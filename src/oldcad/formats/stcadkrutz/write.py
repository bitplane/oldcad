"""Turns a general drawing into an ST-CAD file.

The program has lines, circles, ellipses, texts, points, dimensions and filled areas with four corners. So a line with
more corners is a group of lines, and so is a hatching, and an area is a group of smaller ones.
"""

import itertools
import math
import statistics
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.stcadkrutz import document as raw
from oldcad.formats.stcadkrutz import figures, own, tables
from oldcad.formats.stcadkrutz.convert import HATCHING, PROGRAM, WORDS, convert
from oldcad.formats.stcadkrutz.document import Document, Record
from oldcad.model.drawing import UNITS, Layer
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Hatch, Line, Lines, Marker, Pen, Text
from oldcad.shared import curves, dimensions, geometry, parts, triangles
from oldcad.shared.colours import apart
from oldcad.shared.extent import around
from oldcad.shared.simplify import DOT, Limits, at_real_size, nearest_style, simplify

ROUGH = 0.02  # millimetres on paper that short lines can be from a curve
ROOM = 1.05  # how much bigger than the drawing a sheet has to be
STEPS = 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5, 8, 10  # for a scale, times any power of 10
MOST_LETTERS = 255
MOST_GROUPS = 65535
THINNEST = 0.13  # how wide a line is that doesn't say, in millimetres
WIDEST = 65.535
NARROWEST, BROADEST = 0.05, 20  # times as wide as usual
STYLES = {dashes: number for number, dashes in reversed(tables.STYLES.items()) if dashes}
# What the program has after the layers in a new drawing: the settings, and some switches after the pens.
SETTINGS = 3.5, 1, 3, 2, tables.SWISS, 0, 0, 0, 10, 10, 0, 1, 1
SWITCHES = 1, 1, 1, 1, 1, 0, 1, 0, 1, 36, 5, 0, 0, 1, 1, 0, 1, 0, 1
DECIMALS = 3


def _keeps(shape):
    return isinstance(shape, Dimension) and isinstance(shape.style, own.Made)


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Lines, Arc, Ellipse, Area, Hatch, Text, Marker),
    styles=None,
    dashes=1000,
    weights=tuple(range(1, 100)),
    paper=(255, 255, 255),
    layers=256,
    first_layer=0,
    layer_name=31,
    text=MOST_LETTERS,
    letters="utf-8",
    length_of=tables.letters,
    slants=True,
    mirrored_text=True,
    wide_pens=True,
    wide_lines=True,
    spacing=True,
    holes=True,
    ends=True,
    several=True,
    groups=True,
    keeps=_keeps,
    keeps_fill=lambda fill: True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == replace(original, format=before.format):
        return source.to_bytes(), []
    return _Writer(original, source, before).run()


