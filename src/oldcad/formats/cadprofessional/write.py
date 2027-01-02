"""Turns a general drawing into a CAD project file."""

import math
import re
import statistics
import struct
from dataclasses import replace

from oldcad.formats.cadprofessional import document as raw
from oldcad.formats.cadprofessional import patterns
from oldcad.formats.cadprofessional.convert import (
    ARROWS,
    CORNER,
    DARK,
    DEEPEST,
    DOT,
    FIRST_ARROW,
    INSIDE,
    LAST_ARROW,
    OUTLINE,
    OUTLINES,
    RAYS,
    SEE_THROUGH,
    STYLES,
    UNDERLINE,
    convert,
    sheet_size,
)
from oldcad.formats.cadprofessional.document import Document, Header, Record, checksum
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Outline, Text
from oldcad.shared import curves, geometry, parts, ruling
from oldcad.shared.atari import BOLD, ITALIC, LIGHT, OUTLINED, encode
from oldcad.shared.black_and_white import INK, PALETTE, PAPER, in_black_and_white, is_plain
from oldcad.shared.copies import copies_as_groups
from oldcad.shared.ends import arrow_size
from oldcad.shared.extent import around
from oldcad.shared.fonts import atari as letters
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_POINTS = 250  # in a new line or area. The program breaks down somewhere between 300 and 600
MOST_RECORDS = 1500  # that the demo opens
MOST_LETTERS = 200  # in one text, which is words in the file anyway
WIDEST = 15  # dots
MARGIN = 0.95  # how much of the sheet a new drawing takes up, at most
USUAL_SHEET = 4  # DIN A
STEPS = 1, 2, 5  # and ten times those and so on, for the scale
TEXT_STEPS = 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5
NEAR = 1.25  # how many times bigger or smaller a text can be without a note
WIDER, NARROWER = 1.5, 0.875  # how far apart the letters of a text can be, in their usual steps
TEXT_LOOK, WORD_LOOK, PIECE_LOOK = 0xB004, 0x3004, 0xF004
NOTHING = raw.END.rjust(raw.LETTERS, b"\0")  # for the last part of a record
TURN = 1 << 4  # for the look of a text that goes up
TEXT_LINE, LINE = 0x14, 0x44  # bits that are always set
FONTS = {10: letters.TALL, 6: letters.SMALL}  # by the size that's in the file
BOXES = {10: (16, 2, 3), 6: (6, 0, 1)}  # dots across a line, how many are under the letters, and what's after them
_STYLES = {dots: number for number, dots in reversed(patterns.DASHES.items())}
_FILLS = {dots: number for number, dots in patterns.DOTS.items() if number != patterns.SOLID}
_WORDS = re.compile("^ *[^ ]+ *|[^ ]+ *")


def _keeps(thing):
    if isinstance(thing, Outline):
        return bool(parts.arc_of(thing) or parts.box_of(thing))
    return isinstance(thing, Arc) or isinstance(thing, Ellipse) and not parts.untilted(thing).angle


