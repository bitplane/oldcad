"""Turns what's in a T-Square file into a general drawing."""

import itertools
import math
from collections import deque
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.tsquare import document as raw
from oldcad.formats.tsquare import letters, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Dimension,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Rule,
    Text,
    named,
)
from oldcad.shared import curves, ruling
from oldcad.shared.beside import nothing, stays

PROGRAM = "T-Square"
KINDS = {
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.PART: "part of a circle",
    raw.HATCH: "hatching",
    raw.SYMBOL: "symbol",
    raw.LOADED: "symbol",
    raw.TEXT: "text",
    raw.DIMENSION: "dimension",
    raw.NODE: "node",
    raw.THICK: "thick line",
}
ARROW = "arrow"
SHEET = 1  # the number of the one view
SYMBOLS = 1 << 20  # where the numbers of the symbols start, above any that a drawing has room for
MOST_SYMBOLS = 1000
MOST_SHAPES = 100000  # in one copy of a symbol
FOLDERS = "", "SEGMENTS/", "../SEGMENTS/"  # where the files of the symbols can be
CLOSE = 1e-3  # millimetres on paper, for places that are the same. The numbers have about seven figures
FIGURES = 6


def convert(document, beside=nothing):
    """What's in a drawing or a symbol. The symbols in it are in files of their own, so `beside` looks for those."""
    size, (left, bottom) = document.scale, document.origin
    new = drawing.Drawing(PROGRAM, [], "mm", tables.BLACK, palette=tables.PENS, source=document)
    new.problem = document.problem
    symbols = _Symbols(new, beside)
    maker = _Maker(new, symbols, size, (left, bottom), None if document.symbol else SHEET)
    new.objects = maker.objects(document.items)
    new.symbols = symbols.found
    if not document.symbol:
        new.sheets = [drawing.Sheet("", raw.SHEETS[int(document.head[raw.SHEET])], "mm")]
        new.views[SHEET] = drawing.View(scale=size, ratio=size, origin=(left * size, bottom * size))
    new.layers = {number: drawing.Layer(number, tables.COLOURS[0]) for number in range(1, raw.LEVELS + 1)}
    return new


@dataclass
class Figures:
    """A dimension in the file, with the lines that go up to it."""

    item: raw.Item
    lines: list


class _Symbols:
    """The symbols that a drawing has copies of, from the files that they're in."""

    def __init__(self, new, beside):
        self.new, self.beside = new, beside
        self.numbers, self.found = {}, []

    def number(self, name):
        """The number of a symbol, or None if its file isn't there."""
        name = name.upper()
        if name in self.numbers:
            return self.numbers[name]
        self.numbers[name] = None  # until it's all there, as it can't be in itself
        if len(self.numbers) <= MOST_SYMBOLS and (document := self.document(name)):
            maker = _Maker(self.new, self, 1, document.origin, None)
            maker.numbers = itertools.count(SYMBOLS * (len(self.numbers) + 1))
            number = next(maker.numbers)
            self.found.append(drawing.Object(number, "symbol", name=name, children=maker.objects(document.items)))
            self.numbers[name] = number
        else:
            self.new.note(f"symbol-lost: The symbol {name} is in a file of its own, which wasn't found")
        return self.numbers[name]

    def has_round(self, number):
        """Whether there are circles in a symbol."""
        return any(
            isinstance(shape, Arc) or isinstance(shape, Reference) and self.has_round(shape.target)
            for child in self.inside(number)
            for shape in child.shapes
        )

    def inside(self, number):
        return next((symbol.children for symbol in self.found if symbol.id == number), ())

    def drawn(self, reference, place=None):
        """What a copy that's wider than it's high looks like. The circles in it stay round, and go through the point
        that was clicked for them."""
        place, found = reference.place.inside(place or Place()), []
        for child in self.inside(reference.target):
            for shape in child.shapes:
                if isinstance(shape, Reference):
                    found += self.drawn(shape, place)
                    continue
                new = [curves.moved(shape, place, CLOSE)]
                if isinstance(shape, Arc):
                    new = [_still_round(child.source, shape, place)]
                elif isinstance(shape, Dimension):
                    new = [curves.moved(part, place, CLOSE) for part in child.drawn]
                found += [replace(part, layer=child.layer) for part in new]
                if len(found) > MOST_SHAPES:
                    raise FormatError("The drawing has too many copies of its symbols")
        return found

    def document(self, name):
        file = f"{name}.SEG"
        data = name and stays(file) and next(filter(None, (self.beside(folder + file) for folder in FOLDERS)), None)
        try:
            document = raw.Document.parse(data) if data else None
        except FormatError:
            return None
        return document if document and document.symbol else None


