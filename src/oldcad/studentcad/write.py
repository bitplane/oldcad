"""Turns a general drawing into a STudent-CAD2 file."""

import itertools
import math
from dataclasses import replace

from oldcad import curves, drawing, geometry, parts
from oldcad.drawing import DEEPEST, Object
from oldcad.extent import around
from oldcad.gem.ends import ARROW, FLAT, arrow_size
from oldcad.gem.ink import INK, PALETTE, PAPER, in_black_and_white, is_plain
from oldcad.gem.tables import BOLD, DOTS, ITALIC, UNDERLINED, encode
from oldcad.multicad import tables
from oldcad.shapes import Arc, Area, Ellipse, Fill, Line, Outline, Reference, Text
from oldcad.simplify import Limits, at_real_size, simplify
from oldcad.studentcad import document as raw
from oldcad.studentcad import letters
from oldcad.studentcad.convert import CORNER, DOT, OWN_PICTURE, UNITS, convert, factor_for, usual_factor
from oldcad.studentcad.document import Document, Look, Record

ROOM = 24000, 12400  # units that can all be seen at once
MARGIN = 300  # units from the corner of the sheet to a new drawing
LEAST = 1000  # units that a new drawing has across or up, if it isn't tiny on purpose
FURTHEST = 32767
MOST_COPIES = 20000  # objects that the copies of symbols can become before they're left to come apart
MOST_STRIPS = 400  # that one area is cut into, from top to bottom
FIRST, STEP = 0x40000, 0x80  # the numbers of new objects, which look like places in the program's memory
BLACK = 8  # the pattern that's all dots
OWN_PATTERN = 39
WIDEST = 9  # dots
NEAR = 1.25  # how many times bigger or smaller a text can be without a note
_STYLES = {dots: number for number, dots in reversed(tables.DASHES.items())}
_FILLS = {dots: style for style, dots in reversed(DOTS.items())}


def _keeps(thing):
    if isinstance(thing, Outline):
        return bool(parts.arc_of(thing) or parts.box_of(thing))
    return isinstance(thing, Arc) or isinstance(thing, Ellipse) and not parts.untilted(thing).angle


LIMITS = Limits(
    program="STudent-CAD2",
    unit="mm",
    shapes=(Line, Arc, Ellipse, Area, Text),
    styles=((), *(dots for dots in tables.DASHES.values() if dots)),
    in_dots=True,
    weights=tuple(range(1, WIDEST + 1, 2)),
    fills=(Fill(INK), Fill(PAPER), *(tables.fill(*style) for style in DOTS)),
    palette=PALETTE,
    paper=PAPER.rgb,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=raw.MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=lambda text: letters.length(text, letters.TALL, 1) / letters.TALL.width,
    turned_arcs=False,
    turned_text=(0, 90, 180, 270),
    slants=(0, letters.LEAN),
    underlines=True,
    bold=True,
    wide_lines=True,
    ends=True,
    groups=True,
    holes=True,
    keeps=_keeps,
    keeps_fill=lambda fill: fill.pattern == OWN_PICTURE or not (fill.lines or fill.marks) and _known(fill),
)


def _known(fill):
    return is_plain(fill) or bool(fill.back) and fill.dots in _FILLS


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        before = None
    were = {item.id: item for item in before.everything()} if before else {}
    same = {item.id for item in original.everything() if item.id in were and were[item.id] == item}
    plain, coloured = in_black_and_white(_with_copies(at_real_size(original)), same)
    limits = replace(LIMITS, unit="" if original.unit not in drawing.UNITS else "mm")
    new = simplify(plain, limits, same=same)
    if coloured:
        new.note("Its colours are black and white, as the Atari's screen was")
    sheet = _Sheet(new, usual_factor(source) if before else None)
    records = _Records(new, sheet, {number: item.source for number, item in were.items()}, same).run()
    return Document(records).to_bytes(), new.notes


