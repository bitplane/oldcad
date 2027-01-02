"""Turns what's in an Anim8or file into the general model. Its y goes up and its z to the front."""

import itertools
import math
from dataclasses import replace

from oldcad.model import drawing
from oldcad.model.shapes import Bezier, Colour, Fill, Line, Lines, Pen, Place, Text, Texture
from oldcad.model.solids import Mesh
from oldcad.shared import arial, curves, textures
from oldcad.shared.beside import linked, nothing

PROGRAM = "Anim8or"
PAPER = (102, 102, 153)
GREY = (224, 224, 224)  # of anything without a material
BLACK = Pen(colour=Colour(rgb=(0, 0, 0)))  # which every line and text has
DEFAULT = " -- default --"  # the name of no material
CAPITAL = 0.092  # how high a letter is, in the size of a text
LETTER = CAPITAL * arial.LETTER / arial.CAPITAL
SMOOTH = 45  # degrees between two faces that look like one
KINDS = {
    "sphere": "sphere",
    "cube": "block",
    "cylinder": "cylinder",
    "mesh": "mesh",
    "subdivision": "subdivision",
    "pathcom": "line",
    "textcom": "text",
    "group": "group",
    "modifier": "modifier",
}
EDITORS = "figure", "sequence", "scene"
ON_TEXTURE = 4  # a flag of a face
MOST_FACES = 300000  # in a file
MOST_ROUND = 6  # times that a shape is cut finer
CLOSE = 1e-6
ROUNDED = 2e-5  # of a number, which the program writes with five digits


def convert(document):
    return _Converter(document).run()


def place_of(chunk):
    """Where something goes, or None if it stays where it is."""
    base = chunk.find("base")
    if base is None:
        return None
    origin = base.numbers("origin", 3) or (0, 0, 0)
    turn = base.numbers("orientation", 4) or (0, 0, 0, 1)
    size = math.hypot(*turn)
    x, y, z, w = (value / size for value in turn) if size else (0, 0, 0, 1)
    return Place(
        origin,
        (1 - 2 * (y * y + z * z), 2 * (x * y + z * w), 2 * (x * z - y * w)),
        (2 * (x * y - z * w), 1 - 2 * (x * x + z * z), 2 * (y * z + x * w)),
        (2 * (x * z + y * w), 2 * (y * z - x * w), 1 - 2 * (x * x + y * y)),
    )


def files_of(document):
    """The names of the files of its textures, by the textures' own names."""
    files = {chunk.title: chunk.find("file") for chunk in document.every("texture")}
    return {title: str(chunk.values[0]) for title, chunk in files.items() if chunk is not None and chunk.values}


