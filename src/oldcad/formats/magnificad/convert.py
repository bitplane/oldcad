"""Turns what's in a MagnifiCAD file into a general drawing."""

import math

from oldcad.formats.magnificad import document as raw
from oldcad.formats.magnificad import library, tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, BSpline, Ellipse, Line, Lines, Marker, Pen, Place, Reference, Text
from oldcad.shared.beside import nothing

KINDS = {
    raw.POLYLINE: "polyline",
    raw.RECTANGLE: "rectangle",
    raw.CIRCLE: "circle",
    raw.ELLIPSE: "ellipse",
    raw.TEXT: "text",
    raw.ARC: "arc",
    raw.CURVE: "curve",
    raw.INSERT: "symbol",
    raw.POLYGON: "polygon",
    raw.LINE: "line",
    raw.POINT: "point",
    raw.GROUP: "group",
}
FILLED_CORNERS = 79  # that the program can fill between. It leaves anything with more empty
WINDOW = 572  # pixels across the work area, when all of it shows
CROSS = 2  # pixels from the middle of a point to its ends


def convert(document, tolerant=False, beside=nothing):
    """Damaged parts are dealt with when the file is read, so there's nothing left to be strict about.

    The folder is where to look for the files of its symbols.
    """
    return _Converter(document, beside).run()


