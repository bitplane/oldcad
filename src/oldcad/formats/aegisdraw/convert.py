"""Turns what's in a file from Aegis Draw into a general drawing.

The file never says what its numbers are: the program shows the same ones as plain numbers, feet or inches.
"""

import itertools
import math
from dataclasses import replace

from oldcad.formats.aegisdraw import document as raw
from oldcad.formats.aegisdraw import letters, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import curves
from oldcad.shared.dimensions import towards, way_to

PROGRAM = "Aegis Draw"
INCH = 25.4
WORDS = {
    raw.CIRCLE: "circle",
    raw.TEXT: "text",
    raw.DIMENSION: "dimension",
    raw.COPY: "part",
    raw.ARC: "arc",
    raw.ELLIPSE: "ellipse",
}
ROUNDED = 2e-5  # how far two numbers can be apart that should be the same
PLACES = 4  # after the point in the number of a dimension


def convert(document):
    """What's in a file, in whatever its numbers are."""
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document, self.numbers, self.is_2000 = document, itertools.count(1), document.is_2000
        paper = tables.palette(self.is_2000)[tables.PAPER]
        self.new = drawing.Drawing(PROGRAM, [], "", paper, palette=list(tables.palette(self.is_2000)), source=document)
        self.new.problem = document.problem
        self.parts = {}  # the symbol and the things of each, by its name

    def run(self):
        document, new = self.document, self.new
        for part in document.parts:
            if not document.is_part:
                symbol = drawing.Object(next(self.numbers), "part", name=_text(part.name), source=part)
                symbol.children = self.objects(part.elements)
                self.parts.setdefault(part.name, (symbol, part.elements))
                new.symbols.append(symbol)
        new.objects = self.objects(document.parts[0].elements if document.is_part else document.elements)
        scale = None if document.is_part or document.scale in (0, 1) else abs(document.scale) / INCH
        used = {item.layer for item in new.everything() if item.layer is not None} | {0}
        for number in sorted(used):
            new.layers[number] = drawing.Layer(number, Colour(0, (0, 0, 0)), layer_name(number), scale=scale)
        if not document.is_part:
            left, bottom, wide, high = document.sheet
            if wide > 0 and high > 0:
                new.last_view = drawing.SavedView("", (left, bottom, left + wide, bottom + high))
        return new

    def objects(self, elements):
        return [self.made(one) for one in elements]

    def made(self, one):
        item = drawing.Object(next(self.numbers), WORDS.get(one.kind, ""), one.layer, source=one)
        if one.kind == raw.COPY:
            self.copy(item, one)
            return item
        item.word = item.word or _word_for(one)
        item.shapes = [shape_of(one, self.is_2000)]
        if one.kind == raw.DIMENSION:
            (shape,) = item.shapes
            item.drawn, item.worked_out = picture(*shape.places[:2], *one.numbers[4:], shape.pen), True
        return item

    def copy(self, item, one):
        """A part that's in the drawing.

        If it's stretched, the program still has round circles and upright letters, and a dimension in it never gets
        smaller letters. No other program has copies like that, so those are what the part looks like.
        """
        x, y, across, up, angle, _ = one.numbers
        symbol, elements = self.parts.get(one.text, (None, ()))
        if not symbol:
            self.new.note("symbol-lost: A part isn't in the file")
            return
        if math.isclose(abs(across), abs(up), rel_tol=ROUNDED):
            up = math.copysign(across, up)  # as they only have 6 digits
        place = Place.at((x, y), (across, up), angle)
        item.shapes = [Reference(_text(one.text), place, symbol.id)]
        item.name = _text(one.text)
        if any(_looks_different(one, place, abs(across) == abs(up)) for one in elements):
            item.shapes = [shape for part in elements for shape in self.stretched(part, place)]

    def stretched(self, one, place):
        """What a part has of one thing in it, if that isn't what the place alone would make of it."""
        if one.kind == raw.COPY:
            return []  # as the programs don't put parts in parts
        shape = shape_of(one, self.is_2000)
        if one.kind == raw.DIMENSION:
            ends = [place.point(point) for point in shape.places[:2]]
            return [replace(part, layer=one.layer) for part in picture(*ends, *one.numbers[4:], shape.pen)]
        if one.kind == raw.CIRCLE:
            moved = _with(shape, place.point(one.numbers[:2]), lambda found: {"radius": found.radius * place.scale[1]})
        elif one.kind == raw.ELLIPSE:
            x, y, wide, high, angle = one.numbers
            across, up = place.direction((wide * math.cos(angle), wide * math.sin(angle)))[:2]
            # The other axis stays square to the first one, and what's inside is as big as it should be.
            longer = math.hypot(across, up) or 1e-9
            size = {
                "radii": (longer, wide * high * place.scale[0] * place.scale[1] / longer),
                "angle": math.atan2(up, across),
            }
            moved = _with(shape, place.point((x, y)), lambda found: size)
        elif one.kind == raw.ARC:
            ends = [
                place.direction((shape.radius * math.cos(angle), shape.radius * math.sin(angle)))[:2]
                for angle in ((shape.start, shape.end) if not place.mirrored else (shape.end, shape.start))
            ]
            start, end = (math.atan2(y, x) for x, y in ends)
            centre = place.point(one.numbers[:2])
            moved = replace(shape, centre=centre, radius=math.hypot(*ends[0]), start=start, end=_after(start, end))
        else:
            moved = curves.moved(shape, place, 0)
            if one.kind == raw.TEXT:
                # It starts straight above the corner of its first letter, as it doesn't slant.
                corner, way = place.point(one.numbers[:2]), moved.angle
                x, y = (a - b for a, b in zip(moved.position[:2], corner[:2], strict=True))
                start = towards(corner, way + math.pi / 2, y * math.cos(way) - x * math.sin(way))
                moved = replace(moved, slant=0, position=start)
        moved.layer = one.layer
        return [moved]