def fill_of(material, files=None, beside=nothing):
    """How a face looks with a material. `files` has the names of the pictures."""
    surface = material.find("surface") if material else None
    if surface is None:
        return Fill(Colour(rgb=GREY))
    light, picture = [0, 0, 0], ""
    for name, usual in (("ambiant", 0.3), ("diffuse", 0.7), ("emissive", 0)):
        part = surface.find(name)
        if part is None:
            continue
        share = part.value("factor", usual)
        rgb = part.numbers("rgb", 3) or GREY
        light = [level + share * own for level, own in zip(light, rgb, strict=True)]
        if name == "diffuse":
            picture = part.value("texturename", "")
    rgb = tuple(max(0, min(255, round(level))) for level in light)
    cover = max(0, min(255, surface.value("alpha", 255))) / 255
    name = (files or {}).get(picture, picture)
    texture = Texture(linked(beside, name) or b"", name) if name else None
    return Fill(Colour(rgb=rgb), cover=cover, texture=texture)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.new = drawing.Drawing(PROGRAM, [], paper=PAPER, up="y", problem=document.problem, source=document)
        self.ids = itertools.count(1)
        self.shared = {chunk.title: chunk for chunk in document.every("material")}
        self.materials = {}
        self.fills = {}  # by the names of the materials
        self.files = files_of(document)
        self.faces = 0

    def run(self):
        new, document = self.new, self.document
        for number, chunk in enumerate(document.every("object"), 1):
            own = {part.title: part for part in chunk.every("material")}
            self.materials, self.fills = self.shared | own, {}
            new.views[number] = drawing.View(chunk.title, turn=Place(), open=number == 1)
            item = drawing.Object(next(self.ids), "object", view=number, name=chunk.title, source=chunk)
            item.children = self.parts(chunk)
            new.objects.append(item)
        self.materials, self.fills = self.shared, {}
        for name in self.shared:
            self.fill(name)
        if len(new.objects) > 1:
            new.note("object-lost: Only the first object is shown, as each has a window of its own")
        for name in EDITORS:
            if count := len(document.every(name)):
                new.note(f"object-lost: A {name} was left out", count=count)
        return new

    def parts(self, chunk):
        return [self.part(part) for part in chunk.chunks if part.name in KINDS]

    def part(self, chunk):
        item = drawing.Object(next(self.ids), KINDS[chunk.name], name=chunk.value("name", ""), source=chunk)
        if chunk.name == "modifier":
            self.modifier(chunk, item)
            return item
        item.place = place_of(chunk)
        if chunk.name == "group":
            item.children = self.parts(chunk)
        elif chunk.name == "pathcom":
            item.shapes = self.path(chunk)
        elif chunk.name == "textcom":
            item.shapes = self.text(chunk)
        elif chunk.name in ("mesh", "subdivision"):
            item.shapes = self.mesh(chunk)
        else:
            points, faces = getattr(self, chunk.name)(chunk)
            if faces:
                fill = self.fill(self.material(chunk))
                spots = _spots(chunk, points, faces) if fill.texture else []
                item.shapes = [Mesh(points, faces, None, fill, math.radians(SMOOTH), on_texture=spots)]
        return item

    # How things look.

    def material(self, chunk):
        found = chunk.value("material", "")
        return found or DEFAULT

    def fill(self, name):
        if name not in self.fills:
            self.fills[name] = fill = self.look(name)
            if fill.material:
                self.new.materials.setdefault(name, fill)
            if fill.texture and not fill.texture.data:
                self.new.note(textures.NOT_HERE)
        return self.fills[name]

    def look(self, name):
        known = self.materials.get(name)
        return replace(fill_of(known, self.files, self.document.beside), material=name if known else "")

    def enough(self, count):
        """Whether there's room for more faces, which are counted."""
        if self.faces + count > MOST_FACES:
            self.new.note("object-lost: There's too much in the file to show all of it")
            return False
        self.faces += count
        return True

    # Solids.

    def round(self, chunk, usual):
        across, along = chunk.numbers("longlat", 2) or usual
        return max(3, int(across)), max(1, int(along))

    def sphere(self, chunk):
        radius = chunk.value("diameter", 0) / 2
        if chunk.find("geodesic"):
            return self.geodesic(radius, max(1, int(chunk.value("geodesic", 1))))
        across, along = self.round(chunk, (12, 8))
        along = max(2, along)
        if not radius or not self.enough(across * along):
            return [], []
        rings = [
            (radius * math.sin(math.pi * ring / along), -radius * math.cos(math.pi * ring / along))
            for ring in range(1, along)
        ]
        points, faces = _tube(rings, across)
        low, high = len(points), len(points) + 1
        last = low - across
        points += [(0, -radius, 0), (0, radius, 0)]
        for side in range(across):
            after = (side + 1) % across
            faces += [[low, after, side], [high, last + side, last + after]]
        return points, faces

    def geodesic(self, radius, cuts):
        """The eight sides of an octahedron, each cut into smaller triangles that are moved out to the sphere."""
        if not radius or not self.enough(8 * cuts * cuts):
            return [], []
        points, faces = {}, []

        def put(*corner):
            size = math.hypot(*corner)
            return points.setdefault(tuple(radius * value / size + 0.0 for value in corner), len(points))

        for x, y, z in itertools.product((1, -1), repeat=3):
            way = 1 if x * y * z > 0 else -1

            def at(a, b, signs=(x, y, z)):
                sizes = a, b, cuts - a - b
                return put(*(size * sign for size, sign in zip(sizes, signs, strict=True)))

            for a in range(cuts):
                for b in range(cuts - a):
                    faces.append([at(a, b), at(a + 1, b), at(a, b + 1)][::way])
                    if a + b + 1 < cuts:
                        faces.append([at(a + 1, b), at(a + 1, b + 1), at(a, b + 1)][::way])
        return list(points), faces

    def cylinder(self, chunk):
        """It stands on its origin, and its start is at the bottom."""
        across, along = self.round(chunk, (12, 8))
        length, start = chunk.value("length", 0), chunk.value("diameter", 0) / 2
        end = chunk.value("topdiameter", 2 * start) / 2
        if not self.enough(across * along + 2):
            return [], []
        steps = [step / along for step in range(along + 1)]
        points, faces = _tube([(start + (end - start) * step, length * step) for step in steps], across)
        if chunk.find("capstart"):
            faces.append(list(range(across))[::-1])
        if chunk.find("capend"):
            faces.append(list(range(along * across, (along + 1) * across)))
        return points, faces

    def cube(self, chunk):
        sizes = chunk.numbers("scale", 3) or (0, 0, 0)
        cuts = [max(1, int(value)) for value in chunk.numbers("divisions", 3) or (1, 1, 1)]
        if not self.enough(2 * (cuts[0] * cuts[1] + cuts[1] * cuts[2] + cuts[0] * cuts[2])):
            return [], []
        points, faces = {}, []
        for axis in range(3):
            one, two = (axis + 1) % 3, (axis + 2) % 3
            for side in (0, 1):
                for a in range(cuts[one]):
                    for b in range(cuts[two]):
                        face = []
                        for p, q in ((a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)):
                            where = [0, 0, 0]
                            where[axis], where[one], where[two] = side * cuts[axis], p, q
                            point = tuple(
                                size * (at / cut - 0.5) for size, at, cut in zip(sizes, where, cuts, strict=True)
                            )
                            face.append(points.setdefault(point, len(points)))
                        faces.append(face if side else face[::-1])
        return list(points), faces

    def mesh(self, chunk):
        """A mesh for each of its materials."""
        points = []
        for point in chunk.find("points").values if chunk.find("points") else []:
            good = isinstance(point, list) and len(point) >= 3 and all(_is_number(value) for value in point[:3])
            points.append(tuple(point[:3]) if good else None)
        places = [
            tuple(place[:2]) if isinstance(place, list) and len(place) > 1 and all(map(_is_number, place)) else None
            for place in (chunk.find("texcoords").values if chunk.find("texcoords") else [])
        ]
        values = chunk.find("faces").values if chunk.find("faces") else []
        found, before, lost = [], [], 0
        for value in values:
            if not isinstance(value, list):
                before.append(value)
                continue
            corners = [corner[0] if isinstance(corner, list) and corner else None for corner in value]
            good = len(corners) > 2 and all(
                isinstance(corner, int) and 0 <= corner < len(points) and points[corner] for corner in corners
            )
            kind = before[2] if len(before) > 2 and isinstance(before[2], int) else 0
            flags = before[1] if len(before) > 1 and isinstance(before[1], int) else 0
            before = []
            if good:
                spots = [_place_on(corner, places) for corner in value] if flags & ON_TEXTURE else []
                spots = [] if None in spots else spots
                found.append((corners[::-1], kind, spots[::-1]))  # as the program has them clockwise, seen from outside
            else:
                lost += 1
        if lost:
            self.new.note("solid-lost: A face that isn't right was left out", count=lost)
        if not found or not self.enough(len(found)):
            return []
        if chunk.name == "subdivision":
            for _ in range(min(MOST_ROUND, int(chunk.value("working", 0)))):
                if not self.enough(sum(len(corners) for corners, *_ in found)):
                    break
                points, found = _rounder(points, found)
        names = chunk.find("materiallist")
        names = [name.title for name in names.every("materialname")] if names else []
        smooth = math.radians(max(0, min(180, chunk.value("smoothangle", SMOOTH))))
        looks = {}
        for corners, kind, spots in found:
            name = names[kind] if 0 <= kind < len(names) else self.material(chunk)
            looks.setdefault(name, []).append((corners, spots))
        made = []
        for name, faces in looks.items():
            used = {}
            fill = self.fill(name)
            spots = [spots for _, spots in faces] if fill.texture else []
            faces = [[used.setdefault(corner, len(used)) for corner in corners] for corners, _ in faces]
            made.append(Mesh([points[corner] for corner in used], faces, None, fill, smooth, on_texture=spots))
        return made

    # Flat things.

    def path(self, chunk):
        made = []
        for line in chunk.every("bezier"):
            knots = []
            for knot in line.every("knot"):
                places = [value for value in knot.values if isinstance(value, list) and len(value) >= 3]
                if not places or not all(_is_number(value) for place in places for value in place[:3]):
                    self.new.note("group-lost: Part of a line that isn't right was left out")
                    continue
                places = [tuple(place[:3]) for place in places[:3]]
                places += [(0, 0, 0)] * (3 - len(places))
                knots.append(places)
            closed = line.find("closed") is not None
            if len(knots) > 1:
                made.append(_line(knots, closed))
        return made

    def text(self, chunk):
        words, size = chunk.value("string", ""), chunk.value("size", 0)
        if not words.strip() or size <= 0:
            return []
        bold, font = chunk.find("bold") is not None, chunk.value("typeface", "Arial")
        return [
            Text(
                (0, 0),
                words,
                font,
                CAPITAL * size,
                LETTER * size,
                slant=arial.SLANT if chunk.find("italic") else 0,
                bold=bold,
                pen=BLACK,
                length=length_of(words, size, bold) if font == "Arial" else 0,
            )
        ]

    # Modifiers, which bend what's in them.

    def modifier(self, chunk, item):
        """What's bound to it is where it is in the object, and not where it is in the modifier."""
        item.children = self.parts(chunk)
        method = chunk.find("method")
        kind = next((value for value in method.values if value != "modifier"), "") if method else ""
        amounts = {}
        for part in method.every("parameter") if method else []:
            values = part.values
            if len(values) > 1 and isinstance(values[0], str) and _is_number(values[1]):
                amounts[values[0]] = values[1]
        length = chunk.value("length", 0)
        item.attributes["modifier"] = drawing.Attribute(str(kind))
        for name, amount in amounts.items():
            item.attributes[name] = drawing.Attribute(amount)
        if not item.children or not any(amounts.values()):
            return
        bend = BENDS.get(kind)
        amount = amounts.get({"bend": "angle"}.get(kind, kind), 0)
        if not bend or not length:
            self.new.note(f"object-changed: What's in a {kind or 'modifier'} modifier is as it was before that")
            return
        here = place_of(chunk) or Place()

        def move(point):
            away = [a - b for a, b in zip(point, here.origin, strict=True)]
            inside = [sum(a * b for a, b in zip(axis, away, strict=True)) for axis in (here.x, here.y, here.z)]
            return here.point(bend(*inside, length, amount))

        item.children = [_bent(child, move, Place()) for child in item.children]


