"""Turns what's in a RiscCAD file into a general drawing."""

import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.risccad import document as raw
from oldcad.formats.risccad import labels, tables
from oldcad.model import drawing
from oldcad.model.shapes import BY_LAYER, Arc, Area, Colour, Dimension, Fill, Line, Marker, Pen, Place, Reference, named
from oldcad.shared import lettering
from oldcad.shared.fonts import risccad

KINDS = {
    raw.POINT: "point",
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.TEXT: "text",
    raw.SYMBOL: "symbol",
    raw.GROUP: "group",
} | dict.fromkeys(labels.KINDS | labels.POINTERS, "dimension")
# The order of the switches for what's shown.
SWITCHES = ("point", "line", "circle", "arc", "text", "symbol", "dimension")
TENTHS = 10  # in a millimetre, for the sizes of texts and symbols


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


class _Converter:
    def __init__(self, document, tolerant):
        self.document, self.tolerant = document, tolerant
        self.problem = document.problem
        self.layers = document.layers
        whole = document.is_whole
        self.hidden = {kind for kind, off in zip(SWITCHES, document.head[raw.HIDDEN :], strict=False) if whole and off}
        self.styles = not whole or document.head[raw.STYLES_SHOWN]
        self.weights = not whole or document.head[raw.WEIGHTS_SHOWN]
        crossed = not whole or document.head[raw.CROSSED_ZERO]
        self.font = risccad.FONT if crossed else risccad.PLAIN_ZERO
        self.units = {size: name for name, size in tables.MICROMETRES.items()}
        self.unit = self.units.get(document.unit, "mm")
        paper, real = document.scale
        self.scale = real / paper
        self.size = self.scale / tables.MICROMETRES[self.unit]  # of a micrometre on the paper
        self.origin = document.origin
        self.count = 0
        self.unknown = 0

    def run(self):
        document = self.document
        objects = [self.object(record) for record in document.records]
        view = drawing.View(
            scale=self.scale,
            origin=tuple(start * self.size for start in self.origin),
            ratio=self.scale,
        )
        layers = {
            number: drawing.Layer(number, colour_of(layer.colour), layer.name, layer.visible, layer.visible)
            for number, layer in self.layers.items()
        }
        if not layers:
            used = {record.layer for record in _every(document.records)}
            layers = {number: drawing.Layer(number, colour_of(7)) for number in sorted(used)}
        paper = document.paper
        new = drawing.Drawing(
            program="RiscCAD",
            objects=objects,
            unit=self.unit,
            paper=tables.COLOURS[document.head[raw.PAPER_COLOUR] & 15 if document.is_whole else 0],
            sheets=[drawing.Sheet("", tuple(length / 1000 for length in paper), "mm")] if paper else [],
            layers=layers,
            views={1: view},
            palette=tables.COLOURS,
            problem=self.problem,
            source=document,
        )
        if self.unknown:
            new.note("object-lost: A kind of object that oldcad doesn't know was left out", count=self.unknown)
        if document.unit not in self.units:
            new.note(f"unit-changed: Its own unit of {document.unit / 1000:g} millimetres became millimetres")
        if not self.layers:
            new.note("layer-info: The file doesn't have its layers, so their colours aren't known")
        return new

    def object(self, record, inside=False):
        self.count += 1
        kind = KINDS.get(record.kind, "unknown")
        item = drawing.Object(self.count, kind, self.document.layer_of(record), source=record)
        item.view = None if inside else 1
        item.visible = kind not in self.hidden
        if kind == "group":
            item.children = [self.object(member, True) for member in record.members]
        elif kind == "unknown":
            self.unknown += 1
        else:
            try:
                item.shapes, item.drawn = self.shapes(record, kind)
                item.worked_out = item.drawn is not None
            except FormatError as error:
                if not self.tolerant:
                    raise
                self.problem = self.problem or str(error)
        return item

    def pen(self, number):
        layer = self.layers.get(number)
        if layer is None:
            return Pen(colour=BY_LAYER)
        style = layer.style if self.styles and layer.style < len(tables.STYLES) else 0
        width = layer.thickness / TENTHS if self.weights else 0
        return Pen(width=width, dashes=tables.STYLES[style], colour=BY_LAYER, on_paper=bool(width or style))

    def points(self, record, count):
        values = record.numbers(2 * count)
        return [
            tuple((value - start) * self.size for value, start in zip(point, self.origin, strict=True))
            for point in zip(values[::2], values[1::2], strict=True)
        ]

    def on_paper(self, shapes):
        """Shapes in the drawing's unit, from ones in millimetres on the paper."""
        size = 1000 * self.size
        place = Place.at([-start * self.size for start in self.origin], (size, size))
        return [_placed(shape, place, size) for shape in shapes]

    def shapes(self, record, kind):
        """What an object is, and what's drawn for it if that's something else."""
        pen = self.pen(self.document.layer_of(record))
        if kind == "point":
            return [Marker("point", self.points(record, 1))], None
        if kind == "line":
            return [Line(self.points(record, 2), pen)], None
        if kind == "circle":
            edge, centre = self.points(record, 2)
            return [Arc(centre, math.dist(edge, centre), 0, math.tau, pen)], None
        if kind == "arc":
            end, centre, start = self.points(record, 3)
            first, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, end))
            last += math.tau if last <= first else 0
            return [Arc(centre, math.dist(start, centre), first, last, pen)], None
        if kind == "text":
            return self.on_paper(text_of(record, pen, self.font)), None
        if kind == "symbol":
            return self.symbol(record, pen)
        if record.kind in labels.POINTERS:
            points, style, letters = pointer_of(record)
            shapes = labels.pointer(points, style, letters, pen, self.font)
            whole = Dimension(
                labels.POINTERS[record.kind], named((), self.points(record, len(points))), 0, letters, pen, style
            )
        else:
            points, style = dimension_of(record)
            letters = labels.worded(points, style, self.scale, self.document.unit)
            shapes = labels.dimension(points, style, letters, pen, self.font)
            places = named(labels.names_of(style), self.points(record, len(points)))
            whole = Dimension(labels.KINDS[record.kind], places, 0, letters, pen, style)
            if style.code in labels.ROUND:
                whole.radius = math.dist(*whole.places[-2:])
        return [whole], self.on_paper(shapes)

    def symbol(self, record, pen):
        x, y, angle, size, number = record.numbers(5)
        x, y, size = x / 1000, y / 1000, size / TENTHS / risccad.GRID
        if number not in tables.SYMBOLS:
            return [Marker("symbol", self.points(record, 1))], None
        cos, sin = math.cos(math.radians(angle)) * size, math.sin(math.radians(angle)) * size
        place = Place((x, y, 0), (cos, sin, 0), (-sin, cos, 0))
        symbol, drawn = tables.SYMBOLS[number], symbol_shapes(number, place, pen)
        size = 1000 * self.size
        corner = [-start * self.size for start in self.origin]
        return [Reference(symbol.name, place.inside(Place.at(corner, (size, size))))], self.on_paper(drawn)


