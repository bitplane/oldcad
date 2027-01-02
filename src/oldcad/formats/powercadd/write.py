"""Turns a general drawing into a Professional Power CADD file."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.powercadd import document as raw
from oldcad.formats.powercadd import splines, tables
from oldcad.formats.powercadd.convert import convert, length_of, shape_of
from oldcad.formats.powercadd.document import Document, Element, Entity
from oldcad.model.shapes import Arc, Bezier, Ellipse, Line, Marker, Text
from oldcad.shared import curves
from oldcad.shared.simplify import Limits, at_real_size
from oldcad.shared.writer import Writer

BIGGEST = 0x4000  # bytes in an entity. The program's own go up to 6434
SPARE = b"\x00" + b"\xff" * 4
FURTHEST = 1e30


def _keeps(thing):
    return isinstance(thing, Bezier) and thing.degree == 3 and splines.through(thing.points) is not None


LIMITS = Limits(
    program="Professional Power CADD",
    unit="in",
    shapes=(Arc, Ellipse, Line, Marker, Text),
    styles=tables.STYLES,
    in_dots=True,
    weights=tuple(range(1, tables.WIDTHS + 1)),
    palette=tables.COLOURS,
    paper=tables.PAPER,
    layers=tables.LAYERS,
    layer_name=0,
    hides_layers=False,
    text=80,
    letters="cp437",
    length_of=length_of,
    slants=(0, tables.SLANT),
    underlines=True,
    bold=True,
    several=True,
    furthest=FURTHEST,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A set of
    symbols stays one, and anything else becomes a drawing.
    """
    return _Writer(original).run()


def _head():
    """A header for a new drawing. The program won't save one again that has no number or revision."""
    names = b"1".ljust(15) + b" " * 60 + b"A "
    return bytearray((bytes([raw.MAGIC]) + names).ljust(raw.UNIT - 1, b"\0") + b"\3").ljust(raw.DRAWING, b"\0")


class _Writer(Writer):
    document, everywhere = Document, True

    def convert(self, source):
        return convert(source, tolerant=True)

    def begin(self):
        self.metric = self.original.unit in ("mm", "cm", "m", "km")
        self.limits = replace(LIMITS, unit="cm" if self.metric else "in")

    def unchanged(self):
        before, now = self.before, self.original
        return super().unchanged() if (before.unit, before.paper) == (now.unit, now.paper) else {}

    def prepared(self):
        """A set only has its symbols."""
        original = replace(self.original, objects=[]) if self.source and self.source.is_set else self.original
        return at_real_size(original)

    def can_keep(self, item):
        return isinstance(self.same[item.id], Entity)

    def file(self):
        source = self.source
        if source and source.is_set:
            return self.symbols()
        head = bytearray(source.head if source else _head())
        if not source or self.new.unit != source.unit:
            head[raw.UNIT] = tables.CENTIMETRES if self.metric else tables.FEET_AND_INCHES
        entities = [entity for item in self.new.objects for entity in _entities(self.made([item]))]
        return Document(bytes(head), entities, source.tail if source and source.tail else raw.END).to_bytes()

    def symbols(self):
        """A set of symbols. Those that were in it keep their pages and slots, and the others get the next free ones."""
        used, places = set(), {}
        for symbol in self.original.symbols:
            if isinstance(symbol.source, Entity):
                places[symbol.id] = symbol.source.page, symbol.source.slot
                used.add(places[symbol.id])
        free = (
            (page, slot)
            for page in range(1, raw.PAGE_COUNT + 1)
            for slot in range(1, raw.SLOTS + 1)
            if (page, slot) not in used
        )
        entities = []
        for symbol in self.new.symbols:
            if symbol.id in self.same:
                entities.append(symbol.source)
                continue
            elements = self.made(symbol.children)
            page, slot = places.get(symbol.id) or next(free, (0, 0))
            size = raw.SYMBOL_HEAD + sum(len(element.data) for element in elements)
            if not slot or size > 0xFFFF:
                raise FormatError("There's too much for a set of symbols")
            name = symbol.name.encode("cp437", "replace")[:16].ljust(16)
            if len(symbol.name) > 16:
                self.new.note("symbol-lost: A symbol's name was cut to 16 letters")
            head = struct.pack("<4HIH16sH4f", size, 0, page, slot, raw.NOTHING, 1, name, 0, *_around(elements))
            entities.append(Entity(head, elements))
        entities.sort(key=lambda entity: (entity.page, entity.slot))
        # Each page starts somewhere, and then every symbol says where the next one on its page is.
        pages, place = [raw.NOTHING] * raw.PAGE_COUNT, raw.SYMBOLS
        for number, entity in enumerate(entities):
            if not 1 <= entity.page <= raw.PAGE_COUNT:
                raise FormatError("A symbol is on a page that there isn't")
            if pages[entity.page - 1] == raw.NOTHING:
                pages[entity.page - 1] = place
            place += len(entity.to_bytes())
            more = number + 1 < len(entities) and entities[number + 1].page == entity.page
            after = struct.pack("<I", place if more else raw.NOTHING)
            entities[number] = Entity(entity.head[:8] + after + entity.head[12:], entity.elements)
        head = self.source.head[: raw.PAGES] + struct.pack(f"<{raw.PAGE_COUNT}I", *pages)
        return Document(head, entities).to_bytes()

    def add(self, kind, layer, pen, *values, start=b"", after=b""):
        layer = layer if layer is not None else 1
        colour, style, width = tables.WHITE, 0, 1
        if pen:
            layers = self.new.layers
            colour = layers[layer].colour if pen.colour.by and layer in layers else pen.colour
            colour = tables.WHITE if colour.number is None else colour.number
            style = tables.STYLES.index(pen.dots) if pen.dots in tables.STYLES else 0
            width = 1 if kind == raw.TEXT else pen.weight
        data = start + struct.pack(f"<{len(values)}f", *values) + after
        size = struct.pack("<H", raw.ELEMENT_HEAD + len(data))
        self.found.append(Element(bytes((kind, layer, colour, style, width)) + SPARE + size + data))

    def marker(self, shape, layer):
        for point in shape.places:
            self.add(raw.PORT, layer, None, *point[:2])

    def line(self, points, pen, layer):
        for a, b in itertools.pairwise(points):
            self.add(raw.LINE, layer, pen, *a[:2], *b[:2])

    def arc(self, shape, layer):
        radius = shape.radius
        self.add(raw.ARC, layer, shape.pen, *_ends(shape, radius, radius), *shape.centre, radius)

    def path(self, shape, layer):
        if isinstance(shape, Bezier):
            points, *angles = splines.through(shape.places)
            start = struct.pack("<H2f", len(points), *angles)
            self.add(raw.SPLINE, layer, shape.pen, *itertools.chain(*points), start=start)
        elif isinstance(shape, Ellipse):
            # The ends are where they'd be if it wasn't turned.
            ends, turned = _ends(shape, *shape.radii), (math.sin(shape.angle), math.cos(shape.angle))
            if all(shape.radii):
                self.add(raw.ELLIPSE, layer, shape.pen, *ends, *shape.centre, *shape.radii, *turned)
        else:
            super().path(shape, layer)

    def text(self, shape, layer):
        # The program's letters are all as wide as they're tall, so a narrower text has to be smaller to fit.
        height = shape.height
        if shape.width < height * (1 - 1e-6):
            height = shape.width
            self.new.note("text-changed: A text is smaller, as the letters are wider")
        along = {"left": 0, "centre": 0.5, "right": 1}[shape.align] * length_of(shape.text) * height
        x, y = shape.position[0] - along * math.cos(shape.angle), shape.position[1] - along * math.sin(shape.angle)
        style = tables.UNDERLINED if shape.underlined else tables.ITALIC if shape.slant else tables.NORMAL
        if style == tables.NORMAL and shape.bold:
            style = tables.BOLD
        elif shape.bold or shape.underlined and shape.slant:
            self.new.note("text-changed: A text can only be one of bold, italic and underlined")
        font = int(shape.font) if shape.font in ("0", "1") else 0
        data = shape.text.encode("cp437", "replace")
        start = bytes((font, 0, style, tables.ALIGNS.index(shape.align)))
        after = struct.pack("<H", len(data)) + data
        self.add(raw.TEXT, layer, shape.pen, x, y, height, shape.angle, start=start, after=after)


