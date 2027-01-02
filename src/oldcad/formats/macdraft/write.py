"""Turns a general drawing into a MacDraft 1.2 file.

A drawing that came from one keeps its settings, and whatever hasn't changed keeps its records.
"""

import math
import struct
from dataclasses import replace

from oldcad.formats.macdraft import document as raw
from oldcad.formats.macdraft import own as dimensions
from oldcad.formats.macdraft import tables
from oldcad.formats.macdraft.convert import TO_CORNER, convert, smooth
from oldcad.formats.macdraft.document import Document, Record
from oldcad.model.drawing import UNITS, FormatError
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Fill, Line, Outline, Pen, Text
from oldcad.shared import curves, native, parts
from oldcad.shared.macfile import MacFile
from oldcad.shared.simplify import DOT, Limits, simplify

FURTHEST = 32767  # steps, or 576ths of an inch on paper
MARGIN = 0.5  # inches around a drawing whose place on the paper isn't known
MOST_POINTS = 1000
MOST_LETTERS = 255
CLOSE = 1e-6  # of the size of something, for numbers that are the same
OFF = 1.5  # points that the end of an arc can be away from where it should be
LABEL_HIGH, LABEL_LEFT = 18, 3  # points, for the box of a label
LINE = 16 / 9  # from one line of text to the next, in heights of capitals
DOWN = 7 / 12  # how far the letters of a text go under it, in sizes


def keeps(thing):
    """Whether something odd can stay: a pen with a pattern, or a shape that's just what the program makes."""
    if isinstance(thing, Pen):
        return bool(tables.pattern_of(thing.name))
    if isinstance(thing, Outline):
        return bool(parts.box_of(thing) or slice_of(thing))
    if isinstance(thing, Bezier):
        return bool(corners_of(thing))
    if isinstance(thing, Ellipse):
        turn = math.degrees(thing.angle)
        return abs(thing.end - thing.start) >= math.tau * (1 - CLOSE) and abs(turn - round(turn)) < 0.01
    return False


def slice_of(outline):
    """The arc of a slice of a circle, if that's what it is."""
    arc = parts.arc_of(outline)
    if not arc or abs(arc.radii[0] - arc.radii[1]) > max(arc.radii) * CLOSE:
        return None
    return Arc(arc.centre, arc.radii[0], arc.start + arc.angle, arc.end + arc.angle, arc.pen)


def corners_of(curve):
    """The corners of the polygon that the program would make a curve from."""
    points = curve.points
    if curve.degree != 3 or len(points) < 10 or len(points) % 3 != 1:
        return None
    found = [
        tuple(a + (b - a) / TO_CORNER for a, b in zip(points[place], points[place + 1], strict=True))
        for place in range(0, len(points) - 1, 3)
    ]
    size = max(max(axis) - min(axis) for axis in zip(*points, strict=True))
    same = zip(points, smooth(found, curve.pen).points, strict=True)
    return found if all(math.dist(a, b) <= size * 1e-4 for a, b in same) else None


