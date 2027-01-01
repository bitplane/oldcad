"""Turns what's in a PC-Draft-CAD file into a general drawing."""

import itertools
import math

from oldcad.formats.pcdraftcad import document as raw
from oldcad.formats.pcdraftcad import letters, tables
from oldcad.formats.pcdraftcad.curves import ROUND, double_line, smooth
from oldcad.formats.pcdraftcad.dimensions import dimension
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, Conic, Ellipse, Fill, Line, Lines, Marker, Pen, Place, Reference
from oldcad.shared import curves, geometry, looking
from oldcad.shared.black_and_white import INK, PALETTE

PROGRAM = "PC-Draft-CAD"
KINDS = {
    raw.POINT: "point",
    raw.LINE: "line",
    raw.DOUBLE: "double line",
    raw.BOX: "box",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.ELLIPSE: "ellipse",
    raw.TEXT: "text",
    raw.ACROSS: "horizontal dimension",
    raw.UP: "vertical dimension",
    raw.CURVE: "bent curve",
    raw.PATTERN: "pattern",
    raw.UNKNOWN: "unknown",
    raw.JOINED: "joined line",
    raw.SMOOTH: "smooth curve",
}
MOST_LINES = 100000  # to fill one area with
GAP = 1.25  # how far apart the objects of a library are shown, in sizes of the biggest
FONT_NOTE = "font-info: The file doesn't say which font its texts had, so they're in the program's usual one"
UNITS_NOTE = "dimension-info: The file doesn't say how its dimensions are written, so they're in feet and inches"