def _looks_different(one, place, even):
    """Whether a thing of a part isn't what the place of a copy would make of it."""
    if one.kind != raw.DIMENSION:
        return not even and one.kind != raw.PATH
    first, second = (place.point(point) for point in upright(one.numbers[:2], one.numbers[2:4]))
    return not even or place.mirrored or not math.isclose(place.scale[0], 1) or upright(first, second)[0] != first


def _with(shape, centre, change):
    """A circle or an ellipse at another place, which can be the edge of a filled one."""
    if isinstance(shape, Area):
        (edge,) = shape.boundaries
        return replace(shape, boundaries=[replace(edge, centre=centre, **change(edge))])
    return replace(shape, centre=centre, **change(shape))


def _after(start, end):
    """The end of an arc, which goes round to the left from its start."""
    return start + ((end - start) % math.tau or math.tau)


def _text(name):
    return name.decode("latin-1")


def layer_name(number):
    """The letter and the row of a layer in the program's table, such as A0."""
    return f"{chr(ord('A') + number % raw.ACROSS)}{number // raw.ACROSS}"


def _word_for(one):
    """What a path is."""
    if one.looks & raw.FREEHAND:
        return "freehand"
    if len(one.numbers) < 3:
        return "line"
    return "polygon" if one.numbers[0] == one.numbers[-1] else "path"


def smooth(points):
    """The points of the curve that the program draws through the corners of a path.

    The way that it goes at a corner is from the one before to the one after. How far that pulls it is how far it is to
    the next corner, along both axes together.
    """
    closed = points[0] == points[-1]
    before = [points[-2] if closed else points[0], *points[:-1]]
    after = [*points[1:], points[1] if closed else points[-1]]
    ways = []
    for (ax, ay), (bx, by) in zip(before, after, strict=True):
        far = abs(bx - ax) + abs(by - ay)
        ways.append(((bx - ax) / far, (by - ay) / far) if far else (0, 0))
    found = [points[0]]
    for (a, way), (b, other) in itertools.pairwise(zip(points, ways, strict=True)):
        third = (abs(b[0] - a[0]) + abs(b[1] - a[1])) / 3
        found += [
            (a[0] + way[0] * third, a[1] + way[1] * third),
            (b[0] - other[0] * third, b[1] - other[1] * third),
            b,
        ]
    return found


def corners_of(points):
    """The corners of a path that a curve is the smooth one of, or None if it's another curve."""
    found = points[::3]
    if len(points) % 3 != 1 or len(found) < 3:
        return None
    near = 1e-4 * max(max(values) - min(values) for values in zip(*found, strict=True))
    again = zip(smooth(found), points, strict=True)
    return found if all(math.dist(a, b[:2]) <= near for a, b in again) else None


def pen_of(one, is_2000):
    dots = tables.LINES[one.pattern] if 0 <= one.pattern < len(tables.LINES) else ()
    weight = tables.WEIGHTS[min(max(one.weight, 0), 3)]
    return Pen(weight, dots, colour=tables.colour(one.colour, is_2000))


