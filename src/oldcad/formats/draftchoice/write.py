"""Turns a general drawing into a DraftChoice file."""

import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.draftchoice import dimensions, tables
from oldcad.formats.draftchoice import document as raw
from oldcad.formats.draftchoice.convert import convert, fill_of, middle
from oldcad.formats.draftchoice.document import Document, Look, Record, pack_real
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Dimension,
    Ellipse,
    Line,
    Marker,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.shared import curves, extent, ruling
from oldcad.shared.simplify import Limits, at_real_size
from oldcad.shared.writer import Writer

VERSION = 2151
LAYERS = 256  # that the program always writes
SYMBOL_NAME = 12  # letters
SCREEN = 600, 360  # pixels to fit the drawing in when it opens
PAGE = 0.27  # metres across on paper, for a drawing that doesn't say what scale it's at
# What the program starts with. The sixth and seventh are the decimals and the unit.
CHOICES = (2, 0, 1, 7, 6, 2, 1, 1, 0, 3, 1, 1, 1, 10, 1, 1, 1, 0, 0, 0, 0, 0, 1, 255, 0, 2, 2, 1, 1, 3, 2, 0, 0)
SWITCHES = bytes((0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1))
FILLS = [(fill, number) for number in (*range(1, 47), *range(67, 80), *range(129, 175)) if (fill := fill_of(number))]


def is_spline(shape):
    """Whether it's one of DraftChoice's own splines."""
    if isinstance(shape, BSpline):
        return _is_plain(shape) and len(shape.places) > 3 and shape.places[:2] == shape.places[-2:]
    if not isinstance(shape, Outline) or [type(part) for part in shape.parts] != [Line, BSpline, Line]:
        return False
    first, spline, last = (part.points for part in shape.parts)
    if shape.closed or not _is_plain(shape.parts[1]) or len(first) != 2 or len(last) != 2 or len(spline) < 3:
        return False
    ends = spline[0], middle(*spline[:2]), middle(*spline[-2:]), spline[-1]
    return all(math.dist(a, b) < 1e-9 for a, b in zip([*first, *last], ends, strict=True))


def _is_plain(spline):
    return spline.degree == 2 and not spline.knots and not spline.weights


def _keeps(thing):
    if isinstance(thing, Dimension):
        return isinstance(thing.style, dimensions.Ours)
    return thing.name in tables.STYLE_NAMES.values() if isinstance(thing, Pen) else is_spline(thing)


