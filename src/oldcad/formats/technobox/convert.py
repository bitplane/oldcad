"""Turns what's in a Technobox CAD4 file into a general drawing."""

import itertools
import math
import struct

from oldcad.formats.technobox import document as raw
from oldcad.formats.technobox import tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Dimension, Ellipse, Line, Lines, Marker, Pen, Text, named
from oldcad.shared import looking

PROGRAM = "Technobox CAD4"
KINDS = {
    raw.MARK: "mark",
    raw.LINE: "line",
    raw.ARC: "arc",
    raw.ELLIPSE: "ellipse",
    raw.HATCH: "hatching",
    raw.TEXT: "text",
    raw.DIMENSION: "dimension",
    raw.SYMBOL: "symbol",
}
CURVE = "curve"  # the kind of a group of lines that the program made for one
REFERENCE = "reference"  # the kind of mark that has the two points that a symbol was put on
ALIGNS = {raw.LEFT: "left", raw.CENTRE: "centre", raw.RIGHT: "right"}
CLOSE = 1e-6  # millimetres, for points that are the same
MOST_CIRCLES = 1000000  # to look at for all the measurements of a radius


def convert(document):
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.fonts = {font.number + 1: font.name.decode("cp1252", "replace") for font in document.fonts}
        self.pens = {}
        self.circles = []
        self.looked = 0

    def run(self):
        document = self.document
        paper, *pens = map(tables.rgb, document.colours)
        self.new = drawing.Drawing(PROGRAM, [], "mm", paper, palette=tuple(pens), source=document)
        self.new.problem = document.problem
        size = tuple(length * document.scale for length in document.sheet)
        self.new.sheets = [drawing.Sheet("", size, "mm")]
        self.find_circles(document.records)
        self.new.objects = [self.object(record) for record in document.records]
        self.layers()
        if any(document.corner):
            # The sheet has been moved to where the drawing is.
            origin = tuple(-place for place in document.corner)
            self.new.views[1] = drawing.View(scale=1 / document.scale, ratio=1 / document.scale, origin=origin)
            for item in self.new.objects:
                item.view = 1
        box = struct.unpack_from("<4d", document.head, raw.VIEW)
        looking.add(self.new, "", box, last=True, view=1 if self.new.views else None)
        return self.new

    def layers(self):
        plain, scale = Colour(3, self.new.palette[3]), 1 / self.document.scale
        for row in self.document.layers:
            if row.number != raw.GONE:
                seen = bool(row.flags & raw.VISIBLE)
                name = row.name.decode("cp1252", "replace")
                self.new.layers[row.number] = drawing.Layer(row.number, plain, name, seen, seen, scale)
        for item in self.new.everything():
            if item.layer not in self.new.layers:
                self.new.layers[item.layer] = drawing.Layer(item.layer, plain, scale=scale)

    def find_circles(self, records):
        for record in records:
            if record.kind == raw.ARC:
                self.circles.append(record.numbers()[:3])
            if record.kind != raw.DIMENSION:
                self.find_circles(record.members)

    def object(self, record):
        kind = KINDS.get(record.kind, "")
        item = drawing.Object(next(self.numbers), kind, record.layer, source=record)
        if record.kind == raw.DIMENSION:
            item.shapes = [
                part for member in record.members if _drawn(member) for part in self.shapes(member, record.layer)
            ]
            if measured := self.dimension(record):
                item.shapes, item.drawn = [measured], item.shapes
            return item
        if record.kind not in raw.GROUPS:
            item.shapes = self.shapes(record, record.layer)
            if not _drawn(record):
                item.drawn = []
            return item
        if record.kind == raw.SYMBOL:
            item.name = record.name.decode("cp1252", "replace")
        looks = {(member.kind, member.look, member.layer) for member in record.members}
        if (
            len(looks) == 1
            and _drawn(record.members[0])
            and record.members[0].kind == raw.LINE
            and record.layer == record.members[0].layer
        ):
            lines, pen = [_ends(member) for member in record.members], self.pen(record.members[0])
            if record.kind == raw.HATCH:
                item.shapes = [Lines(lines, pen)]
                return item
            if record.name == tables.CURVE and (points := _chain(lines)):
                item.word, item.name = CURVE, ""
                item.shapes = [Line(points, pen)]
                return item
        item.children = [self.object(member) for member in record.members]
        return item

    def pen(self, record):
        """A pen with its own width and colour, and the dashes of a line type. All of that is in the file."""
        if record.look not in self.pens:
            number = record.pen - 1
            pattern = self.document.patterns[record.line_type - 1] if record.line_type else ()
            pen = Pen(on_paper=True, colour=Colour(3, self.new.palette[3]))
            if 0 <= number < raw.PENS:
                pen.width = self.document.widths[number] / 100
                pen.colour = Colour(number, self.new.palette[number])
            if len(pattern) > 1:
                pen.dashes = tuple(length / 100 for length in pattern)
            self.pens[record.look] = pen
        return self.pens[record.look]

    def shapes(self, record, layer):
        """What an element looks like, on its own layer if it isn't on the one that's given."""
        found = self.shape(record)
        found = found if isinstance(found, list) else [found] if found else []
        for shape in found if record.layer != layer else []:
            shape.layer = record.layer
        return found

    def shape(self, record):
        pen = self.pen(record)
        if record.kind == raw.LINE:
            return Line(_ends(record), pen)
        if record.kind == raw.ARC:
            x, y, radius, start, end = record.numbers()
            return Arc((x, y), abs(radius), *_sweep(start, end), pen)
        if record.kind == raw.ELLIPSE:
            x, y, across, up, angle, start, end = record.numbers()
            return Ellipse((x, y), (abs(across), abs(up)), math.radians(angle), *_sweep(start, end), pen)
        if record.kind == raw.TEXT:
            return self.text(record, pen)
        if record.kind == raw.MARK:
            return self.mark(record, pen)
        self.new.note("object-lost: There's something that oldcad doesn't know")
        return None

    def mark(self, record, pen):
        x, y, angle, across, up = record.numbers()
        if record.mark == raw.PLACED:
            return [Marker(REFERENCE, [(x, y), (across, up)])]
        cos, sin = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        lines = [
            [(x + a * across * cos - b * up * sin, y + a * across * sin + b * up * cos) for a, b in line]
            for line in tables.MARKS.get(record.mark, ())
        ]
        radii = [abs(across) * size for size in tables.CIRCLES.get(record.mark, ())]
        found = [Lines(lines, pen)] if lines else []
        if record.mark == raw.ARROW:
            found = [Line(lines[0][:-1], pen, closed=True)]
        found += [Arc((x, y), radius, 0, math.tau, pen) for radius in radii]
        if not found:
            self.new.note("marker-lost: There's a mark that oldcad doesn't know")
        return found

    def text(self, record, pen):
        x, y, angle, space, length, height = record.numbers()
        lean, flags, font = raw.LEAN.unpack_from(record.body, raw.LEAN_AT)
        text = "\n".join(record.text.decode("cp1252", "replace").splitlines())
        if not text.strip() or not height > 0:
            return None
        return Text(
            (x, y),
            text,
            self.fonts.get(font, ""),
            height * tables.CAPITAL,
            height * tables.LETTER,
            math.radians(angle),
            math.radians(tables.UPRIGHT - lean) if 0 < lean < 180 else 0,
            ALIGNS.get(flags >> 4 & 7, "left"),
            line_spacing=(height + space) / (height * tables.CAPITAL),
            underlined=bool(flags & raw.UNDERLINED),
            bold=bool(flags & raw.BOLD),
            pen=Pen(colour=pen.colour),
            length=abs(length),
        )

    def dimension(self, record):
        """What a dimension measures, going by where its arrows and lines are. The file only has those."""
        tips = [
            member.numbers()[:3] for member in record.members if member.kind == raw.MARK and member.mark == raw.ARROW
        ]
        lines = [_ends(member) for member in record.members if member.kind == raw.LINE]
        arcs = [member.numbers() for member in record.members if member.kind == raw.ARC]
        texts = [
            member.text.decode("cp1252", "replace").strip() for member in record.members if member.kind == raw.TEXT
        ]
        points = [tip[:2] for tip in tips]
        kind, roles, radius = "", (), 0
        if record.look in tables.LENGTHS and len(tips) == 2:
            kind, roles = "linear", ("first", "second", "line", "line end")
            # The lines that go up from what's measured come before the one with the arrows.
            up = len(lines) == 3 and all(_is_on(tip, *line) for tip, line in zip(points, lines[:2], strict=True))
            points = [*([line[0] for line in lines[:2]] if up else points), *points]
        elif record.look in tables.ANGLES and len(tips) == 2 and arcs:
            kind, roles = "angle", ("corner", "start", "end")
            points = [arcs[0][:2], points[1], points[0]]
        elif record.look in tables.RADII and len(tips) == 1:
            if circle := self.circle(tips[0]):
                kind, roles, radius = "radius", ("centre", "edge"), circle[2]
                points = [circle[:2], *points]
        elif record.look in tables.DIAMETERS and len(tips) == 2:
            kind, roles, radius = "diameter", ("far", "edge"), math.dist(*points) / 2
        elif record.look == tables.LEADER and tips and lines:
            kind, points = "leader", [points[0], *lines[0][1:]]
        if not kind or not record.members:
            return None
        text = texts[0] if texts else ""
        return Dimension(kind, named(roles, points), radius, text, self.pen(record.members[0]))

    def circle(self, tip):
        """The circle that an arrow is on and points at the middle of, as only the drawing has that."""
        x, y, angle = tip
        angle = math.radians(angle)
        self.looked += len(self.circles)
        if self.looked > MOST_CIRCLES:
            return None
        for circle in self.circles:
            across, up, radius = circle[0] - x, circle[1] - y, abs(circle[2])
            beside = abs(up * math.cos(angle) - across * math.sin(angle))
            if abs(math.hypot(across, up) - radius) < 1e-4 * radius and beside < 1e-3 * radius:
                return *circle[:2], radius
        return None


def _drawn(record):
    """Whether it has a pen and a line type. The program doesn't show anything that lacks one."""
    return bool(record.pen and record.line_type) or record.kind == raw.MARK and record.mark == raw.PLACED


def _chain(lines):
    """The points of one line that goes through all of these, or None. The program has some of them backwards."""
    for ends in lines, [line[::-1] for line in lines]:
        if all(math.dist(a[1], b[0]) < CLOSE for a, b in itertools.pairwise(ends)):
            return [ends[0][0], *(line[1] for line in ends)]
    return None


def _is_on(point, first, second):
    """Whether a line goes through a point, or would if it were longer."""
    across, up = second[0] - first[0], second[1] - first[1]
    off = across * (point[1] - first[1]) - up * (point[0] - first[0])
    return abs(off) <= 1e-4 * (across**2 + up**2)


def _ends(record):
    x, y, across, up = record.numbers()
    # An end that's nearly on a round number was worked out from the two that the program had.
    return [(x, y), (round(x + across, 9), round(y + up, 9))]


def _sweep(start, end):
    """The start and end of an arc in radians. It always goes anticlockwise."""
    start, end = math.radians(start), math.radians(end)
    turn = (end - start) % math.tau
    return start, start + (turn if turn > CLOSE else math.tau)
