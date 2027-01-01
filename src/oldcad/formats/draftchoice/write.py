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
from oldcad.shared import curves, extent
from oldcad.shared.simplify import Limits, at_real_size, simplify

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
        return _is_plain(shape) and len(shape.points) > 3 and shape.points[:2] == shape.points[-2:]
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
    source, same = original.source, []
    if isinstance(source, Document) and source.real_version >= 200:
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        if before.symbols == original.symbols:
            were = {item.id: item for item in before.everything()}
            same = [item.id for item in original.everything() if were.get(item.id) == item]
    original, angles = at_real_size(original), None
    if same:
        height = source.text_size[0] * tables.CAPITALS * 1000 / drawing.UNITS.get(original.unit, 1)
        angles = source.unit[1], height
    original, angles = dimensions.remade(original, same, extent.millimetre(original), angles)
    new = simplify(original, LIMITS, same=same)
    document = Document(source.version, banner=source.banner) if same else Document(VERSION, banner=True)
    left, bottom, right, top = around(new)
    usual = max(right - left, top - bottom) / PAGE or 1
    steps = {number: (layer.scale or usual) * tables.STEP / 1000 for number, layer in new.layers.items()}
    size = angles[1] * drawing.UNITS.get(original.unit, 1) / 1000 / tables.CAPITALS
    document.records = _settings(new, source if same else None, min(steps.values()), (angles[0], size))
    numbers = {symbol.id: number for number, symbol in enumerate(new.symbols, 1)}
    shapes = Shapes(same, numbers, steps)
    for symbol in new.symbols:
        records = [record for item in symbol.children for record in shapes.records(item)]
        name = symbol.name.encode("cp437", "replace")[:SYMBOL_NAME]
        document.records.append(Record(raw.SYMBOL, struct.pack("<HB", len(records), len(name)) + name))
        document.records += records
    for item in new.objects:
        document.records += shapes.records(item)
    return document.to_bytes(), new.notes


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
            corners = shape.points
        elif isinstance(shape, Reference):
            corners = [shape.place.origin[:2]]
        else:
            corners = [point for line in curves.strokes(shape, math.inf) for point in line]
        points += [found.place.point(point) for point in corners] if found.place else corners
    if not points:
        return 0, 0, 0.27, 0.19
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


