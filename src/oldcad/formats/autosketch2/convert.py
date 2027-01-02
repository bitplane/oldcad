"""Turns what's in an AutoSketch 2.0 file into a general drawing."""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.autosketch2 import document as raw
from oldcad.formats.autosketch2 import tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, BSpline, Colour, Dimension, Fill, Line, Marker, Pen, Text, named
from oldcad.shared import lettering
from oldcad.shared.dimensions import SIDES
from oldcad.shared.fonts import autosketch

KINDS = {
    raw.POINT: "point",
    raw.LINE: "line",
    raw.DIMENSION: "dimension",
    raw.TEXT: "text",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.GROUP: "group",
    raw.FILL: "fill",
}
PATHS = {raw.OPEN: "polyline", raw.CLOSED: "polygon", raw.CURVE: "curve", raw.CLOSED_CURVE: "closed curve"}
FRAMES = "plot box", "clip box"
DEGREE = 3
LEVEL = 1e-6  # how far from level the line of a dimension can be, for each unit of its length


@dataclass(frozen=True)
class Style:
    """What a dimension has besides its points and what it says.

    The points are the two that it measures and one that its line goes through. An angle has the first
    end of one line, the second of the other, the first of that, the second of the first line, and then
    a point on its arc.
    """

    height: float  # of its text, which its arrows and gaps depend on
    font: str
    architectural: bool = False
    digits: int = 3


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


