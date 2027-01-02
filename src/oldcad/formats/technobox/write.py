"""Turns a general drawing into a Technobox CAD4 file.

What came from one keeps its tables, and whatever hasn't changed keeps its records. Anything else gets a new
sheet with the program's usual settings, and pens and line types that are set to what the drawing needs.
"""

import itertools
import math
import struct
from collections import Counter
from dataclasses import dataclass, field, replace

from oldcad.formats.technobox import document as raw
from oldcad.formats.technobox import tables
from oldcad.formats.technobox.convert import ALIGNS, CURVE, PROGRAM, REFERENCE, convert
from oldcad.formats.technobox.document import Document, Record, Row
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Line, Lines, Marker, Reference, Text
from oldcad.shared import curves, dimensions, extent, native
from oldcad.shared.dimensions import remade
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

FURTHEST = 1e9  # millimetres
DRAWING = 1  # what a file starts with, where a library has one more than its symbols
PENS, LINE_TYPES = 8, 6  # that the program lets you pick
SOLID = 6  # the place of another one after them, which always is
MOST_DASHES = 14  # dashes and gaps in a line type
THIN, THICKEST_THIN = 35, 50  # 1/100 mm, for a line without a width
WIDER = 1.2  # times longer than it should be that a text can get before its letters have to be smaller
LEAN = math.radians(tables.UPRIGHT - tables.ITALIC)
SHEETS = (297, 210), (420, 297), (594, 420), (841, 594), (1189, 841)
SCALES = 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000  # times smaller that things usually are on paper
WHITE = 255, 255, 255
LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
USED = 0.9  # how much of a sheet a drawing can take up
# What the program calls each kind of dimension that other drawings have.
MEASURES = {"angle": 7, "angular": 7, "radius": 11, "diameter": 13, "leader": 16}

LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Lines, Arc, Ellipse, Text, Marker),
    weights=tuple(range(1, 9)),
    first_layer=0,
    layer_name=31,
    text=512,
    letters="cp1252",
    length_of=lambda text: tables.width(text) / tables.LETTER,
    line_spacing=True,
    slants=(0, LEAN),
    underlines=True,
    bold=True,
    wide_pens=True,
    dashes=MOST_DASHES,
    several=True,
    groups=True,
    furthest=FURTHEST,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    were = {item.id: item for item in before.objects} if before else {}
    same = {item.id for item in original.objects if were.get(item.id) == item} if original.unit == "mm" else set()
    usual = LETTERS * extent.millimetre(original)
    ours = original.program == PROGRAM  # so its dimensions have everything in the right order
    plain = original if ours else remade(original, same, lambda item: _dimension(item, usual, original.paper or WHITE))
    plain = replace(
        plain,
        objects=[_plain(item) for item in plain.objects],
        symbols=[_plain(item) for item in plain.symbols],
    )
    real = at_real_size(plain)
    new = simplify(real, LIMITS, same=same)
    for note in new.notes:
        if note.text == "A copy of a symbol became loose shapes":
            note.text = "A copy of a symbol has shapes of its own"
    # What's in views on a sheet gets the size that it is there, unless there's only one that shows everything.
    on_sheet = bool(original.front and original.views) and real is plain
    return _Writer(original, new, source, same, on_sheet).run(), new.notes


def _dimension(item, usual, paper):
    """The lines, arrows and text of a dimension, in the order that the program has them, as that's all that says what
    they're for. None for one without a measurement."""
    shape = item.shapes[0]
    measure = dimensions.measure_of(shape)
    if not measure or measure.type == dimensions.ORDINATE:
        return None
    drawn = item.drawn or dimensions.picture(measure, shape.text, usual, shape.pen or tables.THIN)
    texts = [part for part in drawn if isinstance(part, Text)]
    near = (texts[0].height if texts else usual) / 5
    # Some programs clear the paper behind the text.
    shown = [part for part in drawn if not (isinstance(part, Area) and part.fill and part.fill.colour.rgb == paper)]
    others = [part for shape in shown if not isinstance(shape, Text) for part in _taken_apart(shape)]
    tips = measure.tips
    ends = [(tips[0], measure.points.get(13)), (tips[1], measure.points.get(14))]
    if measure.type == dimensions.RADIUS:
        ends = ends[1:]
    arrows, lines = [], []
    for tip, start in ends:
        found = _head(others, tip, measure, near)
        if not found:
            return None
        others = [part for part in others if not any(part is one for one in found[1])]
        arrows.append(found[0])
        if start and measure.type in (dimensions.ROTATED, dimensions.ALIGNED):
            # The ones that go up from what's measured are before the one with the arrows.
            one = next((part for part in others if _goes_up(part, start[:2], tip, near)), None)
            if one:
                others = [part for part in others if part is not one]
                lines.append(replace(one, points=sorted(one.points, key=lambda point: math.dist(point[:2], start[:2]))))
    if "angle" in dimensions.KINDS[measure.type]:
        arrows.reverse()
    word = f"dimension {dimensions.KINDS[measure.type][0]}"
    return replace(item, shapes=[*texts, *arrows, *lines, *others], drawn=None, word=word)


