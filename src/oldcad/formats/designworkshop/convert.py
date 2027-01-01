"""Turns a DesignWorkshop model into a general drawing.

The file's y grows to the south, so it's turned round here. The program does the same when it makes a DXF.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.designworkshop.document import Group
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Fill, Line, Pen, Place
from oldcad.model.solids import Mesh
from oldcad.shared.hiding import normal_of

PROGRAM = "DesignWorkshop"
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
UNITS = {
    "Feet": "ft",
    "Feet Inches": "ft",  # which are feet with decimals in the file
    "Inches": "in",
    "Miles": "mi",
    "Kilometers": "km",
    "Meters": "m",
    "Centimeters": "cm",
    "Millimeters": "mm",
}
NAMES = {"Cube": "block", "Extrusion": "extrusion", "Polyhedron": "polyhedron", "Polyline": "line"}
MOST = 65535  # of a colour
MAIN = 1  # the number of the view that the program opens with
GRID = 50  # feet across the floor in a new model
LOOK = 5  # feet up, which is where that view looks at in the middle of any floor
AWAY = 29.9014, -51.7907, 27.6138  # and how far off that it's seen from, with such a floor
NEAREST = 0.75  # how much of the way to the eye something can be, before the eye is put further away
ROOM = 1.5
UPRIGHT = 1e-6
DEEPEST = 100  # groups inside groups


def convert(document):
    return _Converter(document).run()


def unit_of(document):
    """The unit of everything in the file. The older version doesn't say, but they fit feet."""
    said = document.settings.get("LengthUnits")
    if said is None:
        return "ft"
    for mark in "./":
        said = said.partition(mark)[0]
    return UNITS.get(said.strip(), "")


def floor_of(document):
    """How far it is across the grid on the floor."""
    usual = GRID * drawing.UNITS["ft"] / drawing.UNITS.get(unit_of(document), drawing.UNITS["ft"])
    try:
        size = float(document.settings["BackgroundGridSizeAndSpacing"].partition(",")[0])
    except (KeyError, ValueError):
        return usual
    return size if math.isfinite(size) and size > 0 else usual


def flipped(point):
    """A place with y the other way round."""
    x, y, z = point
    return x, -y or 0.0, z


def rgb_of(colour):
    return tuple(max(0, min(255, round(level * 255 / MOST))) for level in colour)