class _Writer:
    def __init__(self, original, source, before):
        self.original, self.same, self.notes = original, {}, []
        flat = at_real_size(original) is not original
        self.whole_sheet = bool(original.front and original.views) and not flat  # so what's in it has its size on paper
        unit = original.front.unit if self.whole_sheet else original.unit
        self.unit = unit if unit in tables.NUMBERS else {"ft": "in", "yd": "in", "mi": "km"}.get(unit, "mm")
        self.size = tables.MILLIMETRES[self.unit]
        alike = (
            before
            and source.start.startswith(raw.DRAWING)
            and source.version == raw.LATEST
            and (before.unit, before.sheets, before.views) == (original.unit, original.sheets, original.views)
        )
        self.source = source if alike else None
        if alike:
            were = {item.id: item for item in before.objects}
            self.same = {item.id: item.source for item in original.objects if were.get(item.id) == item}
            self.head = list(source.values)
            self.settings = bytearray(source.settings)
            self.move = self.head[4:6]
            self.scale = 1 / self.head[11]  # how many times smaller things are on paper
        else:
            self.start(original)
        self.records, self.group, self.widths = [], 0, {}

    def start(self, original):
        """The settings of a new drawing."""
        size, self.scale, corner = self.sheet(original)
        self.move = [tables.single(-place) if place else 0 for place in corner]  # millimetres
        kind, way = _kind(size)
        number = tables.NUMBERS[self.unit]
        ways = 0, DECIMALS, 0, DECIMALS, 0, 0
        self.head = [0, 0, 0, 0, *self.move, 0, *size, kind, way, 1 / self.scale, number, *ways, 1]
        self.settings = bytearray(raw.SETTINGS.pack(*SETTINGS))
        for pen in range(raw.PENS):
            self.settings += struct.pack(">H2B", round(THINNEST * 1000), pen, 0)
        self.settings += bytes(SWITCHES)

    def run(self):
        plain = self.with_dimensions(self.original)
        rough = ROUGH * self.scale / self.size
        self.new = simplify(at_real_size(plain), replace(LIMITS, unit=self.unit), rough, same=self.same)
        for note in self.notes:
            self.new.note(note)
        self.choose_widths()
        self.choose_layers()
        # Groups that stay as they are keep their numbers.
        self.taken = {record.group for records in self.same.values() for record in _all(records)}
        kept = {number for number, _ in self.kept_groups()}
        self.taken |= kept
        for item in self.new.objects:
            self.object(item)
        self.head[3] = len(self.records)
        self.head[6] = sum(record.state & raw.SELECTED for record in self.records)
        self.head[19] = min(max([self.head[19], *(record.group + 1 for record in self.records)]), MOST_GROUPS)
        texts = self.source.texts if self.source else [b""] * raw.TEXTS
        start = raw.DRAWING + str(raw.LATEST).zfill(4).encode()
        try:
            head = raw.HEAD.pack(*self.head)
        except (struct.error, OverflowError) as error:
            raise FormatError("The drawing is too big for ST-CAD") from error
        return Document(start, texts, head, self.layers, bytes(self.settings), self.records).to_bytes(), self.new.notes

    def kept_groups(self):
        """The groups of what stays as it is, whose records are in the objects in them."""
        for item in self.new.objects:
            if item.id in self.same:
                for record in _records(item):
                    if record.group:
                        yield record.group, record

    # The sheet.

    def sheet(self, original):
        """The size of the sheet in millimetres, how many times smaller things are on it, and where its corner is in the
        drawing, in millimetres. It's the drawing's own, or one with room for it."""
        real = UNITS.get(original.unit, 1)
        if original.front:
            size, scale, corner = original.millimetres, 1, (0, 0)
            if not self.whole_sheet and original.views:
                ((_, view),) = original.views.items()
                scale, inch = view.scale, UNITS.get(original.front.unit, 1)
                places = zip(view.origin, view.corner, strict=True)
                corner = [-(start * real + place * inch * scale) for start, place in places]
            return size, scale, [0 if abs(place) < 1e-9 * scale else place for place in corner]
        edges = around(original)
        left, bottom, right, top = edges if all(map(math.isfinite, edges)) else (0, 0, 0, 0)
        wide, high = (right - left) * ROOM, (top - bottom) * ROOM
        scale = self.find_scale(original, wide, high, real)
        sides = sorted(tables.SHEETS.items(), reverse=True)
        fits = [
            size[::-1] if high > wide else size
            for _, size in sides
            if max(wide, high) <= size[0] * scale and min(wide, high) <= size[1] * scale
        ]
        size = fits[1 if len(fits) > 1 else 0] if fits else [max(10, math.ceil(side / scale)) for side in (wide, high)]
        here, corner = [length * scale for length in size], (0, 0)
        if left < 0 or bottom < 0 or right > here[0] or top > here[1]:
            corner = [(left + right - here[0]) / 2, (bottom + top - here[1]) / 2]
        if scale != 1:
            self.notes.append(f"scale-changed: It's at 1:{scale:g} on the sheet")
        return size, scale, corner

    def find_scale(self, original, wide, high, real):
        """How many times smaller a drawing without a sheet has to be, going by its texts and its size."""
        known = {layer.scale for layer in original.layers.values() if layer.scale}
        known |= {item.scale for item in original.everything() if item.scale}
        if len(known) == 1:
            return known.pop()
        long, short = tables.SHEETS[4]
        fits = max(max(wide, high) / long, min(wide, high) / short)
        tall = [
            shape.height * real
            for item in original.everything()
            for shape in item.picture
            if isinstance(shape, Text) and shape.height and shape.height > 0 and not shape.on_paper
        ]
        if tall:
            usual = statistics.median(tall) / SETTINGS[0]
            scale = min(_scales(), key=lambda step: abs(math.log(step / usual)))
            if fits / 4 <= scale <= fits * 8:
                return scale
        if 0.1 < fits <= 1 or not fits:
            return 1
        return next(step for step in _scales() if step >= fits)

    # Dimensions.

    def with_dimensions(self, original):
        """A drawing with the program's own dimensions."""
        size = UNITS.get(original.unit, 1)  # millimetres in one of the drawing's units
        paper = self.scale / size  # a millimetre on paper, in the drawing's unit
        usual = SETTINGS[0] * paper

        def factor(item):
            return 2 if self.whole_sheet and dimensions.has_another_size(original, item) else 1

        if not any(_measures(item) for item in self.same_items()):
            looks = []
            dimensions.remade(original, self.same, lambda item: looks.append(own.look_of(item, usual)), placed=False)
            if looks := [look for look in looks if look]:
                high, inside = own.usual(looks, 1 / paper)
                if 0 < high < 1000:
                    struct.pack_into(">fH", self.settings, 0, high, 1 + inside)
        high, way, *_ = raw.SETTINGS.unpack_from(self.settings)
        values = self.head
        look = figures.Look(
            1, high * paper, way == 2, unit=values[12], scientific=values[15] == 1, angles=values[17]
        )  # with its height in the unit of the drawing

        def make(item):
            found = own.look_of(item, usual)
            return found and own.made(item, found, look, size, factor(item), self.notes.append)

        return dimensions.remade(original, self.same, make, placed=False)

    def same_items(self):
        return [item for item in self.original.objects if item.id in self.same]

    # Pens and layers.

    def choose_widths(self):
        """How wide each pen is, as every line of one colour has the same width. It's the one that most of them have."""
        if self.source:
            self.widths = {pen: width / 1000 for pen, width in enumerate(self.source.widths)}
            return
        found = {}
        for seen in self.new.walk(hidden=True):
            shape = seen.shape
            pen = getattr(shape, "pen", None)
            if pen and not isinstance(shape, (Text, Dimension)):
                number = self.ink(pen.colour, seen.layer, quiet=True)
                found.setdefault(number, Counter())[round(self.width(pen), 3)] += 1
        self.widths = {pen: min(widths.most_common(1)[0][0], WIDEST) for pen, widths in found.items()}
        for pen, width in self.widths.items():
            struct.pack_into(">H", self.settings, raw.SETTINGS.size + 4 * pen, round(width * 1000))

    def width(self, pen):
        """How wide a line is in millimetres on paper."""
        return pen.width * (1 if pen.on_paper else self.size / self.scale) or max(THINNEST, (pen.weight - 1) * DOT)

    def choose_layers(self):
        """A record for each layer. If some are from the file, they keep their numbers."""
        used = sorted(number for number in self.new.layers if number is not None and 0 <= number < 256)
        self.numbers = {number: number for number in used}
        if not self.source:
            self.numbers = {number: place for place, number in enumerate(used)}
        layers = {self.numbers[number]: self.new.layers[number] for number in used}
        old = self.source.layers if self.source else []
        was = convert(self.source).layers if self.source else {}
        self.layers = []
        for number in range(max([0, *layers, len(old) - 1]) + 1):
            layer = layers.get(number)
            if number < len(old) and (not layer or was.get(number) == layer):
                self.layers.append(old[number])
                continue
            layer = layer or Layer(number, tables.PENS[tables.BLACK])
            name = bytes(tables.encode(" ".join((layer.name or str(number)).split())))[:31]
            pen = self.nearest(layer.colour.rgb or tables.COLOURS[tables.BLACK])
            style = raw.LAYER.unpack(old[number])[2] if number < len(old) else tables.SOLID
            self.layers.append(raw.LAYER.pack(name, pen, style, int(layer.visible), 0))
        self.shown = [bool(data[-2] & 1) for data in self.layers]

    def nearest(self, rgb, quiet=False):
        """The pen for a colour."""
        rgb = tuple(rgb)
        if rgb in tables.COLOURS:
            return tables.COLOURS.index(rgb)
        if not quiet:
            self.new.note("colour-changed: A colour became the nearest one there is")
        return min(range(1, raw.PENS), key=lambda pen: apart(tables.COLOURS[pen], rgb))

    def ink(self, colour, layer, quiet=False):
        return self.nearest(self.new.rgb(colour, layer) or tables.COLOURS[tables.BLACK], quiet)

    def style(self, pen):
        """The type of line for the dashes of a pen. All of those have one size."""
        paper = self.scale if pen.on_paper else self.size
        dashes = [length * paper for length in pen.dashes] or [DOT * dots * self.scale for dots in pen.dots]
        if not any(dashes):
            return tables.SOLID
        near = nearest_style(dashes, list(STYLES), sized=True)
        if len(near) != len(dashes) or any(abs(a - b) > 0.1 * b + 0.01 for a, b in zip(near, dashes, strict=True)):
            self.new.note("dash-changed: A line has the nearest style that the program has")
        return STYLES[near]

    # Objects.

    def object(self, item):
        if item.id in self.same:
            self.records += _records(item)
            return
        first = len(self.records)
        self.add_all(item, item.layer)
        if len(self.records) - first > 1:
            group = self.next_group()
            for place in range(first, len(self.records)):
                data = bytearray(self.records[place].data)
                struct.pack_into(">H", data, 7, group)
                self.records[place] = Record(bytes(data))

    def next_group(self):
        self.group += 1
        while self.group in self.taken:
            self.group += 1
        if self.group > MOST_GROUPS:
            self.new.note("group-lost: Some of the things aren't in groups, as there are too many")
            return 0
        return self.group

    def add_all(self, item, layer):
        """An object and everything in it, as one group at most."""
        layer = layer if item.layer is None else item.layer
        self.word = item.word
        words = None
        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if words and isinstance(shape, Text):
                self.text(shape, on, raw.WORDS)
                words = None
                continue
            self.shape(shape, on)
            words = isinstance(shape, Dimension) and shape.style.style & raw.NO_NUMBER
        for child in item.children:
            self.add_all(child, layer)

    def add(self, kind, layer, colour, numbers, style=tables.SOLID, flags=0, body=b"", pen=None):
        """One object. Its colour can be that of its layer."""
        number = self.numbers.get(layer, 0)
        by_layer = pen is None and bool(colour.by) and layer in self.new.layers
        if pen is None:
            pen = self.ink(colour, layer)
        state = 0 if self.shown[number] else raw.OFF
        try:
            data = struct.pack(f">{len(numbers)}f", *numbers)
        except OverflowError as error:
            raise FormatError("The drawing is too big for ST-CAD") from error
        head = struct.pack(">BH4BH", kind, state, number, flags | by_layer, pen, style, 0)
        self.records.append(Record(head + data + body))

    def at(self, point):
        """A place in millimetres from the corner of the sheet."""
        return tuple(value * self.size + move for value, move in zip(point[:2], self.move, strict=True))

    def shape(self, shape, layer):
        if isinstance(shape, Area):
            self.area(shape, layer)
        elif isinstance(shape, Text):
            self.text(shape, layer)
        elif isinstance(shape, Dimension):
            self.dimension(shape, layer)
        elif isinstance(shape, Marker):
            for point in shape.points:
                self.add(raw.POINT, layer, Pen().colour, self.at(point))
        elif isinstance(shape, Hatch):
            self.rule(shape.boundaries, shape.spacing, shape.angle, shape.pen, layer)
        elif isinstance(shape, Lines):
            kind = raw.RULE if self.word == HATCHING else raw.LINE
            for points in shape.lines:
                self.line(points, shape.pen, layer, kind)
        elif isinstance(shape, (Arc, Ellipse)):
            self.ends(shape, layer)
            self.round(shape, layer)
        else:
            self.ends(shape, layer)
            points = [*shape.points, shape.points[0]] if shape.closed and len(shape.points) > 2 else shape.points
            endless = self.word == WORDS[raw.ENDLESS] and len(points) == 2
            ruled = self.word == WORDS[raw.RULE]
            self.line(points, shape.pen, layer, raw.ENDLESS if endless else raw.RULE if ruled else raw.LINE)

    def ends(self, shape, layer):
        """Arrows, as what they're made of."""
        if any(getattr(shape, "ends", ())):
            for part in parts.line_ends(shape, self.scale / self.size):
                self.shape(part, layer)

    def check_width(self, pen, layer):
        number = self.ink(pen.colour, layer, quiet=True)
        if (pen.width or pen.weight > 1) and abs(
            self.width(pen) - self.widths.get(number, THINNEST)
        ) > 0.05 + 0.1 * self.width(pen):
            self.new.note("width-changed: Lines with the same colour have the same width")

    def line(self, points, pen, layer, kind=raw.LINE):
        self.check_width(pen, layer)
        places, style = [self.at(point) for point in points], self.style(pen)
        kept = [a for a, b in itertools.pairwise([*places, None]) if a != b]
        for start, end in itertools.pairwise(kept if len(kept) > 1 else kept * 2):
            self.add(kind, layer, pen.colour, (*start, *end), style)

    def round(self, shape, layer):
        pen, (start, end) = shape.pen, sorted((shape.start, shape.end))
        self.check_width(pen, layer)
        whole = end - start >= math.tau * (1 - 1e-9)
        style, centre = self.style(pen), self.at(shape.centre)
        if isinstance(shape, Arc):
            radius = shape.radius * self.size
            if radius > 0 and start != end:
                ends = () if whole else (start % math.tau, end % math.tau)
                self.add(raw.CIRCLE if whole else raw.ARC, layer, pen.colour, (*centre, radius, *ends), style)
            return
        across, up = (abs(radius) * self.size for radius in shape.radii)
        if across and up and start != end:
            ends = () if whole else (start % math.tau, end % math.tau)
            kind = raw.ELLIPSE if whole else raw.PART
            self.add(kind, layer, pen.colour, (*centre, across, up, shape.angle % math.tau, *ends), style)

    def text(self, shape, layer, kind=raw.TEXT):
        rows = shape.text.split("\n")
        if not shape.text.strip() or not shape.height or shape.height <= 0:
            return
        known = {name: number for number, name in tables.FONTS.items()}
        font = known.get(shape.font, tables.SWISS)
        real = self.size / self.scale  # millimetres on paper for one in the drawing
        high = shape.height * real * tables.POINTS
        usual = max((tables.length(row, high, high, font) for row in rows), default=0)
        long = shape.length * real
        if not long and shape.width:
            long = max(map(tables.letters, rows)) * shape.width * real
        wide = high * (min(max(long / usual, NARROWEST), BROADEST) if long and usual else 1)
        # Letters that are upside down are backwards after half a turn.
        angle = shape.angle + math.pi * shape.mirrored
        turn = round(math.degrees(angle) * 10) % 3600
        lean = -round(math.degrees(shape.slant) * 10)
        align = {"left": 0, "centre": tables.CENTRE, "right": tables.RIGHT}[shape.align]
        high, wide = (min(round(value * 65536), 2**31 - 1) for value in (high, wide))
        if not high or not wide:
            return
        for number, row in enumerate(rows):
            said = tables.encode(row)
            if tables.decode(said) != row:
                self.new.note("text-lost: ST-CAD doesn't have some of the letters")
            if not row.strip():
                continue
            down = number * shape.line_spacing * shape.height * (-1 if shape.mirrored else 1)
            place = shape.position[0] + down * math.sin(shape.angle), shape.position[1] - down * math.cos(shape.angle)
            body = struct.pack(">2i2HhH", high, wide * (-1 if shape.mirrored else 1), font, turn, lean, 0)
            self.add(kind, layer, shape.pen.colour, self.at(place), align, body=body + bytes(said) + b"\0")

    def dimension(self, shape, layer):
        """One of the program's own dimensions, whose points are all in the shape."""
        kind, ends = shape.style.kind, shape.style.ends
        points = [self.at(point) for point in shape.points]
        *points, number = points
        if kind == raw.LENGTH:
            first, second, start, end = points
            angle = dimensions.way_to(start, end) % math.tau
            away = (start[1] - first[1]) * math.cos(angle) - (start[0] - first[0]) * math.sin(angle)
            numbers = *first, *second, away, angle, *number
        elif kind == raw.RADIUS:
            centre, edge, far = points
            long = math.dist(edge, far) * shape.style.numbers[0]
            numbers = *centre, *edge, long, dimensions.way_to(centre, edge) % math.tau, *number
        else:
            corner, *sides, start, end = points
            ways = [dimensions.way_to(corner, tip) % math.tau for tip in (start, end)]
            if (ways[1] - ways[0]) % math.tau > math.pi and _turned(shape.points):
                sides, ways, ends = sides[::-1], ways[::-1], ends[::-1]
            near = [(math.dist(corner, side), way) for side, way in zip(sides, ways, strict=True)]
            aside = dimensions.way_to(corner, number) % math.tau
            numbers = *corner, *near[0], *near[1], math.dist(corner, start), aside
        flags = ends[0] << 4 | ends[1] << 6
        self.add(kind, layer, shape.pen.colour, numbers, shape.style.style, flags)

    # Areas.

    def area(self, shape, layer):
        """An area, as pieces with four corners, and the lines round it."""
        fill, rough = shape.fill, ROUGH * self.scale / self.size
        edges = [[point[:2] for point in edge] for edge in curves.boundaries(shape, rough)]
        edges = [edge[:-1] if len(edge) > 1 and edge[0] == edge[-1] else edge for edge in edges]
        edges = [edge for edge in edges if len(edge) > 2]
        outline, pieces = 0, None
        if fill.marks and not fill.lines:
            self.new.note("fill-changed: A pattern became lines")
            for points in geometry.repeated_marks(edges, fill.marks, self.scale / self.size, geometry.MOST_CORNERS):
                self.line(points, Pen(colour=fill.colour), layer)
        elif fill.lines:
            for angle, spacing in fill.lines:
                self.rule(shape.boundaries, spacing * self.scale / self.size, angle, Pen(colour=fill.colour), layer)
        elif edges:
            pieces = [edges[0]] if len(edges) == 1 and _is_simple(edges[0]) else triangles.pieces(edges)
            if pieces is None:
                self.new.note("fill-lost: An area that's too complicated only has the lines round it")
            pen, strength = self.paint(fill, layer)
            by_layer = bool(fill.colour.by) and pen == self.ink(fill.colour, layer, quiet=True)
            line = shape.pen
            if pieces and len(edges) == 1 and len(pieces) == 1 and line and not shape.open:
                plain = self.ink(line.colour, layer, quiet=True) == pen and not line.dashes and not line.dots
                outline = raw.OUTLINED * (plain and bool(line.colour.by) == by_layer)
            for piece in pieces or ():
                corners = [point[:2] for point in piece]
                corners += corners[-1:] * (4 - len(corners))
                numbers = [value for corner in corners for value in self.at(corner)]
                self.add(raw.SOLID, layer, fill.colour, numbers, strength, outline | by_layer, pen=pen)
        if not shape.pen or outline:
            return
        for boundary in shape.boundaries:
            if isinstance(boundary, Arc):
                self.round(replace(boundary, pen=shape.pen), layer)
                continue
            points = [point[:2] for point in curves.flatten(boundary, rough)]
            self.line(points if shape.open else [*points, points[0]], shape.pen, layer)

    def paint(self, fill, layer):
        """The pen for a filled area, and how strong it is. The rest of the area is white."""
        rgb = tuple(self.new.rgb(fill.colour, layer) or tables.COLOURS[tables.BLACK])
        cover = fill.cover * (0.5 if fill.shade else 1)
        if fill.dots:
            cover = sum(byte.bit_count() for byte in fill.dots) / (8 * len(fill.dots))
        if cover < 1 and fill.back is None:
            self.new.note("fill-changed: An area hides what's behind it")
        if rgb in tables.COLOURS:
            return tables.COLOURS.index(rgb), 255 if cover >= 1 else min(254, round(cover * 256))
        rgb = [value * cover + 255 * (1 - cover) for value in rgb]
        found = []
        for pen in range(1, raw.PENS):
            least = [255 - value for value in tables.COLOURS[pen]]  # how much of the white each colour takes away
            size = sum(value * value for value in least)
            part = sum(a * (255 - b) for a, b in zip(least, rgb, strict=True)) / size if size else 0
            part = min(max(part, 0), 1)
            off = math.dist([255 - value * part for value in least], rgb)
            found.append((round(off, 1), -part, pen))
        off, part, pen = min(found)
        if off > 8:
            self.new.note("colour-changed: A colour became the nearest one there is")
        return pen, 255 if part <= -0.998 else round(-part * 256)

    def rule(self, boundaries, spacing, angle, pen, layer):
        """Lines all over an area."""
        edges = curves.boundaries(Area(boundaries, None), ROUGH * self.scale / self.size)
        edges = [[point[:2] for point in edge] for edge in edges]
        edges = [edge for edge in edges if len(edge) > 2]
        if edges:
            for points in geometry.hatch_lines(edges, spacing, angle, geometry.MOST_CORNERS):
                self.line(points, pen, layer, raw.RULE)


