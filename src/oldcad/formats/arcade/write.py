"""Turns a general drawing into an ARCADE layer.

The program keeps every layer in a file of its own, and a drawing only has their names. So everything goes
in one layer, which the program can open by itself.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.formats.arcade import document as raw
from oldcad.formats.arcade import letters, tables
from oldcad.formats.arcade.convert import FILLED, OUTLINED, PROGRAM, convert
from oldcad.formats.arcade.document import Document, Layer, Record, Symbol
from oldcad.formats.arcade.tables import DOT, UNIT
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Outline, Pen, Text
from oldcad.shared import atari, curves, geometry, parts, ruling
from oldcad.shared.atari import WHITE, encode
from oldcad.shared.black_and_white import INK, PALETTE, PAPER, in_black_and_white, is_plain
from oldcad.shared.paper import Paper
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_LETTERS = 100  # in a text
MOST_CORNERS = 50  # in a polygon with the first one again at its end. The program crashes with 51
WIDTHS = 1, 3, 5, 7, 9  # dots
THIN = 2  # dots. A line that's any wider than this in the drawing is an area
FURTHEST = 30000  # units from the corner of the sheet, as anything over 32767 doesn't go in a file
MOST_SLANT = 45  # degrees
THICK = 9  # dots, for the lines in letters
LONGER = 1.1  # how much longer a text can be than it was
MOST_WORDS = 0x7FFF  # in a group
LARGEST = 15000  # units, for a radius
ROW, COLUMN = 40, 120  # dots from one symbol to the next
CELL = 108, 35  # dots, which is how big the frames of symbols are
ROOM = 26  # dots, from the top of a frame to its name
PICTURE = 102, 20  # dots for what's in one
CORNER = 10, 26  # dots, of the first one on a page
ACROSS, DOWN = 5, 8  # how many there are on one
SPELLED = {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue", "ß": "ss", "Ø": "O", "ø": "o", "µ": "u"}
_STYLES = {dots: number for number, dots in reversed(tables.STYLES.items())}
_NUMBERS = [turn * tables.TURN + number for turn in range(4) for number in range(atari.COUNT) if atari.dots_of(number)]
# The number of each pattern and how it goes over what's behind it, by its dots and by whether it has a back.
_PATTERNS = {}
for _mode, _number in itertools.product((tables.NORMAL, tables.SEE_THROUGH, tables.REVERSED), _NUMBERS):
    _fill = tables.fill(_number, _mode)
    _PATTERNS.setdefault((_fill.dots, bool(_fill.back)), (_number, _mode))


def _is_kept(thing):
    """Whether a curve can stay one."""
    if isinstance(thing, Outline):
        arc = parts.arc_of(thing)
        return bool(arc) and _is_kept(arc)
    return isinstance(thing, Arc) or isinstance(thing, Ellipse) and not parts.untilted(thing).angle


LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Arc, Ellipse, Area, Text),
    styles=((), *(dots for dots in tables.STYLES.values() if dots)),
    in_dots=True,
    weights=range(1, THICK + 1),  # for texts, as lines only have some of them
    fills=tuple(
        tables.fill(number, mode)
        for number in range(atari.COUNT)
        for mode in (tables.NORMAL, tables.SEE_THROUGH)
        if tables.fill(number, mode)
    ),
    palette=PALETTE,
    paper=WHITE,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    aligns=("left",),
    length_of=lambda text: letters.length_of(text) / letters.KNOWN[letters.FONT].width,
    points=MOST_CORNERS,
    turned_arcs=False,
    slants=True,
    wide_lines=True,
    several=True,
    groups=True,
    keeps=_is_kept,
    keeps_fill=lambda fill: (
        (fill.dots and (fill.dots, bool(fill.back)) in _PATTERNS or is_plain(fill))
        and not ruling.pairs(fill)
        and not ruling.marks(fill)
    ),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A file of symbols stays one
    if only the symbols have changed. Anything else becomes a layer, as that's the only file with shapes in it.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    data, notes = _Writer(original, source, before).run()
    return data, notes


class _Writer:
    def __init__(self, original, source, before):
        self.source = source
        self.same, self.notes = set(), []
        # The page isn't in the file, so it doesn't matter how big that is.
        self.only_symbols = bool(before and source.kind == raw.LIBRARY and before.objects == original.objects)
        original = replace(original, objects=[]) if self.only_symbols else original
        self.sources = {item.id: item.source for item in original.everything()}
        sheets, looks = {tables.USUAL: tables.SHEETS[tables.USUAL]}, ("unit", "sheets", "views")
        ours = before and all(getattr(before, name) == getattr(original, name) for name in looks)
        if ours and before.front:
            # Places are from the top of the sheet, and that isn't in a layer.
            size = tuple(round(length / UNIT) for length in before.front.size)
            sheets = {tables.USUAL: (before.front.name, size)}
            if size != tables.SHEETS[tables.USUAL][1]:
                self.notes.append(
                    "place-changed: The sheet isn't in the file, and ARCADE shows it on DIN A3 until you choose another"
                )
        if ours:
            were = {item.id: item for item in before.everything()}
            self.same = {item.id for item in original.everything() if were.get(item.id) == item}
        self.original = _spelled(original, self.same)
        self.paper = Paper(self.original, PROGRAM, sheets, UNIT, (tables.USUAL,) * 2)

    def run(self):
        plain, coloured = in_black_and_white(self.paper.scaled(at_real_size(self.original)), self.same)
        self.new = simplify(plain, LIMITS, same=self.same)
        for text in self.notes + self.paper.notes:
            self.new.note(text)
        if coloured:
            self.new.note("colour-changed: Its colours are black and white, as the Atari's screen was")
        if self.only_symbols:
            return self.library(), self.new.notes
        pencil = _Pencil(self.new, self.sources, self.paper.at, self.paper.long)
        records = [record for item in self.new.objects for record in pencil.item(item)]
        if self.source and self.source.kind == raw.DRAWING:
            self.new.note("layer-changed: It's a layer, as an ARCADE drawing only has the names of other files")
        old = self.source.layers[1] if self.source and self.source.kind == raw.LAYER else Layer()
        return Document(raw.LAYER, {1: Layer(records, old.check, old.spare)}).to_bytes(), self.new.notes

    def library(self):
        old = self.source.library
        known = {id(symbol) for symbol in old.symbols}
        made, highest, page = [], old.highest, max((symbol.page for symbol in old.symbols), default=-1) + 1
        places = ((n, row, column) for n in itertools.count(page) for row in range(DOWN) for column in range(ACROSS))
        for item in self.new.symbols:
            was = self.sources.get(item.id)
            was = was if id(was) in known else None
            if was and item.id in self.same:
                made.append(was)
                continue
            # Places are from the corner of what's in it.
            pencil = _Pencil(self.new, self.sources, lambda point: (point[0] / UNIT, -point[1] / UNIT), _long)
            inside = [record for child in item.children for record in pencil.item(child)]
            if not inside:
                self.new.note("symbol-lost: A symbol with nothing in it was left out")
                continue
            left, top, right, low = _around(inside)
            inside = [_moved(record, -left, -top) for record in inside]
            records = _group(inside, self.new)
            size = min(PICTURE[0] / max(1, right - left), PICTURE[1] / max(1, low - top))
            corner = tuple(
                _whole((room - across * size) / 2) for room, across in ((CELL[0], right - left), (ROOM, low - top))
            )
            name = bytes(encode(item.name))[: raw.NAME].ljust(raw.NAME, b"\0")
            if was:
                name = was.name if was.title == name.partition(b"\0")[0] else name
                made.append(replace(was, name=name, records=records, scale=_single(size), corner=corner))
                continue
            highest += 1
            page, row, column = next(places)
            x, y = CORNER[0] + column * COLUMN, CORNER[1] + row * ROW
            cell = x, y, x + CELL[0], y + CELL[1]
            made.append(Symbol(highest, name, records, page, cell, _single(size), corner))
        found = replace(old, symbols=made, highest=highest, length=None, rest=b"")
        return Document(raw.LIBRARY, library=found).to_bytes()


class _Pencil:
    """Makes the records for some objects."""

    def __init__(self, new, sources, place, long):
        self.new, self.sources, self.place, self.long = new, sources, place, long

    def item(self, item):
        """The records of an object, which are a group if there are several."""
        was = item.source
        if isinstance(was, Record):
            return [was, *(record for child in item.children for record in self.item(child))]
        found = []
        for shape in item.shapes:
            self.records = []
            if isinstance(shape, Area):
                self.area(shape)
            elif isinstance(shape, Text):
                self.text(shape)
            else:
                self.line(shape)
            found += self.records
        for child in item.children:
            found += self.item(child)
        return _group(found, self.new) if len(found) > 1 or item.children and found else found

    def add(self, kind, places, pattern=0, style=1, weight=1, paint=OUTLINED, mode=tables.NORMAL):
        if kind == raw.ARC:
            x, y, across, up, start, end = places
            box = x - across, y - up, x + across, y + up
            if (end - start) % 3600 == 900 and not start % 900:
                # The program has the box of a quarter itself.
                right, above = start in (0, 2700), start < 1800
                box = (
                    (x if right else box[0]),
                    (box[1] if above else y),
                    (box[2] if right else x),
                    (y if above else box[3]),
                )
        else:
            xs, ys = places[::2], places[1::2]
            box = min(xs), min(ys), max(xs), max(ys)
        self.records.append(Record(kind, _in_reach(box), (0, pattern, style, weight, 0, paint, mode, 0, 0, *places)))

    def flat(self, shape):
        """The points on a curve, or a list of them, in units."""
        points = shape if isinstance(shape, list) else curves.flatten(shape, DOT / 4 / self.long(1))
        return [self.place(point) for point in points]

    # Lines.

    def line(self, shape):
        pen = shape.pen
        weight = self.long(pen.width) / DOT if pen.width else pen.weight
        if pen.colour == PAPER or pen.width and weight > THIN:
            # The program doesn't show all of an area that's thinner.
            self.wide(shape, max(THIN, weight) * DOT)
            return
        weight = self.width(weight)
        if weight > 1 and any(pen.dots):
            self.new.note("dash-lost: A wide line lost its dashes")
        look = {"style": _STYLES.get(pen.dots, 1) if weight == 1 else 1, "weight": weight}
        if isinstance(shape, Outline):
            for part in shape.parts:
                self.line(replace(part, pen=pen))
            return
        if isinstance(shape, (Arc, Ellipse)) and (places := self.round(shape)):
            self.add(raw.ARC, places, **look)
            return
        if isinstance(shape, (Arc, Ellipse)):
            self.new.note("curve-changed: A curve became short lines")
        points = self.flat(shape)
        if getattr(shape, "closed", False) and _is_near(points):
            corners = _corners(points)
            if parts.is_box(corners):
                self.add(raw.BOX, (*map(min, *corners[::2]), *map(max, *corners[::2])), **look)
                return
            if 2 < len(corners) < MOST_CORNERS:
                self.add(raw.POLYGON, _closed(corners), **look)
                return
        runs = [points]
        if not _is_near(points):
            runs = geometry.clip_line(points, (-FURTHEST, -FURTHEST, FURTHEST, FURTHEST))
            self.new.note("line-lost: Lines that go far beyond the sheet were cut off")
        for run in runs:
            dashes = [DOT * length for length in tables.STYLES.get(look["style"], ())]
            if dashes and len(run) > 2 and min(itertools.starmap(math.dist, itertools.pairwise(run))) < sum(dashes):
                # Each line starts its dashes again, so short ones wouldn't have any gaps.
                self.new.note("dash-changed: The dashes of a curve became single lines")
                for dash in geometry.split_dashes([run], dashes, geometry.MOST_CORNERS):
                    self.run(dash, weight=weight)
                continue
            self.run(run, **look)

    def width(self, weight):
        near = min(WIDTHS, key=lambda dots: abs(dots - weight))
        if near != weight:
            self.new.note("width-changed: A line has the nearest width there is")
        return near

    def run(self, points, **look):
        whole = [tuple(map(_whole, point)) for point in points]
        kept = [point for point, before in zip(whole, [None, *whole], strict=False) if point != before]
        for a, b in itertools.pairwise(kept if len(kept) > 1 else kept * 2):
            self.add(raw.LINE, (*a, *b), paint=FILLED | OUTLINED, **look)

    def wide(self, shape, across):
        """A line as an area, for one that's wider than the program's are, or white."""
        if any(shape.pen.dots):
            self.new.note("dash-lost: A wide line lost its dashes")
        number = atari.NO_DOTS if shape.pen.colour == PAPER else atari.ALL_DOTS
        for points in curves.strokes(replace(shape, pen=Pen(colour=INK)), DOT / 4 / self.long(1)):
            if edge := geometry.widen([self.place(point) for point in points], across):
                self.polygon(edge[:-1], pattern=number, paint=FILLED)

    def round(self, shape):
        """The numbers of a part of an ellipse, or None if it can't be one."""
        shape = parts.untilted(shape)
        if not isinstance(shape, Arc) and shape.angle:
            return None
        radii = [
            _whole(self.long(radius)) for radius in ((shape.radius,) * 2 if isinstance(shape, Arc) else shape.radii)
        ]
        middle = self.place(shape.centre)
        if not _is_near([middle]) or max(radii) > LARGEST or min(radii) < 1:
            return None
        angles = 0, 3600
        if abs(shape.end - shape.start) < math.tau * (1 - 1e-6):
            angles = tuple(round(math.degrees(angle) * 10) % 3600 for angle in sorted((shape.start, shape.end)))
            if angles[0] == angles[1]:
                return None
        return (*map(_whole, middle), *radii, *angles)

    # Areas.

    def area(self, shape):
        pen = shape.pen
        fills = self.fills(shape.fill)
        # One that's all in one record looks the same when it's moved, and nothing can come between its parts.
        weight = self.width(pen.weight) if pen and not pen.width else 0
        whole = len(shape.boundaries) == 1 and pen and pen.colour == INK and not pen.width and not shape.open
        arc = not isinstance(shape.boundaries[0], list)
        whole = whole and not (arc and not _is_round(shape.boundaries[0]) and (weight > 1 or any(pen.dots)))
        for place, (pattern, mode) in enumerate(fills):
            look = {"pattern": pattern, "mode": mode, "paint": FILLED}
            if whole and place == len(fills) - 1 and mode == tables.NORMAL:
                look |= {"paint": FILLED | OUTLINED, "weight": weight}
                look["style"] = _STYLES.get(pen.dots, 1) if weight == 1 else 1
                pen = None
            self.filled(shape, look)
        for edge in shape.boundaries if pen else []:
            self.line(Line(edge, pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=pen))

    def fills(self, fill):
        """The pattern and the way it's drawn, for each time that an area has to be filled."""
        if is_plain(fill):
            return [(atari.NO_DOTS if fill.colour == PAPER else atari.ALL_DOTS, tables.NORMAL)]
        if fill.colour == PAPER and fill.back != INK:
            return [(atari.NO_DOTS, tables.NORMAL)] if fill.back else []
        number, mode = _PATTERNS[fill.dots, bool(fill.back)]
        if fill.colour != PAPER:
            return [(number, mode)]
        # White dots on black are black ones in all the other places, over white.
        number, _ = _PATTERNS[fill.dots, False]
        return [(atari.NO_DOTS, tables.NORMAL), (number, tables.REVERSED)]

    def filled(self, shape, look):
        edges = shape.boundaries
        if len(edges) == 1 and not isinstance(edges[0], list):
            edge = parts.arc_of(edges[0]) if isinstance(edges[0], Outline) else edges[0]
            if edge and (isinstance(edges[0], Outline) or _is_round(edge)) and (places := self.round(edge)):
                self.add(raw.ARC, places, **look)
                return
        points = [self.flat(edge) for edge in edges]
        if not all(map(_is_near, points)):
            self.new.note("fill-lost: Areas that go far beyond the sheet were cut off")
            points = [geometry.clip_area(edge, (-FURTHEST, -FURTHEST, FURTHEST, FURTHEST)) for edge in points]
        for group in geometry.separate(points) if len(points) > 1 else [points]:
            self.polygon(geometry.join_holes(group) if len(group) > 1 else group[0], **look)

    def polygon(self, points, **look):
        corners = _corners(points)
        if len(corners) < 3:
            return
        if parts.is_box(corners):
            self.add(raw.BOX, (*map(min, *corners[::2]), *map(max, *corners[::2])), **look)
            return
        if len(corners) < MOST_CORNERS:
            self.add(raw.POLYGON, _closed(corners), **look)
            return
        for part in geometry.cut_up(corners, MOST_CORNERS - 1):
            if len(part := _corners(part)) > 2:
                self.add(raw.POLYGON, _closed(part), **{**look, "paint": FILLED})
        if look["paint"] & OUTLINED:
            self.run([*corners, corners[0]], style=look["style"], weight=look["weight"])

    # Texts.

    def text(self, shape):
        said = shape.text.rstrip()
        if not said.strip() or shape.height <= 0:
            return
        if shape.pen.colour == PAPER:
            self.new.note("text-lost: White words were left out, as ARCADE only has black ones")
            return
        height = self.long(shape.height) * letters.TALL / letters.KNOWN[letters.FONT].height
        if shape.length:
            room = self.long(shape.length) * LONGER * letters.TALL / letters.reach_of(said)
            if room < height:
                self.new.note("text-changed: A text has smaller letters, so that it isn't longer than it was")
                height = room
        height = max(1, _whole(height))
        place = self.place(shape.position)
        if not _is_near([place]) or height > FURTHEST:
            self.new.note("object-lost: Something too far from the sheet was left out")
            return
        angle, slant = math.degrees(shape.angle), math.degrees(shape.slant)
        if abs(angle - round(angle)) > 0.05:
            self.new.note("text-changed: A text is turned by a whole number of degrees")
        x, y = map(_whole, place)
        angle, slant = round(angle) % 360, max(-MOST_SLANT, min(MOST_SLANT, round(slant)))
        long, tall = letters.length_on_screen(said, height), _in_dots(0.75 * height)
        deep = _in_dots(height / 4) if letters.goes_below(said) else 0
        cos, sin = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        xs, ys = zip(*((a * cos - b * sin, a * sin + b * cos) for a in (0, long) for b in (-deep, tall)), strict=True)
        box = _in_reach(map(_whole, (x + min(xs), y - max(ys), x + max(xs), y - min(ys))))
        weight = min(THICK, max(1, round(shape.pen.weight)))
        values = 0, x, y, angle, slant, height, 0, weight, 0, 1, 0, 0, 0
        numbers = bytes(encode(said))
        self.records.append(Record(raw.TEXT, box, values, numbers + bytes(2 - len(numbers) % 2)))


