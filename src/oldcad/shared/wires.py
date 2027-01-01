"""Turns a general drawing into straight lines and flat faces in space, for small programs that only have those.

They're all seen from the front, with y going up.
"""

import math
import unicodedata
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.autosketch2.tables import FONTS
from oldcad.model.shapes import Area, Fill, Line, Marker, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, lettering
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.simplify import Limits, at_real_size, simplify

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


def unchanged(original, before):
    """The objects of a drawing that are still as they were in the file, by their numbers."""
    were = {item.id: item for item in before.objects} if before and before.unit == original.unit else {}
    return {item.id: item.source for item in original.objects if item.visible and were.get(item.id) == item}


def wires(original, limits, same, needs, most, seen_across):
    """Every line and face, and the drawing with the notes on what was lost.

    `same` has what's kept from the file. Curves get coarser while `needs` says that it takes more than `most`, and
    then texts are left out. `seen_across` is how many dots of the screen a new drawing gets, or 0 if it stays as big.
    """
    plain = at_real_size(original)
    way, size = _way(plain), None
    for level, parts in enumerate((None, *COARSER, COARSER[-1])):
        new = simplify(plain, limits, size / parts if size and parts else None, same, way)
        maker = _Maker(new, same, seen_across, level > len(COARSER))
        found = maker.run()
        size = maker.across
        if needs(found) <= most:
            break
    else:
        raise FormatError(f"There's more in the drawing than {limits.program} has room for")
    if new.unit:
        new.note("The file doesn't say what unit its numbers are in")
    return found, new


def _way(original):
    """How to turn a drawing so that it's upright when it's seen from the front."""
    if original.sheet and original.views:
        return None  # as what's written is the sheet
    seen = list(original.walk())
    if original.up == "y" or not any(map(has_depth, seen)):
        return Place()
    plan = all(view.turn is None or view.turn.flat for view in original.views.values())
    return Place() if plan and way_to_face(original, seen) in (None, Place()) else UPRIGHT


class _Maker:
    def __init__(self, new, same, dots, without_text):
        self.new, self.same, self.dots, self.without_text = new, same, dots, without_text
        self.across = _size([point for item in new.objects for shape in item.shapes for point in _points(shape)])

    def run(self):
        found = []
        for item in self.new.objects:
            if item.id in self.same:
                found.append(Wire([], None, kept=self.same[item.id]))
                continue
            for shape in item.shapes:
                layer = item.layer if shape.layer is None else shape.layer
                for points, colour, closed in self.lines(shape):
                    rgb = self.new.rgb(colour, layer if layer in self.new.layers else min(self.new.layers))
                    points = [tuple((*point, 0)[:3]) for point in points]
                    if rgb == self.new.paper:
                        self.new.note("Something that's the colour of the paper was left out")
                    elif points and all(math.isfinite(value) for point in points for value in point):
                        found.append(Wire(points, rgb, closed))
        return self.joined(found)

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

    def lines(self, shape):
        """The points along each line of a shape, its colour, and whether it's closed."""
        if isinstance(shape, Text):
            return [(points, shape.pen.colour, False) for points in self.text(shape)]
        if isinstance(shape, Mesh):
            return self.solid(shape)
        if isinstance(shape, Area):
            return self.area(shape)
        if isinstance(shape, Marker):
            if shape.kind == "point":
                colour = next(iter(self.new.layers.values())).colour
                return [([point], colour, False) for point in shape.points]
            self.new.note("A mark for the screen was left out")
            return []
        found = self.thin(shape.points, shape.pen, shape.closed)
        return [(points, shape.pen.colour, closed) for points, closed in found]

    def thin(self, points, pen, closed):
        """A line without a width, or both edges of one that's so wide that they'd show."""
        if not pen.width:
            return [(points, closed)]
        level = len({(*point, 0)[2] for point in points}) == 1
        shows = pen.width * (self.dots / (self.across or 1) if self.dots else 1) > 3
        whole = [*points, points[0]] if closed else points
        edge = geometry.widen([point[:2] for point in whole], pen.width) if level and shows else []
        if not edge:
            self.new.note("A wide line became a thin one")
            return [(points, closed)]
        self.new.note("A wide line became its edges")
        return [([(*point, *points[0][2:]) for point in edge], True)]

    def area(self, shape):
        pen = shape.pen
        colour = (pen or shape.fill).colour
        self.new.note("An area isn't filled, and only has its edges")
        edges = [edge for edge in curves.boundaries(shape, 0) if edge]
        closed = not (pen and shape.open)
        found = [part for edge in edges for part in (self.thin(edge, pen, closed) if pen else [(edge, closed)])]
        return [(points, colour, closed) for points, closed in found]

    def solid(self, shape):
        look = shape.pen or shape.fill
        if not look:
            return []
        if not shape.smooth and not shape.hidden:
            return [([shape.points[place] for place in face], look.colour, True) for face in shape.faces]
        # Something that's round all over has no edges, so it gets the ones between its flat sides.
        edges = shape.edges or replace(shape, smooth=0, hidden=[]).edges
        return [(edge, look.colour, False) for edge in edges]

    def text(self, shape):
        plain = "".join(map(_nearest, shape.text.translate(ALIKE)))
        if not plain.strip() or not shape.height:
            return []
        if self.without_text:
            self.new.note("A text was left out, as there's too much for the program")
            return []
        if plain != shape.text:
            self.new.note("Some of the letters became the nearest ones that there are lines for")
        self.new.note("A text became lines, as the program has no others")
        width = shape.width or shape.height * _FONT.width / _FONT.height
        return lettering.lines(replace(shape, text=plain, font=LETTERS, width=width)).lines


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
    """The same wires at a size that fits, moved to the middle if they have to be, and how much bigger that is.

    `room` is how far to the right and up from the middle there is to see, `furthest` what a number can be, and
    `eye` how far away the program looks from.
    """
    points = [point for wire in found for point in wire.points]
    if not points:
        return found, 1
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
        return found, 1
    sizes = (step * 10.0**power for power in range(SPREAD, -SPREAD, -1) for step in reversed(STEPS))
    size = next((one for one in sizes if fits([value * one for value in half], half[2] * one)), 0) if any(half) else 1
    if not size:
        raise FormatError("The drawing is too big for the program")
    if size != 1:
        new.note(f"It's {max(size, 1 / size):g} times {'bigger' if size > 1 else 'smaller'}, to fit on the screen")
    move = (0, 0, 0)
    if not stays(size):
        move = [-value * size for value in middle]
        new.note("It was moved to the middle of the screen")
    moved = [
        replace(wire, points=[tuple(a * size + b for a, b in zip(point, move, strict=True)) for point in wire.points])
        for wire in found
    ]
    return moved, size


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
    points = [shape.position] if isinstance(shape, Text) else getattr(shape, "points", ())
    if isinstance(shape, Area):
        points = [point for edge in shape.boundaries for point in curves.flatten(edge, math.inf)]
    return [(*point, 0)[:3] for point in points]


def _size(points):
    """The longest way across some points."""
    points = [point for point in points if all(map(math.isfinite, point))]
    return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0)


def _nearest(letter):
    """The same letter if there are lines for it, or else without its accent, or a question mark."""
    plain = unicodedata.normalize("NFKD", letter)[0]
    return next((one for one in (letter, plain) if one in _FONT.letters or one.isspace()), "?")
