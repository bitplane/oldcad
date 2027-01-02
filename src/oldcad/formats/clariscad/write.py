"""Turns a general drawing into a Claris CAD file.

A drawing that came from one keeps its tables and settings, and whatever hasn't changed
keeps its records.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.clariscad import document as raw
from oldcad.formats.clariscad import own, tables
from oldcad.formats.clariscad.convert import CROSS, convert, library_items, spline, spline_lines, turn
from oldcad.formats.clariscad.document import Document, Record, pack_heap, pascal_strings
from oldcad.model import drawing
from oldcad.model.shapes import Area, Bezier, Dimension, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared import curves, native
from oldcad.shared.extent import millimetre
from oldcad.shared.macfile import MacFile
from oldcad.shared.simplify import DOT, Limits, simplify

MOST_DASHES = 6  # and gaps, in a line
LEAST_DASH = 0.5  # points
LEAN = 0.0005  # radians
FURTHEST = 32000  # points, for a 16.16 number
SMALLEST = 0.001  # points across, for a curve
MARGIN = 36  # points around a drawing whose place on the paper isn't known
SCALES = [step * 10**power for power in range(-6, 9) for step in (1, 2, 2.5, 5)]
FEET = (1 / 8, 1 / 4, 1 / 2, 1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 384, 600, 1200, 2400, 4800, 12000)
METRIC = ("mm", "cm", "m", "km")
ENGLISH = ("in", "ft", "mi")
LEAST_UNIT = 4  # points on paper for one unit of the ruler
ARROW = 2  # the number of the usual one
ARROW_SIZE = 9, 158076 / 65536  # how long it is, and half how wide, in points
NO_OBJECT = 0xFFFFFFFF
BOX_SPARE = 2  # points that the box of a caption is wider than its letters


def keeps(thing):
    """Whether something odd can stay: a pen with a pattern, or a curve or a dimension that the program would make."""
    if isinstance(thing, Dimension):
        return isinstance(thing.style, own.Ours)
    if isinstance(thing, Bezier):
        held = thing.points[::3]
        if thing.degree != 3 or len(held) < 3 or len(thing.points) % 3 != 1:
            return False
        size = max(max(axis) - min(axis) for axis in zip(*thing.points, strict=True))
        return all(math.dist(a, b) < size / 10000 for a, b in zip(spline(held), thing.points, strict=True))
    return pattern_of(getattr(thing, "name", "")) > 0


def pattern_of(name):
    number = name.removeprefix("pattern ")
    return int(number) if number != name and number.isdigit() and 0 < int(number) <= len(tables.DOTS) else 0


LIMITS = Limits(
    program="Claris CAD",
    unit="",  # it can have any, and the ruler only says what to call it
    shapes=(Line, Area, Ellipse, Marker, Text),
    styles=((), *((*dash,) for dash in tables.DASHES)),
    palette=tables.COLOURS,
    paper=(255, 255, 255),
    fills=(Fill(tables.colour(2)), *(tables.fill(n, tables.DOTS, tables.COLOURS) for n in tables.PATTERNS)),
    layers=255,
    layer_name=31,
    letters="mac_roman",
    length_of=len,
    turned_arcs=False,
    wide_pens=True,
    ends=True,
    slants=(0, tables.SLANT),
    underlines=True,
    bold=True,
    dashes=MOST_DASHES,
    points=8000,
    keeps=keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    original = native.given_back(original, Document)
    source, before, same = original.source, None, set()
    if isinstance(source, Document):
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        # Something else for the whole paper needs a new file.
        settings = [
            (one.unit, one.front, one.palette, {layer.scale for layer in one.layers.values()})
            for one in (before, original)
        ]
        if settings[0] != settings[1] or source.problem:
            source = None
    else:
        source = None
    if source:
        were = {item.id: item for item in before.objects}
        same = {item.id for item in original.objects if were.get(item.id) == item}
        same = {number for number in same if were[number].layer in original.layers}
    ids = {item.id: item.attributes.get("ID") for item in original.objects if len(item.picture) == 1}
    ids = {number: found.value for number, found in ids.items() if found and _is_id(found.value)}
    plain = [
        replace(item, attributes={name: value for name, value in item.attributes.items() if name != "ID"})
        if item.id in ids and item.id not in same
        else item
        for item in original.objects
    ]
    with_own = own.remade(replace(original, objects=plain), same, millimetre(original))
    plain, symbols = with_own.objects, with_own.symbols
    layers = original.layers
    if not source:
        # The empty ones aren't worth keeping, as some programs always have 256.
        used = {found.layer for found in original.walk(hidden=True)}
        layers = {number: layer for number, layer in layers.items() if number in used}
        layers = layers or dict(itertools.islice(original.layers.items(), 1))
    limits = replace(LIMITS, unit="" if original.unit in drawing.UNITS else "mm")
    runs = []
    for scale, items in itertools.groupby(plain, _scales(original)):
        runs.append(
            (
                scale,
                simplify(
                    replace(original, objects=list(items), symbols=symbols, layers=layers, groups=[]), limits, same=same
                ),
            )
        )
    if not runs:
        runs = [(_scales(original)(None), simplify(replace(original, layers=layers, groups=[]), limits))]
    new = _together([run for _, run in runs])
    builder = _Builder(new, original, source, before, runs)
    for number, layer in new.layers.items():
        builder.layer(number, layer)
    for scale, run in runs:
        builder.use(scale)
        for item in run.objects:
            builder.layer_colour = new.layers[item.layer].colour if item.layer in new.layers else tables.colour(2)
            records = builder.lists[item.layer if item.layer in builder.lists else min(builder.lists)]
            if item.id in same:
                records += item.source if isinstance(item.source, list) else [item.source]
                continue
            made = [record for shape in item.shapes for record in builder.shape(shape)]
            if item.id in ids and len(made) == 1:
                made = [_with_id(made[0], int(ids[item.id]))]
            records += made
    order = [item.layer for item in new.objects if item.layer in new.layers]
    if order != sorted(order) and any(isinstance(shape, Area) for item in new.objects for shape in item.shapes):
        new.note("order-changed: Things are drawn one layer after another, so some may cover others")
    return builder.finish(), new.notes


def _scales(original):
    """Gives how many times smaller an object is on the paper, or None if the drawing doesn't say."""
    if original.front and any(item.view in original.views for item in original.objects):
        return lambda item: 1  # the views already say where things are on the sheet
    known = {layer.scale for layer in original.layers.values() if layer.scale}
    usual = known.pop() if len(known) == 1 else None

    def scale(item):
        layer = item and original.layers.get(item.layer)
        return item and item.scale or layer and layer.scale or usual

    return scale