LIMITS = Limits(
    program="MacDraft",
    unit="",  # it can have a few, and a drawing has one of them before this is used
    shapes=(Line, Arc, Area, Text),
    styles=((), (1, 1)),
    palette=tables.COLOURS,
    paper=(255, 255, 255),
    fills=tuple(tables.fill(number) for number in range(1, len(tables.PATTERNS))),
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="mac_roman",
    length_of=len,
    line_spacing=LINE,
    points=MOST_POINTS,
    turned_arcs=False,
    turned_text=(0, 90, 180, 270),
    slants=(0, tables.SLANT),
    mirrored_text=True,
    underlines=True,
    bold=True,
    wide_pens=True,
    ends=True,
    groups=True,
    keeps=keeps,
)
OWN_UNITS = {"in": tables.FRACTIONS, "ft": tables.DECIMAL_FEET, "mm": tables.METRIC}


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    original = native.given_back(original, Document)
    source, before, same = original.source, None, set()
    if isinstance(source, Document):
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        # Another scale or sheet needs a new file.
        settings = [(one.unit, one.front, [layer.scale for layer in one.layers.values()]) for one in (before, original)]
        if settings[0] != settings[1] or source.problem:
            source = None
    else:
        source = None
    if source:
        were = {item.id: item for item in before.objects}
        same = {item.id for item in original.objects if were.get(item.id) == item}
    own = original.program == "MacDraft"
    plain = replace(original, objects=[_plain(item, own) if item.id not in same else item for item in original.objects])
    patterns = source.patterns if source else tables.PATTERNS
    paper = _Paper(original, source)
    fills = tuple(tables.fill(number, patterns) for number in range(1, len(patterns)))
    limits = replace(LIMITS, unit=paper.unit, fills=fills)
    limits.keeps = lambda thing: paper.measures(thing) if isinstance(thing, Dimension) else keeps(thing)
    notes = []
    if any(isinstance(shape, Dimension) for item in plain.everything() for shape in item.shapes):
        if not source:
            # What its own say depends on the scale, and that on how big everything else is.
            trial = simplify(plain, replace(limits, keeps=keeps), same=same)
            paper.fit(trial, original)
            notes = [note for note in trial.notes if note.code == "scale-changed"]
        plain = dimensions.remade(plain, same, paper)
    new = simplify(plain, limits, same=same)
    paper.fit(new, original)
    new.notes[:0] = [note for note in notes if note not in new.notes]
    builder = _Builder(new, paper, patterns, own)
    records = builder.objects(new.objects, same)
    if source:
        return replace(source, records=records).to_bytes(), new.notes
    made = Document(paper.settings(), records, raw.END, MacFile.new("Drawing", raw.MAC_TYPE, raw.CREATOR, b""))
    return made.to_bytes(), new.notes


def _plain(item, own):
    """An object whose pens with a pattern are black, as the grey is only how they look."""
    shapes = []
    for shape in item.shapes:
        pen = getattr(shape, "pen", None)
        if pen and tables.pattern_of(pen.name):
            shape = replace(shape, pen=replace(pen, colour=tables.BLACK if own else pen.colour))
        shapes.append(shape)
    return replace(item, shapes=shapes, children=[_plain(child, own) for child in item.children])