def _with_copies(original):
    """The drawing with groups in the place of copies of symbols, as the program has nothing else."""
    symbols = {item.id: item for item in original.everything()}
    numbers = itertools.count(max(symbols, default=0) + 1)
    room = MOST_COPIES

    def copied(item, deep):
        nonlocal room
        room -= 1
        return inside(replace(item, id=next(numbers), visible=True, view=None, place=None), deep + 1)

    def inside(item, deep=0):
        children = [copied(child, deep) if deep else inside(child) for child in item.children]
        loose, copies = [], []
        for shape in item.picture:
            target = symbols.get(shape.target) if isinstance(shape, Reference) else None
            if target is None or room <= 0 or deep > DEEPEST:
                loose.append(shape)
                continue
            inner = copied(target, deep)
            inner = inner.children if inner.children and not inner.shapes else [inner]
            layer = item.layer if shape.layer is None else shape.layer
            copies.append(Object(next(numbers), "symbol", layer, name=shape.name, children=inner, place=shape.place))
        if not copies:
            same = all(new is old for new, old in zip(children, item.children, strict=True))
            return item if same else replace(item, children=children)
        if len(copies) == 1 and not loose and not children:
            (copy,) = copies
            place = copy.place.inside(item.place) if item.place else copy.place
            return replace(
                item, name=copy.name, layer=copy.layer, shapes=[], drawn=None, children=copy.children, place=place
            )
        return replace(item, shapes=loose, drawn=None, children=[*children, *copies])

    return replace(original, objects=[inside(item) for item in original.objects])


class _Sheet:
    """Where things go on the sheet, and how big they are there."""

    def __init__(self, new, factor):
        self.size, self.left, self.top, self.factor = UNITS, 0, 0, factor
        if factor:
            return
        left, bottom, right, top = around(new)
        wide, high = right - left, top - bottom
        has_text = any(isinstance(found.shape, Text) for found in new.walk())
        scale = _scale(wide * UNITS, high * UNITS, (1, 2, 5) if has_text else (1,))
        if scale != 1:
            smaller = f"{scale:g} times smaller, to fit on the sheet"
            new.note(f"It's {smaller}" if scale > 1 else f"It's {1 / scale:g} times bigger, as it would be tiny")
        self.size = UNITS / scale
        self.factor = factor_for(wide * self.size, high * self.size)
        if wide or high or left or top:
            self.left, self.top = MARGIN - _whole(left * self.size), MARGIN + _whole(top * self.size)

    @property
    def dot(self):
        """How many units there are to a dot of the screen."""
        return DOT * self.factor

    def at(self, point):
        x, y = self.left + _whole(point[0] * self.size), self.top - _whole(point[1] * self.size)
        if max(abs(x), abs(y)) > FURTHEST:
            raise _TooFar
        return x, y


class _TooFar(Exception):
    pass


def _whole(value):
    return math.floor(value + 0.5) if abs(value) < 1e9 else 10**9


def _scale(wide, high, steps):
    """How many times smaller something is than it really is, to go on the sheet."""
    if max(wide, high) < LEAST:
        # Something tiny is made bigger.
        powers = (10**power for power in range(7))
        size = max(wide, high)
        return 1 / next((power for power in powers if not size or size * power >= LEAST), 1e6)
    scales = (step * 10**power for power in range(30) for step in steps)
    return next((scale for scale in scales if wide <= ROOM[0] * scale and high <= ROOM[1] * scale), 1e30)