def line_colour(rgb):
    """Lines are half as light on the screen as the colour that they have."""
    return tuple(level // 2 for level in rgb)


def seen_from(eye, look, parallel=False):
    """How to turn the model so that somebody at the eye sees it, with the look point in the middle."""
    away = tuple(a - b for a, b in zip(eye, look, strict=True))
    far = math.hypot(*away)
    if not far:
        return None
    back = tuple(value / far for value in away)
    level = math.hypot(*back[:2])
    right = (-back[1] / level, back[0] / level, 0) if level > UPRIGHT else (1, 0, 0)
    up = tuple(back[a] * right[b] - back[b] * right[a] for a, b in ((1, 2), (2, 0), (0, 1)))
    axes = list(zip(right, up, back, strict=True))
    origin = tuple(-sum(a * b for a, b in zip(way, look, strict=True)) for way in (right, up, back))
    return Place(origin, *axes, eye=None if parallel else (0, 0, far))


def mesh_of(solid):
    """The faces of a solid, with its openings cut out of them and the sides of those.

    The corners of the openings come after its own.
    """
    points = [flipped(point) for point in solid.points]
    edges = {frozenset(edge) for edge in solid.edges}
    faces = [list(face) for face in solid.faces]
    hidden = [
        [frozenset(side) not in edges for side in zip(face, [*face[1:], *face[:1]], strict=True)] for face in faces
    ]
    normals = [normal_of([points[place] for place in face]) for face in faces]
    for hole in solid.openings:
        first, count = len(points), len(hole.points) // 2
        points += [flipped(point) for point in hole.points]
        rings = [list(range(start, start + count)) for start in (first, first + count)]
        ways = [_same_way(points, ring, normals[face]) for ring, face in zip(rings, hole.faces, strict=True)]
        for ring, face, same in zip(rings, hole.faces, ways, strict=True):
            _cut(points, faces[face], hidden[face], ring[::-1] if same else ring)
        for a, b in zip(*(list(zip(ring, [*ring[1:], *ring[:1]], strict=True)) for ring in rings), strict=True):
            side = [a[0], a[1], b[1], b[0]]
            faces.append(side if ways[0] else side[::-1])
            hidden.append([False] * 4)
    if not any(map(any, hidden)):
        hidden = []
    return Mesh(points, faces, Pen(colour=Colour(rgb=BLACK)), Fill(Colour(rgb=rgb_of(solid.colour))), hidden=hidden)


def face_of(edges, fill):
    """A flat mesh with one face, whose first edge goes round it and whose others are holes."""
    points, face = list(edges[0]), list(range(len(edges[0])))
    hidden, normal = [False] * len(face), normal_of(points)
    for hole in edges[1:]:
        ring = list(range(len(points), len(points) + len(hole)))
        points += hole
        _cut(points, face, hidden, ring[::-1] if _same_way(points, ring, normal) else ring)
    return Mesh(points, [face], fill=fill, hidden=[hidden])


def _same_way(points, ring, normal):
    """Whether a ring of corners goes round the same way as the face that it's on."""
    own = normal_of([points[place] for place in ring]) if len(ring) > 2 else None
    return bool(own and normal) and sum(a * b for a, b in zip(own, normal, strict=True)) > 0


def _cut(points, face, hidden, ring):
    """Put a hole in a face, by going to it and back along a side that isn't drawn."""
    if not face or not ring:
        return
    here, there = min(
        itertools.product(range(len(face)), range(len(ring))),
        key=lambda pair: math.dist(points[face[pair[0]]], points[ring[pair[1]]]),
    )
    face[here + 1 : here + 1] = [*ring[there:], *ring[: there + 1], face[here]]
    hidden[here : here + 1] = [True, *[False] * len(ring), True, hidden[here]]


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.new = drawing.Drawing(PROGRAM, [], unit_of(document), WHITE, source=document)
        self.new.problem = document.problem

    def run(self):
        new, document = self.new, self.document
        if not new.unit:
            new.note("unit-info: The unit isn't known")
        black = Colour(rgb=BLACK)
        for phase in document.phases:
            new.layers[phase.number] = drawing.Layer(phase.number, black, phase.name, phase.visible, phase.visible)
        found = []  # each with how many groups are inside each other in it
        for item in document.items:
            if not isinstance(item, Group):
                found.append((self.solid(item), 0))
                continue
            if item.count > len(found):
                # As much of a damaged file as there is.
                if not document.problem:
                    raise FormatError("A group has more in it than there is before it")
                new.note("group-changed: A group has lost some of what was in it")
            inside = found[len(found) - item.count :] if item.count <= len(found) else found[:]
            deep = max((deep for _, deep in inside), default=0) + 1
            if deep > DEEPEST:
                raise FormatError("There are too many groups inside each other")
            found[len(found) - len(inside) :] = []
            children = [child for child, _ in inside]
            found.append(
                (
                    drawing.Object(next(self.numbers), "group", name=item.name, children=children, source=item),
                    deep,
                )
            )
        new.objects = [item for item, _ in found]
        self.views()
        return new

    def solid(self, solid):
        made = drawing.Object(next(self.numbers), NAMES[solid.kind], name=solid.name, source=solid)
        if solid.phase in self.new.layers:
            made.layer = solid.phase
        if solid.material:
            name = self.document.materials.get(solid.material, str(solid.material))
            made.attributes["material"] = drawing.Attribute(name)
        if solid.faces:
            made.shapes = [mesh_of(solid)]
            return made
        points = [flipped(point) for point in solid.points]
        pen = Pen(colour=Colour(rgb=line_colour(rgb_of(solid.colour))))
        round_ = _round(solid.edges, len(points))
        if round_ is not None:
            made.shapes = [Line(points, pen, round_)]
        else:
            made.shapes = [Line([points[a], points[b]], pen) for a, b in solid.edges]
        return made

    def views(self):
        """The one that the program opens with, and the saved ones."""
        new = self.new
        points = [point for item in new.everything() for shape in item.shapes for point in shape.points]
        if not points:
            return
        if any(point[2] for point in points):
            view = drawing.View("perspective", turn=self.opening(points))
        else:
            # It's all on the floor, which is only easy to read from above.
            view = drawing.View("plan", turn=Place())
        new.views[MAIN] = view
        for item in new.objects:
            item.view = MAIN
        for number, saved in enumerate(self.document.views, MAIN + 1):
            turn = seen_from(flipped(saved.eye), flipped(saved.look), saved.kind != "Perspective")
            new.views[number] = drawing.View(saved.name, turn=turn or Place(), open=False, same_as=MAIN)

    def opening(self, points):
        """How a model looks when it's opened. The eye is further away if it would be in the middle of it."""
        size = floor_of(self.document) / GRID
        look = 0, 0, LOOK * drawing.UNITS["ft"] / drawing.UNITS.get(self.new.unit, drawing.UNITS["ft"])
        away = tuple(value * size for value in AWAY)
        far = math.hypot(*away)
        turn = seen_from(tuple(a + b for a, b in zip(look, away, strict=True)), look)
        if max(replace(turn, eye=None).point(point)[2] for point in points) < NEAREST * far:
            return turn
        return seen_from(*all_of(points))


def all_of(points, least=0):
    """Where to look at some points from, at least so far away, and the middle of them."""
    low, high = ([way(values) for values in zip(*points, strict=True)] for way in (min, max))
    look = tuple((a + b) / 2 for a, b in zip(low, high, strict=True))
    far = max(least, ROOM * math.dist(low, high)) / math.hypot(*AWAY)
    return tuple(a + b * far for a, b in zip(look, AWAY, strict=True)), look


def _round(edges, count):
    """Whether edges that go from each corner to the next one also go back to the first, or None if they don't."""
    along = [tuple(pair) for pair in itertools.pairwise(range(count))]
    if edges == along:
        return False
    return True if count > 2 and edges == [*along, (count - 1, 0)] else None