class _Paper:
    """The unit, the scale and the size of the sheet, and where the drawing goes on that."""

    def __init__(self, original, source):
        self.source = source
        self.offset = 0, 0
        unit = original.unit if original.unit in UNITS else "mm"
        self.unit = unit if unit in OWN_UNITS else "ft" if unit in ("yd", "mi") else "mm"
        self.kind = OWN_UNITS[self.unit]
        self.step = UNITS[unit] / UNITS[self.unit]  # how long a unit of the drawing is in that
        self.code = None
        if source:
            self.use(source.scale)
            self.size = source.number(raw.WIDTH), source.number(raw.HEIGHT)
            return
        if self.unit == "in" and dimensions.has_decimals(original):
            self.kind = tables.DECIMAL_INCHES
        known = {layer.scale for layer in original.layers.values() if layer.scale}
        known |= {view.scale for view in original.views.values()} if original.front else set()
        # What's in a view gets the size that it is on the sheet.
        self.wanted = 1 if original.front and original.views else known.pop() if len(known) == 1 else None
        if self.wanted:
            self.use(self.nearest(self.wanted))

    def use(self, code):
        self.code, self.scale = code, tables.SCALES[code]
        self.kind = code & 3
        self.steps = 1 / self.scale.step(self.unit)
        self.inch = self.scale.ratio * UNITS["in"] / UNITS[self.unit]  # how long one on the paper is
        self.point = self.inch / 72

    def nearest(self, ratio):
        """The code for a scale that's just as small, or the next one, which can be in another unit."""
        good = {code: scale for code, scale in tables.SCALES.items() if code & 3 == self.kind}
        good = {code: scale for code, scale in good.items() if code not in tables.SHOWN_AS_HALF}
        exact = [code for code, scale in good.items() if math.isclose(scale.ratio, ratio, rel_tol=1e-6)]
        small = [code for code, scale in good.items() if scale.ratio >= ratio]
        return (exact or sorted(small, key=lambda code: good[code].ratio) or [max(good, key=lambda c: good[c].ratio)])[
            0
        ]

    def fit(self, new, original):
        """Choose the scale, if there isn't one, and the size of the sheet."""
        if self.source:
            return
        box = _around(new.objects) or (0, 0, 0, 0)
        needed = [box[2] - box[0], box[3] - box[1]]
        room = [length / tables.PAGE_UNITS - 2 * MARGIN for length in tables.PAGE]
        if not self.code:
            inch = UNITS["in"] / UNITS[self.unit]
            least = max(need / inch / length for need, length in zip(needed, room, strict=True))
            self.use(self.nearest(1 if 0.02 < least <= 1 or not least else least))
        elif not math.isclose(self.scale.ratio, self.wanted, rel_tol=1e-6):
            new.note(
                f"scale-changed: MacDraft doesn't have the scale 1:{self.wanted:g}, so it's at 1:{self.scale.ratio:g}"
            )
        self.wanted = self.scale.ratio
        size = [length / 25.4 for length in original.millimetres] if original.millimetres else [0, 0]
        most = tables.MOST_PAPER / tables.PAGE_UNITS
        if max(needed) > (most - 2 * MARGIN) * self.inch:
            self.use(self.nearest(max(needed) / (most - 2 * MARGIN) * UNITS[self.unit] / UNITS["in"]))
            new.note("scale-changed: It was too big for the paper at its own scale, so it has another")
            if max(needed) > most * self.inch:
                raise FormatError("The drawing is too big for MacDraft")
        size = [min(length, most) for length in size]
        inside = min(box[:2]) >= -self.point
        inside = inside and all(
            high <= length * self.inch + self.point for high, length in zip(box[2:], size, strict=True)
        )
        if not inside:
            size = [max(length, need / self.inch + 2 * MARGIN) for length, need in zip(size, needed, strict=True)]
        pages = zip(size, tables.PAGE, strict=True)
        self.pages = [max(1, math.ceil(length * tables.PAGE_UNITS / page - 0.01)) for length, page in pages]
        self.size = [
            min(tables.MOST_PAPER, number * page) for number, page in zip(self.pages, tables.PAGE, strict=True)
        ]
        if not inside:
            # Everything goes in the middle.
            middle = [(low + high) / 2 for low, high in zip(box[:2], box[2:], strict=True)]
            sheet = [length / tables.PAGE_UNITS * self.inch / 2 for length in self.size]
            self.offset = tuple(half - place for half, place in zip(sheet, middle, strict=True))
            if original.millimetres:
                new.note("place-changed: Everything was moved to be on the paper")
        height = self.size[1] / tables.PAGE_UNITS * self.inch
        if inside:
            # The window opens at the top of the sheet, which can be higher than before.
            self.offset = 0, height - size[1] * self.inch
        # It keeps to whole steps, and with it the lengths between them.
        across, up = (round(value * self.steps) for value in (self.offset[0], height - self.offset[1]))
        self.offset = across / self.steps, height - up / self.steps

    def measures(self, shape):
        """Whether the program would show a dimension just like this, which can still be in the unit of the drawing."""
        if not self.code or shape.kind != "linear" or len(shape.places) != 2 or shape.radius:
            return False
        sizes = [1] if self.step == 1 or not shape.text else [1, self.step]
        return any(
            self.shows(replace(shape, points=[tuple(value * size for value in point[:2]) for point in shape.places]))
            for size in sizes
        )

    def shows(self, shape):
        unit = 0 if not shape.text else self.metric_unit(shape)
        # The program garbles most metric lengths that aren't whole.
        garbled = self.kind == tables.METRIC and not self.source and "." in self.label(shape, unit or 0)
        return unit is not None and not garbled

    def metric_unit(self, shape):
        """Which of its units gives a dimension the text that it has, or None if none does."""
        return next((unit for unit in range(4) if self.label(shape, unit).strip() == shape.text.strip()), None)

    def label(self, shape, unit):
        settings = self.source.settings if self.source else self.settings()
        return tables.length_shown(
            math.dist(*[[round(value * self.steps) for value in point[:2]] for point in shape.places]),
            self.code,
            self.look(shape).places,
            settings[raw.SHOWS_FEET],
            settings[raw.SHOWS_INCHES],
            unit,
        )

    def look(self, shape):
        return shape.style if isinstance(shape.style, tables.Label) else tables.Label()

    def settings(self):
        """The settings of a new drawing."""
        found = bytearray(raw.START)
        for place, known in tables.KNOWN.items():
            data = bytes.fromhex(known)
            found[place : place + len(data)] = data
        numbers = tables.ratio(self.scale)
        metric, feet = self.kind == tables.METRIC, self.kind == tables.DECIMAL_FEET
        words = {raw.SCALE: self.code, raw.METRIC: metric, raw.SCALE_NUMBER + 2: self.code >> 2}
        words[raw.FRACTIONS] = self.kind == tables.FRACTIONS
        words[raw.SCALE_NUMBER] = self.kind
        size, pages = getattr(self, "size", tables.PAGE), getattr(self, "pages", (1, 1))
        words |= {raw.WIDTH: size[0], raw.HEIGHT: size[1], raw.PAGES: pages[0], raw.PAGES + 2: pages[1]}
        for place in (raw.RATIO, *raw.RULERS):
            words |= {place: numbers[0], place + 2: numbers[1]}
        for place, value in words.items():
            struct.pack_into(">H", found, place, value)
        found[raw.SHOWS_FEET], found[raw.SHOWS_INCHES] = 1, not feet
        for place in raw.RULERS:
            data = bytes.fromhex(tables.RULER)
            found[place + 4 : place + 4 + len(data)] = data
        return bytes(found)


