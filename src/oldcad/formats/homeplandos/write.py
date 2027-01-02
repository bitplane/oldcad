"""Turns a general drawing into a Home Plan file.

Whatever hasn't changed since it was read keeps its record, and something that was only moved does too, with new places
in it. So walls, doors and dimensions are still that.
"""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.homeplandos import document as raw
from oldcad.formats.homeplandos import figures, labels, letters, own
from oldcad.formats.homeplandos.convert import BASELINE, DOTS, INK, PAPER, PROGRAM, THICK, Look, convert, symbol_of
from oldcad.formats.homeplandos.document import Document, Record
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Fill, Line, Place, Reference, Text
from oldcad.shared import curves, geometry, lettering, native
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST = 999  # elements. The program leaves out what comes after the first thousand, without a word
ROOM = 620, 440  # dots of the screen to put a new drawing on
MIDDLE = 320, 234
EDGE = 639, 469  # the last dots that show the plan
MOST_STEP = raw.LARGEST - raw.SMALLEST + 1
SIZES = [digit * 10**power for power in range(9) for digit in (1, 2, 5)]  # to make a drawing bigger or smaller by
SMALL, WANTED = 24, 200  # dots: what's smaller than the first gets to be at least the second
BIGGEST_LETTER = 1.5  # times the size of the program's, for one that's still a text
SMALLEST_LETTER = 4  # dots, for one that's made of lines
CLOSE = 1e-6


@dataclass(frozen=True)
class Saving:
    """Ways to have fewer elements."""

    tolerance: float  # dots that a curve can be out
    apart: int = 1  # how many dots there are to the next line in an area
    plain: bool = False  # texts are never made of lines
    bare: bool = False  # areas aren't filled


SAVINGS = Saving(0.25), Saving(0.25, 2), Saving(0.5, 4), Saving(1, 8, plain=True), Saving(1, plain=True, bare=True)
ROUND = 1.5  # dots that an arc can be out, as its angles are whole degrees


def keeps(thing):
    """Whether something odd can stay: a whole ellipse that isn't at an angle, and a line with a width."""
    if isinstance(thing, Ellipse):
        return _whole(thing) and abs(math.sin(2 * thing.angle)) < CLOSE
    return isinstance(thing, (Line, Arc)) and bool(thing.pen.width)


def _is_ours(thing, metric):
    """Whether a dimension is one that the program would show with the same number."""
    if not isinstance(thing, Dimension) or not isinstance(thing.style, Look) or len(thing.places) != 2:
        return False
    if isinstance(thing.style, own.Ours) and not thing.style.fits(thing.places):
        return False
    (x, y), (right, top) = (point[:2] for point in thing.places)
    return thing.style.metric == metric and min(abs(right - x), abs(top - y)) < CLOSE and not thing.text


def _whole(curve):
    return abs(curve.end - curve.start) >= math.tau - 1e-9