def _taken_apart(shape):
    """Lines as single ones, and the edges of an area as lines."""
    if isinstance(shape, Lines):
        return [Line(points, shape.pen, layer=shape.layer) for points in shape.lines]
    if isinstance(shape, Area) and all(isinstance(edge, list) for edge in shape.boundaries):
        pen = shape.pen or replace(tables.THIN, colour=shape.fill.colour)
        return [Line(edge, pen, closed=True, layer=shape.layer) for edge in shape.boundaries]
    return [shape]


def _head(shapes, tip, measure, near):
    """A hollow arrow for the one that's at the end of a dimension line, and what was drawn of it. None if it's not
    an arrow."""
    kind, size = dimensions.head_at(shapes, tip, measure, near)
    if kind not in ("arrow", "open"):
        return None
    drawn, far = [], []
    for shape in shapes:
        points = [point[:2] for point in shape.places] if isinstance(shape, Line) else []
        away = [math.dist(point, tip) for point in points]
        if not points or min(away) > near or max(away) > size * 1.01 + near:
            continue
        ends = [point for point, long in zip(points, away, strict=True) if long > size / 2]
        if len(points) > 2 or not dimensions.is_along(measure, tip, *points):
            drawn.append(shape)
            far += ends
    if not far:
        return None
    if len(far) == 1:
        far.append(_across(measure, tip, far[0]))  # some programs only draw one side
    middle = [sum(values) / len(far) for values in zip(*far, strict=True)]
    long = math.dist(tip, middle)
    if long < size / 4:
        return None  # it goes both ways
    cos, sin = (middle[0] - tip[0]) / long, (middle[1] - tip[1]) / long
    # Its tip has to be the sharpest corner, or there's no telling which one it is.
    half = min(0.9 * long, max(abs((y - tip[1]) * cos - (x - tip[0]) * sin) for x, y in far))
    back = [(tip[0] + long * cos - side * sin, tip[1] + long * sin + side * cos) for side in (half, -half)]
    pen = replace(drawn[0].pen, dashes=(), dots=())
    return Line([tip, *back], pen, closed=True, layer=drawn[0].layer), drawn


def _across(measure, tip, point):
    """Where the other side of an arrow would be, given one."""
    (ax, ay), (bx, by) = measure.tips
    way = math.atan2(by - ay, bx - ax)
    if "angle" in dimensions.KINDS[measure.type]:
        centre = measure.arc[0]
        way = math.atan2(tip[1] - centre[1], tip[0] - centre[0]) + math.pi / 2
    cos, sin = math.cos(2 * way), math.sin(2 * way)
    x, y = point[0] - tip[0], point[1] - tip[1]
    return tip[0] + x * cos + y * sin, tip[1] + x * sin - y * cos


def _goes_up(shape, start, tip, near):
    """Whether a line goes from about what's measured to the end of a dimension line."""
    if not isinstance(shape, Line) or len(shape.places) != 2:
        return False
    first, last = (point[:2] for point in shape.places)
    long, way = math.dist(start, tip), math.dist(first, last)
    if long < near or way < near:
        return False
    across = abs((last[0] - first[0]) * (tip[1] - start[1]) - (last[1] - first[1]) * (tip[0] - start[0])) / long / way
    off = abs((last[0] - first[0]) * (tip[1] - first[1]) - (last[1] - first[1]) * (tip[0] - first[0])) / way
    return across < 0.01 and off < near / 4 and max(math.dist(end, start) for end in (first, last)) > long - near