class _Builder:
    """Makes the records of a file."""

    def __init__(self, new, paper, patterns, own):
        self.behind = Fill(tables.WHITE) if own else None  # the program's own texts hide what's under them
        self.new, self.paper, self.patterns = new, paper, patterns
        self.steps, self.code = paper.steps, paper.code
        self.on_paper = tables.PAGE_UNITS / paper.inch
        self.height = paper.size[1] / tables.PAGE_UNITS * paper.inch

    def at(self, point):
        """How far down and across a point is from the top left corner, in the drawing's unit."""
        return self.height - point[1] - self.paper.offset[1], point[0] + self.paper.offset[0]

    def objects(self, items, same=()):
        """The records for objects that have been cut down to what there is, or are the same as before."""
        made, last = [], None
        for item in items:
            if item.id in same:
                made += item.source if isinstance(item.source, list) else [item.source]
                last = None
                continue
            if item.children:
                made += self.group(item)
                last = None
                continue
            for shape in item.shapes:
                if _is_around(shape, last):
                    # The program's slices have the area and the line in one.
                    made[-1:] = self.arc(shape, last.fill)
                    last = None
                    continue
                made += self.shape(shape)
                last = shape
        return made

    def group(self, item):
        made = self.objects([replace(item, children=[]), *item.children])
        if not made:
            return []
        tops, lefts, bottoms, rights = zip(*(record.page_box for record in made), strict=True)
        page = min(tops), min(lefts), max(bottoms), max(rights)
        box = [round(value / self.on_paper * self.steps) for value in page]
        size = struct.pack(">I2h", 0, *_whole((box[2] - box[0], box[3] - box[1])))
        return [Record(self.record(raw.GROUP, (0, 0), box, page, size, Pen()).data, made)]

    def record(self, kind, position, box, page, more=b"", pen=None, fill=None, flags=0, turn=0):
        """A record whose place and box are in steps down and across, and its box on the page in 576ths of an inch."""
        weight, ink, dashed = self.pen(pen)
        inside = self.fill(fill)
        look = kind | weight >> 1, (weight & 1) << 7 | ink << 1 | inside >> 5, (inside & 31) << 3 | 2
        flags |= raw.DASHED * dashed
        data = bytes(8) + struct.pack(">6BH", *look, flags, self.code, self.code, turn)
        return Record(data + struct.pack(">4h2h4x4h", *_whole(page), *_whole(position), *_whole(box)) + more)

    def pen(self, pen):
        """The numbers of its width and its pattern, and whether it has dashes."""
        if not pen:
            return 0, tables.NOTHING, False
        points = (pen.width or pen.weight * DOT) / tables.POINT
        weight = min(range(len(tables.WEIGHTS)), key=lambda number: abs(tables.WEIGHTS[number] - points))
        if abs(tables.WEIGHTS[weight] - points) > 0.5:
            self.new.note("width-changed: A line has the nearest width there is")
        ink = tables.pattern_of(pen.name)
        if not ink:
            ink = tables.PLAIN_WHITE if pen.colour.rgb == tables.WHITE.rgb else tables.PLAIN_BLACK
        return weight, ink, any(pen.dashes)

    def fill(self, fill):
        if not fill:
            return tables.NOTHING
        if fill.dots:
            return self.patterns.index(tuple(fill.dots), 1)
        return tables.PLAIN_WHITE if fill.colour.rgb == tables.WHITE.rgb else tables.PLAIN_BLACK

    # The shapes.

    def shape(self, shape):
        if isinstance(shape, Text):
            return self.text(shape)
        if isinstance(shape, Dimension):
            return self.dimension(shape)
        if isinstance(shape, Area):
            [edge] = shape.boundaries
            return self.edge(edge, shape.pen, shape.fill, not shape.open)
        return self.edge(shape, shape.pen, None, getattr(shape, "closed", False))

    def edge(self, edge, pen, fill, closed):
        if isinstance(edge, list):
            return self.line(edge, pen, fill, closed)
        if isinstance(edge, Line):
            return self.line(edge.points, pen, fill, closed, edge.ends)
        if isinstance(edge, Bezier):
            return self.line(corners_of(edge), pen, fill, True, kind=raw.SMOOTHED)
        if isinstance(edge, Outline):
            if (arc := slice_of(edge)) is not None:
                found = self.arc(replace(arc, pen=None), fill) if fill else []
                if pen:
                    # The program never draws the straight sides of one, so they're lines of their own.
                    ends = [
                        arc.radius * math.cos(angle) + 1j * arc.radius * math.sin(angle)
                        for angle in (arc.start, arc.end)
                    ]
                    x, y = arc.centre[:2]
                    sides = [(x + ends[0].real, y + ends[0].imag), (x, y), (x + ends[1].real, y + ends[1].imag)]
                    found += [*self.arc(replace(arc, pen=pen), None), *self.line(sides, pen, None, False)]
                return found
            *box, across, up = parts.box_of(edge)
            corner = struct.pack(">2h", *_whole((2 * up * self.steps, 2 * across * self.steps)))
            return [self.boxed(raw.ROUNDED, box, pen, fill, 0, corner)]
        if isinstance(edge, Ellipse):
            (x, y), (across, up) = edge.centre[:2], edge.radii
            turn = round(-math.degrees(edge.angle)) % 360
            return [self.boxed(raw.OVAL, (x - across, y - up, x + across, y + up), pen, fill, turn)]
        if abs(edge.end - edge.start) >= math.tau * (1 - CLOSE):
            return [self.circle(edge, pen, fill)]
        if fill:
            # Only a slice can be filled, and this goes straight from one end to the other.
            points = curves.flatten(edge, self.paper.point / 20)
            return self.line(points, pen, fill, True)
        return self.arc(edge, None)

    def boxed(self, kind, box, pen, fill, turn=0, more=b""):
        (top, left), (bottom, right) = self.at((box[0], box[3])), self.at((box[2], box[1]))
        down, across = (round(value * self.steps) for value in (top, left))
        size = [round(value * self.steps) - start for value, start in ((bottom, down), (right, across))]
        page = top, left, bottom, right
        if turn:
            middle, angle = ((left + right) / 2, (top + bottom) / 2), math.radians(turn)
            page = _hull([_turned(x, y, middle, angle) for x in (left, right) for y in (top, bottom)])
        return self.record(kind, (down, across), (0, 0, *size), self.page(page), more, pen=pen, fill=fill, turn=turn)

    def page(self, box):
        return [round(value * self.on_paper) for value in box]

    def circle(self, arc, pen, fill):
        down, across = self.at(arc.centre)
        size = round(arc.radius * self.steps)
        page = down - arc.radius, across - arc.radius, down + arc.radius, across + arc.radius
        where = round(down * self.steps), round(across * self.steps)
        # The two places that the mouse was at.
        more = struct.pack(">4h", 0, 0, *_whole((0, size)))
        return self.record(raw.CIRCLE, where, (-size, -size, size, size), self.page(page), more, pen=pen, fill=fill)

    def arc(self, arc, fill):
        """Part of a circle, which the program draws from one whole degree to another."""
        start, end = max(arc.start, arc.end), min(arc.start, arc.end)  # it goes clockwise here
        first, last = (round(90 - math.degrees(angle)) for angle in (start, end))
        rough = [math.radians(90 - angle) for angle in (first, last)]
        apart = max(abs(a - b) for a, b in zip(rough, (start, end), strict=True)) * arc.radius
        if first == last or apart > OFF * self.paper.point:
            self.new.note("curve-changed: An arc became short lines, as the program only has whole degrees")
            points = curves.flatten(arc, self.paper.point / 20)
            return self.line([arc.centre[:2], *points] if fill else points, None if fill else arc.pen, fill, bool(fill))
        down, across = self.at(arc.centre)
        ends = [(-arc.radius * math.sin(angle), arc.radius * math.cos(angle)) for angle in (start, end)]
        quarters = range(math.ceil(end / (math.pi / 2)), math.floor(start / (math.pi / 2)) + 1)
        reach = [(-arc.radius * math.sin(n * math.pi / 2), arc.radius * math.cos(n * math.pi / 2)) for n in quarters]
        box = _hull([(x, y) for y, x in [(0, 0), *ends, *reach]])
        page = [value + (down, across)[place % 2] for place, value in enumerate(box)]
        size = round(arc.radius * self.steps)
        points = [round(value * self.steps) for end in ends for value in end]
        more = struct.pack(">2h2h4h", first % 360, last - first, 0, 0, *_whole(points))
        where = round(down * self.steps), round(across * self.steps)
        box = -size, -size, size, size
        return [self.record(raw.ARC, where, box, self.page(page), more, pen=arc.pen, fill=fill)]

    def line(self, points, pen, fill, closed, ends=("", ""), kind=raw.POLYGON, flags=0, turn=0):
        if closed and len(points) == 4 and kind == raw.POLYGON and (found := _box_of(points)):
            return [self.boxed(raw.RECTANGLE, found[0], pen, fill, found[1])]
        places = [self.at(point) for point in points]
        places += places[:1] if closed and (places[0] != places[-1] or len(places) == 2) else []
        steps = [tuple(round(value * self.steps) for value in place) for place in places]
        down, across = (min(axis) for axis in zip(*steps, strict=True))
        steps = [(y - down, x - across) for y, x in steps]
        box = 0, 0, *(max(axis) // 2 for axis in zip(*steps, strict=True))
        if not closed:
            flags |= sum(bit for end, bit in zip(ends, (raw.ARROW_AT_START, raw.ARROW_AT_END), strict=True) if end)
        more = struct.pack(">H", len(steps) - 1) + b"".join(struct.pack(">2h", *_whole(point)) for point in steps)
        page = self.page(_hull([(x, y) for y, x in places]))
        return [self.record(kind, (down, across), box, page, more, pen=pen, fill=fill, flags=flags, turn=turn)]

    def dimension(self, shape):
        """A line that's measured, and a record for its label."""
        unit = self.paper.metric_unit(shape) or 0
        [line] = self.line(shape.places, shape.pen, None, False, flags=raw.MEASURED, turn=unit * raw.FIRST_METRIC_UNIT)
        text, look = self.paper.label(shape, unit), self.paper.look(shape)
        wide = max(1, round(look.size * tables.room_for(text, False))) + 2 * LABEL_LEFT
        across, down = (
            (a + b) / 2 * 8 for a, b in zip(*[self.page(self.at(p)[::-1]) for p in shape.places], strict=True)
        )
        left, top = round(across / 8 - 4 * wide), round(down / 8 - 4 * LABEL_HIGH)
        page = _whole((top, left, top + 8 * LABEL_HIGH, left + 8 * wide))
        data = bytes(8) + struct.pack(">8B4h2B", 0, 13, tables.GENEVA, look.size, 1, 1, 0, 0, *page, look.places, 4)
        whole = [
            pick(pair) for pick, pair in zip((min, min, max, max), zip(line.page_box, page, strict=True), strict=True)
        ]
        line = Record(line.data[:16] + struct.pack(">4h", *whole) + line.data[24:28] + raw.HAS_LABEL + line.data[32:])
        return [line, Record(data)]

    def text(self, shape):
        letters = shape.text.replace("\n", "\r").encode("mac_roman", "replace")
        if not letters.strip():
            return []
        point = self.paper.point
        size = min(127, max(1, round(shape.height / point / tables.CAPITALS)))
        words = shape.font.split()
        font = next((number for number, name in tables.FONTS.items() if shape.font.startswith(name)), tables.GENEVA)
        style = sum(
            bit for bit, word in tables.STYLES.items() if word in words and word not in ("italic", "underlined")
        )
        style |= raw.BOLD * shape.bold | raw.ITALIC * bool(shape.slant) | raw.UNDERLINED * shape.underlined
        rows = shape.text.split("\n")
        wide = (shape.length or shape.width * max(map(len, rows))) / point
        room = size * max(tables.room_for(row, style & 1) for row in rows)
        if not shape.font.startswith(f"{tables.FONTS[font]} {size}") or not shape.length or wide < 0.8 * room:
            wide = max(wide, room)
        wide += 0.25 * size
        side = next(number for number, name in tables.ALIGNS.items() if name == shape.align)
        left = {"left": 0, "centre": -wide / 2, "right": -wide}[shape.align]
        edge = {"left": 1, "centre": 0, "right": -1}[shape.align]
        ascent, step = tables.heights(font, size)
        box = -ascent, left, (len(rows) - 1) * step + size * DOWN, left + wide
        # It's turned about the middle of its box, and starts a point from its edge.
        angle = -shape.angle + (math.pi if shape.mirrored else 0)
        middle = (box[1] + box[3]) / 2, (box[0] + box[2]) / 2

        def turned(x, y):
            return _turned(2 * middle[0] - x if shape.mirrored else x, y, middle, angle)

        down, across = (value / point for value in self.at(shape.position))
        x, y = turned(edge, 0)
        across, down = across - x, down - y
        page = _hull([turned(x, y) for x in (box[1], box[3]) for y in (box[0], box[2])])
        page = [(value + (down, across)[place % 2]) * 8 for place, value in enumerate(page)]
        turn = round(math.degrees(angle)) % 360 | raw.MIRRORED * shape.mirrored
        more = struct.pack(">4x8BHhH", style, 0, font, size, side, 2, 0, tables.AS_TYPED, 1, len(letters), 1) + letters
        steps = [value * point * self.steps for value in (down, across, *box)]
        return [self.record(raw.TEXT, steps[:2], steps[2:], page, more + bytes(2), Pen(), self.behind, turn=turn)]


def _box_of(points):
    """The left, bottom, right and top of four corners before they were turned, and by how many degrees."""
    points = [point[:2] for point in points]
    (x1, y1), (x2, y2), (x3, y3), _ = points
    across, up = math.dist(points[0], points[1]), math.dist(points[1], points[2])
    if not across or not up:
        return None
    turn = round(-math.degrees(math.atan2(y2 - y1, x2 - x1))) % 90
    middle = (x1 + x3) / 2, (y1 + y3) / 2
    for size in ((across, up), (up, across)):
        corners = [
            (middle[0] + a * size[0] / 2, middle[1] + b * size[1] / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
        ]
        placed = [_turned(x, y, middle, math.radians(-turn)) for x, y in corners]
        if all(min(math.dist(point, other) for other in placed) < CLOSE * (across + up) for point in points):
            return (*corners[0], *corners[2]), turn
    return None


def _is_around(arc, area):
    """Whether something is the line around an area that's a slice."""
    if (
        not isinstance(area, Area)
        or area.pen
        or not isinstance(arc, Arc)
        or not isinstance(area.boundaries[0], Outline)
    ):
        return False
    own = slice_of(area.boundaries[0])
    if own is None or math.dist(own.centre, arc.centre) > CLOSE * arc.radius:
        return False
    sizes = (own.radius, arc.radius), (own.start, arc.start), (own.end, arc.end)
    return all(math.isclose(*pair, rel_tol=CLOSE, abs_tol=CLOSE) for pair in sizes)


def _turned(x, y, middle, angle):
    """Where a point goes, for an angle that's clockwise with y going down."""
    cos, sin = math.cos(angle), math.sin(angle)
    x, y = x - middle[0], y - middle[1]
    return middle[0] + x * cos - y * sin, middle[1] + x * sin + y * cos


def _hull(points):
    """The top, left, bottom and right around some points."""
    xs, ys = zip(*points, strict=True)
    return min(ys), min(xs), max(ys), max(xs)


def _whole(values):
    found = [round(value) for value in values]
    if max(map(abs, found)) > FURTHEST:
        raise FormatError("Something is too far from the paper for MacDraft")
    return found


def _around(objects):
    """The left, bottom, right and top of everything, near enough for the paper."""
    points = []
    for item in objects:
        for shape in item.shapes:
            points += _reach(shape)
        if box := _around(item.children):
            points += [box[:2], box[2:]]
    if not points:
        return None
    xs, ys = zip(*(point[:2] for point in points), strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def _reach(shape):
    if isinstance(shape, Text):
        size = shape.length or len(shape.text) * shape.width
        start = {"left": 0, "centre": -size / 2, "right": -size}[shape.align]
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y = shape.position[:2]
        return [
            (x + a * cos - b * sin, y + a * sin + b * cos) for a in (start, start + size) for b in (0, shape.height)
        ]
    if isinstance(shape, Dimension):
        return shape.places
    edge = shape.boundaries[0] if isinstance(shape, Area) else shape
    if isinstance(edge, (Arc, Ellipse)):
        size = edge.radius if isinstance(edge, Arc) else max(edge.radii)
        return curves.flatten(edge, size / 100 or 1)
    return edge if isinstance(edge, list) else curves.flatten(edge, math.inf)