class _Converter:
    def __init__(self, document, beside):
        self.document, self.beside = document, beside
        self.unit, self.size = tables.UNITS.get(document.unit, ("" if document.is_symbol else "mm", 1))
        area = [edge for edge in document.area if edge is not None and math.isfinite(edge)]
        wide = abs(area[1] - area[0]) if len(area) == 4 else 0
        self.pixel = wide * self.size / WINDOW or self.size
        self.count = 0

    def run(self):
        document = self.document
        layers, objects = {}, []
        for layer in document.layers:
            shown = layer.state != 0
            name = layer.name.decode("latin-1")
            colour = tables.colour(tables.USUAL)
            layers.setdefault(layer.number, drawing.Layer(layer.number, colour, name, shown, shown))
            for element in layer.elements:
                item = self.object(element)
                item.layer = layer.number
                objects.append(item)
        new = drawing.Drawing(
            program="MagnifiCAD",
            objects=objects,
            unit=self.unit,
            paper=tables.COLOURS[tables.WHITE],
            layers=layers,
            palette=tables.COLOURS,
            problem=document.problem,
            source=document,
        )
        if not document.is_symbol and document.unit not in tables.UNITS:
            new.note("unit-info: The file doesn't say what unit it's in, so it's taken to be millimetres")
        self.link(new)
        return new

    def link(self, new):
        """Put in the symbols that can be found, after everything else so that it has the same numbers without them."""
        found, left = {}, [(item, None) for item in new.everything()]
        while left:
            item, outer = left.pop()
            for shape in item.shapes:
                if not isinstance(shape, Reference):
                    continue
                if shape.name not in found:
                    document = library.load(self.beside, shape.name)
                    found[shape.name] = symbol = document and self.symbol(shape.name, document)
                    if symbol:
                        new.symbols.append(symbol)
                        left += [(part, symbol) for part in _parts(symbol)]
                symbol = found[shape.name]
                if not symbol:
                    new.note(f"symbol-lost: The symbol {shape.name} is in a file of its own, which wasn't found")
                elif outer and _has(symbol, outer, new.symbols):
                    new.note("symbol-lost: A symbol that has itself in it was left out")
                else:
                    shape.target = symbol.id

    def symbol(self, name, document):
        children = [self.object(element) for layer in document.layers for element in layer.elements]
        self.count += 1
        return drawing.Object(self.count, "symbol file", name=name, children=children, source=document)

    def object(self, element):
        self.count += 1
        item = drawing.Object(self.count, KINDS[element.kind], source=element)
        if element.kind == raw.GROUP:
            item.children = [self.object(member) for member in element.members]
        elif all(math.isfinite(value) for point in element.points for value in point):
            # The program can write a place that isn't a number, and doesn't draw what's there.
            item.shapes = self.shapes(element)
            if element.kind == raw.POINT:
                item.drawn, item.worked_out = [self.cross(*item.shapes[0].points[0], element)], True
        return item

    def cross(self, x, y, element):
        """What shows where a point is, which is the same size however big the drawing is."""
        arm = self.pixel * CROSS
        lines = [[(x - arm, y), (x + arm, y)], [(x, y - arm), (x, y + arm)]]
        return Lines(lines, Pen(colour=tables.colour(element.colour)))

    def shapes(self, element):
        kind, pen = element.kind, tables.pen(element)
        points = [(x * self.size, y * self.size) for x, y in element.points]
        first, second = (abs(value) * self.size if math.isfinite(value) else 0 for value in element.sizes)
        if kind == raw.TEXT:
            return [self.text(element, points[0], first)]
        if kind == raw.INSERT:
            # It's always drawn at its own size and level, whatever the two numbers for that are.
            name, colour = element.text.decode("latin-1"), tables.colour(element.colour)
            return [Reference(name, Place.at(points[0]), colour=colour)]
        if kind == raw.POINT:
            return [Marker("point", points[:1])]
        if kind in (raw.RECTANGLE, raw.POLYGON) or kind == raw.POLYLINE and element.sizes[0] == 1:
            return self.closed(points[kind == raw.POLYGON :], pen, tables.fill(element))
        if not pen or len(points) < raw.LEAST.get(kind, 2):
            return []
        if kind == raw.CIRCLE:
            return [Arc(points[0], first, 0, math.tau, pen)]
        if kind == raw.ELLIPSE:
            return [Ellipse(points[0], (first, second), 0, 0, math.tau, pen)]
        if kind == raw.ARC:
            (x, y), start = points[:2]
            angle = math.atan2(start[1] - y, start[0] - x)
            turn = min(max(element.sizes[0], -360), 360) if math.isfinite(element.sizes[0]) else 0
            return [Arc((x, y), math.dist(start, (x, y)), angle, angle + math.radians(turn), pen)]
        if kind == raw.CURVE:
            return [BSpline([_beyond(points[0], points[1]), *points, _beyond(points[-1], points[-2])], pen)]
        return [Line(points, pen)]

    def closed(self, points, pen, fill):
        if len(points) < 2:
            return []
        if fill and 2 < len(points) <= FILLED_CORNERS:
            return [Area([points], fill, pen)]
        return [Line(points, pen, True)] if pen else []

    def text(self, element, position, height):
        letters = element.text.decode("latin-1")
        return Text(
            position,
            letters,
            "" if element.font == raw.NO_FONT else element.font.decode("latin-1").removesuffix(".font"),
            height * tables.CAPITAL,
            height * tables.LETTER,
            slant=tables.SLANT if element.style & tables.ITALIC else 0,
            underlined=bool(element.style & tables.UNDERLINED),
            bold=bool(element.style & tables.BOLD),
            pen=Pen(colour=tables.colour(element.colour)),
            length=tables.length(letters, element.font, height),
        )


def _parts(symbol):
    """Every object in a symbol."""
    left = [*symbol.children]
    while left:
        item = left.pop()
        yield item
        left += item.children


def _has(symbol, other, symbols):
    """Whether a symbol is another one, or has it inside."""
    known = {item.id: item for item in symbols}
    left, seen = [symbol.id], set()
    while left:
        number = left.pop()
        if number in seen:
            continue
        seen.add(number)
        shapes = (shape for item in _parts(known[number]) for shape in item.shapes)
        left += [shape.target for shape in shapes if isinstance(shape, Reference) and shape.target is not None]
    return other.id in seen


def _beyond(end, inner):
    """The point past the end of a curve that makes it start there, and head the right way."""
    return 2 * end[0] - inner[0], 2 * end[1] - inner[1]