def _together(runs):
    """One drawing from the parts of it that were cut down on their own."""
    new = replace(runs[0], objects=[], layers={}, notes=[])
    for run in runs:
        new.objects += run.objects
        new.layers |= run.layers
        for note in run.notes:
            new.note(note)
    return new


def _is_id(value):
    return isinstance(value, int) and 0 < value < 1 << 31


def _with_id(record, number):
    data = bytearray(record.data)
    data[16] |= raw.HAS_ID
    struct.pack_into(">I", data, 28, number)
    return replace(record, data=bytes(data))


class _Builder:
    """Collects the tables, the layers and the objects of a file."""

    def __init__(self, new, original, source, before, runs):
        self.new, self.source = new, source
        self.lists, self.layers, self.names = {}, [], []
        self.libraries = original.groups if source else []
        if original.groups and not source:
            new.note("group-lost: The groups were left out")
        if source:
            self.scale = next(iter(before.layers.values())).scale
            self.width, self.height = (length * 72 for length in before.front.size)
            self.header = source.header
            self.tables = {part: source.rows(part, size) for part, size in tables.ROWS.items()}
            self.offset = 0, 0
            self.fitted = False
            self.main_ruler = tables.current_ruler(source.file.resources)
        else:
            self.header = bytes(tables.HEADER)
            self.tables = {part: list(rows) for part, rows in tables.ROWS_AT_FIRST.items()}
            self.main_ruler = 1
            self.new_paper(original, runs)
        self.use(self.scale)
        self.colours = tables.colours(source.file.resources if source else {})

    def use(self, scale):
        """Takes what comes next to be at a scale, with a ruler of its own if it's not the drawing's."""
        scale = scale if scale and not self.fitted else self.scale
        self.unit = drawing.UNITS.get(self.new.unit, 1) / scale / tables.POINT  # points for one of the drawing's units
        self.ruler = self.main_ruler
        if not math.isclose(scale, self.scale, rel_tol=1e-6):
            self.ruler = self.row(raw.RULERS, tables.ruler_row(*self.ruler_for(scale)))

    def ruler_for(self, scale):
        """The unit of a ruler, how many points that is on the paper, and if it's metric."""
        kinds = ENGLISH if self.new.unit in (*ENGLISH, "yd") else METRIC
        first = kinds.index(self.new.unit) if self.new.unit in kinds else 0
        sizes = {name: drawing.UNITS[name] / scale / tables.POINT for name in kinds[first:]}
        name = next((name for name, points in sizes.items() if points >= LEAST_UNIT), kinds[-1])
        return name, sizes[name], kinds is METRIC

    def new_paper(self, original, runs):
        """Finds a size and a scale for the paper, and what moves the drawing onto it."""
        self.scale = next((scale for scale, _ in runs if scale), None)
        self.fitted = not self.scale  # to the paper, as it has no scale of its own
        unit = drawing.UNITS.get(self.new.unit, 1) / tables.POINT
        boxes = [(scale, box) for scale, run in runs if (box := _around(run))]
        corners = _hull([[value * unit / (scale or self.scale or 1) for value in box] for scale, box in boxes])
        page = tables.PAGE
        size = [length / tables.POINT for length in original.millimetres] if original.millimetres else page
        if max(corners[2] - corners[0], corners[3] - corners[1], *size) > FURTHEST - 2 * MARGIN:
            size = page
            self.new.note("scale-changed: It was too big for the paper at its own scale, so it has another")
            self.fitted = True
        if self.fitted:
            left, bottom, right, top = _hull([box for _, box in boxes])
            least = max((right - left) / (page[0] - 2 * MARGIN), (top - bottom) / (page[1] - 2 * MARGIN)) * unit
            series = FEET if self.new.unit in ENGLISH else SCALES
            self.scale = 1 if 0.02 < least <= 1 or not least else next((one for one in series if one >= least), least)
            corners = [value * unit / self.scale for value in (left, bottom, right, top)]
        self.offset = 0, 0
        if min(corners[:2]) < -1 or corners[2] > size[0] + 1 or corners[3] > size[1] + 1:
            needed = corners[2] - corners[0], corners[3] - corners[1]
            size = [max(length, need + 2 * MARGIN) for length, need in zip(size, needed, strict=True)]
            self.offset = [
                (length - need) / 2 - corner for length, need, corner in zip(size, needed, corners, strict=False)
            ]
            self.new.note("place-changed: Everything was moved to be on the paper")
        self.width, self.height = size
        self.tables[raw.RULERS][0] = tables.ruler_row(*self.ruler_for(self.scale), 2)

    def at(self, point):
        """Where a point is on the paper, from the top left."""
        x, y = point[0] * self.unit + self.offset[0], point[1] * self.unit + self.offset[1]
        return x, self.height - y

    def layer(self, number, layer):
        old = self.source.layers[number - 1] if self.source and number <= len(self.source.layers) else None
        hidden = not layer.visible
        flags = (struct.unpack_from(">I", old.data)[0] & raw.LOCKED_LAYER if old else 0) | (raw.HIDDEN_LAYER * hidden)
        self.layers.append(flags | len(self.layers) + 1)
        self.names.append(layer.name or f"Layer#{number}")
        self.lists[number] = []

    # The rows of the tables that things look like.

    def row(self, part, row):
        """The number of a row, which is put at the end if it isn't there. The first four bytes only count uses."""
        rows = self.tables[part]
        skip = 2 if part == raw.STYLES else 4
        for number, known in enumerate(rows, 1):
            if known[skip:] == row[skip:]:
                return number
        if len(rows) >= 255:
            raise FormatError("There are too many different pens or texts for Claris CAD")
        rows.append(row)
        return len(rows)

    def colour(self, colour):
        """The pattern that's all of a colour. The program's layers don't have any."""
        return tables.number_of(self.layer_colour if colour.by else colour, self.colours)

    def pen(self, pen):
        """The number of the pen, its width, its pattern and the number of its dashes."""
        if pen is None:
            return 1, self.pen_width(1), tables.NOTHING, 0
        width = pen.width if pen.width else 0.1 if pen.weight <= 1 else pen.weight * DOT
        points = width / tables.POINT
        rows = self.tables[raw.PENS]
        number = min(range(1, len(rows) + 1), key=lambda number: abs(self.pen_width(number) - points))
        if abs(self.pen_width(number) - points) > 0.001:
            dots = max(1, round(points))
            number = self.row(raw.PENS, struct.pack(">IIHH", 1, round(points * 65536), dots, dots))
        dash = 0
        if any(pen.dashes):
            size = 1 / tables.POINT if pen.on_paper else self.unit
            dash = self.dash([length * size for length in pen.dashes])
        pattern = pattern_of(pen.name) or self.colour(pen.colour)
        return number, self.pen_width(number), pattern, dash

    def pen_width(self, number):
        return struct.unpack_from(">I", self.tables[raw.PENS][number - 1], 4)[0] / 65536

    def dash(self, sizes):
        sizes = (sizes * 2 if len(sizes) % 2 else sizes)[:MOST_DASHES]
        for number, row in enumerate(self.tables[raw.DASHES], 1):
            known = tables.dash(row)
            if len(known) == len(sizes) and all(abs(a - b) < 0.01 for a, b in zip(known, sizes, strict=True)):
                return number
        if min(sizes) < LEAST_DASH:
            self.new.note("dash-changed: A dash or a gap is longer, as the shortest is half a point")
        sizes = [round(max(LEAST_DASH, size) * 65536) for size in sizes]
        sizes[1] |= 1 << 31
        return self.row(raw.DASHES, struct.pack(">7I", 2, *sizes, *[0] * (6 - len(sizes))))

    def fill(self, fill):
        if fill is None:
            return tables.NOTHING
        if not fill.dots:
            return self.colour(fill.colour)
        ink = self.layer_colour if fill.colour.by else fill.colour
        if ink.rgb != (0, 0, 0) or fill.back and fill.back.rgb != (255, 255, 255):
            self.new.note("fill-changed: A pattern became black and white")
        return tables.DOTS.index(fill.dots) + 1

    # The records.

    def record(self, kind, box, look, inside=0, word=0, chunk=b"", text=b""):
        """A record whose box goes around its points, and gets half the pen on each side."""
        number, width, pattern, _ = look
        half = width / 2
        left, top, right, bottom = box
        edges = top - half, left - half, bottom + half, right + half
        if max(map(abs, edges)) > FURTHEST:
            raise FormatError("Something is too far from the paper for Claris CAD")
        flags = raw.HAS_CHUNK if chunk else 0
        ruler = self.ruler
        data = struct.pack(
            ">4i4B2HII", *map(_fixed, edges), flags, kind, ruler, number, pattern, inside, word & 0xFFFFFFFF, 0
        )
        return Record(data, chunk, text)

    def shape(self, shape):
        """The records for a shape that's been cut down to the ones that there are."""
        if isinstance(shape, Text):
            return self.text(shape)
        if isinstance(shape, Dimension):
            return self.dimension(shape)
        if isinstance(shape, Marker):
            boxes = [(x - CROSS, y - CROSS, x + CROSS, y + CROSS) for x, y in map(self.at, shape.places)]
            number, _, pattern, dash = self.pen(Pen(colour=tables.colour(2)))
            look = number, 0, pattern, dash  # its box has no room for the pen
            return [self.record(raw.POINT, box, look, 0, 1) for box in boxes]
        fill, edge, closed = None, shape, getattr(shape, "closed", False)
        if isinstance(shape, Area):
            fill, edge, closed = shape.fill, shape.boundaries[0], not shape.open
        look, inside = self.pen(shape.pen), self.fill(fill)
        if isinstance(edge, Ellipse):
            if min(edge.radii) * self.unit < SMALLEST:
                self.new.note("curve-lost: A curve too small to see was left out")
                return []
            return [self.oval(edge, look, inside)]
        if isinstance(edge, Bezier):
            return [self.curve(edge, look)]
        points = [self.at(point) for point in (edge if isinstance(edge, list) else edge.points)]
        if len(points) == 2 and not fill:
            return [self.line(points, look, shape.ends if isinstance(shape, Line) else ("", ""))]
        kind = raw.POLYGON | raw.CLOSED * closed
        return [self.path(kind, points, look, inside, 0)]

    def dimension(self, shape):
        """A group with the parts of a dimension, in the order that the program has them in."""
        found, text = own.pieces(shape)
        parts = [], []
        for part, about in found:
            records = self.shape(part)
            if not records:
                return []  # as its arc is too small to see
            (record,) = records
            parts[about.late].append(own.marked(record if about.seen else own.unseen(record), about.number))
        numbers = {own.ANGULAR: own.ANGLE_TEXT, own.LINEAR: own.LENGTH_TEXT}
        (text,) = self.text(text)
        top, left, bottom, right = text.box
        nothing, margin = self.pen(None), own.MARGIN
        around = self.record(raw.RECTANGLE, (left - margin, top - margin, right + margin, bottom + margin), nothing)
        middle = ((left + right) / 2, (top + bottom) / 2) * 2
        last = [
            own.marked(self.record(raw.LINE, middle, nothing), number, raw.IN_DIMENSION)
            for number in own.LAST.get(shape.kind, own.USUAL_LAST)
        ]
        around = own.marked(around, own.BOX, raw.IN_DIMENSION)
        text = own.marked(text, numbers.get(shape.kind, own.ROUND_TEXT))
        return own.group(shape.kind, [around, *parts[0], text, *parts[1], *last])

    def path(self, kind, points, look, inside, held):
        box = _box(points)
        chunk = struct.pack(">I", held) + _pairs(points, box)
        return self.record(kind, box, look, inside, look[3] << 24, chunk)

    def line(self, points, look, ends):
        (x1, y1), (x2, y2) = points
        box = _box(points)
        angle = math.atan2(y2 - y1, x2 - x1)
        kind = raw.LINE | raw.LEFTWARDS * (x2 < x1) | raw.UPWARDS * (y2 < y1)
        if not any(ends):
            return self.record(kind, box, look, 0, look[3] << 24 | _fixed(angle) & 0xFFFFFF)
        length, half = ARROW_SIZE
        way = math.atan2(y2 - y1, x2 - x1)
        heads = []
        for (x, y), end, sign in ((points[0], ends[0], 1), (points[1], ends[1], -1)):
            if end:
                along, across = (math.cos(way), math.sin(way)), (-math.sin(way), math.cos(way))
                heads += [
                    (x + sign * length * along[0] + side * across[0], y + sign * length * along[1] + side * across[1])
                    for side in (-half, 0, half)
                ]
        whole = _box([*points, *heads])
        # The ends are the corners of the line's own box, and the kind says which.
        corners = [(box[0], box[1]), (box[2], box[3])]
        chunk = struct.pack(">HHi", ARROW, bool(ends[0]) + 2 * bool(ends[1]), _fixed(angle))
        chunk += _pairs([*corners, *heads], whole)
        return self.record(kind, whole, look, 0, look[3] << 24, chunk)

    def curve(self, shape, look):
        """A curve through some points, and then the points of the short lines that it's drawn with."""
        held = [self.at(point) for point in shape.places[::3]]
        return self.path(raw.POLYGON | 0xC0, [*held, *spline_lines(held)], look, 0, len(held))

    def oval(self, shape, look, inside):
        x, y = self.at(shape.centre)
        across, up = (radius * self.unit for radius in shape.radii)
        whole = x - across, y - up, x + across, y + up
        if abs(shape.end - shape.start) < math.tau * (1 - 1e-12):
            start, end = max(shape.start, shape.end), min(shape.start, shape.end)  # it goes clockwise here
            tips = [(x + across * math.cos(angle), y - up * math.sin(angle)) for angle in (start, end)]
            quarters = range(math.ceil(end / (math.pi / 2)), math.floor(start / (math.pi / 2)) + 1)
            reach = [
                (x + across * math.cos(n * math.pi / 2), y - up * math.sin(n * math.pi / 2))
                for n in itertools.islice(quarters, 4)
            ]
            box = _box([*tips, *reach])
            clock = (90 - math.degrees(start)) % 360, math.degrees(start - end)
            corners = [whole[:2], whole[2:]]
            chunk = bytes(4) + struct.pack(">2i", *map(_fixed, clock)) + _pairs([*tips, *corners], box)
            return self.record(raw.ARC, box, look, inside, look[3] << 24, chunk)
        if not shape.angle or math.isclose(across, up, rel_tol=1e-9):
            return self.record(raw.OVAL, whole, look, inside, look[3] << 24)
        # A turned one also has eight points, which are the corners of the shape that fits around it.
        angle = -shape.angle
        slope = math.sqrt(2) - 1
        around = [(-1, slope), (-1, -slope), (-slope, -1), (slope, -1)]
        around += [(-a, -b) for a, b in around]
        points = [turn((x + a * across, y + b * up), (x, y), angle) for a, b in around]
        box, chunk = turned_box(whole, (x, y), angle)
        record = self.record(raw.OVAL, box, look, inside, look[3] << 24, chunk + _pairs(points, box))
        return _with_flag(record, raw.TURNED)

    def text(self, shape):
        text = shape.text.encode("mac_roman", "replace")
        if not text.strip():
            return []
        size = min(255, max(1, round(shape.height * self.unit / tables.CAPITALS)))
        words = shape.font.split()
        font = next((number for number, name in tables.FONTS.items() if shape.font.startswith(name)), tables.GENEVA)
        face = sum(bit for bit, word in tables.FACES.items() if word in words)
        face |= shape.bold | 2 * bool(shape.slant) | 4 * shape.underlined
        high, ascent = round(size * 4 / 3), size
        ink = self.layer_colour if shape.pen.colour.by else shape.pen.colour
        colour = [level * 257 for level in ink.rgb or (0, 0, 0)]
        row = struct.pack(">HhhHBBHHHH", 1, high, ascent, font, face, 0, size, *colour)
        style = self.row(raw.STYLES, row) - 1
        x, y = self.at(shape.position)
        wide = (shape.length or shape.width * len(shape.text)) * self.unit
        room = size * tables.room_for(shape.text, face & 1)
        known = shape.font.startswith(f"{tables.FONTS[font]} {size}")
        if not known or wide < 0.8 * room:
            # A word that goes past the box isn't shown, and the program's letters may be wider than they were.
            wide = max(wide, room)
        wide += BOX_SPARE
        across = {"left": 0, "centre": wide / 2, "right": wide}[shape.align]
        side = next(number for number, name in tables.ALIGNS.items() if name == shape.align)
        x -= across
        flat = x, y - ascent, x + wide, y - ascent + high
        chunk = struct.pack(">Ii4H", 0, side, len(text), 1, 1, 0)
        # Where the lines and the styles start, and how high each line is.
        rest = struct.pack(">2H4H4H", 0, len(text), 0, style, len(text) + 1, 0xFFFF, high, ascent, high, ascent)
        chunk = chunk[:14] + rest
        chunk += bytes(-len(chunk) % 4)
        nothing = 0, 0, 0, 0
        if not shape.angle:
            return [self.record(raw.TEXT, flat, nothing, 0, 0, chunk, text)]
        # The program doesn't show text past half a turn, and garbles it at exactly these angles.
        angle = math.remainder(-shape.angle, math.tau)
        for bad in (-math.pi / 2, -math.pi, math.pi):
            if abs(angle - bad) < LEAN:
                angle = bad + (LEAN if bad < 0 else -LEAN)
                self.new.note(
                    "text-changed: A text leans by a thirtieth of a degree, as the program garbles it otherwise"
                )
        x += across
        middle = (flat[0] + flat[2]) / 2, (flat[1] + flat[3]) / 2
        # It turns about where it starts, and not its middle.
        moved = turn(middle, (x, y), angle)
        flat = [value + moved[place % 2] - middle[place % 2] for place, value in enumerate(flat)]
        box, prefix = turned_box(flat, moved, angle)
        record = self.record(raw.TEXT, box, nothing, 0, 0, chunk[:4] + prefix[4:] + chunk[4:])
        return [_with_flag(replace(record, text=text), raw.TURNED)]

    # Putting it together.

    def finish(self):
        """The bytes of the whole file."""
        library = self.library()
        chunks, texts, lists, about = [], [], [], []
        runs = []
        for (number, records), flags in zip(self.lists.items(), self.layers, strict=True):
            kept = [record for record in records if not record.flags & raw.DELETED]
            data = [self.place(record, chunks, texts) for record in kept]
            lists.append(b"".join(struct.pack(">2I", *pair) for pair in library[1].get(number, [])))
            runs.append(b"".join(data))
            about.append(_descriptor(flags, len(about), data))
        parts = [b""] * raw.PARTS
        for part in tables.ROWS:
            parts[part] = b"".join(self.tables[part])
        parts[raw.LAYERS] = b"".join(row for row, _ in about)
        parts[raw.NAMES] = _pascal(self.names)
        parts[raw.LIBRARY_HEAP] = pack_heap(lists)
        parts[raw.LIBRARY] = bytes(8 * len(library[0]))
        parts[raw.LIBRARY_NAMES] = _pascal(library[0])
        parts[raw.GEOMETRY], parts[raw.TEXTS] = pack_heap(chunks), pack_heap(texts)
        header = bytearray(self.header)
        for place, part in tables.COUNTS.items():
            struct.pack_into(">H", header, place, len(self.tables[part]))
        count = len(self.layers)
        struct.pack_into(">H", header, 0x100, 0)
        struct.pack_into(">H", header, 0x102, count)
        header[0x11C:0x1A0] = bytes(0x1A0 - 0x11C)
        total = sum(len(run) for run in runs) // raw.OBJECT
        struct.pack_into(">HHII", header, 0x11C, 1, 1, 0, count + 1)
        struct.pack_into(">I", header, 0x150, total)
        boxes = [box for _, box in about if box]
        if boxes:
            struct.pack_into(">4i", header, 0x140, *_union(boxes))
            struct.pack_into(">4i", header, 0x158, *_union(boxes))
        struct.pack_into(f">{raw.PARTS}I", header, raw.SIZES, *map(len, parts))
        struct.pack_into(">3I", header, raw.SIZES + 4 * raw.PARTS, 8 * len(library[0]), 0, 0)
        data = bytes(header) + b"".join(parts) + b"".join(runs)
        if self.source:
            return replace(self.source.file, data=data).to_bytes()
        return MacFile.new("Drawing", b"CAD2", raw.CREATOR, data, self.resources()).to_bytes()

    def place(self, record, chunks, texts):
        """The 32 bytes of a record, after its chunk and text have got new places on their heaps."""
        if not record.flags & raw.HAS_CHUNK or record.kind in (raw.START, raw.END):
            return record.data
        chunk = record.chunk
        if record.kind == raw.TEXT:
            texts.append(record.text)
            chunk = struct.pack(">I", raw.FIRST + 4 * (len(texts) - 1)) + chunk[4:]
        chunks.append(chunk)
        data = bytearray(record.data)
        struct.pack_into(">I", data, 24, raw.FIRST + 4 * (len(chunks) - 1))
        return bytes(data)

    def library(self):
        """The names in the library, and which records they're for on each layer."""
        if not self.source:
            return [], {}
        wanted = {group.name for group in self.libraries}
        old = pascal_strings(self.source.parts[raw.LIBRARY_NAMES])
        names, places = [], {}
        for number, layer in enumerate(self.source.layers, 1):
            new = {id(record): place for place, record in enumerate(self.kept(number), 1)}
            for which, place in library_items(self.source, layer):
                if not (0 < which <= len(old) and 0 < place <= len(layer.records)):
                    continue
                now = new.get(id(layer.records[place - 1]))
                if old[which - 1] in wanted and now:
                    names.append(old[which - 1])
                    places.setdefault(number, []).append((len(names), now))
        if {group.name for group in self.libraries} - set(names):
            self.new.note("group-lost: A group that wasn't in the library before, or has changed, was left out")
        return names, places

    def kept(self, number):
        return [record for record in self.lists.get(number, []) if not record.flags & raw.DELETED]

    def resources(self):
        about = bytearray(tables.SETTINGS)
        struct.pack_into(">2I", about, 54, *(round(length * 65536) for length in (self.width, self.height)))
        return {**tables.resources(), (b"Dinf", 256): bytes(about)}