def _spelled(original, same):
    """The drawing with other letters for the ones that the program has no shapes for."""
    changed = False

    def spell(shape):
        nonlocal changed
        if not isinstance(shape, Text) or all(map(letters.is_shown, shape.text)):
            return shape
        changed = True
        return replace(shape, text="".join(SPELLED.get(letter, letter) for letter in shape.text))

    def inside(item):
        if item.id in same:
            return item
        drawn = item.drawn and list(map(spell, item.drawn))
        children = [inside(child) for child in item.children]
        return replace(item, shapes=list(map(spell, item.shapes)), drawn=drawn, children=children)

    found = replace(original, objects=[*map(inside, original.objects)], symbols=[*map(inside, original.symbols)])
    return found if changed else original


def _group(records, new):
    """Some records as the members of a group."""
    words = sum(record.words for record in records) + raw.GROUP_SIZE
    if words > MOST_WORDS:
        new.note("group-changed: A group was too big, and came apart")
        return records
    members, left = 0, 0
    for record in records:
        if not left:
            members += 1
            left = record.inside if record.kind == raw.GROUP else record.words
        left = max(0, left - record.words)
    inside = [replace(record, values=(1, *record.values[1:])) if record.known else record for record in records]
    return [Record(raw.GROUP, _around(records), (0, words, members, 0, 0)), *inside]


