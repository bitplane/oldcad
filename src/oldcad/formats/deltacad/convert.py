"""Turns what's in a DeltaCad file into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.deltacad import document as raw
from oldcad.formats.deltacad import labels, tables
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
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import arial, looking
from oldcad.shared.curves import flatten, moved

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
MOST_COPIED = 50000  # shapes, for the groups whose texts are the other way up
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
    """The name of a font, which says if it's an italic one."""
    return text_of(font.name) + " Italic" * bool(font.italic)


def is_bold(font):
    return font.weight >= 600


def measures(font):
    """How far the letters of a font go above and below their line, and lines are apart, in sizes."""
    em, above, below, gap = font.size, font.above, font.below, font.gap
    if not (0.5 * em < above < 2 * em and -em < below <= 0 <= gap < em):
        # Some fonts have measures for another size. The program's DXF files use them, but its screen doesn't.
        em, above, below, gap = tables.ARIAL
    return tuple(tables.FACE * length / em for length in (above, -below, above - below + gap))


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
        name = f"{text_of(symbol.section)}: {text_of(symbol.name)}"
        inside = converter.objects(symbol.document.records)
        converter.right_way_up(inside)
        new.problem = new.problem or converter.problem
        made = drawing.Object(next(numbers), "symbol", name=name, children=inside, source=symbol)
        new.symbols += [made, *converter.symbols]
        left, top, right, bottom = (value * converter.size for value in symbol.box)
        boxes.append((made, left, bottom, right, top))
    size = 1.25 * max((max(box[3] - box[1], box[4] - box[2]) for box in boxes), default=0) or 1
    for number, (symbol, left, bottom, right, top) in enumerate(boxes):
        row, column = divmod(number, IN_A_ROW)
        middle = column * size - (left + right) / 2, -row * size - (bottom + top) / 2
        use = Reference(symbol.name, Place.at(middle), symbol.id)
        new.objects.append(drawing.Object(next(numbers), "symbol", shapes=[use]))
    new.note("symbol-info: The symbols are only side by side here to be seen, as the file has no places for them")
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
        self.above = {}  # how far the letters of a font go above their line, by its name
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
        self.known = {symbol.id: symbol for symbol in self.symbols}
        self.room = MOST_COPIED
        self.written = {}  # which of them have texts and dimensions
        for symbol in self.symbols:
            self.right_way_up(symbol.children)

    def drawing(self, objects):
        self.right_way_up(objects)
        self.new.objects = objects
        self.new.symbols = self.symbols
        if self.settings.view > 0:  # or it opens with all of it
            middle = [place * self.size for place in self.settings.middle]
            size = [length * self.settings.view * self.inch for length in tables.WINDOW]
            looking.add(self.new, "", looking.round_middle(middle, size), last=True)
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

    def right_way_up(self, objects):
        """Draw what's in some of the groups, as their letters are never back to front and those of dimensions are level."""
        for item in objects:
            for shape in item.shapes:
                if not isinstance(shape, Reference) or shape.target not in self.known:
                    continue
                odd = shape.place.mirrored, abs(shape.place.angle) > 1e-9
                if not any(odd) or not any(a and b for a, b in zip(odd, self.letters(shape.target), strict=True)):
                    continue
                drawn = list(itertools.islice(self.placed(self.known[shape.target], shape.place), self.room + 1))
                if len(drawn) <= self.room:
                    self.room -= len(drawn)
                    item.drawn, item.worked_out = drawn, True

    def letters(self, number):
        """Whether there are any texts in a group, and whether there are dimensions."""
        if number not in self.written:
            self.written[number] = False, False  # in case it's in itself
            texts = dimensions = False
            for shape in (shape for item in self.known[number].children for shape in item.shapes):
                dimensions |= isinstance(shape, Dimension)
                texts |= isinstance(shape, (Text, Dimension))
                if isinstance(shape, Reference) and shape.target in self.known:
                    inside = self.letters(shape.target)
                    texts, dimensions = texts | inside[0], dimensions | inside[1]
            self.written[number] = texts, dimensions
        return self.written[number]

    def placed(self, symbol, place, deep=0):
        """Everything in a group, where it goes."""
        for item in symbol.children if deep < drawing.DEEPEST else []:
            [first] = item.shapes[:1] or [None]
            if isinstance(first, Reference):
                if first.target in self.known:
                    yield from self.placed(self.known[first.target], first.place.inside(place), deep + 1)
                continue
            parts = [moved(shape, place, self.size) for shape in item.picture if not isinstance(first, Dimension)]
            if isinstance(first, Dimension):
                turn = -complex(*place.x[:2]) if place.mirrored else complex(*place.x[:2])
                points = [place.point(point) for point in first.points[:3]]
                points, style = labels.turned(first.style, points, turn, place.mirrored)
                parts = self.labelled(points, style, first.text, first.pen, abs(turn))
            for part in parts:
                if isinstance(part, Text) and part.mirrored:
                    # It takes up the same room.
                    align = {"left": "right", "right": "left"}.get(part.align, part.align)
                    part = replace(part, angle=part.angle + math.pi, align=align, mirrored=False)
                yield replace(part, layer=item.layer)

    def labelled(self, points, style, text, pen, size=1):
        """The lines and the text of a dimension that's this many times bigger."""
        return labels.Drawer(self.settings, self.inch * size, self.above[style.font, style.bold], pen).draw(
            points, style, text
        )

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
        drawn = self.broken([ends], pen)
        if any(arrows):
            drawer = labels.Drawer(self.settings, self.inch, 0, pen)
            drawer.line(*ends)
            for tip, tail, arrow in zip(ends, ends[::-1], arrows, strict=True):
                if arrow:
                    drawer.head(tip, math.atan2(tip[1] - tail[1], tip[0] - tail[0]))
            drawn = drawer.found
        return [Line(ends, pen, ends=arrows, end_sizes=sizes)], drawn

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
        # Only what has straight sides or is round can have dashes.
        edge.pen = Pen(pen.weight, colour=pen.colour) if pen.name or kind == raw.SPLINE else pen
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
        """The name of a font, whether it's bold, and how far its letters go above and below and lines are apart, in sizes."""
        fonts = self.document.fonts
        font = fonts[number] if 0 <= number < len(fonts) else raw.Font(*tables.ARIAL, tables.PLAIN, 0, 0, 0, b"Arial")
        return font_name(font), is_bold(font), *measures(font)

    def text(self, record):
        _, font, width, _, x, y, space, more, angle, points, bits = record.numbers
        name, bold, above, below, step = self.font(font)
        size = points / 1000 / tables.POINT * self.inch
        if size <= 0:
            raise FormatError("A text has no size")
        step = step * size + more * self.size
        words = record.text.rstrip(b"\0").replace(b"\0", b"\n").decode("cp1252", "replace")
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
            BOTTOM: down + below * size,
        }[bits & BOTTOM]
        cos, sin = math.cos(angle), math.sin(angle)
        x, y = self.point((x, y))
        longest = wide
        if bits & SEVERAL:
            # The file has the width that the lines are cut at.
            longest = max(arial.width(line, bold) * size + space * max(0, len(line) - 1) for line in lines)
        return labels.text_shape(
            (x + across * cos - up * sin, y + across * sin + up * cos),
            words,
            name,
            size,
            Pen(colour=self.colour(record)),
            angle,
            align=align,
            letter_spacing=space / (size * arial.LETTER),
            line_spacing=step / (size * arial.CAPITAL),
            length=longest,
            bold=bold,
        )

    def dimension(self, record):
        numbers = record.numbers
        points = [self.point(point) for point in zip(numbers[4:10:2], numbers[5:11:2], strict=True)]
        if record.pattern >= len(labels.KINDS):
            raise FormatError("There's a kind of dimension that oldcad doesn't know")
        name, bold, above, _, _ = self.font(numbers[1])
        style = labels.Style(
            record.pattern,
            record.weight,
            record.subtype,
            (numbers[11] / raw.STEPS, numbers[12] / raw.STEPS),
            tuple(points),
            numbers[10] / 1000 / tables.POINT * self.inch,
            numbers[2] * self.size,
            name,
            text_of(record.text),
            bold,
        )
        if style.size <= 0:
            raise FormatError("A text has no size")
        pen = Pen(round(abs(self.settings.thickness[tables.THIN]) / tables.DOT, 6) or 1, colour=self.colour(record))
        text = labels.plain(style.text)
        self.above[name, bold] = above
        drawn = self.labelled(points, style, text, pen)
        more, roles = labels.measured(points, style)
        shape = Dimension(labels.KINDS[record.pattern], [*points, *more], text=text, pen=pen, style=style, roles=roles)
        return [shape], drawn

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
    middle, high = length / 2, 2 / 3 * high
    corners = (middle - gap / 2, 0), (middle - gap / 6, -high), (middle + gap / 6, high), (middle + gap / 2, 0)
    return [ends[0], *((x + a * cos - b * sin, y + a * sin + b * cos) for a, b in corners), ends[1]]
