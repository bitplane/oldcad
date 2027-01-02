"""Turns a general drawing into straight lines and flat faces in space, for small programs that only have those.

They're all seen from the front, with y going up.
"""

import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.model.shapes import Area, Fill, Line, Marker, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, lettering
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.fonts.autosketch import FONTS
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, simplify
from oldcad.shared.writer import Writer

UPRIGHT = Place(y=(0, 0, -1), z=(0, 1, 0))  # for a model that has z going up
COARSER = 1000, 300, 100  # how many times smaller than the drawing the errors of a curve can be, if it has to be so
STEPS = 1, 2, 2.5, 4, 5, 8  # and ten times each of those and so on, that a drawing can get bigger or smaller by
SPREAD = 30  # how many powers of ten
SMALL = 4  # times smaller than the room there is, for a drawing that gets bigger
SAME = 1e-9  # of the size of the drawing, between two ends that meet
LETTERS = FONTS["romans"]
ALIKE = str.maketrans(
    {"×": "x", "–": "-", "—": "-", "‘": "'", "’": "'", "“": '"', "”": '"', "ø": "o", "Ø": "O", "µ": "u", "ß": "ss"}
)
_FONT = lettering.KNOWN[LETTERS]


def limits(program, **others):
    """What a program with only lines in space can hold."""
    return Limits(
        program=program,
        unit="",
        shapes=(Line, Area, Marker, Text, Mesh),
        fills=(Fill(),),  # which are only shown by their edges, but the lines of a hatch are lines
        layers=65536,  # which only matter for their colours
        first_layer=0,
        layer_name=0,
        hides_layers=False,
        letters="utf-8",
        line_spacing=True,
        slants=True,
        mirrored_text=True,
        underlines=True,
        wide_lines=True,
        heights=True,
        holes=True,
        **others,
    )


@dataclass
class Wire:
    """A line through some points, or the edge of a flat face if it's closed. One point is a dot."""

    points: list
    rgb: tuple
    closed: bool = False
    kept: object = None  # what it was in the file, if it's from there and hasn't changed


def _way(original):
    """How to turn a drawing so that it's upright when it's seen from the front."""
    if original.front and original.views:
        return None  # as what's written is the sheet
    seen = list(original.walk())
    if original.up == "y" or not any(map(has_depth, seen)):
        return Place()
    plan = all(view.turn is None or view.turn.flat for view in original.views.values())
    return Place() if plan and way_to_face(original, seen) in (None, Place()) else UPRIGHT


