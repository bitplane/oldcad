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
from oldcad.shared.simplify import Limits, simplify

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
    source, same = original.source if isinstance(original.source, Document) else None, []
    if source:
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        if before.unit == original.unit and before.paper == original.paper:
            were = {item.id: item for item in before.everything()}
            same = [item.id for item in original.everything() if were.get(item.id) == item]
    metric = original.unit in ("mm", "cm", "m", "km")
    limits = replace(LIMITS, unit="cm" if metric else "in")
    if source and source.is_set:
        return _symbols(simplify(replace(original, objects=[]), limits, same=same), original, same)
    new = simplify(original, limits, same=same)
    head = bytearray(source.head if source else _head())
    if not source or new.unit != source.unit:
        head[raw.UNIT] = tables.CENTIMETRES if metric else tables.FEET_AND_INCHES
    document = Document(bytes(head), tail=source.tail if source and source.tail else raw.END)
    for item in new.objects:
        if item.id in same:
            document.entities.append(item.source)
            continue
        elements, size = [], 0
        for element in _elements(item, new):
            if size + len(element.data) > BIGGEST:
                document.entities.append(_entity(elements))
                elements, size = [], 0
            elements.append(element)
            size += len(element.data)
        if elements:
            document.entities.append(_entity(elements))
    return document.to_bytes(), new.notes


def _head():
    """A header for a new drawing. The program won't save one again that has no number or revision."""
    names = b"1".ljust(15) + b" " * 60 + b"A "
    return bytearray((bytes([raw.MAGIC]) + names).ljust(raw.UNIT - 1, b"\0") + b"\3").ljust(raw.DRAWING, b"\0")


def _symbols(new, original, same):
    """A set of symbols. The ones that were in it keep their pages and slots, and the others get the next free ones."""
    used, places = set(), {}
    for symbol in original.symbols:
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
    for symbol in new.symbols:
        if symbol.id in same:
            entities.append(symbol.source)
            continue
        elements = [element for item in symbol.children for element in _elements(item, new)]
        page, slot = places.get(symbol.id) or next(free, (0, 0))
        size = raw.SYMBOL_HEAD + sum(len(element.data) for element in elements)
        if not slot or size > 0xFFFF:
            raise FormatError("There's too much for a set of symbols")
        name = symbol.name.encode("cp437", "replace")[:16].ljust(16)
        if len(symbol.name) > 16:
            new.note("symbol-lost: A symbol's name was cut to 16 letters")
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
    head = original.source.head[: raw.PAGES] + struct.pack(f"<{raw.PAGE_COUNT}I", *pages)
    return Document(head, entities).to_bytes(), new.notes


def _entity(elements):
    size = raw.ENTITY_HEAD + sum(len(element.data) for element in elements)
    ports = any(element.kind == raw.PORT for element in elements)
    return Entity(struct.pack("<3H4f", size, 0, ports, *_around(elements)), elements)


def _elements(item, new):
    """The elements for an object that's been cut down to the shapes that there are."""
    for shape in item.shapes:
        layer = item.layer if shape.layer is None else shape.layer
        yield from _shape(shape, layer if layer is not None else 1, new)


def _shape(shape, layer, new):
    pen = getattr(shape, "pen", None)
    colour, style, width = tables.WHITE, 0, 1
    if pen:
        colour = new.layers[layer].colour if pen.colour.by and layer in new.layers else pen.colour
        colour = tables.WHITE if colour.number is None else colour.number
        style = tables.STYLES.index(pen.dots) if pen.dots in tables.STYLES else 0
        width = pen.weight

    def element(kind, *values, start=b"", after=b""):
        data = start + struct.pack(f"<{len(values)}f", *values) + after
        size = raw.ELEMENT_HEAD + len(data)
        look = bytes((kind, layer, colour, style, 1 if kind in (raw.TEXT, raw.PORT) else width))
        return Element(look + SPARE + struct.pack("<H", size) + data)

    if isinstance(shape, Marker):
        return [element(raw.PORT, *point[:2]) for point in shape.places]
    if isinstance(shape, Text):
        return _text(shape, element, new)
    if isinstance(shape, Line):
        points = [*shape.places, shape.places[0]] if shape.closed else shape.places
        return [element(raw.LINE, *a, *b) for a, b in itertools.pairwise(points)]
    if isinstance(shape, Bezier):
        points, *angles = splines.through(shape.places)
        start = struct.pack("<H2f", len(points), *angles)
        return [element(raw.SPLINE, *itertools.chain(*points), start=start)]
    centre, start, end = shape.centre, min(shape.start, shape.end), max(shape.start, shape.end)
    whole = end - start >= math.tau * (1 - 1e-9)
    if isinstance(shape, Arc):
        ends = [
            (centre[0] + shape.radius * math.cos(angle), centre[1] + shape.radius * math.sin(angle))
            for angle in (start, start if whole else end)
        ]
        return [element(raw.ARC, *ends[0], *ends[1], *centre, shape.radius)] if shape.radius else []
    (across, up), sin, cos = shape.radii, math.sin(shape.angle), math.cos(shape.angle)
    if not across or not up:
        return []
    # The ends are where they'd be if it wasn't turned.
    ends = [
        (centre[0] + across * math.cos(angle), centre[1] + up * math.sin(angle))
        for angle in (start, start if whole else end)
    ]
    return [element(raw.ELLIPSE, *ends[0], *ends[1], *centre, across, up, sin, cos)]


def _text(shape, element, new):
    if not shape.text.strip():
        return []
    # The program's letters are all as wide as they're tall, so a narrower text has to be smaller to fit.
    height = shape.height
    if shape.width < height * (1 - 1e-6):
        height = shape.width
        new.note("text-changed: A text is smaller, as the letters are wider")
    along = {"left": 0, "centre": 0.5, "right": 1}[shape.align] * length_of(shape.text) * height
    x, y = shape.position[0] - along * math.cos(shape.angle), shape.position[1] - along * math.sin(shape.angle)
    style = tables.UNDERLINED if shape.underlined else tables.ITALIC if shape.slant else tables.NORMAL
    if style == tables.NORMAL and shape.bold:
        style = tables.BOLD
    elif shape.bold or shape.underlined and shape.slant:
        new.note("text-changed: A text can only be one of bold, italic and underlined")
    font = int(shape.font) if shape.font in ("0", "1") else 0
    data = shape.text.encode("cp437", "replace")
    start = bytes((font, 0, style, tables.ALIGNS.index(shape.align)))
    return [element(raw.TEXT, x, y, height, shape.angle, start=start, after=struct.pack("<H", len(data)) + data)]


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
