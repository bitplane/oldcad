"""Turns what's in a SuperCAD file into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad import curves, drawing, parts
from oldcad.gem.tables import ITALIC, UNDERLINED, decode
from oldcad.shapes import Arc, Area, Ellipse, Line, Pen, Place, Reference, Text
from oldcad.supercad import document as raw
from oldcad.supercad import letters, tables
from oldcad.supercad.document import Record
from oldcad.supercad.screen import FURTHEST, Screen, TooMuch, fewer, mask_of
from oldcad.supercad.tables import DOT, UNIT

PROGRAM = "SuperCAD"
UPSIDE_DOWN, LEFT_TO_RIGHT = 1, 2  # bits for how a copy of a symbol is mirrored
ARROW, ROUND = 1, 2  # what's on the end of a line
ARROW_LENGTH, ARROW_HALF, LEAST_ARROW = 3, 1.5, 3  # in widths of the line, which counts as three dots if it's thinner
PAGE = 1480  # units from one page of symbols to the next
DEEPEST = 8  # symbols inside symbols, which the program never makes
MOST_SHAPES = 100000  # to work out for the copies of symbols
LETTER = 6  # units for each letter of a text in a mirrored symbol
KINDS = {
    raw.LINE: "line",
    raw.BOX: "rectangle",
    raw.ARC: "arc",
    raw.ELLIPSE: "elliptical arc",
    raw.SEED: "flood fill",
    raw.TEXT: "text",
    raw.FILLED_BOX: "filled rectangle",
    raw.SLICE: "slice",
    raw.ELLIPSE_SLICE: "elliptical slice",
    raw.PLACED: "symbol",
}
ENDED = {raw.LINE: slice(4, 6), raw.ARC: slice(5, 7), raw.ELLIPSE: slice(6, 8)}  # where a record has its ends


def convert(document):
    return _Converter(document).run()


def words(letters):
    return decode(letters)


def is_whole(start, end):
    """Whether some angles go all the way round."""
    return abs(end - start) >= 3600


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.symbols = {}  # the objects, by the file they're in and their number
        self.records = {}  # the records in each of those
        self.shapes = 0

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], "mm", paper=tables.WHITE, palette=tables.PALETTE, source=document)
        self.new.problem = document.problem
        size = 0, 0
        if document.layers:
            sheets = [tables.SHEETS.get(layer.sheet) for layer in document.layers.values()]
            known = [sheet for sheet in sheets if sheet]
            if len({*sheets}) > 1 or not known:
                self.new.note("Its layers don't agree on a sheet")
            name, size = max(known or tables.SHEETS.values(), key=lambda sheet: math.prod(sheet[1]))
            self.new.sheet = drawing.Sheet(name, tuple(length * UNIT for length in size), "mm")
            self.new.views[1] = drawing.View()
        for slot, library in sorted(document.libraries.items()):
            for symbol in library.symbols:
                self.records.setdefault((slot, symbol.number), symbol.records)
                made = drawing.Object(next(self.numbers), "symbol", name=words(symbol.title), source=symbol)
                self.symbols.setdefault((slot, symbol.number), made)
                self.new.symbols.append(made)
        for slot, library in sorted(document.libraries.items()):
            for symbol in library.symbols:
                made = self.symbols[slot, symbol.number]
                if made.source is symbol:
                    made.children = self.objects(symbol.records, None, self.alone(symbol.records), 0)
        if document.layers:
            self.high = size[1]
            screen = Screen(*(math.ceil(length / DOT) for length in size))
            for number, layer in sorted(document.layers.items()):
                self.new.layers[number] = drawing.Layer(number, tables.INK)
                self.new.objects += self.objects(layer.records, number, screen, self.high)
        else:
            self.page()
        return self.new

    def page(self):
        """A file of symbols as the program shows it, though all its pages are below each other."""
        self.new.layers[1] = drawing.Layer(1, tables.INK)
        records = []
        for slot, library in self.document.libraries.items():
            for symbol in library.symbols:
                x, y = (DOT * (symbol.cell[side] + symbol.middle[side]) for side in (0, 1))
                values = slot, symbol.number, x, y + PAGE * symbol.page, *symbol.size, 0, 0, 10
                records.append(Record(raw.PLACED, values))
        self.new.objects = self.objects(records, 1, self.alone(records), 0)
        for item in self.new.objects:
            item.source = None

    def alone(self, records):
        """A screen without a sheet that's big enough for some records, if there's something in them that needs one."""
        if not self.special(records):
            return None
        xs, ys = [0], [0]
        for record in self.loose(records):
            for x, y in _reach(record):
                xs.append(x)
                ys.append(y)
        left, top = (max(-FURTHEST, math.floor(min(values) / DOT) - 2) for values in (xs, ys))
        wide, high = (
            min(2 * FURTHEST, math.ceil(max(values) / DOT) + 3 - start) for values, start in ((xs, left), (ys, top))
        )
        return Screen(wide, high, left, top, endless=True)

    def special(self, records, deep=0):
        """Whether what some records look like depends on more than where their symbol is."""
        for record in records:
            if record.kind in (raw.TEXT, raw.SEED) or any(record.values[ENDED.get(record.kind, slice(0, 0))]):
                return True
            inside = self.records.get(record.values[:2]) if record.kind == raw.PLACED else None
            if inside and deep < DEEPEST and self.special(inside, deep + 1):
                return True
        return False

    def loose(self, records, deep=0):
        """Some records with copies of symbols as the records that they stand for."""
        for record in records:
            if record.kind != raw.PLACED:
                yield record
                continue
            inside = self.records.get(record.values[:2], ())
            if deep >= DEEPEST:
                self.new.note("Symbols inside each other were left out")
                continue
            for part in self.loose(inside, deep + 1):
                self.shapes += 1
                if self.shapes > MOST_SHAPES:
                    raise drawing.FormatError("The drawing has too many copies of its symbols")
                yield placed(part, record)

    # Records.

    def objects(self, records, layer, screen, high):
        """The objects for some records. What they look like is worked out on the screen, if they need one."""
        found = []
        if screen and not self.special(records):
            screen = None
        self.high = high
        for record in records:
            view = 1 if self.new.views and layer else None
            made = drawing.Object(next(self.numbers), KINDS.get(record.kind, "unknown"), layer, view, source=record)
            found.append(made)
            if not record.known:
                self.new.note("There's a kind of object that oldcad doesn't know")
                continue
            if record.kind == raw.PLACED:
                self.copy(record, made, screen)
                continue
            made.shapes, drawn = self.look(record, screen)
            if drawn is not None:
                made.drawn, made.worked_out = drawn, True
        return found

    def copy(self, record, made, screen):
        slot, number, x, y, _, _, turn, mirror, scale = record.values
        target = self.symbols.get((slot, number))
        made.name = target.name if target else f"{slot}/{number}"
        place = Place.at(self.at((x, y)), *_place_of(turn, mirror, scale))
        made.shapes = [Reference(made.name, place, target and target.id)]
        if not target:
            self.new.note("A symbol isn't in the file, and SuperCAD doesn't show anything for it")
            made.drawn, made.worked_out = [], True
            return
        if turn % 900:
            self.new.note("A symbol is turned by the nearest quarter")
        if not self.special(self.records[slot, number]) and turn % 900 == 0 and not screen:
            return
        shown = []
        for part in self.loose([record]):
            if part.known:
                shapes, drawn = self.look(part, screen)
                shown += shapes if drawn is None else drawn
        if self.special(self.records[slot, number]) or turn % 900:
            made.drawn, made.worked_out = shown, True

    def at(self, point):
        return point[0] * UNIT, (self.high - point[1]) * UNIT

    def look(self, record, screen):
        """The shapes for a record, and what they look like if that's something else."""
        kind, values = record.kind, record.values
        if kind == raw.TEXT:
            return self.text(record, screen)
        if kind == raw.SEED:
            return self.seed(values, screen), None
        fill = pen = None
        if kind in (raw.FILLED_BOX, raw.SLICE, raw.ELLIPSE_SLICE):
            pen = Pen(colour=tables.INK)
            number = values[-1]
            if not 0 <= number < tables.PATTERNS:
                self.new.note("A pattern has a number that oldcad doesn't know")
                number = tables.EMPTY
            fill = tables.fill(number)
        else:
            style, weight = values[-2:]
            if style not in tables.DASHES:
                self.new.note("A type of line has a number that oldcad doesn't know")
            weight = max(1, weight)
            pen = Pen(weight, tables.DASHES.get(style, ()) if weight == 1 else (), colour=tables.INK)
        if kind == raw.LINE:
            edge = Line([self.at(values[:2]), self.at(values[2:4])], pen)
        elif kind in (raw.BOX, raw.FILLED_BOX):
            x, y, right, low = values[:4]
            edge = [self.at(corner) for corner in ((x, y), (right, y), (right, low), (x, low))]
        else:
            edge = self.round(record, pen)
        ends = values[ENDED[kind]] if kind in ENDED else ()
        shape, drawn = self.with_ends(edge, ends) if any(ends) else (edge, None)
        if screen:
            self.show(record, edge, (drawn or [])[1:], screen)
        if fill:
            return [Area([edge], fill, pen)], None
        return [Line(edge, pen, True) if isinstance(edge, list) else shape], drawn

    def round(self, record, pen):
        """An arc or an ellipse, or a slice of one."""
        kind, values = record.kind, record.values
        centre = self.at(values[:2])
        single = kind in (raw.ARC, raw.SLICE)
        radii = [abs(radius) * UNIT for radius in (values[2:3] * 2 if single else values[2:4])]
        first, last = values[3:5] if single else values[4:6]
        whole = is_whole(first, last)
        turn = math.tau if whole else math.radians((last - first) % 3600 / 10)
        start = 0 if whole else math.radians(first % 3600 / 10)
        filled = kind in (raw.SLICE, raw.ELLIPSE_SLICE)
        if single and (whole or not filled):
            return Arc(centre, radii[0], start, start + turn, pen)
        edge = Ellipse(centre, tuple(radii), 0, start, start + turn, pen)
        return edge if whole or not filled else parts.wedge(edge)

    def with_ends(self, shape, ends):
        """A line with something on its ends, whose sizes are in dots, and what the program draws for it."""
        pen = shape.pen
        dot = DOT * UNIT
        wide = max(pen.weight, LEAST_ARROW)
        length, half = ((share * wide + 1) * dot for share in (ARROW_LENGTH, ARROW_HALF))
        if hasattr(shape, "ends"):
            named = tuple("arrow" if end == ARROW else "" for end in ends)
            shape = replace(shape, ends=named, end_sizes=tuple(length * bool(name) for name in named))
        plain = replace(shape, ends=("", ""), end_sizes=(0, 0)) if hasattr(shape, "ends") else shape
        points, extra, thin = curves.flatten(plain, dot / 10), [], Pen(colour=pen.colour)
        if len(points) < 2:
            return shape, None
        for end in ends:
            tip = points[0]
            if end == ROUND and pen.weight > 1:
                extra.append(Area([Arc(tip, pen.weight * dot / 2, 0, math.tau, thin)], tables.fill(tables.SOLID)))
            elif end == ARROW:
                place = next((n for n, point in enumerate(points) if math.dist(point, tip) >= length), len(points) - 1)
                tail = points[place]
                angle = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
                extra.append(parts.arrow(tip, angle, length, half, "delta", thin))
                inside = min(length, math.dist(tip, tail)) / 2
                points = [(tip[0] + inside * math.cos(angle), tip[1] + inside * math.sin(angle)), *points[place:]]
            points = points[::-1]
        return shape, [Line(points, pen), *extra] if extra else None

    # What depends on the screen.

    def dot(self, point):
        """The dot that a place in the drawing is in, as the program rounds them down."""
        x, y = point[0] / UNIT, self.high - point[1] / UNIT
        limit = FURTHEST
        return tuple(max(-limit, min(limit, math.floor(value / DOT + 1e-6))) for value in (x, y))

    def show(self, record, edge, ends, screen):
        """Draw something, so that what comes after it can depend on it."""
        try:
            points = [self.dot(point) for point in curves.flatten(edge, DOT * UNIT / 4)]
            style, weight = 1, 1
            if record.kind in (raw.FILLED_BOX, raw.SLICE, raw.ELLIPSE_SLICE):
                number = record.values[-1]
                if number == tables.SOLID:
                    screen.area([points])
                elif 0 <= number < tables.PATTERNS:
                    screen.area([points], tables.dots_of(number) or bytes(8))
            else:
                style, weight = record.values[-2:]
            mask = mask_of(style, weight)
            for a, b in itertools.pairwise(points):
                screen.line(a, b, mask, min(weight, 64))
            for end in ends:
                screen.area([[self.dot(point) for point in curves.flatten(end.boundaries[0], DOT * UNIT / 4)]])
        except TooMuch:
            self.too_much()

    def too_much(self):
        self.new.note("There's too much in it to work out what its flood fills look like")

    def seed(self, values, screen):
        """A flood fill, whose place is all that the file has."""
        x, y, number = values
        rows = {}
        if not 0 <= number < tables.PATTERNS:
            self.new.note("A pattern has a number that oldcad doesn't know")
        elif screen:
            pattern = tables.dots_of(number) or bytes((255 if number == tables.SOLID else 0,) * 8)
            try:
                rows = screen.flood(math.floor(x / DOT), math.floor(y / DOT), pattern)
            except TooMuch:
                self.too_much()
        if not rows or number == tables.EMPTY:
            return []
        self.new.note("A flood fill is as it is in the normal view, as the file only has the point where it starts")
        # The edge is on the lines around it, which are just outside.
        cells = {}
        for row, bits in rows.items():
            for y in (-row - 1, -row):
                cells[y] = cells.get(y, 0) | bits | bits << 1
        left = (screen.left - 1) * DOT
        found = []
        for edge in letters.outlines(cells):
            points = fewer(edge, 1)
            if len(points) > 2:
                found.append([self.at((left + x * DOT, -y * DOT)) for x, y in points])
        return [Area(found, tables.fill(number, back=False))]

    def text(self, record, screen):
        x, y, style, height, turn = record.values
        text = words(record.text)
        if not text.strip():
            return [], None
        size = letters.size_of(height)
        if height not in letters.SIZES:
            self.new.note("A text has a height that SuperCAD doesn't have")
        dots = letters.turned(letters.dots(record.text, height, style), turn)
        x, y = math.floor(x / DOT), math.floor(y / DOT)
        white = set()
        if screen:
            try:
                white = {(across - x, y - down) for across, down in screen.turn_over({(x + a, y - b) for a, b in dots})}
            except TooMuch:
                self.too_much()
        # Most of it is white if it's on something black.
        colour = tables.PAPER if 2 * len(white) > len(dots) else tables.INK
        step = letters.spacing(height, style) * DOT * UNIT
        shape = Text(
            self.at(record.values[:2]),
            text,
            size.font.name,
            size.font.capital * size.zoom * DOT * UNIT,
            size.font.wide * size.zoom * DOT * UNIT,
            math.radians(turn // 900 % 4 * 90),
            letters.LEAN if style & ITALIC else 0,
            underlined=bool(style & UNDERLINED),
            pen=Pen(colour=colour),
            length=len(text) * step,
        )
        drawn = []
        for some, colour in ((dots - white, tables.INK), (white, tables.PAPER)):
            rows, left = letters.rows_of(some)
            edges = [
                [self.at(((x + left + a) * DOT, (y + 1 - b) * DOT)) for a, b in edge] for edge in letters.outlines(rows)
            ]
            if edges:
                drawn.append(Area(edges, tables.fill(tables.SOLID if colour == tables.INK else tables.EMPTY)))
        return [shape], drawn


def _place_of(turn, mirror, scale):
    """The scale, angle and mirroring of a place, for a copy of a symbol. Left to right is upside down and half a turn."""
    size = max(scale, 1) / 10
    quarters = _quarters(turn) + (2 if mirror & LEFT_TO_RIGHT else 0)
    upside_down = bool(mirror & UPSIDE_DOWN) != bool(mirror & LEFT_TO_RIGHT)
    return (size, size), quarters % 4 * math.pi / 2, upside_down


def _quarters(turn):
    return round(turn / 900) % 4


def placed(record, copy):
    """A record of a symbol, as it is where a copy of that is."""
    _, _, right, down, _, _, turn, mirror, scale = copy.values
    quarters, size = _quarters(turn), max(scale, 1) / 10
    cos, sin = ((1, 0), (0, 1), (-1, 0), (0, -1))[quarters]
    kind, values = record.kind, record.values

    def at(x, y):
        x, y = -x if mirror & LEFT_TO_RIGHT else x, -y if mirror & UPSIDE_DOWN else y
        return right + size * (x * cos + y * sin), down + size * (y * cos - x * sin)

    def angles(first, last):
        if is_whole(first, last):
            return first, last
        if mirror & LEFT_TO_RIGHT:
            first, last = 1800 - last, 1800 - first
        if mirror & UPSIDE_DOWN:
            first, last = -last, -first
        return tuple((angle + 900 * quarters) % 3600 for angle in (first, last))

    if not record.known:
        return record
    if kind in (raw.LINE, raw.BOX, raw.FILLED_BOX):
        values = *at(*values[:2]), *at(*values[2:4]), *values[4:]
    elif kind in (raw.ARC, raw.SLICE):
        rest = values[5:]
        if kind == raw.ARC and mirror in (UPSIDE_DOWN, LEFT_TO_RIGHT):
            rest = rest[1], rest[0], *rest[2:]
        values = *at(*values[:2]), values[2] * size, *angles(*values[3:5]), *rest
    elif kind in (raw.ELLIPSE, raw.ELLIPSE_SLICE):
        radii, rest = [radius * size for radius in values[2:4]], values[6:]
        if kind == raw.ELLIPSE and mirror in (UPSIDE_DOWN, LEFT_TO_RIGHT):
            rest = rest[1], rest[0], *rest[2:]
        values = *at(*values[:2]), *(radii[::-1] if quarters % 2 else radii), *angles(*values[4:6]), *rest
    elif kind == raw.SEED:
        values = *at(*values[:2]), values[2]
    elif kind == raw.TEXT:
        x, y, *look, angle = values
        across, up = ((1, 0), (0, 1), (-1, 0), (0, -1))[_quarters(angle)]
        if mirror & (LEFT_TO_RIGHT if across else UPSIDE_DOWN):
            # It starts where its end was, but the program takes every letter to be this wide.
            x, y = x + LETTER * len(record.text) * across, y - LETTER * len(record.text) * up
        values = *at(x, y), *look, (angle + 900 * quarters) % 3600
    elif kind == raw.PLACED:
        # Mirroring goes before turning, so a copy in a copy is turned the other way by a mirror.
        slot, number, x, y, wide, high, angle, flips, inner = values
        way = -1 if mirror in (UPSIDE_DOWN, LEFT_TO_RIGHT) else 1
        angle = (way * angle + 900 * quarters) % 3600
        values = slot, number, *at(x, y), wide, high, angle, flips ^ mirror, inner * size
    return replace(record, values=tuple(values))


def _reach(record):
    """Points that show how far something goes, in units."""
    kind, values = record.kind, record.values
    if kind in (raw.LINE, raw.BOX, raw.FILLED_BOX):
        return [values[:2], values[2:4]]
    if kind in (raw.ARC, raw.SLICE, raw.ELLIPSE, raw.ELLIPSE_SLICE):
        x, y = values[:2]
        across, up = (values[2], values[2]) if kind in (raw.ARC, raw.SLICE) else values[2:4]
        return [(x - abs(across), y - abs(up)), (x + abs(across), y + abs(up))]
    if kind == raw.TEXT:
        x, y, style, height, _ = values
        far = (len(record.text) + 1) * letters.spacing(height, style) * DOT
        return [(x - far, y - far), (x + far, y + far)]
    return [values[:2]] if kind == raw.SEED else []