class _Converter:
    def __init__(self, document, tolerant):
        self.document, self.tolerant = document, tolerant
        self.problem = document.problem
        self.style_size = document.float(raw.STYLE_SIZE)
        self.framed = document.number(raw.FRAME)
        self.count = 0

    def run(self):
        document = self.document
        objects = [self.object(record) for record in document.records]
        shown = document.number(raw.LAYERS_SHOWN)
        layers = {}
        for number in range(1, tables.LAYERS + 1):
            visible = bool(shown >> number & 1)
            layers[number] = drawing.Layer(number, colour_of(tables.BLACK), "", visible, visible)
        return drawing.Drawing(
            program="AutoSketch",
            objects=objects,
            unit=self.unit(),
            layers=layers,
            palette=tables.COLOURS,
            problem=self.problem,
            source=document,
        )

    def unit(self):
        """The unit, which only shows in how dimensions are written."""
        document = self.document
        if document.number(raw.UNITS):
            return "in"
        suffix = document.suffix.lower()
        suffix = {'"': "in", "'": "ft"}.get(suffix, suffix)
        return suffix if suffix in drawing.UNITS else ""

    def object(self, record):
        self.count += 1
        kind = KINDS.get(record.kind)
        if record.kind == raw.PATH:
            kind = PATHS[record.number(raw.SORT) & 3]
        elif record.kind == raw.FRAMES:
            kind = FRAMES[record.data[raw.SORT + 1] & 1]
        item = drawing.Object(self.count, kind, record.number(raw.LAYER), source=record)
        if kind == "group":
            item.children = [self.object(member) for member in record.members]
            return item
        try:
            item.shapes = self.shapes(record, kind)
            item.drawn = self.drawn(record, item.shapes[0])
            item.worked_out = item.drawn is not None and kind != "dimension"
        except FormatError as error:
            if not self.tolerant:
                raise
            self.problem = self.problem or str(error)
        return item

    def pen(self, record):
        style = record.number(raw.STYLE)
        dashes = tables.STYLES[style] if style < len(tables.STYLES) else ()
        return Pen(dashes=tuple(length * self.style_size for length in dashes), colour=self.colour(record))

    def colour(self, record):
        return colour_of(record.number(raw.COLOUR))

    def shapes(self, record, kind):
        pen, start = self.pen(record), raw.INSIDE
        if kind == "point":
            return [Marker("point", record.points(start, 1))]
        if kind in FRAMES:
            (left, bottom), (right, top) = record.points(62, 2)
            return [Marker(kind, [(left, bottom), (right, bottom), (right, top), (left, top)])]
        if kind == "line":
            return [Line(record.points(start, 2), pen)]
        if kind == "circle":
            *centre, radius = record.floats(start, 3)
            return [Arc(tuple(centre), radius, 0, math.tau, pen)]
        if kind == "arc":
            return [arc(record, start, pen)]
        if kind == "fill":
            points = record.points(raw.FILL_POINTS, record.data[raw.FILL_COUNT])
            return [Area([points], Fill(self.colour(record)))]
        if kind == "text":
            return [self.text(record)]
        if kind == "dimension":
            return [self.dimension(record)]
        points = record.points(raw.PATH_POINTS, (len(record.data) - raw.PATH_POINTS - raw.CHECK) // 8)
        closed = bool(record.number(raw.SORT) & 1)
        if "curve" in kind and points:
            return [curve(points, closed, pen)]
        return [Line(points, pen, closed)]

    def text(self, record):
        height, angle, factor, slant = record.floats(54, 4)
        letters, underlined = tables.plain(record.data[raw.LETTERS : -raw.CHECK].decode("latin-1"))
        font = record.string(86, 13)
        length = math.dist(*record.points(raw.INSIDE, 2))
        place, colour = record.points(raw.INSIDE, 1)[0], self.colour(record)
        shape = lettered(place, letters, font, height, colour, angle, factor, slant, length)
        return replace(shape, underlined=underlined)

    def dimension(self, record):
        architectural, digits = record.number(266), record.number(270)
        height = record.floats(158, 1)[0]
        style = Style(height, record.string(274, 13), bool(architectural), digits)
        letters = record.string(166, 20)
        at = record.points(54, 1)
        if is_angle(record):
            kind, (a, b, c, d) = "angle", record.points(186, 4)
            points = [a, d, c, b, *at]
            names = tuple(SIDES.values())
        else:
            points = record.points(raw.INSIDE, 2) + at
            (ax, ay), (bx, by) = record.points(98, 2)
            slack = LEVEL * (abs(ax) + abs(ay) + abs(bx) + abs(by))
            names = "first", "second", "line"
            kind = "horizontal" if abs(ay - by) <= slack else "vertical" if abs(ax - bx) <= slack else "aligned"
        return Dimension(
            kind, named(names, points), 0, tables.plain(letters)[0], Pen(colour=self.colour(record)), style
        )

    def drawn(self, record, shape):
        """The lines and text of a dimension, which are in the file, or a curve with the frame that it hangs in."""
        if isinstance(shape, BSpline) and self.framed:
            points = record.points(raw.PATH_POINTS, (len(record.data) - raw.PATH_POINTS - raw.CHECK) // 8)
            return [shape, Line(points, shape.pen, bool(record.number(raw.SORT) & 1))]
        if not isinstance(shape, Dimension):
            return None
        pen = shape.pen
        tips, barbs = record.points(98, 2), record.points(114, 4)
        found = [Line([a, tip, b], pen) for tip, a, b in zip(tips, barbs[::2], barbs[1::2], strict=True)]
        if shape.kind == "angle":
            found += [arc(record, place, pen) for place in (222, 242)]
        else:
            found += [Line(record.points(place, 2), pen) for place in (98, 66, 82)]
        angle, height = record.floats(154, 2)
        place = record.points(146, 1)[0]
        return [*found, lettered(place, shape.text, shape.style.font, height, pen.colour, angle)]


def is_angle(record):
    """Whether a dimension measures an angle. There's a mark for it, but in the others that can be anything."""
    return record.string(166, 20).endswith("%%d")


def arc(record, place, pen):
    *centre, radius, start, end = record.floats(place, 5)
    # It always goes anticlockwise, and the start can be a whole turn more than it has to be.
    turn = (end - start) % math.tau or math.tau
    start %= math.tau
    return Arc(tuple(centre), radius, start, start + turn, pen)


def curve(points, closed, pen):
    """The curve that has some points for its frame."""
    if closed:
        return BSpline([*points, *itertools.islice(itertools.cycle(points), DEGREE)], pen, DEGREE)
    return BSpline(points, pen, DEGREE, open_knots(len(points)))


def open_knots(count):
    """The knots of a curve that reaches the points at its ends."""
    degree = min(DEGREE, count - 1)
    return (*[0] * degree, *range(count - degree + 1), *[count - degree] * degree)


def colour_of(number):
    known = number < len(tables.COLOURS)
    return Colour(number, tables.COLOURS[number if known else tables.BLACK])


def lettered(place, letters, font, height, colour, angle=0, factor=1, slant=0, length=0):
    """A text in one of the program's fonts, where the factor makes it wider."""
    name = autosketch.FONTS.get(font.lower(), font)
    known = lettering.KNOWN.get(name)
    if known:
        length = known.starts(letters)[1] / known.height * height * factor
        width = known.width / known.height * height * factor
    else:
        width = tables.LETTER * height * factor
    return Text(place, letters, name, height, width, angle, slant, length=length, pen=Pen(colour=colour))