LIMITS = Limits(
    program="CAD project",
    unit="mm",
    shapes=(Line, Arc, Ellipse, Area, Text),
    styles=((), *(dots for dots in patterns.DASHES.values() if dots)),
    in_dots=True,
    weights=tuple(range(1, WIDEST + 1, 2)),
    fills=(
        Fill(INK),
        Fill(PAPER),
        *(patterns.pattern(number, through) for number in _FILLS.values() for through in (0, 1)),
    ),
    palette=PALETTE,
    paper=PAPER.rgb,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=lambda text: letters.length(text, letters.TALL, 1) / letters.TALL.width,
    points=MOST_POINTS,
    turned_arcs=False,
    turned_text=(0, 90),
    slants=(0, letters.LEAN),
    underlines=True,
    bold=True,
    wide_lines=True,
    ends=True,
    groups=True,
    keeps=_keeps,
    keeps_fill=lambda fill: not ruling.is_ruled(fill) and (is_plain(fill) or fill.dots in _FILLS),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and (before.unit, before.front, before.views) != (original.unit, original.front, original.views):
        before = None
    were = {item.id: item for item in before.everything()} if before else {}
    same = {item.id for item in original.everything() if item.id in were and were[item.id] == item}
    plain, coloured = in_black_and_white(copies_as_groups(at_real_size(original)), same)
    sheet = _Sheet(original, source.header if before else None)
    new = simplify(plain, replace(LIMITS, unit="mm"), same=same)
    if coloured:
        new.note("colour-changed: Its colours are black and white, as the Atari's screen was")
    if sheet.moved:
        new.note("place-changed: It was moved to the middle of the sheet")
    if before and any(record.type not in raw.TYPES for record in source.records):
        new.note("object-lost: Some records that nobody knows were left out")
    records = _Records(new, sheet, {number: item.source for number, item in were.items()}, same).run()
    if len(records) > MOST_RECORDS:
        new.note(f"file-info: It has {len(records)} records, and the demo of CAD project only takes {MOST_RECORDS}")
    header = replace(sheet.header, checksum=checksum(records))
    return Document(header, records).to_bytes(), new.notes


class _TooFar(Exception):
    pass


class _Sheet:
    """The sheet with its scale, and where a drawing in millimetres goes on it."""

    def __init__(self, original, header):
        self.header, self.offset, self.moved = header, (0, 0), False
        if header:
            return
        scales = {layer.scale for layer in original.layers.values() if layer.scale}
        known = scales.pop() if len(scales) == 1 else None
        if original.front and self.same_sheet(original, known):
            return
        left, bottom, right, top = around(at_real_size(original))
        self.header = _best_sheet(original, right - left, top - bottom, known)
        size = [length * self.header.scale for length in sheet_size(self.header)]
        # A line on the very edge of the sheet can't be seen.
        edge = self.dot
        if left < edge or bottom < edge or right > size[0] - edge or top > size[1] - edge or original.front:
            self.offset = tuple(
                (length - low - high) / 2 for length, low, high in zip(size, (left, bottom), (right, top), strict=True)
            )
            self.moved = True

    def same_sheet(self, original, known):
        """Use the drawing's own sheet, or the smallest one that it goes on, and say whether there is one."""
        wide, high = original.millimetres
        header = next((one for one in _sheets(wide <= high) if _holds(one, wide, high, 1.002)), None)
        if not header:
            return False
        scale = 1
        if at_real_size(original) is not original:
            ((_, view),) = original.views.items()
            unit = drawing.UNITS.get(view.unit or original.unit, 1)
            inch, scale = drawing.UNITS[original.front.unit] * view.scale, view.scale
            self.offset = tuple(
                start * unit + place * inch for start, place in zip(view.origin, view.corner, strict=True)
            )
        elif not original.views:
            scale = known or 1
        if not abs(math.log2(scale)) < raw.MOST_POWERS:
            return False
        self.header = replace(header, scale=scale)
        return True

    @property
    def dot(self):
        """How long a dot of the screen is in the drawing."""
        return DOT * self.header.scale

    def at(self, point):
        high = sheet_size(self.header)[1]
        x, y = ((value + away) / self.header.scale for value, away in zip(point[:2], self.offset, strict=True))
        return self.units(x), self.units(high - y)

    @staticmethod
    def units(length):
        if not abs(length * raw.UNITS) < raw.FURTHEST:
            raise _TooFar
        return round(length * raw.UNITS)


def _sheets(upright):
    """All the sheets, with the smallest first."""
    return [Header(number, upright) for number in range(raw.SMALLEST_SHEET, -1, -1)]


def _holds(header, wide, high, share=MARGIN):
    """Whether something fits on a sheet at its scale."""
    return all(
        length <= most * header.scale * share for length, most in zip((wide, high), sheet_size(header), strict=True)
    )


def _best_sheet(original, wide, high, scale):
    """A sheet and a scale for something of this size. If there's text, it's best if that's as big as the program's."""
    sheets = _sheets(high > wide)
    usual = sheets[raw.SMALLEST_SHEET - USUAL_SHEET :]
    limit = 2**raw.MOST_POWERS
    if scale and 1 / limit < scale < limit:
        found = next((one for one in (replace(one, scale=scale) for one in usual) if _holds(one, wide, high)), None)
        if found:
            return found
    texts = []
    unit = drawing.UNITS.get(original.unit, 1)
    for found in original.walk():
        if isinstance(found.shape, Text) and not found.shape.on_paper and found.shape.height > 0:
            texts.append(found.shape.height * unit * (min(found.place.scale) if found.place else 1))
    if texts and not original.front:
        middle = statistics.median_low(texts)
        for size, font in FONTS.items():
            least = middle / (font.height * DOT) / NEAR
            if not 1 / limit < least < limit:
                continue
            scale = next(one for one in _scales(TEXT_STEPS, least) if one >= least)
            found = next((one for one in (replace(one, scale=scale) for one in usual) if _holds(one, wide, high)), None)
            if found and (size == min(FONTS) or found.sheet > USUAL_SHEET - 2):
                return found
    least = max(length / most for length, most in zip((wide, high), sheet_size(usual[0]), strict=True)) / MARGIN
    least = min(max(least, 1e-6), limit / 10) if least else 1
    # Anything that fits at its real size and isn't tiny stays like that.
    return replace(
        usual[0], scale=1 if 0.05 < least <= 1 else next(one for one in _scales(STEPS, least) if one >= least)
    )


def _scales(steps, least):
    power = math.floor(math.log10(least)) - 1
    return (step * 10.0 ** (power + more) for more in range(4) for step in steps)


class _Records:
    """Makes the records of a file."""

    def __init__(self, new, sheet, sources, same):
        self.new, self.sheet, self.sources, self.same = new, sheet, sources, same
        self.found = []
        self.inside = 0  # a bit for everything that's in a group

    def run(self):
        for item in self.new.objects:
            self.object(item, 0)
        return self.found

    def object(self, item, deep):
        self.was = self.sources.get(item.id)
        if item.id in self.same and not item.children:
            self.found += self.was
            return
        if not item.children:
            for shape in item.shapes:
                self.draw(shape)
            return
        if deep > DEEPEST:
            self.new.note(f"group-changed: There are more than {DEEPEST} groups in each other, and the rest came apart")
            for child in item.children:
                self.object(child, deep)
            return
        place, outer, kind = len(self.found), self.inside, self.was[0].type if self.was else raw.GROUP
        self.found.append(None)
        self.inside = INSIDE
        for child in item.children:
            self.object(child, deep + 1)
        self.inside = outer
        inner = self.found[place + 1 :]
        if item.id in self.same:
            self.found[place] = replace(self.sources[item.id][0], rest=_counted(inner, self.sources[item.id][0].rest))
        elif inner:
            box = [pick(one.box[side] for one in inner) for side, pick in enumerate((min, min, max, max))]
            kind = kind if kind == raw.SCREEN else raw.GROUP
            self.found[place] = Record(kind, tuple(box), 0, 4 | outer, _counted(inner))
        else:
            self.found.pop()

    def draw(self, shape):
        before = len(self.found)
        try:
            if isinstance(shape, Area):
                self.area(shape)
            elif isinstance(shape, Text):
                self.text(shape)
            elif shape.pen.width:
                self.wide(shape)
            else:
                self.line(shape)
        except _TooFar:
            del self.found[before:]
            self.new.note("object-lost: Something was too far away for the sheet, and was left out")

    @property
    def fine(self):
        """How far short lines can be from a curve."""
        return self.sheet.dot / 4

    # Lines and areas have the same records.

    def add(self, kind, box, look, line, numbers=()):
        rest = struct.pack(f">{len(numbers)}I", *numbers).ljust(raw.LETTERS - len(raw.END), b"\0") + raw.END
        self.found.append(Record(kind, tuple(box), look, line | self.inside, rest))

    def path(self, points, look, line):
        points = [self.sheet.at(point) for point in points]
        xs, ys = zip(*points, strict=True)
        points += points[-1:] * (len(points) % 2)
        box = min(xs), min(ys), max(xs), max(ys)
        self.add(raw.PATH, box, look, line, (len(points) // 2,))
        # These have the arrows the other way round.
        arrows = line & FIRST_ARROW and LAST_ARROW, line & LAST_ARROW and FIRST_ARROW
        line = line & ~(FIRST_ARROW | LAST_ARROW) | arrows[0] | arrows[1] | INSIDE
        for start, end in zip(points[::2], points[1::2], strict=True):
            self.add(raw.CORNERS, (*start, *end), look, line)

    def look(self, pen, fill=None):
        """The numbers for a pen and a filling."""
        look = patterns.SOLID << 4 | DARK
        line = LINE | patterns.SOLID << 3
        if pen:
            look |= OUTLINE
            look &= -1 if _ink(pen.colour) else ~DARK
            style = _STYLES.get(pen.dots, patterns.SOLID) if pen.weight == 1 else patterns.SOLID
            line = LINE | style << 3 | int(pen.weight) // 2 << 7
        if fill:
            filling, number = self.filling(fill)
            look = look & ~(63 << 4) | filling << 1 | number << 4
            look |= SEE_THROUGH * (filling == patterns.PATTERN and not fill.back)
        return look, line

    def filling(self, fill):
        """What kind it is, and the number of its pattern."""
        ink = _ink(fill.colour)
        if fill.dots in _FILLS and ink:
            return patterns.PATTERN, _FILLS[fill.dots]
        if fill.dots and fill.back and _ink(fill.back):
            # White dots on black are the black dots that cover about as much.
            share = 1 - fill.cover
            number = min(_FILLS.values(), key=lambda one: abs(patterns.pattern(one).cover - share))
            self.new.note("fill-changed: A white pattern on black became a black one on white")
            return patterns.PATTERN, number
        return patterns.BLACK if ink else patterns.WHITE, patterns.SOLID

    def wide(self, shape):
        """A line with a real width. It has that many dots, or it's an area if the program's lines aren't that wide."""
        pen = shape.pen
        dots = pen.width / self.sheet.dot
        thin = replace(pen, width=0)
        if dots <= WIDEST + 1:
            self.line(replace(shape, pen=replace(thin, weight=min(LIMITS.weights, key=lambda one: abs(one - dots)))))
            return
        if any(pen.dots):
            self.new.note("dash-lost: A wide line lost its dashes")
        for points in curves.strokes(replace(shape, pen=replace(thin, dots=())), self.fine):
            most = MOST_POINTS // 2 - 2
            for start in range(0, max(1, len(points) - 1), most):
                edge = geometry.widen(points[start : start + most + 1], pen.width)
                if edge:
                    self.area(Area([edge[:-1] if edge[0] == edge[-1] else edge], Fill(pen.colour)))

    def line(self, shape):
        look, line = self.look(shape.pen)
        if isinstance(shape, Line):
            closed = shape.closed and shape.places[0] != shape.places[-1]
            self.path([*shape.places, *shape.places[:1]] if closed else shape.places, look, line | self.ends(shape))
        elif isinstance(shape, Outline):
            if self.outline(shape, look, line):
                return
            for part in shape.parts:
                self.line(replace(part, pen=shape.pen))
        elif not self.round(parts.untilted(shape), look, line):
            self.curve(shape)

    def curve(self, shape):
        self.new.note("curve-changed: A curve became short lines", self.fine)
        ends = (shape.ends, shape.end_sizes) if isinstance(shape, Arc) else (("", ""), (0, 0))
        for points in curves.strokes(shape, self.fine):
            last = len(points) - 1
            for start in range(0, last, MOST_POINTS - 1):
                end = min(start + MOST_POINTS - 1, last)
                here = ends[0][0] if not start else "", ends[0][1] if end == last else ""
                self.line(Line(points[start : end + 1], shape.pen, ends=here, end_sizes=ends[1]))

    def ends(self, shape):
        """The bits for the arrows on a line, whose size comes from how wide it is. Anything else is drawn here."""
        usual = arrow_size(shape.pen.weight, self.sheet.dot)[0]
        bits, left = 0, []
        for end, size, bit in zip(shape.ends, shape.end_sizes, (FIRST_ARROW, LAST_ARROW), strict=True):
            fits = end == "arrow" and shape.pen.weight <= ARROWS
            bits |= bit * fits
            left.append("" if fits else end)
            if fits and size and not 0.5 < size / usual < 2:
                self.new.note("line-changed: An arrow is the size that the program draws it")
        for part in parts.line_ends(replace(shape, ends=tuple(left)), self.sheet.header.scale) if any(left) else ():
            self.area(replace(part, pen=None, fill=Fill(part.fill.colour)))
        return bits

    def round(self, shape, look, line, rays=False):
        """Write part of a circle or an ellipse, or all of it, and say whether the program has it."""
        radii = [abs(size) for size in (shape.radii if isinstance(shape, Ellipse) else (shape.radius,) * 2)]
        turn = shape.end - shape.start
        whole = abs(turn) >= math.tau * (1 - 1e-6)
        # The angles are in tenths of a degree, which isn't enough for a small part of a big circle.
        rough = max(radii) * math.radians(0.05) > self.sheet.dot / 2 or abs(turn) < math.radians(0.5)
        if not whole and rough or getattr(shape, "angle", 0) or max(radii) / self.sheet.header.scale > 10000:
            return False
        x, y = self.sheet.at(shape.centre)
        across, up = (self.sheet.units(radius / self.sheet.header.scale) for radius in radii)
        box = x - across, y - up, x + across, y + up
        ends = self.ends(shape) if isinstance(shape, Arc) and not rays else 0
        if whole:
            self.add(raw.CIRCLE, box, look, line | ends, (0, 3600))
            return True
        angles = [round(math.degrees(angle) * 10) % 3600 for angle in sorted((shape.start, shape.end))]
        if turn < 0:
            ends = (ends & FIRST_ARROW and LAST_ARROW) | (ends & LAST_ARROW and FIRST_ARROW)
        angles[1] = angles[1] or 3600
        self.add(raw.ARC, box, look, line | ends | RAYS * rays, angles)
        return True

    def corner(self, box):
        """Whether the round corners of a box are about as big as the program's."""
        size = self.sheet.dot
        wanted = (min(CORNER * size, length / 2) for length in (box[2] - box[0], box[3] - box[1]))
        return all(abs(radius - want) <= 2 * size for radius, want in zip(box[4:], wanted, strict=True))

    def outline(self, shape, look, line):
        """Write a box with round corners or part of a circle with lines to its middle, if it's one that there is."""
        box, arc = parts.box_of(shape), parts.arc_of(shape)
        if box and self.corner(box):
            self.rounded(box, look, line)
            return True
        return bool(arc) and self.round(parts.untilted(arc), look, line, True)

    def rounded(self, box, look, line):
        self.add(raw.ROUNDED, (*self.sheet.at((box[0], box[3])), *self.sheet.at((box[2], box[1]))), look, line)

    def area(self, shape):
        (edge, *more), pen = shape.boundaries, shape.pen
        if more:
            edge = geometry.join_holes(curves.boundaries(shape, self.fine))
        look, line = self.look(pen, shape.fill)
        if isinstance(edge, Outline):
            if self.outline(edge, look, line):
                return
        elif isinstance(edge, (Arc, Ellipse)):
            whole = abs(edge.end - edge.start) >= math.tau * (1 - 1e-6)
            if whole and self.round(parts.untilted(edge), look, line):
                return
        if not isinstance(edge, list):
            self.new.note("curve-changed: A curve became short lines", self.fine)
            edge = curves.flatten(edge, self.fine)
            edge = edge[:-1] if math.dist(edge[0], edge[-1]) < 1e-9 else edge
        if len(edge) < 3:
            return
        if len(edge) >= MOST_POINTS:
            self.new.note("fill-changed: An area with too many corners was cut up")
            bare, line_too = self.look(None, shape.fill)
            for some in geometry.cut_up(edge, MOST_POINTS - 1):
                self.path([*some, some[0]], bare, line_too)
            if pen:
                points = edge if shape.open else [*edge, edge[0]]
                for start in range(0, len(points) - 1, MOST_POINTS - 1):
                    self.line(Line(points[start : start + MOST_POINTS], pen))
            return
        self.path(edge if shape.open and pen else [*edge, edge[0]], look, line)

    # Texts.

    def text(self, shape):
        text = shape.text.rstrip()
        if not text.strip() or shape.height <= 0:
            return
        if any(code == ord("?") != ord(letter) for code, letter in zip(encode(text), text, strict=True)):
            self.new.note("text-lost: CAD project doesn't have some of the letters")
        high, long = shape.height / self.sheet.dot, shape.length / self.sheet.dot
        style = ITALIC * bool(shape.slant) | BOLD * shape.bold
        if self.was and self.was[0].type in (raw.TEXT, raw.TURNED, raw.WORD):
            style |= sum(number for bit, number in STYLES if self.was[0].line & bit and number == LIGHT)
            style |= OUTLINED * bool(self.was[0].look & OUTLINES)
        size = min(FONTS, key=lambda one: self.apart(text, one, high, long))
        font, (tall, under, after) = FONTS[size], BOXES[size]
        if not 1 / NEAR <= font.height / high <= NEAR:
            self.new.note("text-changed: A text has the nearer of the two sizes that the program has")
        step = font.width + 2 * bool(style & OUTLINED)
        last = letters.length(text, font, 1) - (len(text) - 1) * font.width
        if long > 0 and len(text) > 1:
            step *= max(NARROWER, min(WIDER, (long - last) / (len(text) - 1) / step))
            if not 1 / NEAR < ((len(text) - 1) * step + last) / long < NEAR:
                self.new.note("text-changed: A text is longer or shorter than it was")
        turned = round(math.degrees(shape.angle) / 90) % 4 == 1
        look = (TURN if turned else 0) | UNDERLINE * shape.underlined | OUTLINES * bool(style & OUTLINED)
        look |= 0 if _ink(shape.pen.colour) else DARK
        line = TEXT_LINE | size << 6 | sum(bit for bit, number in STYLES if style & number)
        lean = font.tall // 2 if style & ITALIC else 0
        self.place, self.tall, self.under, self.turned = self.sheet.at(shape.position), tall, under, turned
        # A space follows the last word too.
        start = 0
        for word in _WORDS.findall(f"{text} "):
            self.word(word, start * step, step, lean, look, line, after)
            start += len(word)

    def apart(self, text, size, high, long):
        """How badly the letters of one size would do."""
        font = FONTS[size]
        longer = math.log(letters.length(text, font, 1) / long) if long > 0 else 0
        return abs(math.log(font.height / high)) + 2 * max(0, longer) + max(0, -longer)

    def word(self, word, start, step, lean, look, line, after):
        """Every word has a record of its own, or several if it's long."""
        said = bytes(encode(word))
        both = [said[place : place + raw.LETTERS] for place in range(0, len(said), raw.LETTERS)]
        if len(both[-1]) < raw.LETTERS:
            both[-1] += bytes([after])
        elif len(both) > 1:
            both.append(bytes([after]))
        boxes, done = [], 0
        for piece in both:
            count = min(len(piece), len(said) - done)
            boxes.append(self.box(start + done * step, start + (done + count) * step + lean * bool(count)))
            done += count
        kind = raw.TURNED if self.turned else raw.TEXT
        if len(both) == 1 or self.turned:
            for piece, box in zip(both, boxes, strict=True):
                if piece[:1] >= b" ":
                    self.letters(kind, box, TEXT_LOOK ^ look, line | self.inside, piece)
            return
        whole = self.box(start, start + len(said) * step + lean)
        self.letters(raw.WORD, whole, WORD_LOOK ^ look, line | self.inside, struct.pack(">I", len(both)))
        for piece, box in zip(both, boxes, strict=True):
            self.letters(kind, box, PIECE_LOOK ^ look, line | INSIDE, piece)

    def letters(self, kind, box, look, line, rest):
        self.found.append(Record(kind, box, look, line, rest.ljust(raw.LETTERS, b"\0")))

    def box(self, start, end):
        """The box around some letters, from how many dots along they start and end."""
        (x, y), dot = self.place, DOT * raw.UNITS
        start, end = round(start * dot), round(end * dot)
        under = round(self.under * dot)
        above = round(self.tall * dot) - under
        box = (x - above, y - end, x + under, y - start) if self.turned else (x + start, y - above, x + end, y + under)
        if max(map(abs, box)) > raw.FURTHEST:
            raise _TooFar
        return box


def _counted(inner, rest=NOTHING):
    """The end of a group's record, which says how many there are in it."""
    return len(inner).to_bytes(4, "big") + rest[4:]


def _ink(colour):
    return colour != PAPER and colour.rgb != PAPER.rgb