def _records(item):
    """The records that something was read from, in their order."""
    found = list(_all(item.source)) if item.source else []
    for child in item.children:
        found += _records(child)
    return found


def _all(source):
    return source if isinstance(source, tuple) else ()


def _measures(item):
    return any(isinstance(shape, Dimension) for shape in item.shapes) or any(map(_measures, item.children))


def _turned(points):
    """Whether an angle was mirrored, as its sides go round the wrong way then."""
    corner, _, _, start, end, number = points
    ways = [dimensions.way_to(corner, place) for place in (start, number, end)]
    return (ways[1] - ways[0]) % math.tau > (ways[2] - ways[0]) % math.tau


def _is_simple(points):
    """Whether an area is one that the program fills as it is."""
    if len(points) > 4:
        return False
    turns = [
        (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        for a, b, c in zip(points, points[1:] + points[:1], points[2:] + points[:2], strict=True)
    ]
    return len(points) == 3 or all(turn >= 0 for turn in turns) or all(turn <= 0 for turn in turns)


def _kind(size):
    """Which of the program's sheets has a size in millimetres, and which way it is."""
    for kind, (long, short) in tables.SHEETS.items():
        for sides, way in (((long, short), tables.LEVEL), ((short, long), tables.UPRIGHT)):
            if all(abs(a - b) < 0.1 for a, b in zip(sides, size, strict=True)):
                return kind, way
    return tables.OWN_SHEET, tables.FREE


def _scales():
    """The scales that a drawing can have if it doesn't say."""
    return (step * 10.0**power for power in range(-9, 13) for step in STEPS)
