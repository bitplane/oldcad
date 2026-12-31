"""Turns what's in a DeltaCad file into a general drawing."""

import itertools
import math

from oldcad import drawing
from oldcad.curves import flatten
from oldcad.deltacad import document as raw
from oldcad.deltacad import labels, tables
from oldcad.errors import FormatError
from oldcad.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
)

KINDS = {
    raw.POINT: "point",
    raw.LINE: "line",
    raw.ELLIPSE: "circle",
    raw.RECTANGLE: "rectangle",
    raw.TEXT: "text",
    raw.DIMENSION: "dimension",
    raw.ARC: "arc",
    raw.TURNED_ELLIPSE: "ellipse",
    raw.ELLIPTICAL_ARC: "elliptical arc",
    raw.POLYGON: "polygon",
    raw.SPLINE: "spline",
    raw.GROUP: "group",
}
# Bits of the way that a line goes.
LEVEL, UPRIGHT, RISING, FALLING = range(4)
FIRST_ARROW, LAST_ARROW = 0x80, 0x40
CLOCKWISE = 2  # the way that an arc was drawn, though it's kept the other way
MIRRORED = 1
# What the bits of a text say: which part of it is at its place, and how its lines are lined up.
ACROSS = {0: 0, 2: 0.5, 4: 1}
TOP, MIDDLE, BASELINE, BOTTOM = 0, 8, 0x10, 0x18
CENTRED, RIGHT, FULL, SEVERAL = 0x20, 0x40, 0x60, 0x80
IN_A_ROW = 8  # symbols of a library, side by side
METRIC = {"mm": 25.4, "m": 0.0254}  # to an inch


def convert(document, tolerant=False):
    if isinstance(document, raw.Library):
        return _library(document, tolerant)
    converter = _Converter(document, itertools.count(1), tolerant)
    new = converter.drawing(converter.objects(document.records))
    new.problem = converter.problem
    new.source = document
    return new


def unit_of(scale):
    """The unit that a drawing is likely to be in, and its scale on paper.

    The file only says how many units there are to an inch on paper. A drawing in millimetres at 1:5 has 127.
    """
    for unit, size in METRIC.items():
        whole = scale / size
        if whole > 0.999 and abs(whole - round(whole)) < 1e-4:
            return unit, round(whole)
    return "in", scale


def text_of(data):
    return data.split(b"\0")[0].decode("cp1252", "replace")


def font_name(font):
    """The name of a font with its style, as Windows writes that."""
    looks = " Bold" * (font.weight >= 600) + " Italic" * bool(font.italic)
    return text_of(font.name) + looks


def _library(library, tolerant):
    """The symbols, side by side so that they can be seen."""
    numbers = itertools.count(1)
    new = drawing.Drawing("DeltaCad 2.4", [], "in", paper=tables.WHITE, palette=tables.COLOURS, source=library)
    new.problem = library.problem
    if library.symbols:
        new.unit = _Converter(library.symbols[0].document, numbers, tolerant).unit
    boxes = []
    for symbol in library.symbols:
        converter = _Converter(symbol.document, numbers, tolerant, new)
        base = tuple(-value * converter.size for value in symbol.base)
        name = f"{text_of(symbol.section)}: {text_of(symbol.name)}"
        inside = converter.objects(symbol.document.records)
        new.problem = new.problem or converter.problem
        made = drawing.Object(next(numbers), "symbol", name=name, children=inside, place=Place.at(base), source=symbol)
        new.symbols += [made, *converter.symbols]
        left, top, right, bottom = ((value - symbol.base[side % 2]) for side, value in enumerate(symbol.box))
        boxes.append((made, *(value * converter.size for value in (left, bottom, right, top))))
    size = 1.25 * max((max(box[3] - box[1], box[4] - box[2]) for box in boxes), default=0) or 1
    for number, (symbol, left, bottom, right, top) in enumerate(boxes):
        row, column = divmod(number, IN_A_ROW)
        middle = column * size - (left + right) / 2, -row * size - (bottom + top) / 2
        use = Reference(symbol.name, Place.at(middle), symbol.id)
        new.objects.append(drawing.Object(next(numbers), "symbol", shapes=[use]))
    new.note("The symbols are only side by side here to be seen, as the file has no places for them")
    return new