def _ends(shape, across, up):
    """Where an arc starts and ends, which is the same place for a whole one."""
    start, end = min(shape.start, shape.end), max(shape.start, shape.end)
    x, y = shape.centre
    angles = start, start if end - start >= math.tau * (1 - 1e-9) else end
    return [value for angle in angles for value in (x + across * math.cos(angle), y + up * math.sin(angle))]


def _entities(made):
    """What goes in the drawing for an object, which is more than one thing if it's too big for that."""
    found, elements, size = [], [], 0
    for one in made:
        if isinstance(one, Entity):
            found.append(one)
            continue
        if size + len(one.data) > BIGGEST:
            found.append(_entity(elements))
            elements, size = [], 0
        elements.append(one)
        size += len(one.data)
    return [*found, _entity(elements)] if elements else found


def _entity(elements):
    size = raw.ENTITY_HEAD + sum(len(element.data) for element in elements)
    ports = any(element.kind == raw.PORT for element in elements)
    return Entity(struct.pack("<3H4f", size, 0, ports, *_around(elements)), elements)


def _around(elements):
    """The left, bottom, right and top of some elements."""
    points = []
    for element in elements:
        if element.kind == raw.TEXT:
            x, y, height, angle = element.numbers(16, 4)
            length, sin, cos = len(element.text) * height, math.sin(angle), math.cos(angle)
            for right, up in ((0, 0), (length, 0), (0, height), (length, height)):
                points.append((x + right * cos - up * sin, y + right * sin + up * cos))
        elif element.kind == raw.PORT:
            points.append(element.numbers())
        else:
            points += _along(shape_of(element))
    if not points:
        return 0, 0, 0, 0
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def _along(shape):
    """Points on a shape, with the furthest ones each way."""
    if isinstance(shape, Arc):
        shape = Ellipse(shape.centre, (shape.radius, shape.radius), 0, shape.start, shape.end, shape.pen)
    if isinstance(shape, Ellipse):
        (x, y), (across, up), sin, cos = shape.centre, shape.radii, math.sin(shape.angle), math.cos(shape.angle)
        angles = [shape.start, shape.end]
        for first in (math.atan2(-up * sin, across * cos), math.atan2(up * cos, across * sin)):
            later = (first - shape.start) % math.pi + shape.start
            angles += [angle for angle in (later, later + math.pi) if angle < shape.end]
        turned = [(across * math.cos(angle), up * math.sin(angle)) for angle in angles]
        return [(x + a * cos - b * sin, y + a * sin + b * cos) for a, b in turned]
    if isinstance(shape, Bezier):
        size = max(max(values) - min(values) for values in zip(*shape.places, strict=True))
        return curves.flatten(shape, size / 1000)
    return shape.places if shape else []
