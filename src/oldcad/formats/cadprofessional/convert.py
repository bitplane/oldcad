"""Turns the records of a CAD project drawing into a general drawing."""

import math
from dataclasses import replace

from oldcad.formats.cadprofessional import document as raw
from oldcad.formats.cadprofessional import patterns
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Pen, Text
from oldcad.shared import parts
from oldcad.shared.atari import BOLD, ITALIC, LIGHT, OUTLINED, UNDERLINED, decode
from oldcad.shared.black_and_white import INK, PALETTE, PAPER
from oldcad.shared.ends import ARROW, FLAT, ROUND, with_ends
from oldcad.shared.fonts import atari as letters
from oldcad.shared.lettering import edges

PROGRAM = "CAD project"
SHEET = 1  # the number of the one view
DOT = 0.375  # millimetres on paper to a dot of the screen, in the program's normal view
CORNER = 10  # dots across and up in each round corner
DEEPEST = 60  # groups inside groups
LARGEST_SHEET = 841, 1189  # millimetres. Each of the others is half of the one before
ROUNDING = 2  # units that the sides of a circle's box can differ by
WHOLE = 3600  # tenths of a degree
ARROWS = 3  # dots across the widest line that gets its arrows
# Parts of the numbers that say how something looks.
OUTLINE, DARK, SEE_THROUGH = 1, 1 << 12, 1 << 13
FIRST_ARROW, LAST_ARROW, RAYS = 1 << 12, 1 << 13, 1 << 14
UNDERLINE, OUTLINES = 1, 2  # of a text
USELESS = 1 << 15 | 1 << 14 | 1 << 2  # parts of a text's look that don't change how it's drawn
INSIDE = 1 << 1  # for a line or a text that's in something else
STYLES = (1 << 13, BOLD), (1 << 14, LIGHT), (1 << 15, ITALIC)
MOST_UNDERLINED = 5000  # dots across
SMALL = 8  # the largest size with the small letters
# How many dots the row that letters stand on is above the bottom of their box. It goes by the number after them, which
# is 3 for the usual letters and 1 for small ones. The others are as the demo shows them, which may not have their fonts.
GAPS = {0: 21, 1: 0, 3: 2, 8: 5}
NAMES = {
    raw.GROUP: "group",
    raw.SCREEN: "screen file",
    raw.PATH: "path",
    raw.WORD: "text",
    raw.TEXT: "text",
    raw.TURNED: "text",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.ROUNDED: "rounded rectangle",
}


def convert(document):
    return _Converter(document).run()


def sheet_size(header):
    """The width and height of the sheet in millimetres."""
    short, long = LARGEST_SHEET
    for _ in range(header.sheet):
        short, long = long // 2, short
    return (short, long) if header.upright else (long, short)


def corners(records):
    """The points of a path, from the records with its corners."""
    points = [point for one in records for point in (one.box[:2], one.box[2:])]
    # The last one is there twice if there's an odd number of them.
    return points[:-1] if len(points) > 2 and points[-1] == points[-2] else points


def said(record):
    """What a record with letters says, how many there are with the spaces at its end, and the number after them."""
    end = next((place for place, code in enumerate(record.rest) if code < 32), raw.LETTERS)
    text = decode(record.rest[:end])
    after = record.rest[end] if end < raw.LETTERS else None
    # A 0 says that the space before it isn't a part of the text.
    return text, len(text) - (after == 0 and text.endswith(" ")), after