class _Maker:
    """Makes objects, whose places are measured from a point on the paper and have their real size."""

    def __init__(self, new, symbols, size, origin, view):
        self.new, self.symbols, self.size, self.origin, self.view = new, symbols, size, origin, view
        self.numbers = itertools.count(1)

    def objects(self, items):
        lines = deque(item for item in items if item.kind == raw.LINE and item.extra == raw.EXTENSION)
        measured = [item for item in items if item.kind == raw.DIMENSION]
        figures = {id(item): _with_lines(item, lines) for item in measured}
        taken = {id(line) for found in figures.values() for line in found.lines if line}
        return [self.object(figures.get(id(item), item)) for item in items if id(item) not in taken]

    def object(self, source):
        item = source.item if isinstance(source, Figures) else source
        made = drawing.Object(next(self.numbers), KINDS[item.kind], item.level, self.view, source=source)
        if item.kind == raw.DIMENSION:
            self.dimension(source, made)
        elif item.kind == raw.LOADED and item.data[1] in raw.OWN:
            made.word, made.shapes = ARROW, self.arrow(item)
        else:
            shape = self.shape(item)
            made.shapes = [shape] if shape else []
            if isinstance(shape, Reference) and not shape.place.even and self.symbols.has_round(shape.target):
                made.drawn, made.worked_out = self.symbols.drawn(shape), True
        return made

    def at(self, point):
        """Where a place on the paper is in the drawing. The last figures are only from how the numbers are stored."""
        return tuple(_rounded(value, start) * self.size for value, start in zip(point, self.origin, strict=True))

    def pen(self, item):
        line_type, pen = item.look
        return Pen(dashes=tables.dashes(line_type), on_paper=True, colour=tables.colour(pen))

    def shape(self, item):
        if item.kind in (raw.LINE, raw.THICK):
            numbers, pen = item.numbers(), self.pen(item)
            if item.kind == raw.THICK and item.extra:
                pen = Pen(width=item.extra / 10, on_paper=True, colour=pen.colour)
            return Line([self.at(numbers[:2]), self.at(numbers[2:])], pen)
        if item.kind in (raw.CIRCLE, raw.ARC, raw.PART):
            return self.arc(item.kind, item.records, self.pen(item))
        if item.kind == raw.HATCH:
            return self.hatch(item)
        if item.kind in (raw.SYMBOL, raw.LOADED):
            return self.reference(item)
        if item.kind == raw.TEXT:
            return self.text(item.records)
        x, y, *other = item.numbers()
        places = [(x, y)] + ([tuple(other)] if any(other) else [])
        return Marker("node", [self.at(place) for place in places])

    def arc(self, kind, records, pen):
        """A circle or a part of one, that goes anticlockwise between two places."""
        first, second = map(raw.numbers, records[:2])
        centre, start, end = self.at(second[:2]), self.at(first[:2]), self.at(first[2:])
        radius = math.dist(centre, start)
        if kind == raw.CIRCLE:
            return Arc(centre, radius, 0, math.tau, pen)
        begin, turn = _angle(centre, start), _angle(centre, end) - _angle(centre, start)
        whole = math.dist(start, end) <= CLOSE * self.size
        return Arc(centre, radius, begin, begin + (math.tau if whole else turn % math.tau), pen)

    # Hatching.

    def hatch(self, item):
        """Lines across an area, whose edges are all there."""
        records = item.records
        *_, spacing, angle = raw.numbers(records[-1])
        edges, edge, place = [], [], 1
        while place < len(records) - 1:
            record = records[place]
            if record[:2] == bytes([raw.JUMP] * 2):
                edges, edge, place = [*edges, edge], [], place + 1
                continue
            if (record[0] - 1) // raw.LEVELS == raw.LINE:
                edge.append([self.at(raw.numbers(record)[:2]), self.at(raw.numbers(record)[2:])])
                place += 1
                continue
            kind = (record[0] - 1) // raw.LEVELS
            if kind not in (raw.CIRCLE, raw.ARC, raw.PART) or place + 2 >= len(records):
                self.new.note("fill-lost: The edge of some hatching can't be read")
                break
            edge.append(self.arc(kind, records[place : place + 2], Pen()))
            place += 2
        boundaries = [_joined(edge, CLOSE * self.size) for edge in (*edges, edge) if edge]
        if not boundaries:
            return None
        return ruling.hatched(boundaries, Rule(math.radians(angle), abs(spacing) * self.size, self.pen(item)))

    # Symbols.

    def reference(self, item):
        x, y, across, up = item.numbers()
        records = item.records
        if item.kind == raw.SYMBOL:
            angle, name = (item.data[1] * 100 + item.data[2]) / 10 % 360, records[1][:4]
        else:
            angle, name = raw.number(records[1][:4]), records[1][4:8]
        name = name.decode("cp437").strip(" \0")
        # What's in a symbol has the size that it is on the paper.
        place = Place.at(self.at((x, y)), (across * self.size, up * self.size), math.radians(angle))
        return Reference(name, place, self.symbols.number(name))

    def arrow(self, item):
        """One of the program's own arrows, as the file doesn't have its lines."""
        x, y, across, up = item.numbers()
        angle = math.radians(raw.number(item.records[1][:4]))
        # It doesn't say which pen it has.
        return [self.head(item.data[1], self.at((x, y)), angle, (across, up), Pen(colour=tables.COLOURS[0]))]

    def head(self, number, tip, angle, scale, pen):
        kind, points = tables.ARROWS[number]
        cos, sin = math.cos(angle), math.sin(angle)
        sizes = [(x * scale[0] * self.size, y * scale[1] * self.size) for x, y in points]
        points = [(tip[0] + x * cos - y * sin, tip[1] + x * sin + y * cos) for x, y in sizes]
        if kind == tables.FILLED:
            return Area([points], Fill(pen.colour), pen)
        return Line(points, pen, closed=kind == tables.CLOSED)

    # Texts.

    def text(self, records):
        """A text from its three records or more, which has the corners of its box."""
        count, (font, pen) = records[0][2], raw.look(records[0][1])
        x, y, *end = raw.numbers(records[0])
        top = raw.numbers(records[1])
        said = b"".join((records[2][4:], *records[3:]))[:count]
        said = said.decode("cp437")
        along, up = (end[0] - x, end[1] - y), (top[0] - x, top[1] - y)
        long = math.hypot(*along)
        if not said.strip() or not long:
            return None
        cos, sin = along[0] / long, along[1] / long
        high, lean = up[1] * cos - up[0] * sin, up[0] * cos + up[1] * sin
        if abs(high) <= CLOSE:
            return None
        if high < 0:
            # The program doesn't draw one upside down, but the right way up from what's lowest.
            x, y, up, high, lean = *top[:2], (-up[0], -up[1]), -high, -lean
        position = self.at((x + up[0] * letters.UNDER, y + up[1] * letters.UNDER))
        return Text(
            position,
            said,
            letters.FONTS[font - 1] if 0 < font <= len(letters.FONTS) else letters.FONTS[0],
            _plain(high) * letters.CAPITAL * self.size,
            _plain(long / count) * self.size,
            _turn(math.atan2(sin, cos)),
            _turn(math.atan(lean / high)),
            proportional=False,
            pen=Pen(colour=tables.colour(pen)),
            length=_plain(long) * self.size,
        )

    # Dimensions.

    def dimension(self, source, made):
        item, lines = source.item, source.lines
        pen, numbers = self.pen(item), item.numbers()
        ends = [self.at(numbers[:2]), self.at(numbers[2:])]
        text = self.text(item.records[1:]) if len(item.records) > 1 else None
        made.drawn = [self.shape(line) for line in lines if line]
        made.drawn.append(Line(ends, pen))
        plain = Pen(colour=pen.colour)
        angle, number = _angle(*ends), item.extra % 10
        sides = item.extra // 10  # 1 is only at the start and 2 only at the end
        for place, tip in enumerate(ends):
            if number in tables.ARROWS and sides in (0, place + 1):
                turned = angle if place else angle + math.pi
                made.drawn.append(self.head(number, tip, turned, (1, 1), plain))
        made.drawn += [text] if text else []
        if math.dist(*ends) <= CLOSE * self.size:
            made.shapes, made.drawn = made.drawn, None
            return
        made.worked_out = True
        feet = [self.foot(line, tip) for line, tip in zip(lines, ends, strict=True)]
        said = text.text.strip() if text else ""
        said = "" if _is(said, math.dist(*ends)) else said
        made.shapes = [Dimension("linear", named(ROLES, [*feet, *ends]), text=said, pen=pen)]

    def foot(self, line, tip):
        """What's measured at one end of a dimension, going by the line that goes up from it."""
        if line is None:
            return tip
        near, far = self.at(line.numbers()[:2]), self.at(line.numbers()[2:])
        long = math.dist(near, far) or 1
        gap = tables.GAP * self.size / long
        return tuple(_plain(a - (b - a) * gap) for a, b in zip(near, far, strict=True))