class Shapes:
    """Makes the records for shapes that have been cut down to the ones that there are.

    `numbers` has the number of each symbol, and `steps` how long the size that dashes and hatches
    start as is on each layer.
    """

    record_class = Record
    fills = FILLS
    tables = tables

    def __init__(self, same, numbers, steps):
        self.same, self.numbers, self.steps = same, numbers, steps

    def records(self, item):
        if item.id in self.same and isinstance(item.source, self.record_class):
            return [item.source]
        layer = item.layer if item.layer is not None else 1
        step = self.steps.get(layer, min(self.steps.values()))
        return [record for shape in item.shapes for record in self.shape(shape, layer, step)]

    def look(self, layer, step, pen=None, fill=None):
        look = Look(layer=layer, spacing=step)
        if pen:
            weights = self.tables.WEIGHTS
            look.width = weights.index(pen.weight) if pen.weight in weights else 2
            named = {name: number for number, name in self.tables.STYLE_NAMES.items()}
            look.style = named.get(pen.name, 0)
            if any(pen.dashes):
                look.style, look.spacing = self.style(pen.dashes)
        if fill:
            plain = fill.spaced(1)
            known, look.fill = next(
                pair for pair in self.fills if pair[0].spaced(1) == replace(plain, colour=pair[0].colour)
            )
            if fill.spacing and not (pen and any(pen.dashes)):
                look.spacing = self.spacing(fill, known, step)
        return look

    def spacing(self, fill, known, step):
        return step * fill.spacing / known.spacing

    def style(self, dashes):
        for number, pattern in enumerate(self.tables.STYLES):
            if len(pattern) == len(dashes):
                size = sum(dashes) / sum(pattern)
                if all(math.isclose(a * size, b, abs_tol=1e-6 * size) for a, b in zip(pattern, dashes, strict=True)):
                    return number, size
        raise FormatError("There's no line style like that")

    def record(self, kind, look, *values, after=b""):
        head = struct.pack("<HBBBBH", look.style, look.width, look.font, look.fill, 0, look.layer)
        return self.record_class(kind, head + pack_real(look.spacing) + _reals(*values) + after)

    def dimension(self, shape, look):
        """One of the program's own, whose radius is how tall its letters are."""
        style, height = shape.style, shape.radius / self.tables.CAPITALS
        if shape.kind == "angle":
            radius = math.dist(*shape.points[:2])
            start, end = (math.atan2(y - shape.points[0][1], x - shape.points[0][0]) for x, y in shape.points[1:])
            arc = Arc(shape.points[0], radius, start, start + (end - start) % math.tau)
            return _round(arc, lambda _, *values: [self.record(raw.ANGLE, look, *values)])
        look.style, look.width, look.font = style.unit, style.details & 255, style.details >> 8
        start, step = shape.points[0], _step(*shape.points)
        sizes = height, height * dimensions.WIDTH
        if shape.kind == "linear":
            return [self.record(raw.DIMENSION, look, *start, *step, *sizes, after=struct.pack("<H", 1))]
        return [self.record(raw.RADIUS, look, *start, *step, *sizes[::-1], after=bytes(2))]

    def shape(self, shape, layer, step):
        """The records for a shape that's been cut down to the ones that there are."""
        pen, fill = getattr(shape, "pen", None), None
        outline, closed = shape, True
        if isinstance(shape, Area):
            fill, closed = shape.fill, not shape.open
            outline = shape.boundaries[0]
            if isinstance(outline, list):
                outline = Line(outline, pen, closed)
        look = self.look(layer, step, pen, fill)

        def record(kind, *values, after=b""):
            return [self.record(kind, look, *values, after=after)]

        if isinstance(outline, Text):
            return record(raw.TEXT, *_text(outline, look), after=_letters(outline.text)) if outline.text.strip() else []
        if isinstance(outline, Reference):
            place = outline.place
            across, up = place.scale
            values = *place.origin[:2], across, -up if place.mirrored else up, place.angle, 0
            return record(raw.USE, *values, after=struct.pack("<H", self.numbers[outline.target]))
        if isinstance(outline, Marker):
            return [found for point in outline.points for found in record(raw.MARK, *point)]
        if isinstance(outline, (Arc, Ellipse)):
            return _round(outline, record)
        if isinstance(outline, Dimension):
            return self.dimension(outline, look)
        if isinstance(outline, Bezier):
            start, control, end = outline.points
            return record(raw.BEZIER, *start, *_step(start, end), *_step(start, control))
        if is_spline(outline):
            points = outline.points[:-1] if isinstance(outline, BSpline) else outline.parts[1].points
            return record(raw.SPLINE, *points[0], after=_steps(points))
        points = outline.points
        if len(points) == 2 and not outline.closed and not fill:
            return record(raw.LINE, *points[0], *_step(*points))
        points = [*points, points[0]] if outline.closed else points
        if pen and pen.inside:
            look.font = tables.BOX
            if pen.weight == tables.WIDEST:
                look.width = look.font = tables.NO_LINE
        return record(raw.POLYLINE, *points[0], after=_steps(points))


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


def _round(shape, record):
    x, y = shape.centre[:2]
    across, up, angle = (shape.radius, shape.radius, 0) if isinstance(shape, Arc) else (*shape.radii, shape.angle)
    if not across or not up:
        return []
    aspect = across / up
    if abs(shape.end - shape.start) >= math.tau * (1 - 1e-12):
        return record(raw.CIRCLE, x, y, across, 0, aspect, -angle)
    # They go clockwise here.
    start, end = -max(shape.start, shape.end), -min(shape.start, shape.end)
    turns = math.floor(start / math.tau) * math.tau if not -math.tau <= start <= math.tau else 0
    return record(raw.ARC, x, y, across, aspect, start - turns, end - turns)


def _text(shape, look):
    height, width = shape.height / tables.CAPITALS, shape.width / tables.LETTER_WIDTH
    look.font = int(shape.font) if shape.font.isdigit() and int(shape.font) < 256 else 0
    down = tables.BASELINE * height
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    return shape.position[0] + sin * down, shape.position[1] - cos * down, width, height, cos, sin


def _letters(text):
    data = text.encode("cp437", "replace")
    return bytes([len(data)]) + data