class _Records:
    """Makes the records of a file."""

    def __init__(self, new, sheet, sources, same):
        self.new, self.sheet, self.sources, self.same = new, sheet, sources, same
        self.found = []
        self.parent = 0
        self.numbers = itertools.count(FIRST, STEP)
        self.taken = {source.id for source in sources.values()}

    def run(self):
        for item in self.new.objects:
            self.object(item)
        return self.found

    def object(self, item):
        self.was = self.sources.get(item.id)
        if item.id in self.same:
            self.add(replace(self.was, parent=self.parent, before=0, after=0))
            number = self.was.id
        elif item.children:
            # The box around it is only known when everything's in it.
            number = self.was.id if self.was and self.was.type == raw.MACRO else self.number()
            self.add(Record.macro(number, self.name(item), (0, 0, 0, 0), parent=self.parent))
        else:
            for shape in item.shapes:
                self.draw(shape)
            return
        place, outer, self.parent = len(self.found) - 1, self.parent, number
        for child in item.children:
            self.object(child)
        self.parent = outer
        if item.id not in self.same:
            boxes = [self.reach(record) for record in self.found[place + 1 :]]
            box = (
                [pick(side) for pick, side in zip((min, min, max, max), zip(*boxes, strict=True))] if boxes else [0] * 4
            )
            box = [max(-FURTHEST, min(FURTHEST, side)) for side in box]
            old = self.found[place]
            self.found[place] = Record.macro(old.id, old.name.rstrip(b"\0 "), box, parent=old.parent)

    def name(self, item):
        name = bytes(encode(item.name or item.kind))
        if len(name) > raw.MOST_NAME:
            self.new.note(f"The name of a group was cut to {raw.MOST_NAME} letters")
        return name[: raw.MOST_NAME]

    def number(self):
        return next(number for number in self.numbers if number not in self.taken)

    def reach(self, record):
        box = record.reach
        if record.type == raw.SIMPLE and record.kind == raw.TEXT:
            said, angle, style, _, size, _ = record.text
            font, times = letters.font_of(size)
            long = _whole(letters.length(said, font, times, style) * self.sheet.dot)
            high = _whole(font.height * times * self.sheet.dot)
            x, y = record.x, record.y
            along, up = ((long, 0), (0, -long), (-long, 0), (0, long))[(angle + 450) // 900 % 4], None
            up = (along[1] * high // (long or 1), -along[0] * high // (long or 1))
            corners = [(x, y), (x + along[0], y + along[1]), (x + along[0] + up[0], y + along[1] + up[1])]
            xs, ys = zip(*corners, strict=True)
            return min(xs), min(ys), max(xs), max(ys)
        return box

    # Each kind of thing.

    def add(self, record):
        self.found.append(record)

    def simple(self, place, kind, look, own):
        if any(abs(value) > FURTHEST for value in own if not isinstance(own, bytes)):
            raise _TooFar
        self.add(Record.simple(self.number(), place, kind, look, own, parent=self.parent))

    def draw(self, shape):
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
            self.new.note("Something was too far away for the sheet, and was left out")

    def look(self, pen):
        style = _STYLES.get(pen.dots, 1) if pen.weight == 1 else 1
        return Look(style, int(pen.weight), colour=_ink(pen.colour))

    def wide(self, shape):
        """A line with a real width. It has that many dots, or it's an area if the program's lines aren't that wide."""
        pen = shape.pen
        dots = pen.width * self.sheet.size / self.sheet.dot
        thin = replace(pen, width=0)
        if dots <= WIDEST + 1:
            weight = min(LIMITS.weights, key=lambda weight: abs(weight - dots))
            self.line(replace(shape, pen=replace(thin, weight=weight)))
            return
        if any(pen.dots):
            self.new.note("A wide line lost its dashes")
        for points in curves.strokes(replace(shape, pen=replace(thin, dots=())), self.fine):
            edge = geometry.widen(points, pen.width)
            if edge:
                self.area(Area([edge[:-1] if edge[0] == edge[-1] else edge], Fill(pen.colour)))

    @property
    def fine(self):
        """How far short lines can be from a curve."""
        return self.sheet.dot / 4 / self.sheet.size

    def line(self, shape):
        look = self.look(shape.pen)
        if isinstance(shape, Line):
            points = [self.sheet.at(point) for point in shape.points]
            ends = self.ends(shape, look)
            if shape.closed and not any(ends) and parts.is_box(points):
                self.simple(points[0], raw.PLAIN_BOX, look, points[2][::-1])
                return
            points = [*points, points[0]] if shape.closed else points
            points = [point for place, point in enumerate(points) if not place or point != points[place - 1]]
            points = points * 2 if len(points) == 1 else points
            last = len(points) - 2
            for place, (start, end) in enumerate(itertools.pairwise(points)):
                begins = ends[0] if not place and ends[0] else FLAT
                finishes = ends[1] if place == last and ends[1] else FLAT
                self.simple(start, raw.LINE, replace(look, start=begins, end=finishes), end[::-1])
            return
        if isinstance(shape, Outline):
            self.outline(shape)
            return
        shape = parts.untilted(shape)
        radii = [abs(radius) for radius in (shape.radii if isinstance(shape, Ellipse) else (shape.radius,) * 2)]
        size = max(radii) * self.sheet.size
        turn = shape.end - shape.start
        whole = abs(turn) >= math.tau * (1 - 1e-6)
        angles = shape.start, shape.end
        ends = self.ends(shape, look) if isinstance(shape, Arc) else (0, 0)
        if turn < 0:
            angles, ends = angles[::-1], ends[::-1]
        # The angles are in tenths of a degree, which isn't enough for a small part of a big circle.
        rough = not whole and (size * math.radians(0.05) > self.sheet.dot / 2 or abs(turn) < math.radians(0.5))
        if rough or size > FURTHEST or isinstance(shape, Ellipse) and shape.angle:
            self.curve(shape)
            return
        across, up = (_whole(radius * self.sheet.size) for radius in radii)
        own = (across,) if isinstance(shape, Arc) else (up, across)
        middle = self.sheet.at(shape.centre)
        if whole:
            self.simple(middle, raw.PLAIN_CIRCLE if isinstance(shape, Arc) else raw.PLAIN_ELLIPSE, look, own)
            return
        look = replace(look, start=ends[0] or FLAT, end=ends[1] or FLAT)
        own = *_tenths(*angles), *own
        self.simple(middle, raw.ARC if isinstance(shape, Arc) else raw.ELLIPSE_ARC, look, own)

    def curve(self, shape):
        self.new.note("A curve became short lines", self.fine)
        for points in curves.strokes(shape, self.fine):
            ends = (shape.ends, shape.end_sizes) if isinstance(shape, Arc) else (("", ""), (0, 0))
            self.line(Line(points, shape.pen, ends=ends[0], end_sizes=ends[1]))

    def ends(self, shape, look):
        """What's on the ends of a line. The size of an arrow comes from how wide the line is."""
        usual = arrow_size(look.width, self.sheet.dot)[0]
        found = []
        for end, size in zip(shape.ends, shape.end_sizes, strict=True):
            if end == "arrow" and size and not 0.5 < size * self.sheet.size / usual < 2:
                self.new.note("An arrow is the size that the program draws it")
            found.append(ARROW if end == "arrow" else 0)
        for part in parts.line_ends(shape, self.sheet.dot / self.sheet.size / 0.35):
            if isinstance(part.boundaries[0], Arc):
                self.area(replace(part, fill=Fill(part.fill.colour)))
        return found

    def outline(self, shape):
        """Lines and curves joined up, which the program only has as a box with round corners of one size."""
        box = parts.box_of(shape)
        look = self.look(shape.pen)
        if box and self.corner(box):
            self.rounded(box, raw.PLAIN_ROUNDED, look)
            return
        for part in shape.parts:
            self.line(replace(part, pen=shape.pen))

    def corner(self, box):
        """Whether the round corners of a box are about as big as the program's."""
        wide, high, *radii = ((box[2] - box[0]), (box[3] - box[1]), *box[4:])
        size = self.sheet.dot / self.sheet.size
        wanted = (min(CORNER * size, length / 2) for length in (wide, high))
        return all(abs(radius - want) <= 2 * size for radius, want in zip(radii, wanted, strict=True))

    def rounded(self, box, kind, look):
        left, bottom, right, top = box[:4]
        self.simple(self.sheet.at((left, top)), kind, look, self.sheet.at((right, bottom))[::-1])

    # Areas.

    def area(self, shape):
        fill, pen = shape.fill, shape.pen
        if fill.pattern == OWN_PICTURE:
            filling, pattern = raw.OWN, OWN_PATTERN
        elif fill.dots:
            filling, pattern = _FILLS[fill.dots]
        else:
            filling, pattern = (2, BLACK) if _ink(fill.colour) else (0, BLACK)
        # One number is for the colour of the line and of the filling.
        around = pen and not shape.open and len(shape.boundaries) == 1 and (_ink(pen.colour) or not filling)
        look = self.look(pen) if around else Look()
        look = replace(look, outlined=int(bool(around)), filling=filling, pattern=pattern)
        if not filling and not around:
            look = replace(look, colour=0)
        if len(shape.boundaries) != 1 or not self.simple_area(shape.boundaries[0], look):
            around = False
            self.strips(shape, replace(look, outlined=0, colour=1 if filling else 0))
        for edge in shape.boundaries if pen and not around else []:
            if isinstance(edge, list):
                self.line(Line(edge, pen, not shape.open))
            else:
                self.line(replace(edge, pen=pen))

    def simple_area(self, edge, look):
        """Write an area that the program has a tool for, and say whether it's one."""
        if isinstance(edge, list):
            points = [self.sheet.at(point) for point in edge]
            if not parts.is_box(points):
                return False
            self.simple(points[0], raw.BOX, look, points[2][::-1])
            return True
        if isinstance(edge, Outline):
            if (box := parts.box_of(edge)) and self.corner(box):
                self.rounded(box, raw.ROUNDED, look)
                return True
            if not (edge := parts.arc_of(edge)):
                return False
            whole = False
        elif isinstance(edge, (Arc, Ellipse)):
            whole = True
            if abs(edge.end - edge.start) < math.tau * (1 - 1e-6):
                return False
        else:
            return False
        edge = parts.untilted(edge)
        radii = edge.radii if isinstance(edge, Ellipse) else (edge.radius,) * 2
        across, up = (_whole(abs(radius) * self.sheet.size) for radius in radii)
        if getattr(edge, "angle", 0) or max(across, up) > FURTHEST:
            return False
        middle, own = self.sheet.at(edge.centre), (across,) if across == up else (up, across)
        if whole:
            self.simple(middle, raw.CIRCLE if across == up else raw.ELLIPSE, look, own)
            return True
        angles = sorted((edge.start, edge.end))
        self.simple(middle, raw.SLICE if across == up else raw.ELLIPSE_SLICE, look, (*_tenths(*angles), *own))
        return True

    def strips(self, shape, look):
        """Cut an area into boxes, as the program can't fill anything with other corners."""
        edges = curves.boundaries(shape, self.fine)
        edges = [[self.sheet.at(point) for point in edge] for edge in edges if len(edge) > 2]
        boxes = _boxes(edges, self.sheet.dot)
        if boxes:
            self.new.note("An area was cut into boxes, as the program can only fill those and round shapes")
        for left, top, right, bottom in boxes:
            self.simple((left, top), raw.BOX, look, (bottom, right))

    # Texts.

    def text(self, shape):
        if not shape.text.strip() or shape.height <= 0:
            return
        said = encode(shape.text)
        if any(code == ord("?") != ord(letter) for code, letter in zip(said, shape.text, strict=True)):
            self.new.note("STudent-CAD2 doesn't have some of the letters")
        white = not _ink(shape.pen.colour)
        style = BOLD * shape.bold | ITALIC * bool(shape.slant) | UNDERLINED * shape.underlined
        if self.was and self.was.type == raw.SIMPLE and self.was.kind == raw.TEXT:
            style |= self.was.text[2] & ~(BOLD | ITALIC | UNDERLINED)
        elif white:
            # There's paper round its letters, so nobody could see it.
            self.new.note("A white text became black")
            white = False
        size = self.sheet.size / self.sheet.dot
        high, long = shape.height * size, (shape.length or shape.width * LIMITS.length_of(shape.text)) * size

        def apart(option):
            font, times = letters.OFFERED[option]
            length = letters.length(shape.text, font, times, style)
            longer = abs(math.log(length / long)) if length and long > 0 else 0
            return abs(math.log(font.height * times / high)) + longer * (2 if length > long else 1)

        option = min(letters.OFFERED, key=apart)
        font, times = letters.OFFERED[option]
        if not 1 / NEAR <= font.height * times / high <= NEAR:
            self.new.note("A text has the nearest of the six sizes that the program has")
        angle = round(math.degrees(shape.angle) / 90) % 4 * 900
        own = raw.LETTERS.pack(bytes(said), angle, style, 0, option, 0)
        self.simple(self.sheet.at(shape.position), raw.TEXT, Look(0, 0, 0, 0, colour=int(not white)), own)


def _ink(colour):
    return 0 if colour == PAPER or colour.rgb == PAPER.rgb else 1


def _tenths(start, end):
    """The end and the start of an arc, in tenths of a degree from 0 up to 3600."""
    return [round(math.degrees(angle) * 10) % 3600 for angle in (end, start)]


def _boxes(edges, dot):
    """Boxes that fill the space between some edges, which overlaps are holes in. Only sloping sides need many."""
    sides = []
    for edge in edges:
        for (ax, ay), (bx, by) in zip(edge, [*edge[1:], edge[0]], strict=True):
            if ay != by:
                sides.append((ay, by, ax, bx) if ay < by else (by, ay, bx, ax))
    if not sides:
        return []
    levels = sorted({side[0] for side in sides} | {side[1] for side in sides})
    step = max(dot, (levels[-1] - levels[0]) / MOST_STRIPS)
    found, last = [], []
    for top, bottom in itertools.pairwise(levels):
        here = [side for side in sides if side[0] < bottom and side[1] > top]
        upright = all(side[2] == side[3] for side in here)
        count = 1 if upright else math.ceil((bottom - top) / step)
        cuts = [round(top + (bottom - top) * number / count) for number in range(count + 1)]
        for high, low in itertools.pairwise(cuts):
            middle = (high + low) / 2
            xs = sorted(round(x + (end - x) * (middle - a) / (b - a)) for a, b, x, end in here)
            spans = [(left, right) for left, right in zip(xs[::2], xs[1::2], strict=False) if left < right]
            if last and [box[::2] for box in last] == spans and last[0][3] == high:
                last = [(left, start, right, low) for left, start, right, _ in last]
                found[-len(last) :] = last
                continue
            last = [(left, high, right, low) for left, right in spans]
            found += last
    return found
