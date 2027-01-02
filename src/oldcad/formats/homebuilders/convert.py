"""Turns a Home Builders CAD project into a general drawing: its plan, with the heights of things written beside them."""

import math
from dataclasses import replace

from oldcad.formats.homebuilders import letters, tables
from oldcad.formats.homebuilders.document import INCH
from oldcad.model import drawing
from oldcad.model.buildings import Opening, Roof, Wall
from oldcad.model.shapes import Area, Dimension, Fill, Line, Lines, Pen, Place, Reference, Text, named
from oldcad.shared.walls import as_drawn

PROGRAM = "Home Builders CAD"
LEVEL = 110 * INCH  # how much of the height the program shows at a time, starting from 0
HIGHEST = 50  # levels
DOT_HIGH = 16 / 7  # inches, that a dot of a letter is in the view that a project opens with
DOT_WIDE = 1
LETTER_HEIGHT = letters.TALL * DOT_HIGH
LETTER_WIDTH = letters.WIDTH * DOT_WIDE
STROKE = 1.5  # inches across the lines of a letter
CLOSE = 2  # units that an opening can be off the line of its wall
BARS = {
    **{code: ("wall", name, tables.SOLID) for code, name in tables.WALLS.items()},
    **{code: ("wall", name, tables.STIPPLE) for code, name in tables.FOUNDATIONS.items()},
    **{code: ("footer", name, tables.STIPPLE) for code, name in tables.FOOTERS.items()},
    **{code: ("rail", name, tables.SOLID) for code, name in tables.RAILS.items()},
    **{code: ("lumber", name, tables.SOLID) for code, name in tables.LUMBER.items()},
}


def convert(document):
    return _Converter(document).drawing()


def place_of(x, y):
    """Where something is in the drawing, which goes up from the top of the plan."""
    return x / INCH, -y / INCH


def across(record):
    """Which way a thickness goes from the line that a record has, as a length of 1. It's to the right of an upright one."""
    (x, y), (right, bottom) = record.start, record.end
    long = math.dist((x, y), (right, bottom))
    if not long or x == right:
        return (1, 0) if long else (0, 1)
    return (y - bottom) / long, (right - x) / long


def corners_of(record, size=None):
    """The corners of something with a thickness, in the units of the file."""
    size = record.size if size is None else size
    (x, y), (right, bottom), (a, b) = record.start, record.end, across(record)
    return [(x, y), (right, bottom), (right + a * size, bottom + b * size), (x + a * size, y + b * size)]