def _plain(item):
    """An object whose dimensions have hollow arrows, as the program's own do."""
    children = [_plain(child) for child in item.children]
    if not item.drawn or not any(isinstance(shape, Dimension) for shape in item.shapes):
        return replace(item, children=children) if children else item
    drawn = []
    for shape in item.drawn:
        if isinstance(shape, Area):
            edges = [edge for edge in shape.boundaries if isinstance(edge, list)]
            if len(edges) == len(shape.boundaries):
                pen = shape.pen or replace(tables.THIN, colour=shape.fill.colour)
                drawn += [Line(edge, pen, closed=True, layer=shape.layer) for edge in edges]
                continue
        drawn.append(shape)
    return replace(item, shapes=drawn, drawn=None, children=children, word="dimension " + _measure(item))


def _measure(item):
    return next(shape.kind for shape in item.shapes if isinstance(shape, Dimension))


@dataclass
class _Group:
    """What kind of group the shapes of an object belong in."""

    kind: int
    look: int = tables.GROUP
    name: bytes = b""
    info: bytes = b""


@dataclass
class _Box:
    """The left, bottom, right and top of some points."""

    sides: tuple = (math.inf, math.inf, -math.inf, -math.inf)

    def add(self, *points):
        left, bottom, right, top = self.sides
        for x, y in points:
            left, bottom, right, top = min(left, x), min(bottom, y), max(right, x), max(top, y)
        self.sides = left, bottom, right, top

    def join(self, sides):
        self.add(sides[:2], sides[2:])


@dataclass
class _Slots:
    """The pens or the line types, which are few, so each is set to something the drawing needs."""

    settings: list
    kept: set = field(default_factory=set)  # the places of the ones in use

    def exact(self, wanted):
        if wanted not in self.settings:
            return None
        place = self.settings.index(wanted)
        self.kept.add(place)
        return place

    def claim(self, wanted):
        """Set one that isn't in use, or give None if there's none left."""
        place = next((place for place in range(len(self.settings)) if place not in self.kept), None)
        if place is not None:
            self.settings[place] = wanted
            self.kept.add(place)
        return place