def _descriptor(flags, place, data):
    """What a layer says about itself, and the box around it."""
    box = _union([struct.unpack_from(">4i", record) for record in data]) if data else None
    row = [0] * 32
    row[0], row[2], row[6] = flags, len(data), NO_OBJECT
    row[14:18] = [value & 0xFFFFFFFF for value in box or (0, 0, 0, 0)]
    row[30], row[31] = len(data) * raw.OBJECT, raw.FIRST + 4 * place
    return struct.pack(">32I", *row), box


def _union(boxes):
    tops, lefts, bottoms, rights = zip(*boxes, strict=True)
    return min(tops), min(lefts), max(bottoms), max(rights)


def _fixed(value):
    return round(value * 65536)


def _box(points):
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def _pairs(points, box):
    """Points as they are in a chunk, which is down and across from the object's corner."""
    left, top = box[:2]
    return b"".join(struct.pack(">2i", _fixed(y - top), _fixed(x - left)) for x, y in points)


def turned_box(flat, middle, angle):
    """The box around a box that's been turned, and what a chunk has first then: the angle and how it was before.

    After that is how far across the highest corner is, and how far down the one at the right is.
    """
    left, top, right, bottom = flat
    corners = [turn(corner, middle, angle) for corner in ((left, top), (right, top), (right, bottom), (left, bottom))]
    box = _box(corners)
    highest, furthest = min(corners, key=lambda point: point[1]), max(corners)
    chunk = struct.pack(">Ii", 0, _fixed(angle)) + _pairs([flat[:2], flat[2:]], box)
    return box, chunk + struct.pack(">2i", _fixed(highest[0] - box[0]), _fixed(furthest[1] - box[1]))