def _moved(record, across, down):
    if not record.known:
        return record
    values, (left, top, right, low) = list(record.values), record.box
    if record.kind == raw.TEXT:
        values[1], values[2] = values[1] + across, values[2] + down
    elif record.kind != raw.GROUP:
        many = 2 if record.kind == raw.ARC else len(values) - raw.LOOK
        for place in range(raw.LOOK, raw.LOOK + many):
            values[place] += down if (place - raw.LOOK) % 2 else across
    return replace(record, box=(left + across, top + down, right + across, low + down), values=tuple(values))


def _around(records):
    left, top, right, low = zip(*(record.box for record in records), strict=True)
    return min(left), min(top), max(right), max(low)


def _single(value):
    """A number with only as many digits as the file has."""
    return struct.unpack(">f", struct.pack(">f", value))[0]


def _in_reach(box):
    return tuple(max(-0x8000, min(0x7FFF, value)) for value in box)


def _long(length):
    return length / UNIT


def _corners(points):
    """The corners of an area in whole units, without any that are the same as the one before."""
    whole = [tuple(map(_whole, point)) for point in points]
    return [point for point, before in zip(whole, [whole[-1], *whole], strict=False) if point != before]


def _closed(corners):
    return tuple(value for point in [*corners, corners[0]] for value in point)


def _is_round(edge):
    """Whether a curve goes all the way round."""
    return not isinstance(edge, Outline) and abs(edge.end - edge.start) >= math.tau * (1 - 1e-6)


def _in_dots(length):
    """A length in units without the part of a dot."""
    return length // DOT * DOT


def _whole(value):
    return math.floor(value + 0.5)


def _is_near(points):
    """Whether some places in units are near enough to the sheet for the numbers in a file."""
    return all(abs(value) <= FURTHEST for point in points for value in point)
