"""Turns a general drawing into a JustCad file.

What came from one stays the same kind of file, and whatever hasn't changed keeps its records. Anything else
becomes a drawing.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.justcad import dimensions, labels, tables
from oldcad.formats.justcad import document as raw
from oldcad.formats.justcad.convert import ALIGNS, OFFSET, PROGRAM, TALL, WIDE, convert
from oldcad.formats.justcad.document import Document, Record, Settings, Strand, Tile
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Marker, Text
from oldcad.shared import native
from oldcad.shared.extent import millimetre
from oldcad.shared.simplify import Limits, at_real_size, simplify

LETTERS = 900  # in a text. The program stops at 99 when one is typed, but this many can be loaded and saved
MOST_RECORDS = 50000  # which is what the program was tried with. It stops at 60000
FURTHEST = 1e9  # inches
CLOSE = 1e-9
WIDER = 1.2  # times longer than it should be that a text can get before its letters have to be smaller
HEIGHT = 4.0  # inches, of a text or an arrow, unless something says otherwise
LAYERS_IN_LIST = 256
METRIC = b"br"
FONTS = "Arial", "Courier New", "MS Sans Serif", "MS Serif", "Palatino Linotype", "Tahoma", "Times New Roman", "Verdana"
POINTS = {raw.LINEAR: 5, raw.RADIAL: 5, raw.LEADER: 4, raw.ANGULAR: 5}


def keeps(thing):
    """Whether something odd can stay: a whole ellipse, part of a round one, or one of the program's own dimensions."""
    if isinstance(thing, Ellipse):
        return _whole(thing) or math.isclose(*thing.radii, rel_tol=1e-6)
    return isinstance(thing, Dimension) and isinstance(thing.style, labels.Style) and _complete(thing)


def _whole(curve):
    return abs(curve.end - curve.start) >= math.tau - CLOSE


def _complete(dimension):
    return len(dimension.places) == POINTS.get(dimension.style.kind)