def _follows(first, last, record):
    """Whether a record is the next word on the same line, which starts where the one before ends."""
    if record.type not in (raw.WORD, raw.TEXT, raw.TURNED) or (record.type == raw.TURNED) != (first.type == raw.TURNED):
        return False
    if (record.look | USELESS, record.line | INSIDE) != (first.look | USELESS, first.line | INSIDE):
        return False
    (left, top, right, bottom), (start, high, end, low) = last.box, record.box
    if first.type == raw.TURNED:
        return (left, right, top) == (start, end, low)
    return (top, bottom, right) == (high, low, start)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.scale = document.header.scale
        self.size = self.scale / raw.UNITS
        self.dot = DOT * self.scale
        self.sheet = sheet_size(document.header)

    def run(self):
        header = self.document.header
        self.new = drawing.Drawing(PROGRAM, [], "mm", PAPER.rgb, palette=PALETTE, source=self.document)
        self.new.problem = self.document.problem
        self.new.sheets = [drawing.Sheet(f"A{header.sheet}", self.sheet, "mm")]
        self.new.views[SHEET] = drawing.View(scale=self.scale, ratio=self.scale)
        self.new.objects = self.objects(0, len(self.document.records), 0)
        return self.new

    def objects(self, place, last, deep):
        """What the records from one place to another are."""
        made = []
        while place < last:
            record = self.document.records[place]
            end = place + 1 + record.count
            if end > last:
                self.new.note("object-lost: Some of the parts of something are missing")
                end = last
            inner = self.document.records[place + 1 : end]
            if record.type in (raw.GROUP, raw.SCREEN):
                if deep > DEEPEST:
                    self.new.note(f"group-changed: There are more than {DEEPEST} groups in each other")
                    place += 1
                    continue
                item = drawing.Object(place + 1, NAMES[record.type], view=SHEET, source=(record,))
                item.children = self.objects(place + 1, end, deep + 1)
                made.append(item)
            elif record.type in (raw.WORD, raw.TEXT, raw.TURNED):
                item = drawing.Object(place + 1, "text", view=SHEET)
                end = self.words(place, last, item)
                made.append(item)
            elif record.type in NAMES:
                item = drawing.Object(place + 1, NAMES[record.type], view=SHEET, source=(record, *inner))
                self.shape(record, inner, item)
                made.append(item)
            else:
                self.new.note(f"file-lost: There's a record of the unknown type {record.type}")
            place = end
        return made

    def shape(self, record, inner, item):
        if record.type == raw.PATH:
            self.path(record, [one for one in inner if one.type == raw.CORNERS], item)
        elif record.type == raw.ROUNDED:
            left, top, right, bottom = self.box(record)
            size = CORNER * self.dot
            pen = self.pen(record, True)
            around = parts.rounded((left, bottom, right, top), size, size, pen or Pen(colour=INK))
            item.shapes = parts.closed(around, self.fill(record), pen)
        else:
            self.round(record, item)

    def at(self, x, y):
        return x * self.size, (self.sheet[1] - y / raw.UNITS) * self.scale

    def box(self, record):
        """The left, top, right and bottom of a record."""
        (left, top), (right, bottom) = self.at(*record.box[:2]), self.at(*record.box[2:])
        return min(left, right), max(top, bottom), max(left, right), min(top, bottom)

    def pen(self, record, inside=False):
        """What a line is drawn with, or None if it isn't. A wide one is inside anything that's round."""
        if not record.look & OUTLINE:
            return None
        weight = (record.line >> 7 & 31) * 2 + 1
        # Wide lines never have gaps.
        dots = patterns.dashes(record.line >> 3 & 7) if weight == 1 else ()
        return Pen(weight, dots, inside=inside and weight > 1, colour=INK if record.look & DARK else PAPER)

    def fill(self, record):
        filling, number = record.look >> 1 & 7, record.look >> 4 & 63
        if filling == patterns.PATTERN and number and number not in patterns.DOTS:
            self.new.note(f"fill-changed: The pattern {number} isn't one that the program has")
        return patterns.fill(filling, number, bool(record.look & SEE_THROUGH))

    def ends(self, record, pen):
        """What's on the ends of a line. Wide ones are always round."""
        arrows = record.line & FIRST_ARROW, record.line & LAST_ARROW
        usual = ROUND if pen.weight > 1 else FLAT
        return [ARROW if arrow and pen.weight <= ARROWS else usual for arrow in arrows]

    def has_arrows(self, record, pen):
        return ARROW in self.ends(record, pen)

    def line(self, record, shape, item):
        """Put a line or an arc that's open in its object, with what's on its ends."""
        ends = self.ends(record, shape.pen)
        if ends != [FLAT, FLAT]:
            shape, drawn = with_ends(shape, ends, self.dot)
            if drawn:
                item.drawn, item.worked_out = [*(item.drawn or item.shapes), *drawn], True
        elif item.drawn:
            item.drawn.append(shape)
        item.shapes.append(shape)

    def path(self, record, inner, item):
        points = [self.at(*point) for point in corners(inner)]
        pen = self.pen(record)
        if len(points) < 2:
            return
        if record.is_point:
            item.word = "point"
        elif len(points) == 2:
            item.word = "line"
        elif fill := self.fill(record):
            closed = points[0] == points[-1]
            edge = points[:-1] if closed else points
            item.word = "rectangle" if closed and parts.is_box(edge) else "polygon"
            if closed and not (pen and self.has_arrows(record, pen)) or not pen:
                item.shapes = [Area([edge], fill, pen)]
                return
            item.shapes = [Area([edge], fill)]
        elif points[0] == points[-1] and len(points) > 3:
            item.word = "rectangle" if parts.is_box(points[:-1]) else "polygon"
            if pen and not self.has_arrows(record, pen):
                item.shapes = [Line(points[:-1], pen, True)]
                return
        if pen:
            self.line(record, Line(points, pen), item)

    def round(self, record, item):
        left, top, right, bottom = self.box(record)
        centre, radii = ((left + right) / 2, (top + bottom) / 2), ((right - left) / 2, (top - bottom) / 2)
        whole = record.type == raw.CIRCLE
        pen, fill = self.pen(record, whole), self.fill(record)
        start, end = (0, WHOLE) if whole else record.angles
        if start == end:
            return
        turn = (end - start) % WHOLE or WHOLE
        start = math.radians(start % WHOLE / 10)
        angles = start, start + math.radians(turn / 10)
        line = pen or Pen(colour=INK)
        if abs(radii[0] - radii[1]) <= ROUNDING * self.size:
            around = Arc(centre, sum(radii) / 2, *angles, line)
        else:
            around = Ellipse(centre, radii, 0, *angles, line)
        arrows = pen and self.has_arrows(record, pen)
        if whole and not arrows:
            item.shapes = parts.closed(around, fill, pen)
            return
        part = around if whole else parts.wedge(Ellipse(centre, radii, 0, *angles, line))
        if record.line & RAYS and not whole:
            if arrows:
                self.new.note("line-lost: The arrows on part of a circle with lines to its middle were left out")
            item.word = "sector"
            item.shapes = parts.closed(part, fill, pen)
            return
        # Without those lines it still fills the same part.
        item.shapes = [Area([part], fill)] if fill else []
        if pen and isinstance(around, Arc):
            self.line(record, around, item)
            if pen.weight > 1 and not whole:
                thinner = replace(around, radius=max(around.radius - pen.weight * self.dot / 2, 0))
                item.drawn = [
                    *item.shapes[:-1],
                    *(with_ends(thinner, self.ends(record, pen), self.dot)[1] or [thinner]),
                ]
        elif pen:
            item.shapes.append(around)

    def words(self, place, last, item):
        """Put the words of a line in one text, as every word has its own record. It gives the place after them."""
        records = self.document.records
        first, pieces, start = records[place], [], place
        while place < last and (not pieces or _follows(first, pieces[-1], records[place])):
            record = records[place]
            end = min(place + 1 + record.count, last)
            pieces += [one for one in (record, *records[place + 1 : end]) if one.type in (raw.TEXT, raw.TURNED)]
            place = end
            if not pieces:
                break
        item.source = tuple(records[start:place])
        self.text(first, pieces, item)
        return place

    def text(self, record, pieces, item):
        """Letters in the dots of the screen, as the program has no others. Each text is spread out to fill its box."""
        whole = "".join(said(piece)[0] for piece in pieces)
        if not whole.strip():
            return
        turned = record.type == raw.TURNED
        font = letters.SMALL if record.line >> 6 & 63 <= SMALL else letters.TALL
        style = sum(number for bit, number in STYLES if record.line & bit)
        style |= UNDERLINED * bool(record.look & UNDERLINE) | OUTLINED * bool(record.look & OUTLINES)
        pen = Pen(colour=INK if record.look & DARK else PAPER)
        found, covered, starts = set(), set(), []
        boxes = [self.box(piece) for piece in pieces]
        left, _, right, bottom = boxes[0]
        gap = GAPS.get(said(pieces[-1])[2], 0 if font is letters.SMALL else 2) * self.dot
        # Where the left end of the line that the letters stand on is.
        place = (right - gap, bottom) if turned else (left, bottom + gap)
        for piece, box in zip(pieces, boxes, strict=True):
            text, count, _ = said(piece)
            length, along = (box[1] - box[3], box[3] - bottom) if turned else (box[2] - box[0], box[0] - left)
            steps = _steps(text, count, round(length / self.dot), font, style)
            steps = [round(along / self.dot) + step for step in steps]
            starts += steps
            for letter, start in zip(text[:count], steps, strict=False):
                found |= {(x + start, y) for x, y in letters.dots(letter, font, 1, style & ~(UNDERLINED | LIGHT))}
                covered |= {(x + start, y) for x, y in letters.cell(letter, font, 1, style)}
        if style & UNDERLINED:
            found |= {(x, -font.under) for x in range(starts[0], min(starts[-1] + font.width, MOST_UNDERLINED))}
        if style & LIGHT:
            found = {(x, y) for x, y in found if (x + y) % 2}
        shown = whole.rstrip()
        long = starts[len(shown) - 1] - starts[0] + letters.length(shown[-1], font, 1)
        shape = Text(place, shown, font.name, font.height * self.dot, font.width * self.dot, math.pi / 2 * turned)
        shape.slant, shape.bold = letters.LEAN if style & ITALIC else 0, bool(style & BOLD)
        shape.length, shape.underlined, shape.pen = long * self.dot, bool(style & UNDERLINED), pen
        item.shapes, item.worked_out, item.drawn = [shape], True, []

        def at(point):
            # The middle of a dot is where its place is.
            x, y = ((value - 0.5) * self.dot for value in point)
            return (place[0] - y, place[1] + x) if turned else (place[0] + x, place[1] + y)

        for dots, colour in ((set() if record.look & SEE_THROUGH else covered, PAPER), (found, pen.colour)):
            around = [[at(point) for point in edge] for edge in edges(dots)]
            item.drawn += [Area(around, Fill(colour))] if around else []


def _steps(text, count, long, font, style):
    """Where each letter starts, in dots, in a box that's this long."""
    more = (font.tall // 2 if style & ITALIC else 0) + font.width + 2 * bool(style & OUTLINED)
    step = (long - more) / (count - 1) if count > 1 else 0
    return [round(number * step) for number in range(len(text))]
