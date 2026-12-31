"""Turns what's in a VersaCAD file into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad import drawing
from oldcad.errors import FormatError
from oldcad.shapes import Arc, Bezier, Colour, Ellipse, Line, Lines, Marker, Pen, Place, Reference, Text
from oldcad.versacadmac import document as raw
from oldcad.versacadmac import tables

USUAL_GROUPS = "", "neu", "new"  # that everything is in, until somebody names another
MOST_SIDES = 1000
TICK, SLASH = 1, 2  # what can be on the end of a dimension
STEP = drawing.UNITS["in"] / 64  # millimetres on paper for each step of width
ARROW = 0.15625, math.radians(8)  # inches, and half the angle at the tip
SLASHED = 0.14  # inches that the ends of a slash are across and up from its middle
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
        self.tolerant = tolerant
        self.numbers = itertools.count(1)
        self.problem = document.problem
        self.groups = {}

    def run(self):
        document = self.document
        self.unit = tables.UNITS.get(document.unit, "") if document.head else ""
        self.new = drawing.Drawing("VersaCAD", [], self.unit, palette=tables.COLOURS, source=document)
        if not document.head:
            self.new.problem = self.problem
            return self.new
        self.settings()
        self.symbols = {symbol.number: next(self.numbers) for symbol in document.symbols}
        for symbol in document.symbols:
            number = self.symbols[symbol.number]
            inside = self.objects(symbol.records)
            self.new.symbols.append(drawing.Object(number, "symbol", name=symbol.name, children=inside, source=symbol))
        self.new.objects = self.objects(document.records)
        if document.library:
            self.lay_out()
        used = {item.layer for item in self.new.everything() if item.layer is not None}
        for number in sorted(used):
            black = Colour(tables.LAST_COLOUR, tables.COLOURS[-1])
            self.new.layers[number] = drawing.Layer(number, black, visible=not document.hides(number))
        self.new.groups = [drawing.Group(name, members) for name, members in self.groups.items()]
        self.new.problem = self.problem
        return self.new

    def damaged(self, error):
        if not self.tolerant:
            raise error
        self.problem = self.problem or str(error)

    def settings(self):
        """How long an inch on paper is, and the pattern of a dashed line."""
        document = self.document
        self.inch = drawing.UNITS["in"] / drawing.UNITS.get(self.unit, 1)
        self.pattern, self.on_paper = 1, False
        if document.library:
            return
        try:
            left, right = (raw.Record(document.head).reals(raw.WINDOW_BASE + place, 1)[0] for place in (0, 8))
            pattern = raw.Record(document.head).reals(raw.DASHES, 1)[0]
        except FormatError as error:
            self.damaged(error)
            return
        if right > left:
            self.inch = (right - left) / tables.SCREEN_INCH
        self.pattern = pattern if pattern > 0 else 1
        self.on_paper = not document.setting(raw.OUTPUT) & raw.DASHES_IN_DRAWING

    def lay_out(self):
        """Show what's in a library, in rows as the program does."""
        columns = max(1, self.document.setting(raw.TOTALS + 2))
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

    def objects(self, records):
        found = []
        for record in records:
            if not record.shown:
                continue
            try:
                item = self.object(record)
            except FormatError as error:
                self.damaged(error)
                continue
            found.append(item)
            if record.group not in USUAL_GROUPS:
                self.groups.setdefault(record.group, []).append(item.id)
        return found

    def object(self, record):
        kind = KINDS.get(record.kind)
        shapes, drawn = [], None
        if record.kind == raw.ROUND:
            kind, shapes = self.round(record)
        elif kind:
            shapes = getattr(self, "_" + kind.replace(" ", "_"))(record)
        else:
            kind = f"kind {record.kind}"
            self.new.note("There's a kind of object that oldcad doesn't know")
        if record.kind == raw.POINT:
            drawn = self.spot(record)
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
        number, step = record.colour, record.data[4]
        colour = Colour(number, tables.COLOURS[min(number, tables.LAST_COLOUR)])
        dashes = tuple(length * self.pattern for length in tables.style(record.data[7]))
        width = step * STEP if step > 1 else 0
        known = record.data[7] <= len(tables.STYLES)
        if self.on_paper and dashes:
            dashes = tuple(length * drawing.UNITS["in"] for length in dashes)
        elif width and dashes:
            # A pen's width and dashes are both on paper or neither is.
            size = drawing.UNITS["in"] / self.inch
            dashes = tuple(length * size for length in dashes)
        return Pen(
            width=width,
            dashes=dashes,
            on_paper=bool(width or self.on_paper and dashes),
            colour=colour,
            name="" if known else f"number {record.data[7]}",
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
        arm = self.inch / 16
        lines = [[(x - arm, y), (x + arm, y)], [(x, y - arm), (x, y + arm)]]
        return Lines(lines, replace(pen, dashes=(), width=0, on_paper=False))

    def spot(self, record):
        """What a point looks like: a dot, an arrowhead or a cross."""
        pen = replace(self.pen(record), dashes=())
        marks, point = record.data[3], record.place
        shapes = []
        if marks & 0xC:
            shapes.append(Lines([self.head(point, record.rotation + math.pi)], pen))
        if marks & 3:
            shapes.append(self.cross(point, pen))
        return shapes or [Line([point, point], pen)]

    def head(self, tip, angle):
        """An arrowhead, whose angle is the way from its tip to its tail."""
        size, half = self.inch * ARROW[0], ARROW[1]
        ends = [
            (tip[0] + size * math.cos(turn), tip[1] + size * math.sin(turn)) for turn in (angle - half, angle + half)
        ]
        return [ends[0], tip, ends[1]]

    def _line(self, record):
        x, y = record.place
        across, up = record.reals(0x50, 2)
        begin = "arrow" if record.data[0] & 0xC0 else ""
        end = "arrow" if record.data[3] & 0xC else ""
        sizes = tuple(self.inch * ARROW[0] if name else 0 for name in (begin, end))
        return [Line([(x, y), (x + across, y + up)], self.pen(record), ends=(begin, end), end_sizes=sizes)]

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
        wide, high = record.reals(0x50, 2)
        text, angle = record.text, record.rotation
        if not text.strip() or not wide or not high:
            return []
        if wide < 0:
            angle += math.pi
        mirrored = (wide < 0) != (high < 0)
        wide, high = abs(wide), abs(high)
        return [
            Text(
                record.place,
                text,
                tables.font(record.data[0x60]),
                high,
                wide,
                angle,
                letter_spacing=tables.LETTER_GAP,
                proportional=False,
                mirrored=mirrored,
                pen=replace(self.pen(record), dashes=()),
                length=tables.width(text) * wide,
            )
        ]

    def _bezier(self, record):
        x, y = record.place
        values = record.reals(0x50, 6)
        points = [(x + across, y + up) for across, up in zip(values[::2], values[1::2], strict=True)]
        return [Bezier([(x, y), *points], self.pen(record))]

    def _point(self, record):
        return [Marker("point", [record.place])]

    def _symbol(self, record):
        number = record.number(0x7C)
        target = self.symbols.get(number)
        name = next((symbol.name for symbol in self.document.symbols if symbol.number == number), record.group)
        place = Place.at(record.place, record.reals(0x6C, 2), record.rotation)
        return [Reference(name, place, target)]

    def _linear_dimension(self, record):
        """Its lines. The number is a text of its own, after it in the file."""
        x, y = record.place
        across, up, depth, gap, middle = record.reals(0x50, 5)
        flags = record.number(0x78)
        if flags & 1:
            up = 0
        elif flags & 2:
            across = 0
        length = math.hypot(across, up)
        if not length:
            return []
        way = across / length, up / length
        side = -way[1], way[0]
        off = math.copysign(self.inch / 16, depth)

        def at(along, out):
            return x + way[0] * along + side[0] * out, y + way[1] * along + side[1] * out

        lines = []
        for place, bit in ((0, 4), (length, 8)):
            if flags & bit and abs(depth) > abs(off):
                lines.append([at(place, off), at(place, depth + off)])
        angle, mark = math.atan2(up, across), flags >> 6 & 15
        ends = at(0, depth), at(length, depth)
        if flags & 0x20:
            size = self.inch / 4
            lines += [[ends[0], at(-size, depth)], [ends[1], at(length + size, depth)]]
            angle += math.pi
        elif flags & 0x10:
            lines += [[ends[0], at(middle - gap, depth)], [at(middle + gap, depth), ends[1]]]
        else:
            lines.append(list(ends))
        lines += [self.mark(mark, ends[0], angle), self.mark(mark, ends[1], angle + math.pi)]
        return [Lines([line for line in lines if line], self.pen(record))]

    def mark(self, kind, point, angle):
        """What's on the end of a dimension, where the angle is the way that its line goes from there."""
        if kind == TICK:
            return self.head(point, angle)
        if kind == SLASH:
            arm = self.inch * SLASHED
            cos, sin = math.cos(angle) * arm, math.sin(angle) * arm
            return [(point[0] - cos - sin, point[1] - sin + cos), (point[0] + cos + sin, point[1] + sin - cos)]
        return []

    def _angular_dimension(self, record):
        x, y = record.place
        across, up, start, radius = record.reals(0x50, 4)
        sweep, gap, middle = record.reals(0x70, 3, "f")
        flags = record.number(0x7C)
        centre = x - radius * math.cos(start), y - radius * math.sin(start)
        turn = -sweep if flags & 0x80 else sweep
        pen, ends = self.pen(record), (start, start + turn)

        def at(angle, radius):
            return centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)

        lines = []
        if flags & 8:
            pieces = []
        elif flags & 4:
            pieces = [(ends[0], middle - math.copysign(gap, turn)), (middle + math.copysign(gap, turn), ends[1])]
        else:
            pieces = [ends]
        inward = math.copysign(math.pi / 2, turn)
        size = self.inch * ARROW[0]
        for angle, way in zip(ends, (inward, -inward), strict=True):
            if radius:
                way += math.copysign(size / radius / 2, way)
            lines.append(self.mark(flags >> 4 & 7, at(angle, radius), angle + way))
        arcs = [Arc(centre, radius, first, last, pen) for first, last in pieces]
        return [*arcs, Lines([line for line in lines if line], pen)]
