"""Turns what's in a Metasequoia file into the general model. Its y goes up and its z to the front."""

import itertools
import math
from dataclasses import replace

from oldcad.formats.metasequoia import patch
from oldcad.formats.metasequoia.document import unquoted
from oldcad.model import drawing
from oldcad.model.drawing import Attribute, Object
from oldcad.model.shapes import Colour, Fill, Lines, Pen, Place, Texture
from oldcad.model.solids import Mesh
from oldcad.shared import textures
from oldcad.shared.beside import linked, nothing

PROGRAM = "Metasequoia"
PAPER = (30, 63, 87)
WHITE = Fill(Colour(rgb=(255, 255, 255)))  # a face without a material
VIEW = 1
AXES = "x", "y", "z"
MIRRORS = {1: "separated", 2: "joined"}
PATCHES = {1: "spline type 1", 2: "spline type 2"}
SEGMENTS = 4  # that each side of a patch is in, if the file doesn't say
MOST_FACES = 300000  # in a file
ROUND = 16  # sides of a blob
HALF = [(0.5 * math.sin(math.pi * step / 8), 0.5 * math.cos(math.pi * step / 8)) for step in range(9)]  # of a circle
# What goes round the middle of each kind of blob to make it, for a scale of one: how far out and how far up.
BLOBS = {
    "sphere": HALF,
    "cylinder": [(0, 0.5), (0.5, 0.5), (0.5, -0.5), (0, -0.5)],
    "box": [(0, 0.5), (0.5, 0.5), (0.5, -0.5), (0, -0.5)],
    "cone": [(0, 0.2), (0.45, -0.75), (0, -0.75)],
    "pyramid": [(0, 0.2), (0.45, -0.75), (0, -0.75)],
    "roundcube": [(0, 0.3), (0.4, 0.3), (0.55, 0.1), (0.55, -0.1), (0.4, -0.3), (0, -0.3)],
    "roundcylinder": [(out * 0.66, up * 0.66 + math.copysign(0.32, up)) for out, up in HALF if abs(up) > 0.01],
}
SQUARE = "box", "pyramid", "roundcube"
HOLLOW = "torus", "tube"
WEIGHT = 0.25  # how thick the hollow ones are, if the file doesn't say


def convert(document):
    """The model in a file, seen from where the program starts."""
    return _Converter(document).run()


def fill_of(material, beside=nothing):
    """How a face looks with a material."""
    if material is None:
        return WHITE
    name = material.picture
    texture = Texture(linked(beside, name) or b"", name) if name else None
    return Fill(Colour(rgb=_rgb(material.colour)), cover=max(0, min(1, material.cover)), texture=texture)