def fill_of(one, is_2000):
    rows = tables.FILLS[one.pattern] if 0 <= one.pattern < len(tables.FILLS) else ()
    cover = sum(row.bit_count() for row in rows) / 64 if rows else 1
    return Fill(tables.colour(one.colour, is_2000), cover=cover, dots=rows)


def shape_of(one, is_2000):
    """What one thing is, if it's not a part."""
    pen, numbers = pen_of(one, is_2000), one.numbers
    if one.kind == raw.TEXT:
        return _letters(one, pen)
    if one.kind == raw.DIMENSION:
        first, second = upright(numbers[:2], numbers[2:4])
        line = towards(first, way_to(first, second) + math.pi / 2, numbers[5] / 2)
        roles = "first", "second", "line"
        return Dimension("aligned", named(roles, [numbers[:2], numbers[2:4], line]), 0, "", pen)
    if one.kind == raw.ARC:
        x, y, radius, start, end = numbers
        return Arc((x, y), abs(radius), start, _after(start, end), pen)
    filled = bool(one.looks & raw.FILLED)
    if filled and (one.kind != raw.PATH or len(numbers) > 2):
        pen = Pen(colour=pen.colour)
    else:
        filled = False
    if one.kind == raw.CIRCLE:
        edge = Arc(numbers[:2], abs(numbers[2]), 0, math.tau, pen)
    elif one.kind == raw.ELLIPSE:
        edge = Ellipse(numbers[:2], (abs(numbers[2]), abs(numbers[3])), numbers[4], 0, math.tau, pen)
    else:
        points = list(numbers) or [(0, 0)]
        closed = len(points) > 3 and points[0] == points[-1]
        if one.looks & raw.SMOOTH and len(points) > 2:
            edge = Bezier(smooth(points), pen)
        elif filled:
            edge = points[:-1] if closed else points
        else:
            edge = Line(points[:-1] if closed else points * 2 if len(points) == 1 else points, pen, closed)
    return Area([edge], fill_of(one, is_2000), pen) if filled else edge


def _letters(one, pen):
    """A text, whose place in the file is the corner of the first letter's room, below the line that it stands on."""
    x, y, wide, high, angle = one.numbers
    if wide < 0:
        wide, high, angle = -wide, -high, angle + math.pi
    place = towards((x, y), angle + math.pi / 2, high * letters.BASE / letters.CELL)
    return Text(
        place,
        _text(one.text),
        letters.FONT,
        abs(high) * letters.HEIGHT / letters.CELL,
        wide,
        angle,
        mirrored=high < 0,
        proportional=False,
        pen=replace(pen, dots=()),
        length=wide * len(one.text),
    )


# Dimensions. The file only has what one measures, and how big its letters are.


def figure(length):
    """The number of a dimension, as the program writes it."""
    steps = math.floor(length * 10**PLACES + 0.5 + 1e-6)
    return f"{steps / 10**PLACES:.{PLACES}f}".rstrip("0").rstrip(".")


def upright(first, second):
    """The ends of a dimension from the left to the right, or from the bottom to the top."""
    ways = [round(b - a, 9) for a, b in zip(first[:2], second[:2], strict=True)]
    return (first, second) if ways > [0, 0] else (second, first)


def picture(first, second, wide, high, pen, text=None):
    """The lines and the text that the program draws for a dimension.

    It stands on what it measures, and is as high as its letters are. Each arrow is twice as long as one of those.
    """
    first, second = (point[:2] for point in upright(first, second))
    length, way = math.dist(first, second), way_to(first, second)
    up = way + math.pi / 2
    text = figure(length) if text is None else text
    middle = length / 2

    def at(along, above):
        return towards(towards(first, way, along), up, above)

    found = []
    for side in (1, -1):
        tip = 0 if side > 0 else length
        back = tip + side * 2 * wide
        near = middle - side * wide * (len(text) / 2 + 1)
        found += [
            Line([at(tip, 0), at(tip, high)], pen),
            Line([at(back, high / 2), at(near, high / 2)], pen),
            Line([at(tip, high / 2), at(back, high * 3 / 4), at(back, high / 4)], pen, True),
        ]
    start = at(middle - wide * len(text) / 2, high * letters.BASE / letters.CELL)
    height = high * letters.HEIGHT / letters.CELL
    return [
        *found,
        Text(start, text, letters.FONT, height, wide, way, proportional=False, pen=pen, length=wide * len(text)),
    ]