LIMITS = Limits(
    program="DraftChoice",
    unit="m",
    shapes=(Arc, Area, Bezier, Ellipse, Line, Marker, Reference, Text),
    styles=tables.STYLES,
    weights=(*tables.WEIGHTS, tables.WIDEST),
    symbol_colours=False,
    fills=tuple(fill for fill, _ in FILLS),
    palette=tables.COLOURS,
    own_colours=False,
    layers=LAYERS,
    layer_name=12,
    points=200,  # it counts them in a byte
    bare=False,
    spacing=True,
    text=255,
    letters="cp437",
    aligns=("left",),
    length_of=lambda text: tables.length_of(text) / tables.LETTER_WIDTH,
    degree=2,
    turned_arcs=False,
    furthest=1e30,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    return Records(original).run()


def _reals(*values):
    return b"".join(map(pack_real, values))


def _settings(new, source, step, angles):
    layers = []
    for number in range(1, LAYERS + 1):
        layer = new.layers.get(number) or drawing.Layer(number, new.layers[min(new.layers)].colour)
        name = (layer.name or f"{number}-Layer").encode("cp437", "replace").ljust(12)
        layers.append(Record(raw.LAYER, b"\x0c" + name + struct.pack("<BBH", layer.visible, 0, layer.colour.number)))
    if source:
        records = [record for record in source.records if record.kind not in raw.OBJECTS and record.kind != raw.SYMBOL]
        first = next((place for place, record in enumerate(records) if record.kind == raw.LAYER), len(records))
        others = [record for record in records if record.kind != raw.LAYER]
        return [*others[:first], *layers, *others[first:]]
    left, bottom, right, top = around(new)
    scale = min(SCREEN[0] / (right - left or 1), SCREEN[1] / (top - bottom or 1))
    grid = 10 ** round(math.log10(max(right - left, top - bottom, 1e-9) / 20))
    margin = 4 / scale
    window = left - margin, bottom - margin, VERSION, scale, grid, grid, grid / 4, grid / 4
    decimals, text = angles if angles[1] else (CHOICES[5], 40 * grid / 200)
    sizes = 1, 0, 1.57, grid, grid, grid / 4, grid / 4, text, 1.2, step, step, step / 5, 1.5708, 1
    unit = next((number for number, (name, _, _) in tables.UNITS.items() if name == new.unit), 2)
    choices = [*CHOICES[:5], decimals, unit, *CHOICES[7:]]
    return [
        Record(raw.WINDOW, _reals(*window)),
        Record(3, struct.pack("<H", 1)),
        Record(raw.OLD_WINDOW, _reals(scale, scale)),
        *layers,
        Record(
            raw.NEW_SIZES,
            _reals(*sizes)
            + struct.pack("<H", 1)
            + _reals(0, text, 0.1524, 0, 0, 0.0381, 0.125, 0.0381, 10, 1)
            + struct.pack("<HH", 1, 0),
        ),
        Record(raw.CHOICES, struct.pack("<33H", *choices)),
        Record(15, SWITCHES),
    ]


def around(new):
    """The left, bottom, right and top of everything, near enough for a window."""
    points = []
    for found in new.walk():
        shape = found.shape
        if isinstance(shape, Text):
            size = tables.length_of(shape.text) * shape.width / tables.LETTER_WIDTH
            cos, sin = math.cos(shape.angle) * size, math.sin(shape.angle) * size
            corners = [shape.position, (shape.position[0] + cos, shape.position[1] + sin)]
        elif isinstance(shape, (Dimension, Marker)):
            corners = shape.places
        elif isinstance(shape, Reference):
            corners = [shape.place.origin[:2]]
        else:
            corners = [point for line in curves.strokes(shape, math.inf) for point in line]
        points += [found.place.point(point) for point in corners] if found.place else corners
    if not points:
        return 0, 0, 0.27, 0.19
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


class Records(Writer):
    """Makes the records for a drawing. Key CAD Complete has nearly the same ones, with other `tables`.

    `steps` is how long the size that dashes and hatches start as is on each layer, and `angles` the decimals and the
    height of the text of every angle.
    """

    limits, document, everywhere = LIMITS, Document, True
    record_class = Record
    fills = FILLS
    tables = tables
    rounds = True  # it has dimensions for a radius and a diameter
    angle_text = 0  # which of the sizes of text in a file is for angles

    def convert(self, source):
        return convert(source, tolerant=True)

    def is_known(self, source):
        return source.real_version >= 200

    def unchanged(self):
        return super().unchanged() if self.before.symbols == self.original.symbols else {}

    def prepared(self):
        original, angles = at_real_size(self.original), None
        size = drawing.UNITS.get(original.unit, 1) / 1000 / tables.CAPITALS
        if self.same:
            angles = self.source.unit[1], self.source.text_size[self.angle_text] / size
        usual = extent.millimetre(original)
        original, angles = dimensions.remade(original, self.same, usual, angles, self.tables.UNITS, self.rounds)
        self.angles = angles[0], angles[1] * size
        return original

    def file(self):
        new, source = self.new, self.source if self.same else None
        document = Document(source.version, banner=source.banner) if source else Document(VERSION, banner=True)
        left, bottom, right, top = around(new)
        usual = max(right - left, top - bottom) / PAGE or 1
        self.start(usual)
        document.records = _settings(new, source, min(self.steps.values()), self.angles)
        for symbol in new.symbols:
            records = self.made(symbol.children)
            name = symbol.name.encode("cp437", "replace")[:SYMBOL_NAME]
            document.records.append(Record(raw.SYMBOL, struct.pack("<HB", len(records), len(name)) + name))
            document.records += records
        document.records += self.made(new.objects)
        return document.to_bytes()

    def start(self, scale):
        """Gives the symbols their numbers and the layers their steps."""
        self.numbers = {symbol.id: number for number, symbol in enumerate(self.new.symbols, 1)}
        layers = self.new.layers.items()
        self.steps = {number: (layer.scale or scale) * tables.STEP / 1000 for number, layer in layers}

    def put(self, item, layer=1):
        if item.id in self.same and not isinstance(item.source, self.record_class):
            item = replace(item, id=None)  # as there's nothing to keep
        super().put(item, layer)

    def step(self, layer):
        return self.steps.get(layer, min(self.steps.values()))

    def look(self, layer, pen=None, fill=None):
        step = self.step(layer)
        look = Look(layer=layer, spacing=step)
        if pen:
            weights = self.tables.WEIGHTS
            look.width = weights.index(pen.weight) if pen.weight in weights else 2
            named = {name: number for number, name in self.tables.STYLE_NAMES.items()}
            look.style = named.get(pen.name, 0)
            if any(pen.dashes):
                look.style, look.spacing = self.dashes(pen.dashes)
        if fill:
            known, look.fill = next(pair for pair in self.fills if ruling.alike(pair[0], fill))
            if ruling.spacing(fill) and not (pen and any(pen.dashes)):
                look.spacing = self.spacing(fill, known, step)
        return look

    def spacing(self, fill, known, step):
        return step * ruling.spacing(fill) / ruling.spacing(known)

    def dashes(self, dashes):
        for number, pattern in enumerate(self.tables.STYLES):
            if len(pattern) == len(dashes):
                size = sum(dashes) / sum(pattern)
                if all(math.isclose(a * size, b, abs_tol=1e-6 * size) for a, b in zip(pattern, dashes, strict=True)):
                    return number, size
        raise FormatError("There's no line style like that")

    def add(self, kind, look, *values, after=b""):
        self.found.append(self.record(kind, look, *values, after=after))

    def record(self, kind, look, *values, after=b""):
        head = struct.pack("<HBBBBH", look.style, look.width, look.font, look.fill, 0, look.layer)
        return self.record_class(kind, head + pack_real(look.spacing) + _reals(*values) + after)

    def dimension(self, shape, layer):
        """One of the program's own, whose radius is how tall its letters are."""
        look, style, height = self.look(layer, shape.pen), shape.style, shape.radius / tables.CAPITALS
        if shape.kind == "angle":
            radius = math.dist(*shape.places[:2])
            start, end = (math.atan2(y - shape.places[0][1], x - shape.places[0][0]) for x, y in shape.places[1:])
            self.curve(Arc(shape.places[0], radius, start, start + (end - start) % math.tau), look, raw.ANGLE)
            return
        look.style, look.width, look.font = style.unit, style.details & 255, style.details >> 8
        start, step = shape.places[0], _step(*shape.places)
        sizes = height, height * dimensions.WIDTH
        if shape.kind == "linear":
            self.add(raw.DIMENSION, look, *start, *step, *sizes, after=struct.pack("<H", 1))
        else:
            self.add(raw.RADIUS, look, *start, *step, *sizes[::-1], after=bytes(2))

    def text(self, shape, layer):
        look = self.look(layer, shape.pen)
        places = _text(shape, look)
        self.add(raw.TEXT, look, *places, after=_letters(shape.text))

    def reference(self, shape, layer):
        place = shape.place
        across, up = place.scale
        values = *place.origin[:2], across, -up if place.mirrored else up, place.angle, 0
        self.add(raw.USE, self.look(layer), *values, after=struct.pack("<H", self.numbers[shape.target]))

    def marker(self, shape, layer):
        for point in shape.points:
            self.add(raw.MARK, self.look(layer), *point)

    def area(self, shape, layer):
        outline = shape.boundaries[0]
        if isinstance(outline, list):
            outline = Line(outline, shape.pen, not shape.open)
        self.outline(outline, self.look(layer, shape.pen, shape.fill), shape.pen, True)

    def path(self, shape, layer):
        self.outline(shape, self.look(layer, shape.pen), shape.pen)

    round = path

    def outline(self, shape, look, pen, filled=False):
        """A line or a curve, or what's around an area."""
        if isinstance(shape, (Arc, Ellipse)):
            self.curve(shape, look)
        elif isinstance(shape, Bezier):
            start, control, end = shape.points
            self.add(raw.BEZIER, look, *start, *_step(start, end), *_step(start, control))
        elif is_spline(shape):
            points = shape.points[:-1] if isinstance(shape, BSpline) else shape.parts[1].points
            self.add(raw.SPLINE, look, *points[0], after=_steps(points))
        elif len(shape.points) == 2 and not shape.closed and not filled:
            self.add(raw.LINE, look, *shape.points[0], *_step(*shape.points))
        else:
            points = [*shape.points, shape.points[0]] if shape.closed else shape.points
            if pen and pen.inside:
                look.font = tables.BOX
                if pen.weight == tables.WIDEST:
                    look.width = look.font = tables.NO_LINE
            self.add(raw.POLYLINE, look, *points[0], after=_steps(points))

    def curve(self, shape, look, kind=raw.ARC):
        """A circle, an ellipse or a part of one."""
        x, y = shape.centre[:2]
        across, up, angle = (shape.radius, shape.radius, 0) if isinstance(shape, Arc) else (*shape.radii, shape.angle)
        if not across or not up:
            return
        aspect = across / up
        if abs(shape.end - shape.start) >= math.tau * (1 - 1e-12):
            self.add(raw.CIRCLE if kind == raw.ARC else kind, look, x, y, across, 0, aspect, -angle)
            return
        # They go clockwise here.
        start, end = -max(shape.start, shape.end), -min(shape.start, shape.end)
        turns = math.floor(start / math.tau) * math.tau if not -math.tau <= start <= math.tau else 0
        self.add(kind, look, x, y, across, aspect, start - turns, end - turns)


def _step(a, b):
    return b[0] - a[0], b[1] - a[1]


def _steps(points):
    """The way from each point to the next. They're added up as they'll be when they're read, to not drift."""
    x, y = (raw.real(pack_real(value)) for value in points[0])
    found = [struct.pack("<HH", 0, len(points) - 1)]
    for point in points[1:]:
        step = [pack_real(value) for value in _step((x, y), point)]
        x, y = x + raw.real(step[0]), y + raw.real(step[1])
        found += step
    return b"".join(found)


def _text(shape, look):
    height, width = shape.height / tables.CAPITALS, shape.width / tables.LETTER_WIDTH
    look.font = int(shape.font) if shape.font.isdigit() and int(shape.font) < 256 else 0
    down = tables.BASELINE * height
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    return shape.position[0] + sin * down, shape.position[1] - cos * down, width, height, cos, sin


def _letters(text):
    data = text.encode("cp437", "replace")
    return bytes([len(data)]) + data