class _Converter:
    """Converts one drawing, which can be a symbol in a library with others."""

    def __init__(self, document, numbers, tolerant, new=None):
        self.document, self.numbers, self.tolerant = document, numbers, tolerant
        self.problem = document.problem
        try:
            self.settings = document.settings
        except FormatError as error:
            if not tolerant:
                raise
            self.problem = self.problem or str(error)
            self.settings = raw.Settings()
        self.unit, self.scale = unit_of(self.settings.scale)
        self.size = 1 / raw.STEPS
        self.inch = self.settings.scale  # on paper, in units
        if new is not None and new.unit != self.unit:
            change = drawing.UNITS[self.unit] / drawing.UNITS[new.unit]
            self.size *= change
            self.inch *= change
        self.new = new or drawing.Drawing("DeltaCad 2.4", [], self.unit, paper=tables.WHITE, palette=tables.COLOURS)
        self.layers = {}  # their numbers in the new drawing
        for number, name in document.layers:
            self.layer(number, text_of(name))
        self.groups = {}
        for group in document.groups:
            self.groups.setdefault(group.number, (next(numbers), text_of(group.name)))
        self.symbols = []
        done = set()
        for group in document.groups:
            if group.number not in done:
                done.add(group.number)
                number, name = self.groups[group.number]
                inside = self.objects(group.records)
                self.symbols.append(drawing.Object(number, "group", name=name, children=inside, source=group))

    def drawing(self, objects):
        self.new.objects = objects
        self.new.symbols = self.symbols
        return self.new

    def layer(self, number, name=""):
        """Where a layer goes. The symbols of a library each have their own, which can have the same number."""
        layers = self.new.layers
        if number in self.layers:
            return
        place = number
        if place in layers and layers[place].name != name:
            same = (other for other, layer in layers.items() if layer.name == name)
            place = next(same, max(layers) + 1)
        self.layers[number] = place
        shown = self.settings.shows(number)
        layers.setdefault(place, drawing.Layer(place, Colour(0, tables.COLOURS[0]), name, shown, shown, self.scale))

    def objects(self, records):
        return [self.object(record) for record in records]

    def object(self, record):
        self.layer(record.layer)
        item = drawing.Object(next(self.numbers), KINDS[record.kind], self.layers[record.layer], source=record)
        try:
            item.shapes, item.drawn = self.shapes(record)
            item.worked_out = item.drawn is not None
        except FormatError as error:
            if not self.tolerant:
                raise
            self.problem = self.problem or str(error)
        return item

    def shapes(self, record):
        """What it is, and what's drawn for it if that isn't the same."""
        kind = record.kind
        if kind == raw.POINT:
            point = self.point(record.box[:2])
            # A line that goes nowhere is a dot.
            return [Marker("point", [point])], [Line([point, point], Pen(colour=self.colour(record)))]
        if kind == raw.LINE:
            return self.line(record)
        if kind == raw.TEXT:
            return [self.text(record)] if record.text.strip(b" \0\n") else [], None
        if kind == raw.DIMENSION:
            return self.dimension(record)
        if kind == raw.GROUP:
            return [self.group(record)], None
        return self.edge(record)

    def point(self, point):
        return point[0] * self.size, point[1] * self.size

    def points(self, record):
        return [self.point(point) for point in record.points]

    def colour(self, record):
        return Colour(record.colour, tables.COLOURS[record.colour] if record.colour < len(tables.COLOURS) else None)

    def pen(self, record, length=0):
        """The pen for a line that's this long."""
        thickness = self.settings.thickness[min(record.weight, tables.THICK)]
        weight = round(abs(thickness) / tables.DOT, 6) or 1
        dashes = tables.dashes(record.pattern, self.settings, length / self.inch)
        dashes = tuple(size * drawing.UNITS["in"] for size in dashes)
        name = tables.BROKEN if record.pattern == tables.BREAK else ""
        return Pen(weight, dashes=dashes, on_paper=bool(dashes), colour=self.colour(record), name=name)

    def line(self, record):
        left, top, right, bottom = record.box
        ends = (left, top, right, bottom) if record.subtype & 3 == FALLING else (left, bottom, right, top)
        ends = [self.point(ends[:2]), self.point(ends[2:])]
        pen = self.pen(record, math.dist(*ends))
        arrows = tuple("arrow" if record.subtype & bit else "" for bit in (FIRST_ARROW, LAST_ARROW))
        sizes = tuple(self.settings.arrow * self.inch if arrow else 0 for arrow in arrows)
        return [Line(ends, pen, ends=arrows, end_sizes=sizes)], self.broken([ends], pen)

    def broken(self, lines, pen):
        """What's drawn for lines with a break in the middle."""
        if pen.name != tables.BROKEN:
            return None
        plain = Pen(pen.weight, colour=pen.colour)
        return [Line(broken(ends, self.settings, self.inch), plain) for ends in lines]

    def edge(self, record):
        """Something with an edge that's filled or not."""
        kind, numbers = record.kind, record.numbers
        left, top, right, bottom = (value * self.size for value in record.box)
        middle, radii = ((left + right) / 2, (bottom + top) / 2), (abs(right - left) / 2, abs(top - bottom) / 2)
        plain = Pen()
        centre = None
        if kind == raw.RECTANGLE:
            edge = [(left, bottom), (right, bottom), (right, top), (left, top)]
        elif kind == raw.POLYGON:
            edge = self.points(record)
        elif kind == raw.SPLINE:
            edge = Bezier(self.points(record), plain)
        elif kind == raw.ELLIPSE:
            edge = _ellipse(middle, radii, 0, 0, math.tau, plain, self.size)
        elif kind == raw.TURNED_ELLIPSE:
            up, along, _, sin, cos = numbers
            angle = self.angle(sin, cos)
            edge = Ellipse(middle, self.point((along, up)), angle, 0, math.tau, plain)
        else:
            centre = self.point(numbers[:2])
            edge = self.arc(record, centre)
        filled = record.pattern == tables.FILLED and kind != raw.SPLINE
        if filled and centre:
            if isinstance(edge, Arc):
                edge = Ellipse(centre, (edge.radius, edge.radius), 0, edge.start, edge.end, plain)
            edge = _slice(edge)
        if filled:
            return [Area([edge], Fill(self.colour(record)))], None
        pen = self.pen(record, _length(edge))
        if isinstance(edge, list):
            sides = [list(side) for side in itertools.pairwise([*edge, *edge[:1]])]
            return [Line(edge, pen, True)] if edge else [], self.broken(sides, pen)
        edge.pen = Pen(pen.weight, colour=pen.colour) if pen.name else pen
        return [edge], None

    def arc(self, record, centre):
        numbers, size = record.numbers, self.size
        turn = numbers[-1]
        if not math.isfinite(turn):
            raise FormatError("An angle isn't a number")
        turn = math.radians(turn)
        x, y = numbers[2] - numbers[0], numbers[3] - numbers[1]
        radii, angle = numbers[6:8], 0
        if record.kind == raw.ELLIPTICAL_ARC:
            # The sine is of the way back to level.
            cos, sin = numbers[9:11]
            angle = self.angle(-sin, cos)
            x, y = x * math.cos(angle) + y * math.sin(angle), y * math.cos(angle) - x * math.sin(angle)
        start = math.atan2(y / (radii[1] or 1), x / (radii[0] or 1))
        ends = (start + turn, start) if record.subtype & 3 == CLOCKWISE else (start, start + turn)
        if record.kind == raw.ELLIPTICAL_ARC:
            return Ellipse(centre, self.point(radii), angle, *ends, Pen())
        return _ellipse(centre, (radii[0] * size, radii[1] * size), 0, *ends, Pen(), size)

    def angle(self, sin, cos):
        if not (math.isfinite(sin) and math.isfinite(cos)):
            raise FormatError("An angle isn't a number")
        return math.atan2(sin, cos)

    def font(self, number):
        """The name of a font, and how far its letters and the gap between lines go above and below, in sizes."""
        fonts = self.document.fonts
        font = fonts[number] if number < len(fonts) else raw.Font(*tables.ARIAL, tables.PLAIN, 0, 0, 0, b"Arial")
        high = font.above - font.below
        if not (0 < font.above <= high and 0 <= font.gap <= high):
            _, above, below, gap = tables.ARIAL
            return font_name(font), above / (above - below), 1 + gap / (above - below)
        return font_name(font), font.above / high, 1 + font.gap / high

    def text(self, record):
        _, font, width, _, x, y, space, more, angle, points, bits = record.numbers
        name, above, step = self.font(font)
        size = points / 1000 / tables.POINT * self.inch
        if size <= 0:
            raise FormatError("A text has no size")
        step = step * size + more * self.size
        words = labels.plain(
            record.text.split(b"\0\0")[0].rstrip(b"\0").replace(b"\0", b"\n").decode("cp1252", "replace")
        )
        lines = words.split("\n")
        angle = math.radians(angle / 10)
        wide, space = width * self.size, space * self.size
        align = {CENTRED: "centre", RIGHT: "right"}.get(bits & FULL, "left")
        across = -ACROSS.get(bits & 6, 0) * wide + {"left": 0, "centre": wide / 2, "right": wide}[align]
        down = (len(lines) - 1) * step
        up = {
            TOP: -above * size,
            MIDDLE: (down - above * size) / 2,
            BASELINE: 0,
            BOTTOM: down + (1 - above) * size,
        }[bits & BOTTOM]
        cos, sin = math.cos(angle), math.sin(angle)
        x, y = self.point((x, y))
        longest = wide
        if bits & SEVERAL:
            # The file has the width that the lines are cut at.
            bold = "Bold" in name
            longest = max(tables.width(line, bold) * size + space * max(0, len(line) - 1) for line in lines)
        return labels.text_shape(
            (x + across * cos - up * sin, y + across * sin + up * cos),
            words,
            name,
            size,
            Pen(colour=self.colour(record)),
            angle,
            align=align,
            letter_spacing=space / (size * tables.LETTER),
            line_spacing=step / (size * tables.CAPITAL),
            length=longest,
        )

    def dimension(self, record):
        numbers = record.numbers
        points = [self.point(point) for point in zip(numbers[4:10:2], numbers[5:11:2], strict=True)]
        if record.pattern >= len(labels.KINDS):
            raise FormatError("There's a kind of dimension that oldcad doesn't know")
        name, above, _ = self.font(numbers[1])
        style = labels.Style(
            record.pattern,
            record.weight,
            record.subtype,
            (numbers[11] / raw.STEPS, numbers[12] / raw.STEPS),
            tuple(points),
            numbers[10] / 1000,
            numbers[2] * self.size,
            name,
        )
        if style.size <= 0:
            raise FormatError("A text has no size")
        pen = Pen(round(abs(self.settings.thickness[tables.THIN]) / tables.DOT, 6) or 1, colour=self.colour(record))
        text = labels.plain(text_of(record.text))
        drawn = labels.Drawer(self.settings, self.inch, above, pen).draw(points, style, text)
        return [Dimension(labels.KINDS[record.pattern], points, text=text, pen=pen, style=style)], drawn

    def group(self, record):
        number, x, y, scale, angle, bits = record.numbers
        if not 0 < scale < 1e9:
            raise FormatError("A group has no size")
        target, name = self.groups.get(number, (None, ""))
        turn = math.radians(angle / raw.STEPS)
        # The program flips it left to right, and a place does that from top to bottom.
        mirrored = bool(bits & MIRRORED)
        place = Place.at(self.point((x, y)), (scale, scale), turn + math.pi * mirrored, mirrored)
        return Reference(name, place, target)