def _still_round(item, arc, place):
    """A circle or a part of one in a symbol that's stretched."""
    start, end = arc.start, arc.end
    if item.kind == raw.CIRCLE:
        x, y, *_ = item.numbers()
        start = _angle(item.numbers(1)[:2], (x, y))
    centre, *ends = (place.point(point) for point in (arc.centre, *_ends(replace(arc, start=start, end=end))))
    radius = math.dist(centre, ends[0])
    if item.kind == raw.CIRCLE:
        return replace(arc, centre=centre, radius=radius)
    begin, finish = (_angle(centre, end) for end in (reversed(ends) if place.mirrored else ends))
    return replace(arc, centre=centre, radius=radius, start=begin, end=begin + (finish - begin) % math.tau)


ROLES = "first", "second", "line", "line end"


def _rounded(value, start):
    """A number without what it only has because of the form that it's in, measured from another one."""
    return round(_plain(value) - _plain(start), FIGURES)


def _plain(value):
    """A number with as many figures as four bytes have room for."""
    return float(f"{value:.7g}")


def _turn(angle):
    """An angle from two places, which are never quite where they should be."""
    return math.radians(round(math.degrees(angle), 3))


def _angle(centre, point):
    return math.atan2(point[1] - centre[1], point[0] - centre[0])