def length_of(words, size, bold=False):
    """How long a text is in Arial."""
    return arial.width(words, bold) * size * CAPITAL / arial.CAPITAL


def _place_on(corner, places):
    """Where the corner of a face in the file is on a texture, or None if that's missing."""
    number = corner[1] if len(corner) > 1 else None
    return places[number] if isinstance(number, int) and 0 <= number < len(places) else None


def _spots(chunk, points, faces):
    """Where the corners of one of the program's own solids are on a texture."""
    if chunk.find("geodesic"):
        return []  # as in the program, where it's only the average colour
    if chunk.name == "cube":
        # It goes straight through from the front to the back.
        sizes = [size or 1 for size in chunk.numbers("scale", 3)]
        return [[(points[at][0] / sizes[0] + 0.5, points[at][1] / sizes[1] + 0.5) for at in face] for face in faces]
    # Once round anything else, starting at the right, and up from its bottom.
    low, high = (pick(point[1] for point in points) for pick in (min, max))
    tall = (high - low) or 1
    found = []
    for face in faces:
        turns = [_turn(points[at]) for at in face]
        known = [turn for turn in turns if turn is not None]
        if max(known, default=0) - min(known, default=0) > 0.5 and len({points[at][1] for at in face}) > 1:
            turns = [turn + 1 if turn is not None and turn < 0.5 else turn for turn in turns]
            known = [turn for turn in turns if turn is not None]
        middle = sum(known) / (len(known) or 1)
        found.append(
            [
                (middle if turn is None else turn, _height(chunk, (points[at][1] - low) / tall))
                for at, turn in zip(face, turns, strict=True)
            ]
        )
    return found