def _ellipse(centre, radii, angle, start, end, pen, near):
    """A circle if it's as round as the file's numbers can say."""
    if abs(radii[0] - radii[1]) <= 1.5 * near:
        return Arc(centre, sum(radii) / 2, start, end, pen)
    return Ellipse(centre, radii, angle, start, end, pen)


def _slice(arc):
    """The edge of a filled arc, which goes to its centre."""
    cos, sin = math.cos(arc.angle), math.sin(arc.angle)
    ends = []
    for turn in (arc.start, arc.end):
        x, y = arc.radii[0] * math.cos(turn), arc.radii[1] * math.sin(turn)
        ends.append((arc.centre[0] + x * cos - y * sin, arc.centre[1] + x * sin + y * cos))
    return Outline([Line([arc.centre, ends[0]], arc.pen), arc, Line([ends[1], arc.centre], arc.pen)], arc.pen, True)


def _length(edge):
    """How far it is round an edge, or along a curve."""
    if isinstance(edge, Bezier):
        points = edge.points  # which is close enough for its dashes
    elif isinstance(edge, list):
        points = [*edge, *edge[:1]]
    else:
        size = edge.radius if isinstance(edge, Arc) else max(edge.radii)
        points = flatten(edge, size / 1000 or 1)
    return sum(itertools.starmap(math.dist, itertools.pairwise(points)))


def broken(ends, settings, inch):
    """The corners of a line with a zigzag in the middle, if it's long enough for one."""
    (x, y), length = ends[0], math.dist(*ends)
    gap, high = settings.gap * inch, settings.zigzag * inch
    if not 0 < gap < length:
        return ends
    cos, sin = (ends[1][0] - x) / length, (ends[1][1] - y) / length
    middle = length / 2
    corners = (middle - gap / 2, 0), (middle, -high / 2), (middle, high / 2), (middle + gap / 2, 0)
    return [ends[0], *((x + a * cos - b * sin, y + a * sin + b * cos) for a, b in corners), ends[1]]
