"""Turns a general drawing into an ST CAD file.

The program only has thin black lines, frames and one size of letters, and it opens its own round
shapes with the wrong size. So a new file has short lines in place of those.
"""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.formats.stcad import document as raw
from oldcad.formats.stcad.convert import BASE, convert
from oldcad.formats.stcad.document import Document, Record
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Marker, Text
from oldcad.shared import curves, geometry, parts, ruling
from oldcad.shared.atari import encode
from oldcad.shared.black_and_white import PALETTE, PAPER, in_black_and_white, is_plain
from oldcad.shared.extent import around, millimetre
from oldcad.shared.fonts.atari import TALL
from oldcad.shared.simplify import Limits, at_real_size, simplify

SCREEN = 0, 16, 639, 399  # the left, top, right and bottom dot that a drawing can have, under the line for commands
MARGIN = 10  # dots round a new drawing
MOST = raw.MOST - 2  # objects, as there's an empty record after them, and the program adds one when it saves
STEPS = 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8  # for the scale of a new drawing
FINE = 0.4  # dots that short lines can be from a curve
COARSEST = 4  # dots, before things are left out
NEAR = 1.25  # how many times bigger or smaller a text can be without a note
UNDER = 2  # dots from the row that letters stand on to a line under them
CLOSEST = 3  # dots between the lines of a hatch

LIMITS = Limits(
    program="ST CAD",
    unit="",
    shapes=(Line, Arc, Ellipse, Area, Text, Marker),
    in_dots=True,
    palette=PALETTE,
    paper=PAPER.rgb,
    layers=1,
    layer_name=0,
    hides_layers=False,
    letters="utf-8",
    length_of=len,
    slants=(0,),
    underlines=True,
    ends=False,
    holes=True,
    keeps_fill=lambda fill: True,
)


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
    were = {item.id: item for item in before.objects} if before else {}
    same = {item.id for item in original.everything() if item.id in were and were[item.id] == item}
    plain, coloured = in_black_and_white(at_real_size(original), same)
    new = simplify(plain, LIMITS, same=same)
    if coloured:
        new.note("colour-changed: Its colours are black and white, as the Atari's screen was")
    kept = {number: were[number].source for number in same}
    records = _Writer(new, kept, on_screen=before is not None).run()
    return Document([*records, Record()]).to_bytes(), new.notes


@dataclass
class _Stroke:
    """A line to draw, in the drawing's own units."""

    points: list
    closed: bool = False


@dataclass
class _Filling:
    """The lines all over an area, which are left out if there isn't room for them."""

    area: Area