LIMITS = Limits(
    program="JustCad",
    unit="in",
    shapes=(Arc, Line, Marker, Text),
    styles=tables.DASHES,
    in_dots=True,
    palette=tables.PENS,
    paper=tables.BLACK,
    first_layer=0,
    layers=LAYERS_IN_LIST,
    hides_layers=False,
    text=LETTERS,
    letters="cp1252",
    length_of=lambda text: tables.width(text) / tables.LETTER,
    underlines=True,
    furthest=FURTHEST,
    keeps=keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if source and source.kind in (raw.HATCH, raw.LINES):
        if _still_definition(original, source.kind):
            return _definition(original, before)
        source = before = None
    same = _unchanged(before.objects, original.objects) if before and original.unit == before.unit else set()
    plain = replace(original, objects=[_loose(item, original.unit != "in") for item in original.objects])
    plain.symbols = [_loose(item, True) for item in original.symbols]
    real = at_real_size(plain)
    new = simplify(dimensions.remade(real, same, millimetre(real), FONTS), LIMITS, same=same)
    return _Writer(original, new, source, same).run(), new.notes


def _unchanged(before, objects):
    """The numbers of the objects that are as they were in the file."""
    were = {item.id: item for item in before}
    return {item.id for item in objects if were.get(item.id) == item}


def _loose(item, moved):
    """An object whose dimensions are lines and text, if it's been moved, as those have to be drawn again."""
    moved = moved or item.place is not None
    if item.children:
        item = replace(item, children=[_loose(child, moved) for child in item.children])
    if moved and item.drawn is not None and any(map(keeps, item.shapes)):
        item = replace(item, shapes=item.drawn, drawn=None)
    return item


# Records.


def _data(size, numbers=(), at=None):
    """The start of a record, with some numbers at its start and others where they're said to be."""
    data = bytearray(size)
    struct.pack_into(f"<{len(numbers)}f", data, 0, *numbers)
    for place, (form, value) in (at or {}).items():
        struct.pack_into(form, data, place, value)
    return bytes(data)


def _steps(*points):
    """Points as the numbers of a file."""
    return [value for x, y in points for value in (x * raw.STEPS, -y * raw.STEPS)]


def _sides(shape):
    """Each side of a line on its own, as the program has them, or any other shape."""
    if not isinstance(shape, Line):
        return [shape]
    points = [*shape.places, shape.places[0]] if shape.closed and len(shape.places) > 2 else shape.places
    return [replace(shape, points=list(ends), closed=False) for ends in itertools.pairwise(points)]


def _style(pen):
    return tables.DASHES.index(pen.dots) if pen.dots in tables.DASHES else 0


def _round_shape(shape):
    """The start and end of an arc, anticlockwise, or None if it's a whole circle."""
    if _whole(shape):
        return None
    turn = shape.angle if isinstance(shape, Ellipse) else 0
    start, end = sorted((shape.start, shape.end))
    return start + turn, end + turn


def _plain_shape(shape, size, radius, angles):
    """The kind of a line, circle or arc and its numbers, given where the last two go."""
    if isinstance(shape, Line):
        return raw.LINE, _data(size, _steps(*(point[:2] for point in shape.places)))
    centre = shape.centre[:2]
    length = shape.radius if isinstance(shape, Arc) else shape.radii[0]
    at = {radius: ("<f", length * raw.STEPS)}
    ends = _round_shape(shape)
    if ends is None:
        return raw.CIRCLE, _data(size, _steps(centre), at)
    start, end = ends
    points = [labels.along(centre, angle, length) for angle in (start, end, (start + end) / 2)]
    at |= {angles: ("<d", start % math.tau), angles + 8: ("<d", end % math.tau)}
    return raw.ARC, _data(size, _steps(centre, *points), at)


class _Writer:
    def __init__(self, original, new, source, same):
        self.original, self.new, self.source, self.same = original, new, source, same

    def run(self):
        kind = self.source.kind if self.source else raw.DRAWING
        made, left = [], []
        if kind == raw.DRAWING:
            left = self.names()
        elif any(layer.name for layer in self.new.layers.values()):
            self.new.note("layer-lost: An associate doesn't have names for layers")
        places = {id(record): place for place, record in enumerate(self.source.records)} if self.source else {}
        for item in self.new.objects:
            if item.id in self.same:
                record = item.source
                # The names of layers are among the objects, and stay where they were.
                while left and left[0][0] < places.get(id(record), 0):
                    made.append(left.pop(0)[1])
                made.append(record)
            else:
                made += [
                    record
                    for shape in item.shapes
                    for part in _sides(shape)
                    if (record := self.record(part, item.layer))
                ]
        made += [record for _, record in left]
        if len(made) > MOST_RECORDS:
            raise FormatError(f"JustCad can only have {MOST_RECORDS} objects, and this needs {len(made)}")
        settings = self.settings() if kind == raw.DRAWING else None
        return Document(kind, settings, made).to_bytes()

    def names(self):
        """A record for each layer that has a name, with where it was in the file if it was there."""
        old = {}
        for place, record in enumerate(self.source.records if self.source else []):
            if record.kind == raw.LAYER:
                old[round(record.numbers(1)[0]) - 2, record.text] = place, record
        found = []
        for number, layer in self.new.layers.items():
            name = layer.name.encode("cp1252", "replace")
            if name:
                data = _data(raw.NUMBERS, [number + 2])
                found.append(old.get((number, name), (math.inf, Record(raw.LAYER, data, text=name))))
        return sorted(found, key=lambda pair: pair[0])

    def settings(self):
        working = min(self.new.layers)
        if self.source:
            old = self.source.settings
            if old.layer in self.new.layers:
                return old
            data = old.data[:80] + struct.pack("<H", working) + old.data[82:]
            return replace(old, data=data)
        size = HEIGHT * raw.STEPS
        looks = tables.stored(tables.PENS[tables.AQUA]), working, 0, raw.UNKNOWN
        data = struct.pack("<5f", size, size, raw.CLOSED, 0, 0.125) + bytes(raw.NUMBERS - 20) + raw.LOOKS.pack(*looks)
        metric = self.original.unit in ("mm", "cm", "m", "km")
        return Settings(data, METRIC if metric else b"")

    def record(self, shape, layer):
        """The record for a shape that the format has, or None if there'd be nothing to see."""
        layer = layer if layer is not None else min(self.new.layers)
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
                return None
            pen = None
            colour = self.new.layers[layer].colour
        else:
            pen = shape.pen
            colour = self.new.layers[layer].colour if pen.colour.by else pen.colour
        colour = self.colour(colour)
        if colour is None:
            self.new.note("colour-lost: Something that was the colour of the paper was left out")
            return None
        style = _style(pen) if pen else 0
        if isinstance(shape, Text):
            return self.text(shape, layer, colour)
        if isinstance(shape, Dimension):
            return self.dimension(shape, layer, colour)
        if isinstance(shape, Marker) or isinstance(shape, Line) and shape.places[0] == shape.places[1]:
            return Record(raw.POINT, _data(raw.NUMBERS, _steps(shape.places[0][:2])), colour, layer, style)
        if isinstance(shape, Ellipse) and not math.isclose(*shape.radii, rel_tol=1e-6):
            (across, up), angle = shape.radii, shape.angle
            if up > across:
                across, up, angle = up, across, angle + math.pi / 2
            end = labels.along(shape.centre, angle, across)
            data = _data(raw.NUMBERS, [*_steps(end, shape.centre[:2]), up / across])
            return Record(raw.ELLIPSE, data, colour, layer, style)
        kind, data = _plain_shape(shape, raw.NUMBERS, 4 * raw.RADIUS, 52)
        return Record(kind, data, colour, layer, style)

    def colour(self, colour):
        rgb = self.new.rgb(colour) or tables.PENS[tables.AQUA]
        return None if tuple(rgb) == tables.BLACK else tables.stored(rgb)

    def text(self, shape, layer, colour):
        if not shape.text.strip() or not shape.height:
            return None
        height = shape.height / tables.CAPITAL
        usual = height * tables.width(shape.text)
        length = shape.length or usual
        if usual > length * WIDER:
            # The letters can't be squeezed, so a narrower text has to be smaller to fit.
            self.new.note("text-changed: A text is smaller, as the letters are wider")
            height *= length / usual
        place = labels.along(shape.position, shape.angle + math.pi / 2, height * tables.FONT)
        share = {"left": 0, "centre": 0.5, "right": 1}[shape.align]
        corner = labels.along(place, shape.angle, -length * share)
        sizes = height * raw.STEPS, ALIGNS.index(shape.align), int(shape.underlined), 0
        numbers = [*_steps(corner), *sizes, *_steps(place)]
        at = {48: ("<f", length * raw.STEPS), 52: ("<d", math.degrees(shape.angle) % 360)}
        font = shape.font
        if self.original.program != PROGRAM and font not in FONTS:
            self.new.note("text-changed: The letters are in another font, as Windows doesn't have theirs")
            font = FONTS[0]
        words = (value.encode("cp1252", "replace") for value in (shape.text, font))
        return Record(raw.TEXT, _data(raw.NUMBERS, numbers, at), colour, layer, 0, *words)

    def dimension(self, shape, layer, colour):
        look, places = shape.style, [point[:2] for point in shape.places]
        if isinstance(look, dimensions.Ours):
            look = look.moved(places)
        size, height, line, angle = look.size * raw.STEPS, look.height * raw.STEPS, look.line, 0.0
        if look.kind in (raw.LINEAR, raw.ANGULAR):
            angle = math.degrees(look.angle) % 360
        at = {52: ("<d", angle), 60: ("<d", height)}
        if look.kind == raw.ANGULAR:
            start, end = labels.sweep(places, shape.radius, look)
            middle = labels.along(places[0], start, shape.radius)
            numbers = [*_steps(*places[:3], middle, places[4]), height, size, shape.radius * raw.STEPS]
            at = {52: ("<d", start % math.tau), 60: ("<d", end % math.tau), 68: ("<d", angle)}
            line = look.arrow
        else:
            if look.kind == raw.LINEAR:
                places[2:4] = places[3], places[2]
            elif look.kind == raw.LEADER:
                places.insert(3, places[0])
            numbers = [*_steps(*places), look.arrow, size]
        words = (value.encode("cp1252", "replace") for value in (shape.text, look.font))
        return Record(look.kind, _data(raw.NUMBERS, numbers, at), colour, layer, line, *words)


# The definitions.


def _still_definition(original, kind):
    """Whether it's still one hatch or one set of multiple lines."""
    if len(original.objects) != 1 or original.objects[0].word != kind or original.symbols or original.unit != "in":
        return False
    (item,) = original.objects
    if item.place or item.shapes or not item.children or not item.name:
        return False
    if kind == raw.LINES:
        return all(OFFSET in child.attributes for child in item.children)
    return all(size in item.attributes and item.attributes[size].value > 0 for size in (WIDE, TALL))


def _definition(original, before):
    (item,), (old,) = original.objects, before.objects
    name = item.name.encode("cp1252", "replace")
    kept = (item.name, item.attributes) == (old.name, old.attributes)
    same = _unchanged(old.children, item.children) if kept else set()
    offsets = {child.id: child.attributes.get(OFFSET) for child in item.children}
    # The lines of multiple lines are only drawn, as where each starts and ends isn't in the file.
    bare = [
        child if child.id in same else replace(child, attributes={}, shapes=child.shapes or child.drawn, drawn=None)
        for child in item.children
    ]
    limits = replace(LIMITS, shapes=(Arc, Line), keeps=lambda thing: isinstance(thing, Ellipse) and keeps(thing))
    new = simplify(replace(original, objects=bare), limits, same=same)
    records = []
    for child in new.objects:
        if child.id in same:
            records.append(child.source)
            continue
        for shape in (part for whole in child.shapes for part in _sides(whole)):
            colour = new.rgb(shape.pen.colour) or tables.PENS[tables.AQUA]
            if colour == tables.BLACK:
                new.note("colour-lost: Something that was the colour of the paper was left out")
                continue
            looks = tables.stored(colour), _style(shape.pen), name
            if original.source.kind == raw.LINES:
                records.append(Strand(_data(raw.STRAND, [-offsets[child.id].value * raw.STEPS]), *looks))
                continue
            sizes = [item.attributes[size].value * raw.STEPS for size in (WIDE, TALL)]
            kind, data = _plain_shape(shape, raw.TILE, 4 * raw.TILE_RADIUS, 44)
            records.append(Tile(kind, data[:32] + _data(8, sizes) + data[40:], *looks))
    if not records:
        raise FormatError("There's nothing left to put in the file")
    return Document(original.source.kind, None, records).to_bytes(), new.notes