def level_of(record):
    """Which part of the height something is in. 0 is the one that a project opens with."""
    if record.low <= LEVEL and record.high >= 0:
        return 0
    return min(HIGHEST, record.low // LEVEL) if record.low > 0 else max(-HIGHEST, record.high // LEVEL)


def words_of(label):
    return label.words.decode("latin-1").rstrip("\r\n")


class _Converter:
    def __init__(self, document):
        self.document = document
        self.labels = {label.number: label for label in reversed(document.labels or ())}
        self.corners = {}
        for record in document.corners or ():
            self.corners.setdefault(record.code, []).append(record)
        self.parts = {}  # the numbers of their symbols, by their codes
        self.places = {id(record): place for place, record in enumerate(document.records)}
        self.lost = {}

    def lose(self, text):
        self.lost[text] = self.lost.get(text, 0) + 1

    def drawing(self):
        groups = self.groups()
        levels = sorted({level_of(group[0]) for group in groups}) or [0]
        shown = 0 if 0 in levels else levels[0]
        layers = {level: number for number, level in enumerate(levels, 1)}
        walls = [record for record in self.document.records if self.is_wall(record)]
        holes, objects, inside = {}, [], {}
        for group in groups:
            item = self.object(group, layers[level_of(group[0])])
            wall = self.wall_of(group[0], walls) if group[0].code == tables.CUT else None
            if wall is None:
                objects.append(item)
                continue
            holes.setdefault(id(wall), []).append(group)
            inside.setdefault(id(wall), []).append(replace(item, layer=None))
        for item in objects:
            record = item.source[0]
            if id(record) in holes:
                self.cut(item, record, holes[id(record)])
                item.children = inside[id(record)]
        objects.sort(key=_order)
        new = drawing.Drawing(
            PROGRAM,
            objects,
            "in",
            tables.WHITE,
            layers={
                number: drawing.Layer(
                    number, tables.INK, _level_name(level) if len(levels) > 1 else "", visible=level == shown
                )
                for level, number in layers.items()
            },
            palette=tables.PALETTE,
            problem=self.document.problem,
            source=self.document,
        )
        new.symbols = [self.symbol(code, number) for code, number in self.parts.items()]
        self.notes(new)
        return new

    def notes(self, new):
        if len(new.layers) > 1:
            new.note(
                "unit-changed: The program shows 110 inches of the height at a time, so what's above or below is on hidden layers"
            )
        if self.parts:
            new.note("group-info: The parts from the program's library are plain shapes of about the same size")
        for text, count in self.lost.items():
            new.note(text, count=count)

    # Which records belong together.

    def groups(self):
        """The records, with the few that are one thing together."""
        records, found, place = self.document.records, [], 0
        while place < len(records):
            record, after = records[place], records[place + 1] if place + 1 < len(records) else None
            count = 2 if after and self.is_pair(record, after) else 1
            other = records[place + 2] if count == 2 and place + 2 < len(records) else None
            if other and record.code == tables.CUT and after.code in tables.HINGED and other.code in tables.HINGED:
                count = 3  # a doorway with two leaves
            found.append(tuple(records[place : place + count]))
            place += count
        return found

    def is_pair(self, one, two):
        if one.code == tables.CUT:
            return two.code in tables.IN_WALLS
        if one.code in tables.FREE:
            return two.code == one.code + 1 and two.host == one.number
        return one.code == tables.DIMENSION_LINE and two.code == tables.DIMENSION

    def is_wall(self, record):
        return BARS.get(record.code, ("",))[0] == "wall" and record.start != record.end

    def wall_of(self, cut, walls):
        """The wall that an opening is in. What the file says about that is often wrong, so it goes by the place."""
        found = [wall for wall in walls if _is_in(cut, wall)]
        return next((wall for wall in found if wall.number == cut.host), found[0] if found else None)

    # What they are.

    def object(self, group, layer):
        record = group[0]
        item = drawing.Object(self.places[id(record)] + 1, "part", layer, source=group)
        code = record.code
        if code in BARS:
            item.word, item.name, fill = BARS[code]
            item.shapes = [Area([self.edge(corners_of(record))], fill)]
            if self.is_wall(record):
                item.trade = self.wall(record)
        elif code in tables.AREAS:
            item.word, item.name, fill = tables.AREAS[code]
            item.shapes = self.area(record, fill)
        elif code in tables.LINES:
            item.word, colour = tables.LINES[code]
            item.shapes = [Line([place_of(*record.start), place_of(*record.end)], Pen(colour=colour))]
            if len(group) > 1:
                self.dimension(item, *group)
        elif code == tables.CUT:
            self.opening(item, group)
        elif code == tables.ROOF:
            self.roof(item, record)
        elif code in tables.COUNTERS:
            item.word, item.name = "counter", tables.COUNTERS[code]
            item.shapes = [Line(self.edge(corners_of(record)), Pen(dots=tables.DASHES, colour=tables.INK), True)]
        elif code in tables.COVERINGS:
            item.word, item.name = "covering", tables.COVERINGS[code]
            if code in tables.SHOWN:
                item.shapes = [self.dashed(record, tables.SHOWN[code])]
        elif code == tables.SURVEY:
            item.word, item.shapes = "survey", [self.dashed(record, tables.PALE)]
        elif code == tables.LABEL:
            self.label(item, record)
        elif code == tables.DIMENSION:
            item.word, item.shapes = "dimension", [self.size(record)]
        elif code in tables.PARTS or code in tables.HINGED:
            self.part(item, record)
        else:
            self.lose("group-lost: A part that oldcad doesn't know is only a line")
            if record.start != record.end:
                item.shapes = [Line([place_of(*record.start), place_of(*record.end)], tables.PEN)]
        self.heights(item, record)
        return item

    def heights(self, item, record):
        """How far up it is, which a plan doesn't show."""
        if item.word in ("text", "line", "dimension", "wiring") or record.low == record.high == 0:
            return
        for name, value in (("bottom", record.low), ("top", record.high)):
            item.attributes[name] = drawing.Attribute(value / INCH, "length", "in")

    def edge(self, corners):
        return [place_of(*corner) for corner in corners]

    def dashed(self, record, colour):
        return Line([place_of(*record.start), place_of(*record.end)], Pen(dots=tables.DASHES, colour=colour))

    def wall(self, record):
        """Where the middle of a wall is, and how high it is."""
        (a, b), half = across(record), record.size / 2
        ends = [place_of(x + a * half, y + b * half) for x, y in (record.start, record.end)]
        return Wall(*ends, record.size / INCH, (record.high - record.low) / INCH)

    def area(self, record, fill):
        if record.code not in tables.FREE:
            (x, y), (right, bottom) = record.start, record.end
            edge = [(x, y), (right, y), (right, bottom), (x, bottom)]
            return [Area([self.edge(edge)], fill)] if x != right and y != bottom else []
        rows = self.corners.get(record.turn, ())
        x, y = record.start
        edge = [(x, y), *((x + row.numbers[3], y + row.numbers[4]) for row in rows[:1])]
        # The first of the other rows has the same corner as that.
        edge += [(x + row.numbers[1], y + row.numbers[2]) for row in rows[1:]]
        edge = [point for place, point in enumerate(edge) if not place or point != edge[place - 1]]
        if len(edge) < 3:
            missing = "the .CUSTOM file, which isn't beside it" if self.document.corners is None else "its file"
            self.lose(f"fill-changed: The corners of an area aren't in {missing}")
            return []
        return [Area([self.edge(edge)], fill)]

    def roof(self, item, record):
        """One slope, with the ridge along its first side. The size is how far it reaches on either side of that."""
        item.word, item.name = "roof", "one slope of a roof"
        pen = Pen(dots=tables.DASHES, colour=tables.PALE)
        item.shapes = [Line(self.edge(corners_of(record)), pen, True)]
        long = math.dist(record.start, record.end) / INCH
        if not long or not record.size:
            return
        # From the eaves, the ridge is on the left if it's seen from the end where the corner is.
        ridge, eaves = corners_of(record)[:2], corners_of(record)[:1:-1]
        first, last = eaves if record.size > 0 else eaves[::-1]
        if across(record) == (1, 0) and record.end[1] > record.start[1]:
            first, last = last, first
        wide = abs(record.size) / INCH
        angle = math.atan2(first[1] - last[1], last[0] - first[0])
        pitch = math.atan2((record.high - record.low) / INCH, wide)
        item.trade = Roof("lean-to", place_of(*first), long, wide, pitch, angle, record.low / INCH)
        item.attributes["ridge"] = drawing.Attribute([place_of(*point) for point in ridge], "points")

    # Doors and windows.

    def opening(self, item, group):
        """A hole in a wall, and what's in it. The program clears the hole first, along with any floor there."""
        cut, *parts = group
        item.word, item.name = "opening", "opening"
        item.shapes = [Area([self.edge(corners_of(cut))], Fill(tables.PAPER))]
        for record in parts:
            part = drawing.Object(0, "")
            self.part(part, record)
            item.word, item.name = part.word, part.name
            item.shapes += part.shapes

    def part(self, item, record):
        """A door that's open, or something from the library."""
        if record.code in tables.HINGED:
            item.word, item.name = "door", tables.HINGED[record.code]
            item.shapes = [Area([self.edge(corners_of(record))], tables.SOLID)]
            return
        part = tables.PARTS[record.code]
        item.word, item.name = part.kind, part.name
        target = self.parts.setdefault(record.code, len(self.document.records) + 1 + len(self.parts))
        place = Place.at(place_of(*record.start), angle=math.radians(record.turn))
        item.shapes = [Reference(part.name, place, target)]

    def symbol(self, code, number):
        part = tables.PARTS[code]
        return drawing.Object(number, "symbol", name=part.name, shapes=list(part.shapes), source=code)

    def cut(self, item, record, groups):
        """Leave the holes out of a wall."""
        long = math.dist(record.start, record.end)
        holes = []
        for cut, *parts in groups:
            start, end = sorted(_along(record, point) for point in (cut.start, cut.end))
            start, end = max(0, start), min(long, end)
            if start >= end:
                continue
            holes.append((start, end))
            codes = [tables.HINGED.get(part.code) or tables.PARTS[part.code].kind for part in parts]
            kind = "opening" if not codes else "window" if "window" in codes else "door"
            sizes = (start, end - start, cut.high - cut.low, max(0, cut.low - record.low))
            hole = Opening(kind, *(value / INCH for value in sizes))
            leaves = [Area([self.edge(corners_of(part))]) for part in parts if part.code in tables.HINGED]
            if kind == "door":
                hole.opens = next((tables.PARTS[part.code].opens for part in parts if part.code in tables.PARTS), "")
                hole = as_drawn(item.trade, hole, leaves, 1)
            item.trade.openings.append(hole)
        edges, reached = [], 0
        for start, end in [*sorted(holes), (long, long)]:
            if start > reached:
                edges.append((reached, start))
            reached = max(reached, end)
        (x, y), (right, bottom) = record.start, record.end
        way, (a, b) = ((right - x) / long, (bottom - y) / long), across(record)
        shape, item.shapes = item.shapes[0], []
        for start, end in edges:
            corners = [(start, 0), (end, 0), (end, record.size), (start, record.size)]
            edge = [(x + way[0] * far + a * up, y + way[1] * far + b * up) for far, up in corners]
            item.shapes.append(replace(shape, boundaries=[self.edge(edge)]))

    # Words.

    def words(self, words, record):
        x, y = place_of(*record.start)
        # The places of its dots are in the middle of them.
        at = x + DOT_WIDE / 2, y + DOT_HIGH / 2
        long = letters.length(words) * LETTER_WIDTH
        pen = Pen(width=STROKE, colour=tables.PALE)
        return Text(at, words, letters.FONT, LETTER_HEIGHT, LETTER_WIDTH, proportional=False, length=long, pen=pen)

    def label(self, item, record):
        item.word = "text"
        label = self.labels.get(record.number)
        if label is None:
            missing = "in the .TEXT file, which isn't beside it" if self.document.labels is None else "in its file"
            self.lose(f"text-lost: The words of a label aren't {missing}")
            return
        words = words_of(label)
        if words.strip():
            item.shapes = [self.words(words, record)]

    def size(self, record):
        feet, inches = divmod(record.size, 12)
        return self.words(f" {feet} ft {inches} in.", record)

    def dimension(self, item, line, size):
        """A line with its length written in the middle of it. The length is a number of its own, in inches."""
        ends = item.shapes[0].places
        text = self.size(size)
        pen = Pen(colour=tables.PALE)
        item.drawn, item.worked_out = [text], True
        long = math.dist(*ends)
        if long:
            # There's no line behind the words.
            way = [(b - a) / long for a, b in zip(*ends, strict=True)]
            item.drawn = [Lines(_around(ends, way, long, text), pen), text]
        if abs(long - size.size) < 1:
            item.shapes = [Dimension("aligned", named(("first", "second"), ends), pen=pen)]
        else:
            item.shapes, item.drawn, item.worked_out = item.drawn, None, False


def _around(ends, way, long, text):
    """The two parts of a line on either side of a text, or all of it if there's none in the way."""
    (x, y), _ = ends
    low = text.position[0] - 0.5, text.position[1] - 2 * DOT_HIGH
    box = *low, low[0] + text.length + DOT_WIDE, low[1] + 9 * DOT_HIGH
    start, end = 0, long
    for axis, origin in enumerate((x, y)):
        if abs(way[axis]) < 1e-9:
            if not box[axis] <= origin <= box[axis + 2]:
                return [ends]
            continue
        near, far = sorted((box[axis + side] - origin) / way[axis] for side in (0, 2))
        start, end = max(start, near), min(end, far)
    if start >= end:
        return [ends]

    def at(far):
        return x + way[0] * far, y + way[1] * far

    return [[at(a), at(b)] for a, b in ((0, start), (end, long)) if b > a]


def _along(wall, point):
    """How far along the line of a wall a point is."""
    (x, y), (right, bottom) = wall.start, wall.end
    return ((point[0] - x) * (right - x) + (point[1] - y) * (bottom - y)) / math.dist(wall.start, wall.end)


def _is_in(cut, wall):
    """Whether an opening is on the line of a wall, and between its ends."""
    (x, y), (a, b) = wall.start, across(wall)
    off = max(abs((px - x) * a + (py - y) * b) for px, py in (cut.start, cut.end))
    if off > CLOSE or cut.low >= wall.high or max(cut.high, cut.low + 1) <= wall.low:
        return False
    start, end = sorted(_along(wall, point) for point in (cut.start, cut.end))
    return start < math.dist(wall.start, wall.end) and end > 0


def _order(item):
    """When the program draws something. Areas are first, and a hole hides the lines and walls that go through it."""
    code = item.source[0].code
    if code in tables.AREAS:
        return 0
    if code in tables.PARTS or code in tables.COUNTERS or item.word in ("text", "dimension"):
        return 3
    return 2 if code == tables.CUT or item.children else 1


def _level_name(level):
    return f"{level * 110} to {(level + 1) * 110} in"