def convert(document):
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.scale = document.header.scale if document.header else raw.USUAL_SCALE
        # The objects are known by their own numbers. A few in old files have none.
        self.objects = dict(enumerate(document.objects, 1))
        self.objects |= {item.number: item for item in reversed(document.objects) if item.number}
        self.symbols = {}
        self.new = drawing.Drawing(PROGRAM, [], palette=PALETTE, source=document)

    def run(self):
        new, document = self.new, self.document
        new.problem, new.unit = document.problem, "in"
        for number, layer in enumerate(document.layers, 1):
            new.layers[number] = drawing.Layer(number, INK, tables.decode(layer.name), bool(layer.shown))
            new.layers[number].was_visible = bool(layer.shown)
            for placement in layer.placements:
                if placement.number in self.objects:
                    self.put(number, placement)
                else:
                    new.note("object-lost: An object that isn't in the file was left out")
        placed = {placement.number for layer in document.layers for placement in layer.placements}
        for number, item in self.objects.items():
            if number not in placed and self.objects.get(item.number, item) is item and number in (item.number, 0):
                self.symbol(number)
        if not document.header:
            self.beside()
        else:
            self.look_at(document.header)
        return new

    def look_at(self, header):
        """The ten views, which a function key brings back. They're all the same until you change one."""
        found = [self.seen(view) for view in raw.VIEW.iter_unpack(header.views)]
        usual = max(found, key=found.count)
        for number, box in enumerate(found):
            if box != usual:
                looking.add(self.new, f"F{number + 1}", box)
        looking.add(self.new, "", found[header.view], last=True)

    def seen(self, view):
        _, _, left, right, top, bottom, *_ = view
        return (*self.at((left, bottom)), *self.at((right, top)))

    def put(self, layer, placement):
        """A copy of an object, where a layer has it."""
        size, turn = placement.size, raw.signed(placement.turn) % 360
        symbol = self.symbol(placement.number, placement)
        place = Place.at(self.at((placement.x, placement.y)), (size, size), math.radians(turn))
        shape = Reference(symbol.name, place, symbol.id, INK)
        made = drawing.Object(next(self.numbers), "object", layer, shapes=[shape], name=symbol.name, source=placement)
        self.new.objects.append(made)

    def beside(self):
        """Show the objects of a library in rows."""
        symbols, scale = [symbol for symbol in self.new.symbols if symbol.children], self.scale
        corners = [raw.box_of(symbol.source.elements) for symbol in symbols]
        size = GAP * max((max(right - left, low - top) for left, top, right, low in corners), default=0) or 1
        across = math.ceil(math.sqrt(len(symbols)))
        for count, (symbol, (left, _, _, low)) in enumerate(zip(symbols, corners, strict=True)):
            place = Place.at(((count % across * size - left) * scale, (low - count // across * size) * scale))
            shape = Reference(symbol.name, place, symbol.id, INK)
            self.new.objects.append(
                drawing.Object(next(self.numbers), "object", shapes=[shape], name=symbol.name, worked_out=True)
            )
        self.new.note(
            "unit-info: A library doesn't say how long its units are, so they're the program's usual 1/16 inch"
        )
        self.new.note("symbol-info: The objects of a library are shown side by side, as they aren't placed anywhere")

    def at(self, point):
        return point[0] * self.scale, -point[1] * self.scale

    def symbol(self, number, placement=None):
        """An object, as it's drawn where it's placed.

        The width of its lines doesn't grow with it, a dimension shows its real length, and a pattern starts from
        the corner of the drawing. An object that has any of those is another symbol in each place where it matters.
        """
        item = self.objects[number]
        placement = placement or raw.Placement(0, 0, 1, 0, number)
        patterns = any(element.kind == raw.PATTERN for element in item.elements)
        sized = patterns or any(element.kind in raw.DIMENSIONS or element.width > 1 for element in item.elements)
        key = number, sized and placement.size
        if patterns:
            key = *key, placement.x, placement.y, placement.turn
        if key not in self.symbols:
            children = []
            made = drawing.Object(next(self.numbers), "object", name=tables.decode(item.name), source=item)
            for count, element in enumerate(item.elements):
                if not count and element.kind == raw.POINT and not any(element.numbers):
                    continue  # as the program starts every object with it
                child = drawing.Object(next(self.numbers), KINDS[element.kind], source=element)
                self.element(element, child, placement)
                children.append(child)
            made.children = children
            self.symbols[key] = made
            self.new.symbols.append(made)
        return self.symbols[key]

    def pen(self, element, size=1):
        """How a line looks. Its width is in the drawing's units, however big its object is."""
        width = element.width * self.scale / abs(size) if element.width > 1 else 0
        return Pen(dots=tables.DASHES.get(element.style, ()), width=width, colour=INK)

    def element(self, element, made, placement):
        size = placement.size
        if element.kind in raw.DIMENSIONS:
            shape, made.drawn = dimension(element, self.scale, size, Pen(colour=INK), self.at)
            made.shapes, made.worked_out = [shape], True
            self.once(UNITS_NOTE)
            self.once(FONT_NOTE)
        elif element.kind == raw.PATTERN:
            self.pattern(element, made, placement)
        elif element.kind == raw.UNKNOWN:
            self.new.note("object-lost: There's a kind of element that nobody knows")
        elif element.kind == raw.TEXT:
            made.shapes = self.text(element)
        elif element.kind in raw.PATHS:
            self.path(element, made, self.pen(element, size))
        else:
            made.shapes = self.simple(element, self.pen(element, size))

    def once(self, text):
        if drawing.Note(text).text not in {note.text for note in self.new.notes}:
            self.new.note(text)

    def simple(self, element, pen):
        """A shape that has two points and perhaps a bit more."""
        start, end = element.points
        a, b = self.at(start), self.at(end)
        if element.kind == raw.POINT:
            return [Marker("point", [a])]
        if element.kind == raw.LINE:
            return [Line([a, b], pen)]
        if element.kind == raw.DOUBLE:
            sides = double_line(start, end, *element.pair)
            return [Lines([[self.at(point) for point in side] for side in sides], pen)] if sides else []
        if element.kind == raw.BOX:
            return [Line([a, (b[0], a[1]), b, (a[0], b[1])], pen, True)]
        if element.kind == raw.CURVE:
            return [Conic(a, self.at(element.pair), b, ROUND, pen)]
        if element.kind == raw.ELLIPSE:
            centre = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            return [Ellipse(centre, (abs(b[0] - a[0]) / 2, abs(b[1] - a[1]) / 2), 0, 0, math.tau, pen)]
        radius = math.dist(a, b)
        if element.kind == raw.CIRCLE:
            return [Arc(a, radius, 0, math.tau, pen)]
        first = math.atan2(b[1] - a[1], b[0] - a[0])
        return [Arc(a, radius, first, first - max(-math.tau, min(math.tau, element.angle)), pen)]

    def path(self, element, made, pen):
        points = [self.at(point) for point in element.path]
        if len(points) < 2:
            self.new.note("line-lost: A line or curve has lost its points, as the program's text form leaves them out")
        elif element.kind == raw.JOINED or len(points) == 2:
            made.shapes = [Line(points, pen)]
        elif curve := smooth(points):
            made.shapes = [Bezier(curve, pen)]
            if len(points) == 3:
                self.new.note(
                    "curve-lost: A curve through three points isn't shown, as the program doesn't show those either"
                )
                made.drawn = []

    def text(self, element):
        said = element.text.decode(tables.CODEPAGE)
        if not said.strip():
            return []
        self.once(FONT_NOTE)
        size = element.style / raw.UNITS_OF_TEXT * self.scale
        # Its place is the middle of the first letter.
        x, y = self.at(element.points[0])
        angle = math.radians(element.turn % 360)
        back = letters.MIDDLE * size
        place = x - back * math.cos(angle), y - back * math.sin(angle)
        return [letters.text(place, said, size, angle, Pen(colour=INK))]

    # Patterns.

    def pattern(self, element, made, placement):
        """An area full of copies of another object, which are in line with the corner of the whole drawing."""
        a, b = map(self.at, element.points)
        number = element.pair[0]
        tile = self.objects.get(number)
        name = tables.decode(tile.name) if tile else ""
        fill = Fill(INK, pattern=name or f"object {number}")
        made.shapes = [Area([[a, (b[0], a[1]), b, (a[0], b[1])]], fill)]
        made.drawn, made.worked_out = [], True
        if not tile:
            self.new.note("symbol-lost: The object that a pattern is made of isn't in the file")
        elif placement.turn % 360:
            self.new.note(
                "fill-lost: A pattern in an object that's turned isn't shown, as the program doesn't show it either"
            )
        else:
            made.drawn = self.copies(element, tile, placement)

    def copies(self, element, tile, placement):
        scale, size = self.scale, placement.size
        x, y = self.at((placement.x, placement.y))
        corners = [self.at(point) for point in element.points]
        xs, ys = zip(*((x + across * size, y + up * size) for across, up in corners), strict=True)
        area = min(xs), min(ys), max(xs), max(ys)
        left, top, right, low = tile.box
        steps = abs(right - left) * scale, abs(low - top) * scale
        if not all(steps):
            self.new.note("fill-lost: A pattern was left out, as the object that it's made of has no size")
            return []
        lines, circles = {}, []
        for part in tile.elements:
            if part.kind in (raw.PATTERN, raw.TEXT, raw.POINT, raw.UNKNOWN, *raw.DIMENSIONS):
                if part.kind != raw.POINT:
                    self.new.note("text-lost: A text, dimension or pattern in a pattern was left out")
                continue
            holder = drawing.Object(0, "")
            self.element(part, holder, raw.Placement(0, 0, 1, 0, 0))
            for shape in holder.picture:
                if isinstance(shape, Arc):
                    circles.append(shape)
                else:
                    tolerance = max(steps) / 500
                    lines.setdefault(self.key(shape.pen), []).extend(curves.strokes(shape, tolerance))
        box = _around(circles, itertools.chain.from_iterable(lines.values()))
        if not box:
            return []
        first = [math.ceil((area[axis] - box[axis + 2]) / steps[axis]) for axis in (0, 1)]
        last = [math.floor((area[axis + 2] - box[axis]) / steps[axis]) for axis in (0, 1)]
        count = max(0, last[0] - first[0] + 1) * max(0, last[1] - first[1] + 1)
        if count * (len(circles) + sum(map(len, lines.values()))) > MOST_LINES:
            self.new.note("fill-lost: A pattern was left out, as there's too much of it")
            return []
        places = [
            (across * steps[0], up * steps[1])
            for up in range(last[1], first[1] - 1, -1)
            for across in range(first[0], last[0] + 1)
        ]

        def back(point):
            return (point[0] - x) / size, (point[1] - y) / size

        found = []
        for (width, dots), strokes in lines.items():
            clipped = []
            for across, up in places:
                for stroke in strokes:
                    moved = [(px + across, py + up) for px, py in stroke]
                    clipped += geometry.clip_line(moved, area)
            clipped = [[back(point) for point in line] for line in clipped if math.dist(line[0], line[-1]) or line[2:]]
            if clipped:
                found.append(Lines(clipped, Pen(dots=dots, width=width / abs(size), colour=INK)))
        for across, up in places:
            for circle in circles:
                # A circle isn't cut off at the edge.
                (cx, cy), reach = circle.centre, circle.radius
                cx, cy = cx + across, cy + up
                if area[0] < cx + reach and cx - reach < area[2] and area[1] < cy + reach and cy - reach < area[3]:
                    width, dots = self.key(circle.pen)
                    pen = Pen(dots=dots, width=width / abs(size), colour=INK)
                    found.append(Arc(back((cx, cy)), reach / abs(size), circle.start, circle.end, pen))
        return found

    @staticmethod
    def key(pen):
        return pen.width, pen.dots


def _around(circles, lines):
    points = [point for line in lines for point in line]
    for circle in circles:
        (x, y), reach = circle.centre, circle.radius
        points += [(x - reach, y - reach), (x + reach, y + reach)]
    if not points:
        return None
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)