class WireWriter(Writer):
    """Puts a drawing in a file for one of these programs, as the `wires` that it became.

    `most` is how much there can be of what it `needs`. Curves get coarser while there's more, and then texts are left
    out. A new drawing gets as many `dots` of the screen, and goes in a `room` that says how far to the right and up from
    the middle there is to see. `deepest` is what a number can be, and `eye` how far away the program looks from.
    """

    most, dots, room, deepest, eye = 1, 0, (0, 0), math.inf, math.inf

    def begin(self):
        if self.before and self.before.unit != self.original.unit:
            self.source = self.before = None

    def unchanged(self):
        seen = {item.id for item in self.original.objects if item.visible}
        return {number: kept for number, kept in super().unchanged().items() if number in seen}

    def needs(self, found):
        """How much of the room there is some wires take."""
        raise NotImplementedError

    def simplified(self):
        plain = self.prepared()
        way, size = _way(plain), None
        for level, parts in enumerate((None, *COARSER, COARSER[-1])):
            self.new = new = simplify(plain, self.limits, size / parts if size and parts else None, self.same, way)
            self.across = _size([point for item in new.objects for shape in item.shapes for point in _points(shape)])
            self.without_text = level > len(COARSER)
            self.wires = self.joined(self.made(new.objects))
            size = self.across
            if self.needs(self.wires) <= self.most:
                break
        else:
            raise FormatError(f"There's more in the drawing than {self.limits.program} has room for")
        if new.unit:
            new.note("unit-info: The file doesn't say what unit its numbers are in")
        if not self.before:
            self.wires = placed(self.wires, new, self.room, self.deepest, self.eye)
        return new

    def keep(self, item, layer):
        self.found.append(Wire([], None, kept=self.same[item.id]))

    def add(self, points, colour, closed, layer):
        """One wire, unless it can't be seen."""
        rgb = self.new.rgb(colour, layer if layer in self.new.layers else min(self.new.layers))
        points = [tuple((*point, 0)[:3]) for point in points]
        if rgb == self.new.paper:
            self.new.note("colour-lost: Something that's the colour of the paper was left out")
        elif points and all(math.isfinite(value) for point in points for value in point):
            self.found.append(Wire(points, rgb, closed))

    def joined(self, found):
        """Lines that meet made into one, and each only once."""
        near = self.across * SAME or 1

        def key(point):
            return tuple(round(value / near) for value in point)

        groups, others, known = {}, [], set()
        for wire in found:
            if wire.kept is not None:
                others.append(wire)
                continue
            points = [point for place, point in enumerate(wire.points) if not place or point != wire.points[place - 1]]
            if len(points) > 1 and key(points[0]) == key(points[-1]):
                points, wire = points[:-1], replace(wire, closed=True)
            look = wire.rgb, frozenset(map(key, points)), len(points) > 2 and wire.closed
            if len(points) < 3 and look in known:
                continue
            known.add(look)
            wire = replace(wire, points=points, closed=wire.closed and len(points) > 2)
            if wire.closed or len(points) == 1:
                others.append(wire)
            else:
                groups.setdefault(wire.rgb, []).append(points)
        for rgb, lines in groups.items():
            for points in _chains(lines, key):
                closed = len(points) > 3 and key(points[0]) == key(points[-1])
                others.append(Wire(points[:-1] if closed else points, rgb, closed))
        return others

    def marker(self, shape, layer):
        if shape.kind != "point":
            self.new.note("marker-lost: A mark for the screen was left out")
            return
        for point in shape.points:
            self.add([point], next(iter(self.new.layers.values())).colour, False, layer)

    def path(self, shape, layer):
        if isinstance(shape, Mesh):
            self.solid(shape, layer)
        else:
            self.edge(shape.points, shape.pen, shape.closed, layer)

    def edge(self, points, pen, closed, layer):
        for part, whole in self.thin(points, pen, closed):
            self.add(part, pen.colour, whole, layer)

    def thin(self, points, pen, closed):
        """A line without a width, or both edges of one that's so wide that they'd show."""
        if not pen.width:
            return [(points, closed)]
        level = len({(*point, 0)[2] for point in points}) == 1
        shows = pen.width * (1 if self.before else self.dots / (self.across or 1)) > 3
        whole = [*points, points[0]] if closed else points
        edge = geometry.widen([point[:2] for point in whole], pen.width) if level and shows else []
        if not edge:
            self.new.note("width-changed: A wide line became a thin one")
            return [(points, closed)]
        self.new.note("width-changed: A wide line became its edges")
        return [([(*point, *points[0][2:]) for point in edge], True)]

    def area(self, shape, layer):
        self.new.note("fill-lost: An area isn't filled, and only has its edges")
        for edge in filter(None, curves.boundaries(shape, 0)):
            if shape.pen:
                self.edge(edge, shape.pen, not shape.open, layer)
            else:
                self.add(edge, shape.fill.colour, True, layer)

    def solid(self, shape, layer):
        look = shape.pen or shape.fill
        if not look:
            return
        if not shape.smooth and not shape.hidden:
            for face in shape.faces:
                self.add([shape.points[place] for place in face], look.colour, True, layer)
            return
        # Something that's round all over has no edges, so it gets the ones between its flat sides.
        for edge in shape.edges or replace(shape, smooth=0, hidden=[]).edges:
            self.add(edge, look.colour, False, layer)

    def text(self, shape, layer):
        plain = "".join(nearest(letter, _FONT.letters) for letter in shape.text.translate(ALIKE))
        if not plain.strip():
            return
        if self.without_text:
            self.new.note("text-lost: A text was left out, as there's too much for the program")
            return
        if plain != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        self.new.note("text-changed: A text became lines, as the program has no others")
        width = shape.width or shape.height * _FONT.width / _FONT.height
        for points in lettering.lines(replace(shape, text=plain, font=LETTERS, width=width)).lines:
            self.add(points, shape.pen.colour, False, layer)


