"""Turns what's in a Professional Power CADD file into a general drawing."""

import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.powercadd import document as raw
from oldcad.formats.powercadd import splines, tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Bezier, Colour, Ellipse, Line, Marker, Pen, Place, Reference, Text

KINDS = {
    raw.LINE: "line",
    raw.ARC: "arc",
    raw.TEXT: "text",
    raw.PORT: "port",
    raw.ELLIPSE: "ellipse",
    raw.SPLINE: "spline",
}
ACROSS = 8  # symbols from a set, side by side


def convert(document, tolerant=False):
    problem = document.problem
    objects, unknown, wide = [], 0, 0
    for number, entity in enumerate(document.entities, 1):
        shapes, kinds = [], set()
        for element in entity.elements:
            if element.kind not in KINDS:
                unknown += 1
                continue
            try:
                shape = shape_of(element)
            except FormatError as error:
                if not tolerant:
                    raise
                problem = problem or str(error)
                continue
            wide += element.width > 1
            kinds.add(KINDS[element.kind])
            if shape:
                shape.layer = element.layer
                shapes.append(shape)
        layer = shapes[0].layer if shapes else None
        for shape in shapes:
            if shape.layer == layer:
                shape.layer = None
        kind = "symbol" if document.is_set else kinds.pop() if len(entity.elements) == len(kinds) == 1 else "group"
        name = entity.name if document.is_set else ""
        item = drawing.Object(number, kind, layer, shapes=shapes, name=name, source=entity)
        if any(isinstance(shape, Text) and shape.bold for shape in shapes):
            # The program's own letters look the same on the screen when they're bold.
            item.drawn = [replace(shape, bold=False) if isinstance(shape, Text) else shape for shape in shapes]
            item.worked_out = True
        objects.append(item)
    symbols = objects if document.is_set else []
    layers = {element.layer for entity in document.entities for element in entity.elements}
    layers.update(range(1, tables.LAYERS + 1))
    new = drawing.Drawing(
        program="Professional Power CADD",
        objects=side_by_side(symbols) if document.is_set else objects,
        unit=document.unit,
        paper=tables.PAPER,
        layers={number: drawing.Layer(number, colour_of(tables.WHITE)) for number in sorted(layers)},
        symbols=symbols,
        palette=tables.COLOURS,
        problem=problem,
        source=document,
    )
    if unknown:
        new.note("object-lost: A kind of shape that oldcad doesn't know was left out", count=unknown)
    if wide:
        new.note("width-info: A line has a numbered width, whose size is only in the program's settings", count=wide)
    if symbols:
        new.note("symbol-info: The symbols are only side by side here to be seen, as the file has no places for them")
    return new


def colour_of(number):
    return Colour(number & 15, tables.COLOURS[number & 15])


def shape_of(element):
    """The shape that an element is, or None if there's nothing of it to see."""
    pen = Pen(dots=tables.STYLES[element.style & 7], colour=colour_of(element.colour))
    if element.kind == raw.TEXT:
        return text_of(element, pen)
    if element.kind == raw.SPLINE:
        start, end = element.numbers(raw.ELEMENT_HEAD + 2, 2)
        points = splines.curve(element.points(), start, end)
        return Bezier(points, pen) if len(points) > 1 else None
    values = element.numbers()
    if element.kind == raw.PORT:
        return Marker("port", [values])
    start, end = values[:2], values[2:4]
    if element.kind == raw.LINE:
        return Line([start, end], pen)
    centre = x, y = values[4:6]
    if element.kind == raw.ARC:
        angles = [math.atan2(point[1] - y, point[0] - x) for point in (start, end)]
        return Arc(centre, values[6], *_turn(*angles, start == end), pen)
    across, up, sin, cos = values[6:]
    if not across or not up:
        return None
    # The ends are where they'd be if it wasn't turned.
    angles = [math.atan2((point[1] - y) / up, (point[0] - x) / across) for point in (start, end)]
    return Ellipse(centre, (across, up), math.atan2(sin, cos), *_turn(*angles, start == end), pen)


def _turn(start, end, whole):
    """Both angles, for something that always goes anticlockwise."""
    if whole:
        return start, start + math.tau
    return start, end + math.tau if end <= start else end


def text_of(element, pen):
    x, y, height, angle = element.numbers(16, 4)
    font, style, align = element.data[12], element.data[14], element.data[15]
    text = element.text
    if not text or not height:
        return None
    # The place is always the left end, whichever way it was put there.
    align = tables.ALIGNS[align] if align < len(tables.ALIGNS) else "left"
    along = {"left": 0, "centre": 0.5, "right": 1}[align] * length_of(text) * height
    pen.dots = ()
    pen.weight = 1
    return Text(
        (x + math.cos(angle) * along, y + math.sin(angle) * along),
        text,
        str(font),
        height,
        height,
        angle,
        slant=tables.SLANT if style == tables.ITALIC else 0,
        align=align,
        proportional=False,
        pen=pen,
        length=length_of(text) * height,
        underlined=style == tables.UNDERLINED,
        bold=style == tables.BOLD,
    )


def length_of(text):
    """How long a text is, in heights, without the gap after its last letter."""
    return max(0, len(text) - tables.GAP)


def side_by_side(symbols):
    """A place for each symbol of a set, in rows, with each page of it below the last."""
    boxes = [_box(symbol.source) for symbol in symbols]
    size = 1.25 * max((max(box[2] - box[0], box[3] - box[1]) for box in boxes), default=0) or 1
    objects = []
    column, row, page = 0, 0, None
    for symbol, (left, bottom, right, top) in zip(symbols, boxes, strict=True):
        if column == ACROSS or page not in (None, symbol.source.page):
            column, row = 0, row + 1
        page = symbol.source.page
        middle = column * size - (left + right) / 2, -row * size - (bottom + top) / 2
        use = Reference(symbol.name, Place.at(middle), symbol.id)
        objects.append(drawing.Object(len(symbols) + len(objects) + 1, "symbol", shapes=[use]))
        column += 1
    return objects


def _box(symbol):
    """The left, bottom, right and top of a symbol, as the file has them."""
    try:
        return raw.Element(symbol.head).numbers(32, 4)
    except FormatError:
        return 0, 0, 0, 0
