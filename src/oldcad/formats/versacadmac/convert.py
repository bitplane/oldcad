"""Turns what's in a VersaCAD file into a general drawing."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.versacadmac import document as raw
from oldcad.formats.versacadmac import own
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Line,
    Lines,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import curves, looking

USUAL_GROUPS = "", "neu", "new"  # that everything is in, until somebody names another
MOST_SIDES = 1000
TICK, SLASHES = 1, (2, 3, 4, 5)  # what can be on the end of a dimension
MOST_VARIED = 300000  # objects to go through for the versions of symbols that have the look of a copy
STEP = 1 / 64  # inches in the drawing for each step of width after the first, in a library
KINDS = {
    raw.LINE: "line",
    raw.RECTANGLE: "rectangle",
    raw.TEXT: "text",
    raw.LINEAR: "linear dimension",
    raw.BEZIER: "bezier",
    raw.POINT: "point",
    raw.PLACED: "symbol",
    raw.ANGULAR: "angular dimension",
}


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


class _Converter:
    def __init__(self, document, tolerant):
        self.document = document
        self.tables = document.tables
        self.tolerant = tolerant
        self.numbers = itertools.count(1)
        self.problem = document.problem
        self.groups = {}

    def run(self):
        document, tables = self.document, self.tables
        self.unit = tables.UNITS.get(document.unit, "") if document.head else ""
        self.new = drawing.Drawing("VersaCAD", [], self.unit, palette=tables.COLOURS, source=document)
        self.new.paper = tables.PAPER
        if not document.head:
            self.new.problem = self.problem
            return self.new
        self.settings()
        self.symbols = {symbol.number: next(self.numbers) for symbol in document.symbols}
        self.known = {symbol.number: symbol for symbol in document.symbols}
        self.varied, self.room = {}, MOST_VARIED
        self.copy = (False, False), 0  # whether it's mirrored across and up, and its angle
        for symbol in document.symbols:
            number = self.symbols[symbol.number]
            inside = self.objects(self.inside(symbol))
            self.new.symbols.append(drawing.Object(number, "symbol", name=symbol.name, children=inside, source=symbol))
        self.new.objects = self.objects(document.records)
        if document.library:
            self.new.is_library = True
            self.lay_out()
        # The plain version of a symbol isn't needed if no copy looks like that.
        used = {shape.target for item in self.new.objects for shape in item.shapes if isinstance(shape, Reference)}
        spare = {number for number, _ in self.varied} - used
        self.new.symbols = [symbol for symbol in self.new.symbols if symbol.id not in spare]
        used = {item.layer for item in self.new.everything() if item.layer is not None}
        for number in sorted(used):
            ink = Colour(tables.INK, tables.COLOURS[tables.INK])
            self.new.layers[number] = drawing.Layer(number, ink, visible=not document.hides(number))
        self.new.groups = [drawing.Group(name, members) for name, members in self.groups.items()]
        self.new.problem = self.problem
        if not document.library and len(document.head) >= raw.WINDOW_NOW + 32:
            left, right, bottom, top = struct.unpack_from(">4d", document.head, raw.WINDOW_NOW)
            looking.add(self.new, "", (left, bottom, right, top), last=True)
            self.windows()
        return self.new

    def windows(self):
        """The places in the drawing that somebody saved."""
        for place in range(raw.SETTINGS * raw.SIZE, len(self.document.head) - raw.SIZE + 1, raw.SIZE):
            window = raw.Record(self.document.head[place : place + raw.SIZE], codec=self.tables.CODEC)
            if window.flags & raw.STATUS == raw.WINDOW:
                try:
                    left, right, bottom, top = window.reals(2, 4)
                except FormatError as error:
                    self.damaged(error)
                    continue
                name = raw.letters(window.data[0x22:0x2A], window.codec)
                looking.add(self.new, name, (left, bottom, right, top))

    def damaged(self, error):
        if not self.tolerant:
            raise error
        self.problem = self.problem or str(error)

    def settings(self):
        """How long an inch on paper is, the pattern of a dashed line, and each step of its width."""
        document = self.document
        real = drawing.UNITS["in"] / drawing.UNITS.get(self.unit, 1)
        self.pattern, self.step = 1, STEP * self.tables.width_unit(real)
        self.sizes = self.tables.sizes(None, real)
        if document.library:
            return
        head = raw.Record(document.head)
        try:
            self.sizes = self.tables.sizes(head, real)
            (pattern,), (step,) = head.reals(raw.DASHES, 1), head.reals(raw.WIDTH_STEP, 1)
        except FormatError as error:
            self.damaged(error)
            return
        if pattern > 0:
            self.pattern = pattern
        if step > 0:
            self.step = step * self.tables.width_unit(real)

    def lay_out(self):
        """Show what's in a library, in rows as the program does."""
        columns = max(1, self.document.setting(raw.COLUMNS))
        sizes = {}
        for symbol in self.document.symbols:
            try:
                wide, high = raw.Record(symbol.data).reals(0x1A, 2)
            except FormatError as error:
                self.damaged(error)
                continue
            sizes[symbol.number] = abs(wide), abs(high)
        if not sizes:
            return
        across = 1.25 * (max(wide for wide, _ in sizes.values()) or 1)
        up = 1.25 * (max(high for _, high in sizes.values()) or 1)
        for symbol in self.document.symbols:
            if symbol.number not in sizes:
                continue
            row, column = divmod(symbol.cell, columns)
            place = Place.at((column * across, -row * up))
            shape = Reference(symbol.name, place, self.symbols[symbol.number])
            self.new.objects.append(drawing.Object(next(self.numbers), "symbol", shapes=[shape]))

    def inside(self, symbol):
        """The records in a symbol, but for any copies of others, as the program loses those."""
        found = [record for record in symbol.records if record.shown]
        kept = [record for record in found if record.kind != raw.PLACED]
        if len(kept) < len(found):
            self.new.note("symbol-lost: A symbol inside another was left out, as the program doesn't show those")
        return kept

    def version(self, record, place):
        """The number of the symbol for a copy, which can give its own look to everything in it.

        The model has no copies like that, so there's another symbol for each look. The program also
        keeps texts readable in a mirrored or turned copy, so those are changed in its symbol.
        """
        symbol = self.known.get(record.number(0x7C))
        if not symbol:
            return None
        number = self.symbols[symbol.number]
        look = bool(record.data[2]), record.colour, record.data[4], record.data[7]
        copy = tuple(size < 0 for size in place), record.rotation
        plain = (False, False), 0
        texts = [part.rotation for part in symbol.records if part.shown and part.kind == raw.TEXT]
        self.room -= len(texts)
        if self.room < 0:
            self.new.note("symbol-lost: Some copies of symbols have too many looks to show them")
            return number
        turns = tuple(self.turns(angle, copy) for angle in texts)
        changed = bool(texts) and (any(copy[0]) or turns != tuple(self.turns(angle, plain) for angle in texts))
        if not any(look) and not changed:
            return number
        look = *look, *((copy[0], turns) if changed else ())
        if (number, look) not in self.varied:
            self.room -= len(symbol.records)
            groups, self.groups = self.groups, {}
            self.copy = copy if changed else plain
            children = self.objects([_dressed(part, look) for part in self.inside(symbol)])
            self.copy, self.groups = plain, groups
            new = drawing.Object(next(self.numbers), "symbol", name=symbol.name, children=children)
            new.source = replace(symbol, look=look)
            self.new.symbols.append(new)
            self.varied[number, look] = new.id
        return self.varied[number, look]

    def turns(self, angle, copy):
        """Whether a text is the other way up than its angle says, in a copy of a symbol."""
        (_, up), turn = copy
        angle = math.pi - angle if up else angle
        other = bool(self.document.switches & raw.UPRIGHT) and self.tables.upside_down(angle + turn)
        return other != up

    def objects(self, records):
        found, last = [], None
        for record in records:
            if not record.shown:
                continue
            try:
                item = self.object(record)
                both = self.with_number(last, item, record) if last and record.kind == raw.TEXT else None
            except FormatError as error:
                self.damaged(error)
                last = None
                continue
            last = item if record.kind in (raw.LINEAR, raw.ANGULAR) else None
            if both:
                found[-1] = both
                continue
            found.append(item)
            if record.group not in USUAL_GROUPS:
                self.groups.setdefault(record.group, []).append(item.id)
        return found

    def with_number(self, item, text, record):
        """A dimension with the text after it, or None if that's something else."""
        source = item.source
        same = record.data[2] == source.data[2] and record.group == source.group
        same = same and (item.visible, item.attributes) == (text.visible, text.attributes)
        if not same or len(item.shapes) == 0 or len(text.shapes) != 1 or source.data[3] & 3 or record.data[3] & 3:
            return None
        measured = (self.length if source.kind == raw.LINEAR else self.angle)(source)
        shape = own.joined(measured, text.shapes[0])
        drawn = [*item.shapes, *(text.shapes if text.drawn is None else text.drawn)]
        return shape and replace(item, shapes=[shape], drawn=drawn, source=(source, record))

    def length(self, record):
        """What a length measures. Its last points are where the line has room for the number."""
        x, y = record.place
        across, up, depth, gap, middle = record.reals(0x50, 5)
        flags = record.number(0x78)
        level, upright = flags & own.LEVEL, flags & own.UPRIGHT and not flags & own.LEVEL
        angle = math.atan2(0 if level else up, 0 if upright else across)
        side = (0, 1) if level else (1, 0) if upright else (-math.sin(angle), math.cos(angle))
        start = x + side[0] * depth, y + side[1] * depth
        long = abs(across) if level else abs(up) if upright else math.hypot(across, up)
        places = [own.towards(start, angle, along) for along in (long, middle - gap, middle + gap)]
        roles = *own.STRAIGHT, "", ""
        points = [(x, y), (x + across, y + up), start, *places]
        return Dimension("linear dimension", named(roles, points), pen=self.pen(record))

    def angle(self, record):
        found = own.Turn.of(record)
        ways = found.start, found.start + found.turn, found.start + found.turn / 2
        points = [found.centre, *map(found.at, (*ways, found.middle - found.gap, found.middle + found.gap))]
        return Dimension("angular dimension", named((*own.ANGLE, "", ""), points), pen=self.pen(record))

    def object(self, record):
        kind = KINDS.get(record.kind)
        shapes, drawn = [], None
        if record.kind == raw.ROUND:
            kind, shapes = self.round(record)
        elif kind:
            shapes = getattr(self, "_" + kind.replace(" ", "_"))(record)
        else:
            kind = f"kind {record.kind}"
            self.new.note("object-lost: There's a kind of object that oldcad doesn't know")
        if record.kind == raw.POINT:
            drawn = self.spot(record)
        elif record.kind == raw.TEXT and not self.document.switches & raw.SHOW_WORDS:
            drawn = [line for shape in shapes for line in _where_it_is(shape)]
            self.new.note("text-info: The program shows lines where the texts are")
        item = drawing.Object(next(self.numbers), kind, record.data[2] or None, shapes=shapes, drawn=drawn)
        switches, marks = self.document.switches, record.data[3]
        if marks & 3 and record.kind != raw.POINT and switches & raw.SHOW_MARKS:
            item.shapes = [*shapes, self.cross(self.middle(record), self.pen(record))]
        if record.flags & raw.TEMPLATE and not switches & raw.SHOW_TEMPLATES:
            item.visible = False
        if record.kind == raw.POINT and marks & 3 and not switches & raw.SHOW_MARKS:
            item.visible = False
        top, bottom = record.reals(0x14, 2, "f")
        if top or bottom:
            item.attributes = {"top": drawing.Attribute(top, "height"), "bottom": drawing.Attribute(bottom, "height")}
        item.source = record
        return item

    def pen(self, record):
        number, step, style = record.colour, record.data[4], record.data[7]
        tables, pattern = self.tables, self.tables.style(record.data[7])
        return Pen(
            width=max(0, step - 1) * self.step,
            dots=tuple(length * tables.DOTS for length in pattern) if tables.DOTS else (),
            dashes=() if tables.DOTS else tuple(length * self.pattern for length in pattern),
            colour=Colour(number, tables.colour(number)),
            name="" if pattern or style <= len(tables.STYLES) else f"number {style}",
        )

    def middle(self, record):
        """Where a marker's cross goes."""
        x, y = record.place
        if record.kind == raw.LINE:
            across, up = record.reals(0x50, 2)
            return x + across / 2, y + up / 2
        return x, y

    def cross(self, point, pen):
        x, y = point
        arm = self.sizes.cross
        lines = [[(x - arm, y), (x + arm, y)], [(x, y - arm), (x, y + arm)]]
        return Lines(lines, replace(pen, dashes=(), dots=(), width=0))

    def spot(self, record):
        """What a point looks like: a dot, an arrowhead or a cross."""
        pen = replace(self.pen(record), dashes=(), dots=())
        marks, point = record.data[3], record.place
        shapes = []
        if marks & 0xC:
            shapes.append(Lines([self.head(point, record.rotation + math.pi)], pen))
        if marks & 3:
            shapes.append(self.cross(point, pen))
        return shapes or [Line([point, point], pen)]

    def head(self, tip, angle):
        """An arrowhead, whose angle is the way from its tip to its tail."""
        size, half = self.sizes.arrow, self.sizes.lean
        ends = [
            (tip[0] + size * math.cos(turn), tip[1] + size * math.sin(turn)) for turn in (angle - half, angle + half)
        ]
        return [ends[0], tip, ends[1]]

    def _line(self, record):
        x, y = record.place
        across, up = record.reals(0x50, 2)
        # There's room to say that it has an arrowhead at the start too, but the program doesn't draw it.
        ends = "", "arrow" if record.data[3] & 0xC else ""
        sizes = 0, self.sizes.arrow if any(ends) else 0
        return [Line([(x, y), (x + across, y + up)], self.pen(record), ends=ends, end_sizes=sizes)]

    def _rectangle(self, record):
        wide, high = record.reals(0x50, 2)
        place = Place.at(record.place, angle=record.rotation)
        corners = [place.point(corner) for corner in ((0, 0), (wide, 0), (wide, high), (0, high))]
        return [Line(corners, self.pen(record), True)]

    def round(self, record):
        centre, angle, pen = record.place, record.rotation, self.pen(record)
        wide, high, start, end = record.reals(0x50, 4)
        sides, bits = record.number(0x70), record.number(0x72)
        wide, high = abs(wide), abs(high)
        if bits & raw.POLYGON:
            place = Place.at(centre, angle=angle)
            sides = min(sides, MOST_SIDES)
            turns = [math.tau * side / sides for side in range(sides)]
            points = [place.point((wide * math.cos(turn), high * math.sin(turn))) for turn in turns]
            return "polygon", [Line(points, pen, True)] if points else []
        if start == end:
            start, turn = 0, math.tau
        elif bits & raw.CLOCKWISE:
            turn = -((start - end) % math.tau)
        else:
            turn = (end - start) % math.tau
        whole = abs(turn) == math.tau
        if wide == high:
            start += angle
            return "circle" if whole else "arc", [Arc(centre, wide, start, start + turn, pen)]
        shape = Ellipse(centre, (wide, high), angle, start, start + turn, pen)
        return "ellipse" if whole else "elliptical arc", [shape]

    def _text(self, record):
        wide, high = self.text_size(record)
        text, angle = record.text, record.rotation
        if not text.strip() or not wide or not high:
            return []
        if wide < 0:
            angle += math.pi
        mirrored = (wide < 0) != (high < 0)
        wide, high = abs(wide), abs(high)
        text = Text(
            record.place,
            text,
            self.tables.font(record.data[0x60]),
            high,
            wide,
            angle,
            letter_spacing=self.tables.LETTER_GAP,
            proportional=False,
            mirrored=mirrored,
            pen=replace(self.pen(record), dashes=(), dots=(), width=0),
            length=self.tables.width(text) * wide,
        )
        flips, _ = self.copy
        if any(flips):
            text = _mirrored(text, flips)
        if self.turns(record.rotation, self.copy):
            text = _other_way_up(text)
        if any(flips):
            # The copy mirrors it again.
            text = curves.moved(text, Place.at((0, 0), tuple(-1 if flip else 1 for flip in flips)), text.height)
        return [text]

    def text_size(self, record):
        if self.document.small_sizes:
            wide, _, high = record.reals(0x50, 3, "f")
            return wide, high
        return record.reals(0x50, 2)

    def _bezier(self, record):
        x, y = record.place
        values = record.reals(0x50, 6)
        points = [(x + across, y + up) for across, up in zip(values[::2], values[1::2], strict=True)]
        return [Bezier([(x, y), *points], self.pen(record))]

    def _point(self, record):
        return [Marker("point", [record.place])]

    def _symbol(self, record):
        sizes = record.reals(0x6C, 2)
        symbol = self.known.get(record.number(0x7C))
        name = symbol.name if symbol else raw.letters(record.data[0x50:0x59], record.codec)
        place = Place.at(record.place, sizes, record.rotation)
        return [Reference(name, place, self.version(record, sizes))]

    def _linear_dimension(self, record):
        """Its lines. The number is a text of its own, after it in the file."""
        x, y = record.place
        across, up, depth, gap, middle = record.reals(0x50, 5)
        flags = record.number(0x78)
        # The line can go straight across or up, whichever way the ends of what it measures are.
        level, upright = flags & 1, flags & 2 and not flags & 1
        length = abs(across) if level else abs(up) if upright else math.hypot(across, up)
        if not length:
            return []
        way = (across / length, 0) if level else (0, up / length) if upright else (across / length, up / length)
        side = (0, 1) if level else (1, 0) if upright else (-way[1], way[0])
        off = self.sizes.off

        def at(along, out):
            return x + way[0] * along + side[0] * out, y + way[1] * along + side[1] * out

        lines = []
        starts = 0, side[0] * across + side[1] * up if level or upright else 0
        for place, start, bit in ((0, starts[0], 4), (length, starts[1], 8)):
            if flags & bit and abs(depth - start) > off:
                step = math.copysign(off, depth - start)
                lines.append([at(place, start + step), at(place, depth + step)])
        angle, mark = math.atan2(way[1], way[0]), flags >> 6 & 15
        ends = at(0, depth), at(length, depth)
        if flags & 0x20:
            size = self.sizes.outside
            lines += [[ends[0], at(-size, depth)], [ends[1], at(length + size, depth)]]
            angle += math.pi
        elif flags & 0x10:
            lines += [[ends[0], at(middle - gap, depth)], [at(middle + gap, depth), ends[1]]]
        else:
            lines.append(list(ends))
        if mark in SLASHES[2:]:
            size = self.sizes.past
            lines += [[ends[0], at(-size, depth)], [ends[1], at(length + size, depth)]]
        lines += [self.mark(mark, ends[0], angle), self.mark(mark, ends[1], angle + math.pi)]
        return [Lines([line for line in lines if line], self.pen(record))]

    def mark(self, kind, point, angle):
        """What's on the end of a dimension, where the angle is the way that its line goes from there."""
        if kind == TICK:
            return self.head(point, angle)
        if kind in SLASHES:
            arm = self.sizes.slash
            angle -= 0 if kind % 2 == 0 else math.pi / 2
            cos, sin = math.cos(angle) * arm, math.sin(angle) * arm
            return [(point[0] - cos - sin, point[1] - sin + cos), (point[0] + cos + sin, point[1] + sin - cos)]
        return []

    def _angular_dimension(self, record):
        found, flags, pen = own.Turn.of(record), record.number(0x7C), self.pen(record)
        ends = found.start, found.start + found.turn
        gap = math.copysign(found.gap, found.turn)
        if flags & own.NO_ARC:
            pieces = []
        elif flags & own.BROKEN_ARC:
            pieces = [(ends[0], found.middle - gap), (found.middle + gap, ends[1])]
        else:
            pieces = [ends]
        inward, size, lines = math.copysign(math.pi / 2, found.turn), self.sizes.arrow, []
        for angle, way in zip(ends, (inward, -inward), strict=True):
            if found.radius:
                way += math.copysign(size / found.radius / 2, way)
            lines.append(self.mark(flags >> 4 & 7, found.at(angle), angle + way))
        sides = (own.ALONG_FIRST, found.first), (own.ALONG_SECOND, found.second)
        for angle, (bit, point) in zip(ends, sides, strict=True):
            if flags & bit and math.dist(point, found.at(angle)) > abs(found.radius) * 1e-6:
                lines.append([point, found.at(angle)])
        arcs = [Arc(found.centre, abs(found.radius), first, last, pen) for first, last in pieces]
        return [*arcs, Lines([line for line in lines if line], pen)]