class _Writer:
    def __init__(self, new, kept, on_screen):
        self.new, self.kept = new, kept
        self.size, self.left, self.top = 1, 0, 0  # dots to a unit, and where 0,0 is on the screen
        self.on_screen = on_screen  # whether everything has its place already

    def run(self):
        new, millimetres = self.new, drawing.UNITS.get(self.new.unit, 1)
        left, bottom, right, top = (value / millimetres for value in around(new))
        things = self.things(max(right - left, top - bottom) / 2000 or 1)
        if not self.on_screen:
            self.fit([box for _, thing in things if (box := self.box(thing))])
            things = self.things(FINE / 2 / self.size)
        most = 0
        for fine in (FINE, 1, 2, COARSEST):
            found = [(records, thing) for number, thing in things if (records := self.records(thing, fine)) is not None]
            count = sum(len(records) for records, thing in found if not isinstance(thing, _Filling))
            most = max(most, count)
            if count <= MOST:
                break
        if count < most:
            self.new.note(
                "curve-changed: Curves are rougher, as the program only has room for 800 things", fine / self.size
            )
        return self.chosen(found)

    # What there is to draw.

    def things(self, fine):
        """Every part of the drawing, with the number of its object."""
        found = []
        for item in self.new.everything():
            if item.id in self.kept:
                found.append((item.id, self.kept[item.id]))
                continue
            for shape in item.shapes:
                found += [(item.id, thing) for thing in self.parts(shape, fine)]
        return found

    def parts(self, shape, fine):
        if isinstance(shape, Area):
            yield from self.area(shape, fine)
        elif isinstance(shape, Marker):
            yield shape
        elif isinstance(shape, Text):
            if shape.text.strip():
                yield shape
        elif not _is_ink(shape.pen.colour):
            self.once("colour-lost: Something white was left out")
        elif isinstance(shape, Line):
            yield _Stroke(shape.places, shape.closed)
        else:
            self.once(
                "curve-changed: Round shapes became short lines, as the program opens its own with the wrong size"
            )
            yield _Stroke(curves.flatten(shape, fine))

    def area(self, shape, fine):
        """The lines that fill an area, and those round it."""
        fill = shape.fill
        white = is_plain(fill) and not _is_ink(fill.colour)
        if white:
            self.once("fill-info: White areas don't hide what's behind them")
        else:
            yield _Filling(replace(shape, boundaries=curves.boundaries(shape, fine)))
        if shape.pen and _is_ink(shape.pen.colour) or not shape.pen and not white:
            for edge in shape.boundaries:
                closed = not (shape.pen and shape.open)
                yield _Stroke(edge, closed) if isinstance(edge, list) else _Stroke(curves.flatten(edge, fine))

    def once(self, text):
        """A note that doesn't say how often, as everything is looked at more than once."""
        if all(note.text != drawing.Note(text).text for note in self.new.notes):
            self.new.note(text)

    # Where it goes.

    def box(self, thing):
        if isinstance(thing, _Filling):
            return None
        if isinstance(thing, Text):
            points = _corners(thing)
        else:
            points = [point[:2] for point in thing.points]
        points = [point for point in points if all(map(math.isfinite, point))]
        if not points:
            return None
        xs, ys = zip(*points, strict=True)
        return min(xs), min(ys), max(xs), max(ys)

    def fit(self, boxes):
        """Choose a scale, and where the drawing goes on the screen."""
        if not boxes:
            return
        (left, bottom, right, top), _ = geometry.without_strays(boxes)
        inside = SCREEN[0] <= left and right <= SCREEN[2] and SCREEN[1] <= -top and -bottom <= SCREEN[3]
        if inside and not self.new.unit and max(right - left, top - bottom) >= 100:
            return  # as it's in dots already
        room = SCREEN[2] - SCREEN[0] - 2 * MARGIN, SCREEN[3] - SCREEN[1] - 2 * MARGIN
        dot = max((right - left) / room[0], (top - bottom) / room[1])  # units to each
        if dot:
            power = 10.0 ** math.floor(math.log10(dot))
            dot = next(step * power for step in (*STEPS, 10, 12) if step * power >= dot * (1 - 1e-9))
            self.new.note(f"unit-changed: Each dot of the screen is {dot:g} {self.new.unit or 'units'}")
            self.size = 1 / dot
        self.left = SCREEN[0] + MARGIN - left * self.size
        self.top = SCREEN[1] + MARGIN + top * self.size

    def at(self, point):
        """The dot that a point is at."""
        x, y = self.left + point[0] * self.size, self.top - point[1] * self.size
        return (_whole(x), _whole(y)) if abs(x) < raw.FURTHEST and abs(y) < raw.FURTHEST else None

    def outside(self, points):
        """Whether something can't be drawn. What's off the screen could end the program, but it's left if it was there."""
        if None in points:
            return True
        left, top, right, bottom = SCREEN
        return not self.on_screen and any(not (left <= x <= right and top <= y <= bottom) for x, y in points)

    # The records.

    def records(self, thing, fine):
        """The records for one thing, or None if it's too far away."""
        if isinstance(thing, Record):
            return [thing]
        if isinstance(thing, _Filling):
            return self.filling(thing.area)
        if isinstance(thing, Text):
            return self.text(thing)
        points = [self.at(point) for point in thing.points]
        if self.outside(points):
            self.once("object-lost: Something was too far away for the screen, and was left out")
            return None
        if isinstance(thing, Marker):
            self.once("marker-lost: The program has points, but doesn't show them when it opens a file")
            return [Record(raw.POINT, *point) for point in points]
        if thing.closed and parts.is_box(points) and points[0][0] != points[2][0] and points[0][1] != points[2][1]:
            return [Record(raw.FRAME, *points[0], x2=points[2][0], y2=points[2][1])]
        exact = [(self.left + x * self.size, self.top - y * self.size) for x, y, *_ in thing.points]
        exact = _thinned([*exact, exact[0]] if thing.closed else exact, fine)
        points = [point for point, _ in itertools.groupby((_whole(x), _whole(y)) for x, y in exact)]
        points = points * 2 if len(points) == 1 else points
        return [Record(raw.LINE, *start, x2=end[0], y2=end[1]) for start, end in itertools.pairwise(points)]

    def filling(self, area):
        """Lines across an area, in dots."""
        fill = area.fill
        edges = [[(self.left + x * self.size, self.top - y * self.size) for x, y, *_ in e] for e in area.boundaries]
        if not edges or self.outside([self.at(point) for edge in area.boundaries for point in edge]):
            return None
        spacings = [(0, 1 / max(fill.cover * (0.5 if fill.shade else 1), 0.05))]
        if ruling.pairs(fill):
            size = millimetre(self.new) * self.size
            spacings = [(-angle, max(CLOSEST, spacing * size)) for angle, spacing in ruling.pairs(fill)]
        elif ruling.marks(fill):
            spacings = [(0, max(CLOSEST, ruling.spacing(fill) * millimetre(self.new) * self.size))]
        lines = []
        for angle, spacing in spacings:
            lines += geometry.hatch_lines(edges, spacing, angle, geometry.MOST_CORNERS)
        return [Record(raw.LINE, _whole(a), _whole(b), x2=_whole(c), y2=_whole(d)) for (a, b), (c, d) in lines]

    def text(self, shape):
        said = shape.text
        codes = encode(said)
        if any(code == ord("?") != ord(letter) for code, letter in zip(codes, said, strict=True)):
            self.once("text-lost: ST CAD doesn't have some of the letters")
        if not _is_ink(shape.pen.colour):
            self.once("colour-changed: A white text became black")
        if not 1 / NEAR <= shape.height * self.size / TALL.height <= NEAR:
            self.once("text-changed: A text has another size, as the program only has one")
        wide = len(said) * TALL.width
        corners = _corners(shape)
        if shape.angle:
            # It's level now, with its middle where that was.
            self.once("text-changed: A text was made level")
            xs, ys = zip(*corners, strict=True)
            place = self.at((sum(xs) / 4, sum(ys) / 4))
            place = place and (place[0] - wide // 2, place[1] + TALL.height // 2)
        else:
            left, right = (self.at(corner) for corner in corners[:2])
            spare = left and right and right[0] - left[0] - wide
            share = {"left": 0, "centre": 0.5, "right": 1}[shape.align]
            place = left and right and (left[0] + _whole(spare * share), left[1])
        place = place and (place[0], place[1] + BASE)
        if not place or not self.on_screen and self.outside([place]) and self.outside([self.at(corners[0])]):
            self.once("object-lost: Something was too far away for the screen, and was left out")
            return None
        x, y = place
        if not self.on_screen:
            inside = max(SCREEN[0], min(x, SCREEN[2] + 1 - wide)), max(SCREEN[1] + TALL.tall, min(y, SCREEN[3] + 1))
            if inside != place:
                self.once("text-changed: A text was moved to be on the screen")
            x, y = inside
            if wide > SCREEN[2]:
                said = said[: (SCREEN[2] + 1) // TALL.width]
                self.once("text-lost: A text was cut, as it's longer than the screen")
        found = []
        for start in range(0, len(said), raw.MOST_LETTERS):
            piece = said[start : start + raw.MOST_LETTERS]
            if piece.strip():
                found.append(Record(raw.TEXT, x + start * TALL.width, y, piece))
        if len(said) > raw.MOST_LETTERS:
            self.once(f"text-changed: A text with more than {raw.MOST_LETTERS} letters was cut up")
        if shape.underlined:
            low = y - BASE + UNDER
            found.append(Record(raw.LINE, x, low, x2=x + len(said) * TALL.width - 1, y2=low))
        return found

    # What there's room for.

    def chosen(self, found):
        """All the records, or the most that the program can have. The same line twice only counts once."""
        known, plain, fillings = set(), [], []
        for place, (records, thing) in enumerate(found):
            fresh = []
            for record in records:
                key = record.kind, record.text, frozenset([(record.x, record.y), (record.x2, record.y2)])
                if isinstance(thing, Record) or record.kind != raw.LINE or key not in known:
                    fresh.append(record)
                known.add(key)
            if isinstance(thing, _Filling):
                fillings.append((len(fresh), place, fresh))
            else:
                plain += [(place, _length(record), isinstance(thing, Record), record) for record in fresh]
        room = MOST - len(plain)
        if room < 0:
            # What the file had stays, and then the longest lines.
            order = sorted(range(len(plain)), key=lambda number: (not plain[number][2], -plain[number][1]))
            most = max(MOST, sum(old for _, _, old, _ in plain))
            lost = len(plain) - most
            if lost > 0:
                self.new.note(
                    "building-lost: The smallest things were left out, as the program only has room for 800", count=lost
                )
            plain = [plain[number] for number in sorted(order[:most])]
        chosen = [(place, record) for place, _, _, record in plain]
        for count, place, fresh in sorted(fillings, key=lambda one: one[:2]):
            if count > room:
                self.new.note("fill-lost: An area isn't filled, as the program only has room for 800 things")
                continue
            if count:
                self.once("fill-changed: A filled area became lines")
            room -= count
            chosen += [(place, record) for record in fresh]

        def order(one):
            # A text has paper round it, which mustn't hide any lines if it's bigger than it was.
            place, record = one
            kind = 0 if isinstance(found[place][1], _Filling) else 1 if record.kind == raw.TEXT else 2
            return 0 if self.on_screen else kind, place

        return [record for _, record in sorted(chosen, key=order)]


def _corners(shape):
    """The ends of a text at the bottom, and then at the top."""
    long = shape.length or len(shape.text) * shape.width
    start = {"left": 0, "centre": -long / 2, "right": -long}[shape.align]
    (x, y), cos, sin = shape.position[:2], math.cos(shape.angle), math.sin(shape.angle)
    places = [(start, 0), (start + long, 0), (start, shape.height), (start + long, shape.height)]
    return [(x + along * cos - up * sin, y + along * sin + up * cos) for along, up in places]


def _is_ink(colour):
    return colour != PAPER and colour.rgb != PAPER.rgb


def _whole(value):
    return math.floor(value + 0.5)


def _length(record):
    """How much there is to see of a record. Texts and points stay the longest."""
    if record.kind not in (raw.LINE, raw.FRAME):
        return math.inf
    return math.dist((record.x, record.y), (record.x2, record.y2))


def _thinned(points, fine):
    """A line with fewer corners, that's nowhere further than this from where it was."""
    keep = {0, len(points) - 1}
    left = [(0, len(points) - 1)]
    while left:
        first, last = left.pop()
        if last - first < 2:
            continue
        a, b = points[first], points[last]
        away, place = max((_distance(points[place], a, b), place) for place in range(first + 1, last))
        if away > fine:
            keep.add(place)
            left += [(first, place), (place, last)]
    return [points[place] for place in sorted(keep)]


def _distance(point, a, b):
    """How far a point is from the line between two others."""
    along, up = b[0] - a[0], b[1] - a[1]
    long = along * along + up * up
    share = max(0, min(1, ((point[0] - a[0]) * along + (point[1] - a[1]) * up) / long)) if long else 0
    return math.dist(point, (a[0] + share * along, a[1] + share * up))