class _Writer:
    def __init__(self, original, new, source, same, on_sheet):
        self.original, self.new, self.source, self.same = original, new, source, same
        self.on_sheet = on_sheet
        self.document = replace(source) if source else _new_document()
        self.fonts = [replace(font) for font in self.document.fonts]
        self.known = {}  # what's in the original, by number
        left = [*original.objects, *original.symbols]
        while left:
            item = left.pop()
            self.known[item.id] = item
            left += item.children
        colours = [tables.rgb(colour) for colour in self.document.colours[1 : PENS + 1]]
        self.pens = _Slots(list(zip(colours, self.document.widths, strict=False)))
        self.types = _Slots([tuple(pattern) if len(pattern) > 1 else () for pattern in self.document.patterns[:-1]])
        if not self.types.settings[0]:
            self.types.kept.add(0)  # so that there's always one without dashes to pick
        self.looks = {}
        self.visible = (0, 0, 0) if sum(original.paper) > 382 else (255, 255, 255)
        self.number = 0
        # The most symbols that a library has numbers for. A drawing doesn't number them.
        self.symbols = max((record.options >> 8 for record in self.document.records), default=0)

    def run(self):
        for item in self.new.objects:
            if item.id in self.same:
                self.keep(item.source)
        self.choose_pens()
        records = []
        for item in self.new.objects:
            made = [item.source] if item.id in self.same else self.object(item)
            if item.id not in self.same:
                self.give_options(item, made)
            records += made
        document = self.document
        document.records = [record for record in records if record]
        document.fonts = self.fonts
        document.layers = self.layers()
        document.preview = b"\xff" * raw.PREVIEW
        self.set_head()
        return document.to_bytes()

    def keep(self, record):
        """Leave the pens and line types of a record as they are."""
        self.number = max(self.number, record.number)
        if record.kind not in raw.GROUPS:
            if 0 < record.pen <= PENS:
                self.pens.kept.add(record.pen - 1)
            if 0 < record.line_type <= LINE_TYPES:
                self.types.kept.add(record.line_type - 1)
        for member in record.members:
            self.keep(member)

    def give_options(self, item, records):
        """In a library, everything has the number of the symbol that it's in."""
        original = self.known.get(item.id)
        if original and isinstance(original.source, Record):
            options = original.source.options
        elif self.symbols > 1 and records and records[0].kind == raw.SYMBOL:
            self.symbols += 1
            options = self.symbols << 8
        else:
            return
        left = list(records)
        while left:
            record = left.pop()
            record.options = options
            left += record.members

    # The tables.

    def layers(self):
        old = {row.number: row for row in self.document.layers if row.number != raw.GONE}
        rows, active = [], False
        for number, layer in self.new.layers.items():
            row = old.get(number)
            name = layer.name.encode("cp1252", "replace")
            if row and (row.name, bool(row.flags & raw.VISIBLE)) == (name, layer.visible):
                rows.append(replace(row))
            else:
                flags = (row.flags if row else 0) & (raw.LOCKED | raw.ACTIVE)
                flags = flags | raw.VISIBLE if layer.visible else raw.HIDDEN
                data = (name or b"Ebene %d" % number).ljust(raw.LAYER - 4, b"\0")
                rows.append(Row(number, flags, data))
            active = active or bool(rows[-1].flags & raw.ACTIVE)
        if not active:
            # There always has to be one for new things to go on, and it can't be hidden.
            row = next((row for row in rows if row.flags & raw.VISIBLE), rows[0])
            row.flags = raw.VISIBLE | raw.ACTIVE
        # A record finds its layer by counting, so those that aren't there have to be rows as well.
        rows = {row.number: row for row in rows}
        old = dict(enumerate(self.document.layers))
        empty = Row(raw.GONE, 0, bytes(raw.LAYER - 4))
        return [
            rows.get(number) or (old[number] if number in old and old[number].number == raw.GONE else empty)
            for number in range(max(max(rows) + 1, len(old)))
        ]

    def font(self, name):
        """What a text says for a font, given its name."""
        known = {font.name.decode("cp1252", "replace").lower(): font.number for font in self.fonts}
        known.pop("", None)
        if name.lower() not in known and self.original.program != PROGRAM and name.lower() not in tables.FONTS:
            self.new.note("text-changed: The letters are in another font, as Windows doesn't have theirs")
            name = "Arial"
        if name.lower() not in known:
            number = next(number for number in itertools.count() if number not in known.values())
            family = tables.FONTS.get(name.lower(), tables.SWISS)
            face = name.encode("cp1252", "replace")[:31].ljust(32, b"\0")
            data = struct.pack("<5h8B", *tables.LETTER_SIZE, 0, 0, 400, 0, 0, 0, 0, 3, 2, 1, family) + face
            self.fonts.append(Row(number, raw.VISIBLE | raw.ACTIVE, data))
            return number + 1
        return known[name.lower()] + 1

    def set_head(self):
        document = self.document
        head = bytearray(document.head)
        if self.symbols > 1:
            struct.pack_into("<H", head, 0, max(self.symbols + 1, *struct.unpack_from("<H", head)))
        colours = [tables.stored(rgb) for rgb, _ in self.pens.settings]
        struct.pack_into(f"<{PENS + 1}I", head, raw.COLOURS, tables.stored(self.original.paper), *colours)
        struct.pack_into(f"<{PENS}H", head, raw.WIDTHS, *(width for _, width in self.pens.settings))
        for number, pattern in enumerate(self.types.settings):
            old = document.patterns[number]
            if pattern != (old if len(old) > 1 else ()):
                row = [*pattern, *[0] * raw.PATTERN][: raw.PATTERN]
                struct.pack_into(f"<{raw.PATTERN}H", head, raw.PATTERNS + 2 * raw.PATTERN * number, *row)
        document.numbers = list(document.numbers)
        placed = self.sheet()
        if placed:
            scale, left, bottom, width, height = placed
            struct.pack_into("<d", head, raw.SCALE, scale)
            struct.pack_into("<4d", head, raw.SHEET, left, bottom, width, height)
            struct.pack_into("<4d", head, raw.VIEW, left, bottom, left + width, bottom + height)
            if len(document.numbers) > max(raw.SIZES):
                for place, value in zip(raw.SIZES, (width, height, scale), strict=True):
                    document.numbers[place] = value
                if self.original.unit in ("in", "ft", "yd", "mi"):
                    document.numbers[raw.UNIT] = UNITS["in"]
        document.head = bytes(head)

    def sheet(self):
        """The scale and the left, bottom, width and height of the sheet in real millimetres, or None if it's the same."""
        original, old = self.original, self.document
        scales = [layer.scale for layer in original.layers.values() if layer.scale]
        if original.front and not self.on_sheet:
            view = next(iter(original.views.values()), None)
            smaller = view.scale if view else scales[0] if scales else 1
            size = tuple(length * smaller for length in original.millimetres)
            unit = UNITS.get(view.unit or original.unit, 1) if view else 1
            corner = tuple(-place * unit for place in view.origin) if view else (0, 0)
            if view and any(view.corner):
                paper = UNITS[original.front.unit]
                corner = tuple(a - b * paper * smaller for a, b in zip(corner, view.corner, strict=True))
            if (
                old.records
                and original.source
                and _same((old.scale, *old.corner, *old.sheet), (1 / smaller, *corner, *size))
            ):
                return None
            return 1 / smaller, *corner, *size
        if original.front:
            return 1, 0, 0, *original.millimetres
        return self.fitted(scales[0] if scales else None)

    def fitted(self, smaller):
        """A sheet that everything fits on, with it in the middle, for a drawing that doesn't have one."""
        box = _Box()
        for record in self.document.records:
            box.join(record.box)
        if not self.document.records:
            box.join((0, 0, 100, 100))
        left, bottom, right, top = box.sides
        across, up = right - left, top - bottom
        for scale in (smaller,) if smaller else SCALES:
            for sides in SHEETS if smaller else SHEETS[:2]:
                wide, high = (length * scale for length in (sides if across >= up else sides[::-1]))
                if across <= USED * wide and up <= USED * high:
                    return 1 / scale, (left + right - wide) / 2, (bottom + top - high) / 2, wide, high
        scale = smaller or SCALES[-1]
        wide, high = (max(length / USED, scale) for length in (across, up))
        return 1 / scale, (left + right - wide) / 2, (bottom + top - high) / 2, wide, high

    # The records.

    def object(self, item):
        """The records for an object that isn't in the file, or has changed."""
        group = self.group_of(item)
        records = [record for shape in item.shapes for record in self.shape(shape, item, group)]
        members = [record for child in item.children for record in self.object(child)]
        if not group or not records + members or len(records + members) == 1 and not (group.name or members):
            return records + members
        records += members
        if group.kind == raw.HATCH and any(record.kind != raw.LINE for record in records):
            group = _Group(raw.SYMBOL)
        if group.kind == raw.SYMBOL and group.info != tables.SPLINE and records[0].kind != raw.MARK:
            records.insert(0, self.reference_points(records))
        return [self.group(group, records)]

    def group_of(self, item):
        """The group that the program would have made for an object, or None if its parts are loose."""
        original = self.known.get(item.id)
        shapes = original.shapes if original else []
        if original and original.word == "dimension" or any(isinstance(shape, Dimension) for shape in shapes):
            measured = next((shape.kind for shape in shapes if isinstance(shape, Dimension)), "")
            if original.source and isinstance(original.source, Record) and original.source.kind == raw.DIMENSION:
                return _Group(raw.DIMENSION, original.source.look)
            return _Group(raw.DIMENSION, MEASURES.get(measured, 1))
        copies = [shape for shape in shapes if isinstance(shape, Reference)]
        if copies:
            return _Group(raw.SYMBOL, name=self.name(copies[0].name))
        if original and (original.word == CURVE or len(shapes) == 1 and isinstance(shapes[0], curves.CURVES)):
            one = len(item.shapes) == 1 and isinstance(item.shapes[0], Line)
            return _Group(raw.SYMBOL, name=tables.CURVE, info=tables.SPLINE) if one else None
        filled = shapes and all(isinstance(shape, (Area, Hatch, Lines)) for shape in shapes)
        if filled or original and original.word == "hatching":
            return _Group(raw.HATCH)
        name = item.name or original.name if original else item.name
        if item.children or name or len(item.shapes) > 1:
            return _Group(raw.SYMBOL, name=self.name(name))
        return None

    def name(self, name):
        found = name.encode("cp1252", "replace")
        if len(found) >= raw.NAME:
            self.new.note(f"symbol-lost: A symbol's name was cut to {raw.NAME - 1} letters")
        return found[: raw.NAME - 1]

    def record(self, kind, look, layer, box, body, **more):
        self.number += 1
        return Record(kind, look, layer, tuple(box), self.number, body, **more)

    def group(self, group, members):
        box = _Box()
        for member in members:
            if member.kind != raw.MARK or member.mark != raw.PLACED or len(members) == 1:
                box.join(member.box)
        body = struct.pack("<I4d", 0, *box.sides)
        if group.kind == raw.SYMBOL:
            info = group.info + b"\0"
            body += group.name.ljust(raw.NAME, b"\0") + info + b"\0" * (len(info) % 2)
        return self.record(group.kind, group.look, members[0].layer, box.sides, body, members=members)

    def reference_points(self, members):
        """The mark for where a group was put, which goes along the bottom of it."""
        box = _Box()
        for member in members:
            box.join(member.box)
        left, bottom, right, _ = box.sides
        right = right if right > left else left + 1
        return self.placed((left, bottom), (right, bottom), members[0].layer)

    def placed(self, first, second, layer):
        body = struct.pack("<H5d", raw.PLACED, *first, 0, *second)
        box = (first[0] - 1, first[1] - 1, first[0] + 1, first[1] + 1)
        return self.record(raw.MARK, 0, layer, box, body)

    def shape(self, shape, item, group):
        """The records for a shape. A line with several sides has one for each."""
        layer = shape.layer if shape.layer is not None else item.layer
        layer = layer if layer is not None else min(self.new.layers)
        if isinstance(shape, Marker):
            if shape.kind != REFERENCE or len(shape.places) != 2:
                self.new.note("marker-lost: A mark for the screen was left out")
                return []
            return [self.placed(*(point[:2] for point in shape.places), layer)]
        look = self.look(shape.pen, item, layer)
        if isinstance(shape, Text):
            return self.text(shape, look, layer)
        if isinstance(shape, (Line, Lines)):
            if group and group.kind == raw.DIMENSION and (arrow := self.arrow(shape, look, layer)):
                return [arrow]
            lines = shape.lines if isinstance(shape, Lines) else [shape.places]
            if isinstance(shape, Line) and shape.closed and len(shape.places) > 2:
                lines = [[*shape.places, shape.places[0]]]
            sides = [pair for line in lines for pair in itertools.pairwise(point[:2] for point in line)]
            return [self.line(a, b, look, layer) for a, b in sides]
        x, y = shape.centre[:2]
        start, end = (math.degrees(angle) for angle in sorted((shape.start, shape.end)))
        whole = end - start >= 360 - 1e-7
        start, end = (0, 360) if whole else (start % 360, end % 360)
        round_one = isinstance(shape, Arc) or math.isclose(*shape.radii, rel_tol=1e-9)
        if round_one:
            radius = shape.radius if isinstance(shape, Arc) else shape.radii[0]
            turn = 0 if whole or isinstance(shape, Arc) else math.degrees(shape.angle)
            start, end = (start, end) if whole else ((start + turn) % 360, (end + turn) % 360)
            body = struct.pack("<5d", x, y, radius, start, end)
            box = _round_box((x, y), (radius, radius), 0, start, end)
            return [self.record(raw.ARC, look, layer, box, body)]
        angle = math.degrees(shape.angle) % 360
        body = struct.pack("<7d", x, y, *shape.radii, angle, start, end)
        box = _round_box((x, y), shape.radii, shape.angle, start, end)
        return [self.record(raw.ELLIPSE, look, layer, box, body)]

    def arrow(self, shape, look, layer):
        """The program's own mark for an arrow, if that's what a shape is."""
        if not isinstance(shape, Line) or not shape.closed or len(shape.places) != 3:
            return None
        a, b, c = (point[:2] for point in shape.places)
        size = max(math.dist(a, b), math.dist(b, c), math.dist(c, a))
        for tip, one, other in (a, b, c), (b, c, a), (c, a, b):
            middle = (one[0] + other[0]) / 2, (one[1] + other[1]) / 2
            long, wide = math.dist(tip, middle), math.dist(one, other)
            if long > wide / 2 > 0 and abs(math.dist(tip, one) - math.dist(tip, other)) < 1e-4 * size:
                angle = math.degrees(math.atan2(middle[1] - tip[1], middle[0] - tip[0])) % 360
                up = wide / 2 / tables.MARKS[raw.ARROW][0][1][1]
                body = struct.pack("<H5d", raw.ARROW, *tip, angle, long, up)
                box = tip[0] - long, tip[1] - up, tip[0] + long, tip[1] + up
                return self.record(raw.MARK, look, layer, box, body)
        return None

    def line(self, first, second, look, layer):
        box = _Box()
        box.add(first, second)
        body = struct.pack("<4d", *first, second[0] - first[0], second[1] - first[1])
        return self.record(raw.LINE, look, layer, box.sides, body)

    def text(self, shape, look, layer):
        rows = shape.text.splitlines()
        if not shape.text.strip() or not shape.height > 0:
            return []
        height = shape.height / tables.CAPITAL
        usual = height * max(map(tables.width, rows))
        if shape.length and usual > WIDER * shape.length:
            # The letters can't be squeezed, so a narrower text has to be smaller to fit.
            self.new.note("text-changed: A text is smaller, as the letters are wider")
            height *= shape.length / usual
            usual = shape.length
        space = shape.line_spacing * shape.height - height
        align = next(bits for bits, name in ALIGNS.items() if name == shape.align) << 4
        flags = align | raw.UNDERLINED * shape.underlined | raw.BOLD * shape.bold
        # A line type means nothing for letters, but without one they wouldn't show.
        look = look & ~7 | 1
        x, y = shape.position[:2]
        length = shape.length if shape.length and self.original.program == PROGRAM else usual
        body = struct.pack("<6d", x, y, math.degrees(shape.angle) % 360, space, length, height)
        body += raw.LEAN.pack(tables.ITALIC if shape.slant else tables.UPRIGHT, flags, self.font(shape.font))
        letters = "\r\n".join(rows).encode("cp1252", "replace") + b"\0"
        body += letters + b"\0" * (len(letters) % 2)
        left = {"left": 0, "centre": -length / 2, "right": -length}[shape.align]
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        box = _Box()
        for along in (left, left + length):
            for up in (1.2 * height, -height / 3 - (len(rows) - 1) * (height + space)):
                box.add((x + along * cos - up * sin, y + along * sin + up * cos))
        return [self.record(raw.TEXT, look, layer, box.sides, body)]

    # Pens.

    def wanted(self, pen, item, layer):
        """The colour and width of a pen, where one that only has to be thin has no width."""
        colour = pen.colour
        if colour.by == "symbol":
            original = self.known.get(item.id)
            copies = [shape for shape in original.shapes if isinstance(shape, Reference)] if original else []
            colour = copies[0].colour if copies else Colour(by="layer")
        layer = self.new.layers.get(layer)
        rgb = self.new.rgb(colour if not colour.by or not layer else layer.colour) or self.visible
        width = pen.width * 100 or (pen.weight * DOT * 100 if pen.weight > 1 else 0)
        return tuple(rgb), min(65535, max(1, round(width))) if width else 0

    def look(self, pen, item, layer):
        """The pen and the line type for something, as they are in its record."""
        dashes = tuple(min(65535, max(1, round(length * 100))) for length in pen.dashes)
        key = self.wanted(pen, item, layer), dashes
        if key not in self.looks:
            self.looks[key] = self.pen(*key[0]) + 1 << 3 | self.line_type(dashes) + 1
        return self.looks[key]

    def choose_pens(self):
        """Give the pens that aren't in use to what the drawing has the most of, and to every colour before every width."""
        counts = Counter()
        left = [item for item in self.new.objects if item.id not in self.same]
        while left:
            item = left.pop()
            left += item.children
            for shape in item.shapes:
                if not isinstance(shape, Marker):
                    layer = item.layer if shape.layer is None else shape.layer
                    many = len(shape.lines) if isinstance(shape, Lines) else 1
                    counts[self.wanted(shape.pen, item, layer)] += many
        found = [look for look, _ in counts.most_common()]
        missing = [look for look in found if self.fitting(*look) is None]
        first = {}
        for look in missing:
            first.setdefault(look[0], look)
        for rgb, width in [*first.values(), *missing]:
            if self.fitting(rgb, width) is None:
                self.pens.claim((rgb, width or THIN))

    def fitting(self, rgb, width):
        """The place of a pen that's just right, which is then in use, or None."""
        for place, (other, thick) in enumerate(self.pens.settings):
            if other == rgb and (thick == width or not width and thick <= THICKEST_THIN):
                self.pens.kept.add(place)
                return place
        return None

    def pen(self, rgb, width):
        place = self.fitting(rgb, width)
        if place is None:
            self.new.note(f"line-changed: A line has the nearest pen, as there are only {PENS}")

            def apart(place):
                other, thick = self.pens.settings[place]
                return sum((a - b) ** 2 for a, b in zip(other, rgb, strict=True)), abs(thick - (width or THIN))

            place = min(range(PENS), key=apart)
        return place

    def line_type(self, dashes):
        if len(dashes) % 2:
            dashes = dashes * 2 if 2 * len(dashes) <= MOST_DASHES else dashes[:-1]
        place = self.types.exact(dashes)
        if place is None and not dashes:
            return SOLID
        if place is None:
            place = self.types.claim(dashes)
        if place is None:
            self.new.note(f"dash-changed: A line has the nearest style, as there are only {LINE_TYPES}")
            broken = range(1, LINE_TYPES)
            place = min(broken, key=lambda place: _unlike(self.types.settings[place], dashes))
        return place