def _chains(lines, key):
    """Lines that meet at their ends, as longer ones."""
    ends = {}
    for number, line in enumerate(lines):
        for point in (line[0], line[-1]):
            ends.setdefault(key(point), []).append(number)
    left = set(range(len(lines)))
    odd = {point for point, there in ends.items() if len(there) % 2}
    found = []
    # A line that starts where an odd number of them meet has to end there anyway.
    for number in sorted(left, key=lambda number: not {key(lines[number][0]), key(lines[number][-1])} & odd):
        if number not in left:
            continue
        left.remove(number)
        line = lines[number]
        chain = list(line if key(line[0]) in odd or key(line[-1]) not in odd else line[::-1])
        while True:
            end = key(chain[-1])
            there = ends[end]
            while there and there[-1] not in left:
                there.pop()
            if not there:
                break
            number = there.pop()
            left.remove(number)
            line = lines[number]
            chain += line[1:] if key(line[0]) == end else line[-2::-1]
        found.append(chain)
    return found


def placed(found, new, room, furthest, eye=math.inf):
    """The same wires at a size that fits, moved to the middle if they have to be.

    `room` is how far to the right and up from the middle there is to see, `furthest` what a number can be, and
    `eye` how far away the program looks from.
    """
    points = [point for wire in found for point in wire.points]
    if not points:
        return found
    ends = [(min(values), max(values)) for values in zip(*points, strict=True)]
    middle = [(low + high) / 2 for low, high in ends]
    half = [(high - low) / 2 for low, high in ends]

    def fits(reach, near):
        bigger = eye / (eye - near) if near < eye < math.inf else 1  # as what's nearer looks
        most = *(length / bigger for length in room), min(furthest, eye / 2)
        return all(one <= there * (1 + 1e-9) for one, there in zip(reach, most, strict=True))

    def stays(size):
        return fits([max(-low, high) * size for low, high in ends], ends[2][1] * size)

    big = not fits([value * SMALL for value in half], half[2] * SMALL)
    if stays(1) and (big or not any(half)):
        return found
    sizes = (step * 10.0**power for power in range(SPREAD, -SPREAD, -1) for step in reversed(STEPS))
    size = next((one for one in sizes if fits([value * one for value in half], half[2] * one)), 0) if any(half) else 1
    if not size:
        raise FormatError("The drawing is too big for the program")
    if size != 1:
        new.note(
            f"scale-changed: It's {max(size, 1 / size):g} times {'bigger' if size > 1 else 'smaller'}, to fit on the screen"
        )
    move = (0, 0, 0)
    if not stays(size):
        move = [-value * size for value in middle]
        new.note("place-changed: It was moved to the middle of the screen")
    return [
        replace(wire, points=[tuple(a * size + b for a, b in zip(point, move, strict=True)) for point in wire.points])
        for wire in found
    ]


def polygons(wire, most):
    """The corners of closed polygons that look like a wire, with so many corners at most.

    A line that isn't closed goes there and back again.
    """
    points = wire.points
    if wire.closed and len(points) <= most:
        return [points]
    points = [*points, points[0]] if wire.closed else points
    step = most // 2
    if len(points) < 3:
        return [points]
    parts = [points[start : start + step + 1] for start in range(0, len(points) - 1, step)]
    return [[*part, *part[-2:0:-1]] for part in parts]


def common(found, most):
    """The colours that are used most, the first one first."""
    return [rgb for rgb, _ in Counter(wire.rgb for wire in found if wire.kept is None).most_common(most)]


def _points(shape):
    points = [shape.position] if isinstance(shape, Text) else getattr(shape, "places", ())
    if isinstance(shape, Area):
        points = [point for edge in shape.boundaries for point in curves.flatten(edge, math.inf)]
    return [(*point, 0)[:3] for point in points]


def _size(points):
    """The longest way across some points."""
    points = [point for point in points if all(map(math.isfinite, point))]
    return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0)