def colour_of(number):
    return Colour(number & 15, tables.COLOURS[number & 15])


def symbol_shapes(number, place, pen):
    """What a built-in symbol looks like, where a step of its grid is as long as the axes of a place."""
    symbol = tables.SYMBOLS[number]
    size = math.hypot(*place.x)

    def lines(code):
        return [[place.point(point) for point in points] for points in lettering.strokes(code)]

    def circles(found):
        return [Arc(place.point((x, y)), radius * size, 0, math.tau, pen) for x, y, radius in found]

    fill = Fill(pen.colour if pen else BY_LAYER)
    drawn = [Line(points, pen) for points in lines(symbol.lines)] + circles(symbol.circles)
    return drawn + [Area([edge], fill) for edge in lines(symbol.filled) + circles(symbol.dots)]


def _every(records):
    for record in records:
        yield record
        yield from _every(record.members)


def _placed(shape, place, size):
    """A shape moved to where it is in the drawing, where the pen's sizes stay as they are on paper."""
    if isinstance(shape, Area):
        [edge] = shape.boundaries
        edge = _placed(edge, place, size) if isinstance(edge, Arc) else [place.point(point) for point in edge]
        return replace(shape, boundaries=[edge])
    if isinstance(shape, Line):
        return replace(shape, points=[place.point(point) for point in shape.places])
    if isinstance(shape, Arc):
        return replace(shape, centre=place.point(shape.centre), radius=shape.radius * size)
    sizes = {name: getattr(shape, name) * size for name in ("height", "width", "length")}
    return replace(shape, position=place.point(shape.position), **sizes)


def _millimetres(record, count):
    values = [value / 1000 for value in record.numbers(2 * count)]
    return list(zip(values[::2], values[1::2], strict=True))


def text_of(record, pen, font):
    """A text and any box round it, in millimetres on the paper."""
    [corner] = _millimetres(record, 1)
    angle, size = record.numbers(2, 8)
    size /= TENTHS
    letters = record.string(16)
    if not letters or size <= 0:
        return []
    # The program leaves a gap after the last letter too, when it puts a text to the left of its place.
    whole = len(letters) * risccad.STEP * size / risccad.GRID
    back = whole if record.flags & raw.RIGHT else whole / 2 if record.flags & raw.CENTRED else 0
    turn = math.radians(angle)
    start = corner[0] - back * math.cos(turn), corner[1] - back * math.sin(turn)
    more = {"underlined": bool(record.flags & raw.UNDERLINED)}
    if record.flags & raw.ITALIC:
        more["slant"] = tables.SLANT
    found = [labels.text(start, letters, size, angle, pen, font, **more)]
    if record.flags & raw.BOXED:
        found.append(labels.box(start, letters, size, angle, pen))
    return found


def dimension_of(record):
    """The points of a dimension in millimetres on the paper, and its style."""
    points = _millimetres(record, 3)
    size, arrow, typed = record.numbers(3, 28)
    if len(record.data) < 56:
        raise FormatError("An object is cut short")
    is_typed, decimals, align, boxed = record.data[24:28]
    style = labels.Style(
        record.kind,
        size / TENTHS,
        arrow / TENTHS,
        min(decimals, 9),
        align,
        bool(boxed),
        typed if is_typed else None,
        record.string(40, 8),
        record.string(48, 8),
    )
    return points, style


def pointer_of(record):
    if record.kind in (labels.ARROW, labels.TWO_ARROWS):
        return _millimetres(record, 2), labels.Style(record.kind, 0, record.numbers(1, 16)[0] / TENTHS), ""
    arrow, size = record.numbers(2, 24)
    points = _millimetres(record, 3 if record.kind == labels.BENT_BUBBLE else 2)
    return points, labels.Style(record.kind, size / TENTHS, arrow / TENTHS), record.string(32, 12)