def _unlike(style, dashes):
    """How far two line types are from each other. The number of dashes matters the most."""
    return abs(len(style) - len(dashes)), abs(sum(style) - sum(dashes))


def _same(one, other):
    return all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9) for a, b in zip(one, other, strict=True))


def _round_box(centre, radii, angle, start, end):
    """The box of part of an ellipse, whose angle is in radians and the others in degrees."""
    (x, y), (across, up) = centre, radii
    cos, sin = math.cos(angle), math.sin(angle)
    start, turn = math.radians(start), math.radians((end - start) % 360 or 360)
    # Where it's furthest to a side, up or down.
    sides = math.atan2(-up * sin, across * cos), math.atan2(up * cos, across * sin)
    angles = [start, start + turn]
    for side in (*sides, *(side + math.pi for side in sides)):
        side = start + (side - start) % math.tau
        if side <= start + turn:
            angles.append(side)
    box = _Box()
    for place in angles:
        a, b = across * math.cos(place), up * math.sin(place)
        box.add((x + a * cos - b * sin, y + a * sin + b * cos))
    return box.sides


def _new_document():
    """An empty drawing with the program's usual settings."""
    head = bytearray(raw.HEAD)
    struct.pack_into("<H", head, 0, DRAWING)
    struct.pack_into("<Hd", head, raw.VERSION, raw.VERSIONS[0], 1)
    struct.pack_into("<4d", head, raw.SHEET, 0, 0, *SHEETS[0])
    for number, pattern in enumerate(tables.PATTERNS):
        struct.pack_into(f"<{len(pattern)}H", head, raw.PATTERNS + 2 * raw.PATTERN * number, *pattern)
    struct.pack_into(f"<{PENS}H", head, raw.WIDTHS, *tables.WIDTHS)
    colours = [tables.stored(rgb) for rgb in tables.COLOURS]
    struct.pack_into(f"<{len(colours)}I", head, raw.COLOURS, *colours)
    numbers = [0.0] * tables.HOW_MANY
    for place, value in tables.NUMBERS.items():
        numbers[place] = float(value)
    switches = [0] * tables.HOW_MANY
    for place, value in enumerate(tables.SWITCHES):
        switches[place] = value
    return Document(bytes(head), numbers=numbers, switches=struct.pack(f"<{len(switches)}h", *switches))