def _with_flag(record, flag):
    data = bytearray(record.data)
    data[16] |= flag
    return replace(record, data=bytes(data))


def _pascal(names):
    letters = [name.encode("mac_roman", "replace")[:255] for name in names]
    return b"".join(bytes([len(name)]) + name for name in letters)


def _around(new):
    """The left, bottom, right and top of everything, near enough for the paper."""
    points = []
    for found in new.walk(hidden=True):
        shape = found.shape
        if isinstance(shape, Text):
            size = shape.length or len(shape.text) * shape.width
            cos, sin = math.cos(shape.angle), math.sin(shape.angle)
            x, y = shape.position
            points += [(x + a * cos - b * sin, y + a * sin + b * cos) for a in (0, size) for b in (0, shape.height)]
        elif isinstance(shape, (Dimension, Marker)):
            points += shape.places
        else:
            edge = shape.boundaries[0] if isinstance(shape, Area) else shape
            fine = max(edge.radii) / 100 if isinstance(edge, Ellipse) else math.inf
            points += edge if isinstance(edge, list) else curves.flatten(edge, fine)
    return _box(points) if points else None


def _hull(boxes):
    """The box around some others."""
    return _box([corner for box in boxes for corner in (box[:2], box[2:])]) if boxes else (0, 0, 0, 0)