def _dressed(record, look):
    """Something in a symbol, with what a copy of it gives to all of it."""
    level, colour, width, style, *_ = look
    data = bytearray(record.data)
    if level:
        data[2] = 0  # so it's on the same one as the copy
    if colour:
        data[0x4E:0x50] = (record.kind << 12 | colour).to_bytes(2, "big")
    data[4], data[7] = width or data[4], style or data[7]
    return replace(record, data=bytes(data))


def _mirrored(text, flips):
    """A text where it is in a mirrored copy of a symbol, though its letters aren't mirrored."""
    across, up = flips
    x, y = (-value if flip else value for value, flip in zip(text.position, flips, strict=True))
    angle = -text.angle if up else text.angle
    high = -text.height if text.mirrored else text.height
    start = Place.at((x, y), angle=angle).point((-text.length if across else 0, -high if up else 0))
    return replace(text, position=start, angle=angle)


def _other_way_up(text):
    """The same text turned by half, in the place that it was."""
    high = -text.height if text.mirrored else text.height
    corner = Place.at(text.position, angle=text.angle).point((text.length, high))
    return replace(text, position=corner, angle=text.angle + math.pi)


def _where_it_is(text):
    """The lines at the bottom and the top of a text, which are drawn in place of it."""
    high = -text.height if text.mirrored else text.height
    place = Place.at(text.position, angle=text.angle)
    return [Line([place.point((0, up)), place.point((text.length, up))], text.pen) for up in (0, high)]