def _is(said, length):
    """Whether a text is a length, to as many decimals as it has."""
    try:
        return abs(float(said) - length) <= 0.51 * 10 ** -len(said.partition(".")[2])
    except ValueError:
        return False


def _with_lines(item, lines):
    """A dimension with the lines that go up to its two ends, which are taken out of the ones that are left."""
    numbers, found = item.numbers(), []
    for tip in (numbers[2:], numbers[:2]):
        line = next((line for line in lines if _goes_through(line, item, tip)), None)
        if line:
            lines.remove(line)
        found.append(line)
    return Figures(item, found[::-1])


def _goes_through(line, item, tip):
    """Whether a line goes up to an end of a dimension, and looks like it's a part of that."""
    x, y, *end = line.numbers()
    across, up = end[0] - x, end[1] - y
    long = math.hypot(across, up)
    if line.data[:2] != bytes((line.data[0], item.data[1])) or line.level != item.level or not long:
        return False
    a, b, c, d = item.numbers()
    along, off = ((tip[0] - x) * across + (tip[1] - y) * up) / long, ((tip[0] - x) * up - (tip[1] - y) * across) / long
    square = abs(across * (c - a) + up * (d - b)) <= 1e-3 * long * (math.hypot(c - a, d - b) or 1)
    # One that's close to what's measured starts on the other side of the dimension.
    return square and abs(off) < CLOSE and -tables.GAP - CLOSE < along < long + CLOSE


def _joined(parts, near):
    """The edge of an area from its lines and arcs, as its corners if it only has lines."""
    if len(parts) == 1 and isinstance(parts[0], Arc) and parts[0].end - parts[0].start >= math.tau - 1e-9:
        return parts[0]
    found, before = [], None
    for part in parts:
        ends = _ends(part)
        if found:
            turned = math.dist(ends[1], before) < math.dist(ends[0], before)
        else:
            after = _ends(parts[1]) if len(parts) > 1 else [ends[1]]
            away = [min(math.dist(end, other) for other in after) for end in ends]
            turned = away[0] < away[1] - near
        if turned:
            part = (
                part[::-1] if isinstance(part, list) else Arc(part.centre, part.radius, part.end, part.start, part.pen)
            )
            ends = ends[::-1]
        found.append(part)
        before = ends[1]
    if all(isinstance(part, list) for part in found):
        points = [part[0] for part in found]
        return points if math.dist(found[-1][1], points[0]) <= near else [*points, found[-1][1]]
    return Outline([Line(part) if isinstance(part, list) else part for part in found], closed=True)


def _ends(part):
    if isinstance(part, list):
        return part
    (x, y), radius = part.centre, part.radius
    return [(x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in (part.start, part.end)]