def view_of(scene):
    """The place that turns a model the way that it's looked at."""
    across, up = scene.number("head"), scene.number("pich")
    left, low, away = scene.numbers("pos", (0, 0, 1500))
    centre = scene.numbers("lookat", (0, 0, 0))
    cos, sin = math.cos(across), math.sin(across)
    level, tilt = math.cos(up), math.sin(up)
    axes = (cos, tilt * sin, -level * sin), (0, level, tilt), (sin, -tilt * cos, level * cos)
    origin = tuple(
        -sum(value * axis[row] for value, axis in zip(centre, axes, strict=True)) - shift
        for row, shift in enumerate((left, low, 0))
    )
    eye = None if scene.number("ortho") or away <= 0 else (0, 0, away)
    return Place(origin, *axes, eye)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.new = drawing.Drawing(PROGRAM, [], paper=PAPER, up="y", problem=document.problem, source=document)
        self.ids = itertools.count(1)
        self.faces = 0
        self.fills = {}  # by the numbers of the materials

    def run(self):
        new, document = self.new, self.document
        scene = document.find("Scene")
        new.views[VIEW] = drawing.View("Perspective", turn=view_of(scene) if scene else Place())
        for solid in document.solids:
            new.objects.append(self.solid(solid))
        for block in document.blocks:
            if block.name == "Blob":
                new.objects.append(self.blobs(block))
        for number, material in enumerate(document.materials):
            new.materials.setdefault(material.name, self.fill(number))
        if document.materials and not new.objects:
            new.note("object-info: It only has materials in it")
        if document.find("BackImage"):
            new.note("picture-lost: The pictures behind the views are left out")
        return new

    def enough(self, count):
        """Whether there's room for more faces, which are counted."""
        if self.faces + count > MOST_FACES:
            self.new.note("object-lost: There's too much in the file to show all of it")
            return False
        self.faces += count
        return True

    def solid(self, solid):
        block = solid.block
        item = Object(next(self.ids), "object", view=VIEW, name=solid.name, source=solid)
        item.visible = block.number("visible", 15) != 0
        pen = Pen(colour=Colour(rgb=_rgb(block.numbers("color", (1, 1, 1)))))
        smooth = math.radians(max(0, min(180, block.number("facet", 59.5)))) if block.number("shading", 1) else 0
        faces = [(face.corners, face.material, face.spots) for face in solid.faces]
        points, more = self.finished(solid, faces, item)
        found = self.looks(points, more, pen, smooth)
        if more == faces:
            item.shapes = found
        else:
            # The file only has the corners that it's made from, which nobody sees.
            item.drawn, item.worked_out = found, True
        return item

    def finished(self, solid, faces, item):
        """What the program makes of an object by its settings."""
        block, points = solid.block, solid.points
        if block.number("lathe"):
            axis = int(block.number("lathe_axis")) % 3
            steps = max(3, min(1000, int(block.number("lathe_seg", 12))))
            item.attributes["lathe"] = Attribute(f"{steps} round {AXES[axis]}")
            points, faces = self.turned(points, faces, axis, steps)
        mirror, sides = int(block.number("mirror")), int(block.number("mirror_axis", 1))
        if mirror in MIRRORS:
            named = [name for place, name in enumerate(AXES) if sides >> place & 1]
            item.attributes["mirror"] = Attribute(f"{MIRRORS[mirror]}, {' '.join(named)}")
        if mirror == 2:
            points, faces = self.mirrored(points, faces, sides, block.number("mirror_dis", math.inf))
        if kind := int(block.number("patch")):
            segments = max(1, min(100, int(block.number("segment", SEGMENTS))))
            item.attributes["patch"] = Attribute(PATCHES.get(kind, str(kind)))
            item.attributes["segments"] = Attribute(segments)
            points, faces = self.patched(points, faces, segments, kind)
        if mirror == 1:
            points, faces = self.mirrored(points, faces, sides)
        return points, faces

    def looks(self, points, faces, pen, smooth):
        """A mesh for each of the materials, and the lines."""
        found = {}
        for corners, material, spots in faces:
            if len(corners) > 1:
                found.setdefault("line" if len(corners) == 2 else material, []).append((corners, spots))
        made = []
        for look, group in found.items():
            if look == "line":
                made.append(Lines([[points[corner] for corner in corners] for corners, _ in group], pen))
                continue
            used, places = {}, group
            # The program has them clockwise, seen from outside.
            group = [[used.setdefault(corner, len(used)) for corner in reversed(corners)] for corners, _ in places]
            known = look is not None and 0 <= look < len(self.document.materials)
            fill = self.fill(look if known else None)
            spots = [spots[::-1] for _, spots in places] if fill.texture else []
            made.append(Mesh([points[corner] for corner in used], group, None, fill, smooth, on_texture=spots))
        return made

    def fill(self, number):
        if number not in self.fills:
            material = None if number is None else self.document.materials[number]
            fill = fill_of(material, self.document.beside)
            self.fills[number] = fill = replace(fill, material=material.name) if material else fill
            if fill.texture and not fill.texture.data:
                self.new.note(textures.NOT_HERE)
            if material and "aplane(" in material.row:
                self.new.note("fill-changed: A picture that says how see-through something is was left out")
        return self.fills[number]

    def turned(self, points, faces, axis, steps):
        """Lines go round an axis, starting from another axis. They have no material."""
        lines = [corners for corners, *_ in faces if len(corners) == 2]
        if not lines or not self.enough(len(lines) * steps):
            return points, faces
        one, two = (place for place in range(3) if place != axis)
        points, made = list(points), [face for face in faces if len(face[0]) != 2]
        rings = {}
        for corner in {corner for corners in lines for corner in corners}:
            rings[corner] = []
            reach = math.hypot(points[corner][one], points[corner][two])
            for step in range(steps):
                cos, sin = math.cos(math.tau * step / steps), math.sin(math.tau * step / steps)
                point = list(points[corner])
                point[one], point[two] = reach * cos, reach * sin
                rings[corner].append(len(points))
                points.append(tuple(point))
        for start, end in lines:
            for step in range(steps):
                after = (step + 1) % steps
                made.append(([rings[start][step], rings[end][step], rings[end][after], rings[start][after]], None, []))
        return points, made

    def mirrored(self, points, faces, sides, reach=0):
        """The same things on the other side too, joined to these if they're within reach of the mirror."""
        for axis in range(3):
            if not sides >> axis & 1 or not self.enough(len(faces)):
                continue
            count = len(points)
            other = [tuple(-value if place == axis else value for place, value in enumerate(point)) for point in points]
            both = faces + [
                ([corner + count for corner in reversed(corners)], look, spots[::-1]) for corners, look, spots in faces
            ]
            both += _between(points, faces, axis, reach)
            points, faces = [*points, *other], both
        return points, faces

    def patched(self, points, faces, segments, kind):
        """The curved surface of a cage. Only what has four corners is in it, as in the program."""
        flat = [face for face in faces if len(face[0]) == 2]
        cage = [face for face in faces if len(face[0]) == 4]
        if len(flat) + len(cage) < len(faces):
            self.new.note("solid-info: Triangles in a curved patch don't show, as in the program")
        if not cage or not self.enough(len(cage) * segments**2):
            return points, flat
        found, made = patch.surface(points, cage, segments, kind)
        start = len(points)
        return [*points, *found], flat + [([corner + start for corner in corners], *rest) for corners, *rest in made]

    def blobs(self, block):
        item = Object(next(self.ids), "blobs", view=VIEW, name=unquoted(block.words[0]) if block.words else "")
        item.source = block
        for part in block.blocks:
            outline = _outline(part)
            if not outline or not self.enough(ROUND * len(outline)):
                self.new.note("solid-lost: A blob was left out")
                continue
            if any(part.numbers("angle", (0, 0, 0))):
                self.new.note("solid-changed: A blob that was turned is straight")
            centre, scale = part.numbers("pos", (0, 0, 0)), part.numbers("scale", (100, 100, 100))
            points, faces = _swept(outline, 4 if part.name in SQUARE else ROUND, part.name in HOLLOW)
            points = [
                tuple(at + size * n for at, size, n in zip(centre, scale, point, strict=True)) for point in points
            ]
            item.shapes.append(Mesh(points, faces, None, WHITE, math.pi / 4))
        if item.shapes:
            self.new.note("solid-info: Blobs are about the right size, and don't flow into each other")
        return item