LIMITS = Limits(
    program=PROGRAM,
    unit="in",
    shapes=(Arc, Area, Line, Reference, Text),
    styles=((), DOTS),
    in_dots=True,
    weights=(1, THICK),
    fills=(Fill(), Fill(cover=0.5), Fill(cover=0.25)),
    palette=(PAPER, INK),
    paper=PAPER,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=raw.MOST_WORDS,
    aligns=("left",),
    length_of=lambda text: letters.width(text) / letters.WIDTH,
    wide_lines=True,
    even=True,
    holes=True,
    keeps=keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if source and original.unit != before.unit:
        source = before = None
    kept = _kept(before, original, source) if before else {}
    metric = original.unit in ("mm", "cm", "m", "km")
    found = {symbol.id: symbol.source for symbol in original.symbols if _is_figure(symbol, metric)}

    def keeps_copy(target, place):
        return target.id in found and figures.turn_of(found[target.id], place) is not None

    def keeps_ours(thing):
        return keeps(thing) or _is_ours(thing, metric)

    limits = replace(LIMITS, unit="mm" if metric else "in", keeps=keeps_ours, keeps_copy=keeps_copy)
    original, same = at_real_size(original), {*kept, *found}
    inch = labels.MILLIMETRES if metric else 1
    if source:
        sheet, notes = _Sheet(source.step * inch), []
    else:
        sheet, step, notes = _fit(simplify(original, limits, same=same), inch)
        source = Document.new(step, metric)
    if math.isclose(sheet.dot, source.step * inch):
        original = own.remade(original, same, source.step, metric)
    for saving in SAVINGS:
        if saving.bare:
            limits = replace(limits, keeps_fill=lambda fill: True)
        new = simplify(original, limits, tolerance=sheet.dot * saving.tolerance, same=same)
        writer = _Writer(new, source, sheet, kept, found, saving)
        records = writer.records()
        if len(records) <= MOST:
            break
    else:
        raise FormatError(f"That's too much for {PROGRAM}: {len(records)} elements, and it takes {MOST}")
    for text in notes:
        new.note(text)
    for text, error in writer.lost.items():
        new.note(text, error)
    return replace(source, records=records).to_bytes(), new.notes


def _kept(before, original, source):
    """The records of the objects that are as they were in the file, or have only been moved."""
    were, found = {item.id: item for item in before.objects}, {}
    dot = source.step * (labels.MILLIMETRES if source.metric else 1)
    for item in original.objects:
        old = were.get(item.id)
        if old is None or replace(item, place=None, layer=old.layer) != old:
            continue
        record = old.source
        if item.place is not None:
            across, up, height = (value / dot for value in item.place.origin)
            whole = all(abs(value - round(value)) < 0.01 for value in (across, up))
            if replace(item.place, origin=(0, 0, 0)) != Place() or height or not whole:
                continue
            record = _moved(record, round(across), -round(up))
        if record:
            found[item.id] = record
    return found


def _moved(record, across, down):
    """A record with other places in it, or None if they don't fit."""
    x, y, *others = record.numbers
    kind, words = record.kind, None
    if kind not in (raw.ELLIPSE, raw.DOUBLE_ELLIPSE, raw.ARC) and not raw.FIGURES <= kind <= raw.LAST_FIGURE:
        others = others[0] + across, others[1] + down
    numbers = x + across, y + down, *others
    if not all(-(2**15) <= value < 2**15 for value in numbers):
        return None
    if kind == raw.WALL and len(record.words) >= 28:
        try:
            values = [(int(record.words[at : at + 4]), int(record.words[at + 4 : at + 7])) for at in range(0, 28, 7)]
        except ValueError:
            return None
        words = "".join(f"{x + across:4}{y + down:3}" for x, y in values).encode()
        if len(words) != 28 or not all(0 <= x + across < 1000 for x, _ in values):
            return None
    return record.changed(numbers, words)


def _is_figure(symbol, metric):
    """Whether a symbol is still one that the program has."""
    known = isinstance(symbol.source, int) and symbol.word == "figure" and 0 <= symbol.source < len(figures.NAMES)
    return known and symbol == symbol_of(symbol.source, symbol.id, metric)


class _Sheet:
    """Where things go on the screen: how much of the drawing is in a dot, and the dot where its 0,0 is."""

    def __init__(self, dot, origin=(0, 0)):
        self.dot, self.origin = dot, origin

    def exact(self, point):
        return point[0] / self.dot + self.origin[0], self.origin[1] - point[1] / self.dot


def _fit(new, inch):
    """A sheet for a new drawing, the number of inches in its dots, and notes on what that changes."""
    symbols, shapes = {item.id: item for item in new.symbols}, [shape for item in new.objects for shape in item.shapes]
    points = [point for shape in shapes for point in _extent(shape, symbols)]
    points = [point for point in points if all(map(math.isfinite, point[:2]))]
    if not points:
        return _Sheet(inch), 1, []
    xs, ys = ([point[axis] for point in points] for axis in (0, 1))
    wide, high = (max(values) - min(values) for values in (xs, ys))
    needed = max(wide / ROOM[0], high / ROOM[1]) / inch  # inches in a dot
    size, notes = 1, []
    if needed > MOST_STEP:
        less = next((size for size in SIZES if needed / size <= MOST_STEP), None)
        if not less:
            raise FormatError(f"That's too big for {PROGRAM}")
        size, notes = 1 / less, [f"scale-changed: It's {less} times smaller, as the biggest plan is 1547 by 1136 feet"]
    elif 0 < max(wide, high) < SMALL * inch and not any(isinstance(shape, Dimension) for shape in shapes):
        size = next((size for size in SIZES if max(wide, high) * size >= WANTED * inch), SIZES[-1])
        notes = [f"scale-changed: It's {size} times bigger, as nothing can be smaller than an inch"]
    step = max(1, math.ceil(needed * size - CLOSE))
    dot = step * inch / size
    middle = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    origin = round(MIDDLE[0] - middle[0] / dot), round(MIDDLE[1] + middle[1] / dot)
    return _Sheet(dot, origin), step, notes


def _extent(shape, symbols):
    """Points that something reaches to."""
    match shape:
        case Text():
            x, y = shape.position[:2]
            along, up = shape.length, shape.height
            cos, sin = math.cos(shape.angle), math.sin(shape.angle)
            return [(x + a * cos - b * sin, y + a * sin + b * cos) for a in (0, along) for b in (0, up)]
        case Reference():
            lines = [line for part in symbols[shape.target].shapes for line in curves.strokes(part, 1)]
            return [shape.place.point(point) for line in lines for point in line]
        case Dimension():
            return shape.places
        case Area():
            return [point for edge in shape.boundaries for point in _corners(edge)]
    return _corners(shape)


def _corners(edge):
    if isinstance(edge, list):
        return edge
    size = getattr(edge, "radius", 0) or max(getattr(edge, "radii", (0,)))
    return curves.flatten(edge, size / 100 or 1)


class _Writer:
    def __init__(self, new, source, sheet, kept, figures, saving):
        self.new, self.source, self.sheet = new, source, sheet
        self.kept, self.figures, self.saving = kept, figures, saving
        self.lost = {}  # notes, with how far something is from its place at most

    def lose(self, text, error=0):
        self.lost[text] = max(error, self.lost.get(text, 0))

    def records(self):
        found = []
        for item in self.new.objects:
            if item.id in self.kept:
                found.append(self.kept[item.id])
                continue
            self.layer = item.layer
            for shape in item.shapes:
                found += self.shape(shape)
        # The same thing twice in a row looks no different.
        return [record for record, _ in itertools.groupby(found)]

    # Places and looks.

    def at(self, point):
        """A place on the screen."""
        exact = self.sheet.exact(point)
        near = tuple(map(round, exact))
        error = math.dist(exact, near)
        if error > 1e-3:
            self.lose("scale-changed: Everything is at the nearest dot of the plan", error * self.sheet.dot)
        return near

    def is_paper(self, colour):
        return self.new.rgb(colour, self.layer) == PAPER

    def record(self, kind, numbers, words=b"", style=0):
        if not all(-(2**15) <= number < 2**15 for number in numbers):
            raise FormatError(f"Something is too far away for {PROGRAM}")
        return Record.made(kind, numbers, words, style)

    def style(self, pen):
        """Which of the three sorts of line a pen is."""
        weight = pen.width / self.sheet.dot if pen.width else pen.weight
        if weight >= (1 + THICK) / 2:
            if pen.dots:
                self.lose("width-changed: A wide line with dots is a plain one")
            return raw.THICK
        return raw.DOTTED if pen.dots else 0

    # Shapes.

    def shape(self, shape):
        pen = getattr(shape, "pen", None)
        if pen and pen.width and not isinstance(shape, (Area, Text)):
            across = pen.width / self.sheet.dot
            if across > THICK + 1:
                lines = curves.strokes(shape, self.sheet.dot / 4)
                edges = [edge for edge in (geometry.widen(line, pen.width) for line in lines) if edge]
                return [record for edge in edges for record in self.area(Area([edge], Fill(pen.colour)))]
        match shape:
            case Line():
                return self.line(shape.places, shape.pen, shape.closed)
            case Arc() | Ellipse():
                return self.round(shape)
            case Area():
                return self.area(shape)
            case Text():
                return self.text(shape)
            case Reference():
                return [self.figure(shape)]
            case Dimension():
                (x, y), (right, bottom) = map(self.at, shape.places)
                if isinstance(shape.style, own.Ours):
                    # Both ends went to the nearest dot, which could make it one too long or too short.
                    if abs(right - x) > abs(bottom - y):
                        right, bottom = x + math.copysign(shape.style.length, right - x), y
                    else:
                        right, bottom = x, y + math.copysign(shape.style.length, bottom - y)
                return [self.record(raw.DIMENSION, [x, y, int(right), int(bottom)])]
        self.lose(f"object-lost: A {type(shape).__name__.lower()} was left out")
        return []

    def line(self, points, pen, closed=False):
        places = [place for place, _ in itertools.groupby(map(self.at, points))]
        if closed and places[0] != places[-1]:
            places.append(places[0])
        style = self.style(pen)
        if self.is_paper(pen.colour):
            pairs = itertools.pairwise(places) if len(places) > 1 else [places * 2]
            return [self.record(raw.ERASED, (*a, *b), style=style) for a, b in pairs]
        if len(places) == 5 and places[0] == places[4]:
            (left, top), (right, bottom) = places[0], places[2]
            if {places[1], places[3]} == {(right, top), (left, bottom)} and left != right and top != bottom:
                return [self.record(raw.RECTANGLE, (left, top, right, bottom), style=style)]
        pairs = itertools.pairwise(places) if len(places) > 1 else [places * 2]
        return [self.record(raw.LINE, (*a, *b), style=style) for a, b in pairs]

    def round(self, curve):
        dot = self.sheet.dot
        radii = [curve.radius] * 2 if isinstance(curve, Arc) else list(curve.radii)
        if isinstance(curve, Ellipse) and abs(math.sin(curve.angle)) > 0.5:
            radii.reverse()
        sizes = [max(1, round(radius / dot)) for radius in radii]
        plain = max(sizes) < 2**15 and not self.is_paper(curve.pen.colour)
        if plain and all(abs(value) < 2**15 for value in self.sheet.exact(curve.centre)):
            centre = self.at(curve.centre)
            style = raw.THICK if self.style(curve.pen) == raw.THICK else 0
            found = None
            if _whole(curve):
                found = self.record(raw.ELLIPSE, (*centre, *sizes), style=style)
            elif isinstance(curve, Arc):
                found = self.arc(curve, centre, sizes[0], style)
            if found:
                if curve.pen.dots:
                    self.lose("dash-changed: Only straight lines can be dotted")
                return [found]
        return self.line(curves.flatten(curve, dot / 4), curve.pen)

    def arc(self, curve, centre, radius, style):
        """An arc whose angles are whole degrees, or None if that's too far out."""
        angles = sorted((curve.start, curve.end))
        degrees = [round(math.degrees(angle)) for angle in angles]
        for angle, degree in zip(angles, degrees, strict=True):
            x, y = curve.centre[0] + curve.radius * math.cos(angle), curve.centre[1] + curve.radius * math.sin(angle)
            turn = math.radians(degree)
            near = centre[0] + radius * math.cos(turn), centre[1] - radius * math.sin(turn)
            error = math.dist(self.sheet.exact((x, y)), near)
            if error > ROUND:
                return None
            self.lose("scale-changed: Everything is at the nearest dot of the plan", error * self.sheet.dot)
        start, end = degrees
        if start == end:
            return None
        whole = start // 360 * 360
        return self.record(raw.ARC, (*centre, start - whole, (end - whole - 1) % 360 + 1), b"%d" % radius, style)

    def area(self, area):
        """Lines beside each other. A box that's the colour of the paper is a deleted area."""
        white = self.is_paper(area.fill.colour)
        edges = [list(map(self.at, _flat(edge, self.sheet.dot / 4))) for edge in area.boundaries]
        found = []
        box = _box(edges[0]) if white and len(edges) == 1 else None
        if box:
            # The program clears the whole screen if any corner is out of place or off the edge.
            (left, top), (right, bottom) = (
                [min(most, max(0, value)) for value, most in zip(corner, EDGE, strict=True)]
                for corner in (box[:2], box[2:])
            )
            if left < right and top < bottom:
                found.append(self.record(raw.BLANK, (left, top, right, bottom)))
        elif self.saving.bare:
            self.lose("fill-lost: Areas aren't filled, as there's only room for so many lines")
        else:
            apart = self.saving.apart * round(1 / area.fill.cover)
            kind = raw.ERASED if white else raw.LINE
            found += [self.record(kind, (start, y, end, y)) for y, start, end in _rows(edges, apart)]
            self.lose("fill-changed: A filled area became lines")
            if self.saving.apart > 1:
                self.lose(
                    "fill-changed: The lines that fill an area are further apart, as there's only room for so many"
                )
        if area.pen:
            for edge in area.boundaries:
                if isinstance(edge, list):
                    found += self.line(edge, area.pen, not area.open)
                else:
                    found += self.shape(replace(edge, pen=area.pen))
        return found

    def text(self, text):
        words = "".join(letter if letter in letters.STEPS else "?" for letter in text.text)
        if not words.strip() or not text.height:
            return []
        size = text.height / self.sheet.dot / letters.HEIGHT
        white = self.is_paper(text.pen.colour)
        level = self.saving.plain or abs(math.remainder(text.angle, math.tau)) < CLOSE
        if level and not white and (size <= BIGGEST_LETTER or self.saving.plain):
            if abs(math.remainder(text.angle, math.tau)) >= CLOSE:
                self.lose("text-changed: A text was made level")
            if abs(size - 1) > 0.02:
                self.lose("text-changed: The letters of a text are the only size there is")
            x, y = self.at(text.position)
            long = letters.width(words)
            return [self.record(raw.TEXT, (x, y - BASELINE, x + long, y - BASELINE + 6), words.encode("ascii"))]
        self.lose("text-changed: A text that's big or turned became lines")
        bigger = max(1, SMALLEST_LETTER / (text.height / self.sheet.dot))
        sizes = {name: getattr(text, name) * bigger for name in ("height", "width", "length")}
        drawn = lettering.lines(replace(text, text=words, font=letters.FONT, **sizes))
        pen = replace(text.pen, width=0, weight=1, dots=())
        return [record for stroke in drawn.lines for record in self.line(stroke, pen)]

    def figure(self, shape):
        figure = self.figures[shape.target]
        turn, size = figures.turn_of(figure, shape.place)
        size *= self.source.step * (labels.MILLIMETRES if self.source.metric else 1) / self.sheet.dot
        words = f"{size:.1f}" if abs(size - round(size, 1)) < CLOSE else f"{size:.3f}"
        kind = raw.FIGURES + 5 * figure + turn
        return self.record(kind, (*self.at(shape.place.origin), 0, 0), words.encode())


def _flat(edge, tolerance):
    return edge if isinstance(edge, list) else curves.flatten(edge, tolerance)


def _box(places):
    """The corners of a box, if that's what some places are."""
    places = [place for place, _ in itertools.groupby(places)]
    places = places[:-1] if places[0] == places[-1] else places
    if len(places) != 4:
        return None
    (left, top), (right, bottom) = places[0], places[2]
    if {places[1], places[3]} != {(right, top), (left, bottom)}:
        return None
    (left, right), (top, bottom) = sorted((left, right)), sorted((top, bottom))
    return left, top, right, bottom


def _rows(edges, apart):
    """Level lines that fill what's inside some edges: how far down each is, and its ends."""
    sides = [pair for edge in edges for pair in zip(edge, edge[1:] + edge[:1], strict=True) if pair[0][1] != pair[1][1]]
    if not sides:
        return
    top, bottom = (pick(y for side in sides for _, y in side) for pick in (min, max))
    for y in range(max(top, -(2**15)), min(bottom, 2**15), apart):
        # A little under the middle of a dot, so that it's never at a corner.
        level = y + 0.001
        cuts = sorted(
            ax + (bx - ax) * (level - ay) / (by - ay) for (ax, ay), (bx, by) in sides if (ay <= level) != (by <= level)
        )
        for start, end in zip(cuts[::2], cuts[1::2], strict=False):
            if round(start) <= round(end):
                yield y, round(start), round(end)