def _turn(point):
    """How far round the y axis something is, or None if it's on that."""
    return math.atan2(-point[2], point[0]) / math.tau % 1 if math.hypot(point[0], point[2]) > CLOSE else None


def _height(chunk, share):
    """How far up a texture something is, which goes by the angle on a ball."""
    return math.acos(max(-1, min(1, 1 - 2 * share))) / math.pi if chunk.name == "sphere" else share


def _is_number(value):
    return isinstance(value, (int, float))


def _tube(rings, across):
    """Points round the y axis for each radius and height, the first of each at the right, and the faces between."""
    points = [
        (radius * math.cos(math.tau * side / across), height, -radius * math.sin(math.tau * side / across))
        for radius, height in rings
        for side in range(across)
    ]
    faces = []
    for start in range(0, (len(rings) - 1) * across, across):
        for side in range(across):
            after = (side + 1) % across
            faces.append([start + side, start + after, start + across + after, start + across + side])
    return points, faces


def _line(knots, closed):
    """A line through some knots, each a place and the ways to the handles after and before it."""
    pairs = list(itertools.pairwise(knots)) + ([(knots[-1], knots[0])] if closed else [])
    points, straight = [knots[0][0]], True
    for (here, out, _), (there, _, back) in pairs:
        one, two = (tuple(a + b for a, b in zip(*ends, strict=True)) for ends in ((here, out), (there, back)))
        points += [one, two, there]
        straight = straight and _along(here, one, there) and _along(here, two, there)
    if straight:
        return Line([knot[0] for knot in knots], BLACK, closed)
    return Bezier(points, BLACK)