def _between(points, faces, axis, reach):
    """Faces between the open edges near a mirror and the same ones on its other side."""
    beside = {}
    for corners, look, _ in faces:
        if len(corners) > 2:
            for a, b in zip(corners, [*corners[1:], corners[0]], strict=True):
                beside.setdefault((min(a, b), max(a, b)), []).append((a, b, look))
    count, made = len(points), []
    for uses in beside.values():
        a, b, look = uses[0]
        far = max(abs(points[a][axis]), abs(points[b][axis]))
        if len(uses) == 1 and 0 < far <= reach:
            made.append(([b, a, a + count, b + count], look, []))
    return made


def _outline(blob):
    if blob.name not in HOLLOW:
        return BLOBS.get(blob.name)
    thick = max(0.01, min(1, blob.number("weight", WEIGHT))) / 2
    if blob.name == "tube":
        return [(0.5 + thick, 0.5), (0.5 + thick, -0.5), (0.5 - thick, -0.5), (0.5 - thick, 0.5)]
    turns = (math.tau * step / 8 for step in range(8))
    return [(0.5 + thick * math.cos(turn), -thick * math.sin(turn)) for turn in turns]


def _swept(outline, sides, hollow):
    """The points and faces that an outline makes round the middle. One with four sides is as wide as it's far out."""
    points, rings = [], []
    for out, up in outline:
        if out < 1e-9:
            rings.append([len(points)] * sides)
            points.append((0, up, 0))
            continue
        rings.append(list(range(len(points), len(points) + sides)))
        far = out * math.sqrt(2) if sides == 4 else out
        turns = (math.tau * (side + 0.5) / sides for side in range(sides))
        points += [(far * math.cos(turn), up, -far * math.sin(turn)) for turn in turns]
    faces = []
    for upper, lower in zip(rings, rings[1:] + rings[:1] if hollow else rings[1:], strict=False):
        for side in range(sides):
            after = (side + 1) % sides
            corners = [upper[side], lower[side], lower[after], upper[after]]
            faces.append([corner for place, corner in enumerate(corners) if corner != corners[place - 1]])
    return points, faces


def _rgb(colour):
    return tuple(max(0, min(255, round(value * 255))) for value in colour)