def _along(a, point, b):
    """Whether a point is on the straight line between two others, as well as the numbers of a file can say."""
    way, off = ([q - p for p, q in zip(a, end, strict=True)] for end in (b, point))
    size = math.hypot(*way)
    if not size:
        return not any(off)
    along = sum(p * q for p, q in zip(way, off, strict=True)) / size
    beside = math.hypot(*(q - p * along / size for p, q in zip(way, off, strict=True)))
    close = 1e-3 * size + ROUNDED * max(map(abs, (*a, *b)))
    return beside <= close and -close <= along <= size + close


def _rounder(points, faces):
    """The next finer faces of a subdivided solid, as Catmull and Clark did it."""
    points = [point or (0, 0, 0) for point in points]
    middles = [_mean([points[corner] for corner in corners]) for corners, *_ in faces]
    beside, around = {}, {}
    for number, (corners, *_) in enumerate(faces):
        for a, b in zip(corners, [*corners[1:], corners[0]], strict=True):
            beside.setdefault((min(a, b), max(a, b)), []).append(number)
            around.setdefault(a, []).append(number)
    ends = {}
    for edge in beside:
        for corner in edge:
            ends.setdefault(corner, []).append(edge)
    new = []
    for corner, point in enumerate(points):
        touching = ends.get(corner, [])
        open_ = [edge for edge in touching if len(beside[edge]) != 2]
        if open_:
            sides = [_mean([points[a], points[b]]) for a, b in open_]
            point = _mean([point, _mean(sides)]) if len(open_) == 2 else point
        elif touching:
            count = len(touching)
            face = _mean([middles[number] for number in around[corner]])
            side = _mean([_mean([points[a], points[b]]) for a, b in touching])
            point = tuple((f + 2 * s + (count - 3) * p) / count for f, s, p in zip(face, side, point, strict=True))
        new.append(point)
    at = {}
    for (a, b), numbers in beside.items():
        at[a, b] = len(new)
        near = [middles[number] for number in numbers] if len(numbers) == 2 else []
        new.append(_mean([points[a], points[b], *near]))
    found = []
    for (corners, kind, spots), middle in zip(faces, middles, strict=True):
        new.append(middle)
        sides = [at[min(a, b), max(a, b)] for a, b in zip(corners, [*corners[1:], corners[0]], strict=True)]
        halves = [_mean(pair) for pair in zip(spots, [*spots[1:], *spots[:1]], strict=True)]
        for place, corner in enumerate(corners):
            own = [spots[place], halves[place], _mean(spots), halves[place - 1]] if spots else []
            found.append(([corner, sides[place], len(new) - 1, sides[place - 1]], kind, own))
    return new, found


def _mean(points):
    return tuple(sum(values) / len(points) for values in zip(*points, strict=True))


def _twist(x, y, z, length, amount):
    turn = math.radians(amount) * y / length
    return x * math.cos(turn) - z * math.sin(turn), y, x * math.sin(turn) + z * math.cos(turn)


def _taper(x, y, z, length, amount):
    size = 1 - amount * y / length
    return x * size, y, z * size


def _bend(x, y, z, length, amount):
    turn = math.radians(amount)
    if abs(turn) < CLOSE:
        return x, y, z
    radius = length / turn
    here = turn * y / length
    return radius - (radius - x) * math.cos(here), (radius - x) * math.sin(here), z


BENDS = {"twist": _twist, "taper": _taper, "bend": _bend}


def _bent(item, move, outer):
    """An object whose points have all been moved, and its children too."""
    place = item.place.inside(outer) if item.place else outer
    shapes = []
    for shape in item.shapes:
        if isinstance(shape, Mesh):
            shape.points = [move(place.point(point)) for point in shape.points]
        elif isinstance(shape, Text):
            shape = curves.moved(shape, place, CLOSE)
        else:
            lines = [[move(place.point((*point, 0)[:3])) for point in curves.flatten(shape, 0.01)]]
            shape = Lines(lines, shape.pen)
        shapes.append(shape)
    item.shapes, item.place = shapes, None
    item.children = [_bent(child, move, place) for child in item.children]
    return item
