"""Turns what's in a TigerCad file into a general drawing."""

import math

from oldcad.errors import FormatError
from oldcad.formats.tigercad import dimensions, tables
from oldcad.formats.tigercad import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Marker, Outline, Pen, Text, named
from oldcad.shared import ruling

NEAR = 1e-9  # how far apart two ends that meet can be, as a share of how far they are from the middle


def convert(document, tolerant=False):
    problem = document.problem
    objects = []
    for number, element in enumerate(document.elements, 1):
        try:
            objects.append(object_of(number, element, document))
        except FormatError as error:
            if not tolerant:
                raise
            problem = problem or str(error)
    return drawing.Drawing(
        program="TigerCad",
        objects=objects,
        paper=tables.PAPER,
        palette=tables.PALETTE,
        problem=problem,
        source=document,
    )


def object_of(number, element, document):
    if element.kind == raw.DIMENSION:
        shape = dimension_of(element, document)
        drawn = dimensions.drawn(shape)
        return drawing.Object(number, "dimension", shapes=[shape], drawn=drawn, worked_out=True, source=element)
    if element.kind == raw.TEXT:
        shape = text_of(element)
        return drawing.Object(number, "text", shapes=[shape] if shape else [], source=element)
    shape = stroke_of(element, document)
    shapes = [shape]
    if element.boundary:
        edge = outline(element.boundary)
        if element.hatch in tables.HATCH_ANGLES:
            shapes.insert(0, Area([edge], hatching(element.hatch)))
        else:
            # A region without hatching is only for editing, and isn't printed.
            shapes.insert(0, Marker("region", [_ends(shape)[0]]))
    return drawing.Object(number, "line" if element.kind == raw.LINE else "arc", shapes=shapes, source=element)


def hatching(way):
    colour = Colour(tables.PALETTE.index(tables.MEASURES), tables.MEASURES)
    return Fill(colour, rules=ruling.ruled([(tables.HATCH_ANGLES[way], tables.HATCH_SPACING)]))


def colour_of(number):
    if number in tables.NUMBERS:
        place = tables.NUMBERS.index(number)
        return Colour(place, tables.PALETTE[place])
    return Colour(rgb=(number & 255, number >> 8 & 255, number >> 16 & 255))


def _pick(choices, number):
    return choices[number] if number < len(choices) else choices[0]


def stroke_of(element, document=None):
    """The line or arc that an element is, without its region."""
    dashes, *ends, weight = element.look
    pen = Pen(_pick(tables.WEIGHTS, weight), dots=_pick(tables.STYLES, dashes), colour=colour_of(element.colour))
    ends = tuple(_pick(tables.ENDS, end) for end in ends)
    known = {}
    if document:
        more = tables.THICK_ARROW if pen.weight == tables.WEIGHTS[-1] else 1
        known = {"arrow": more * document.arrow, "bullet": document.bullet}
    sizes = tuple(max(0, known.get(end, 0)) for end in ends)
    values = element.numbers()
    if len(values) == 4:
        return Line([values[:2], values[2:]], pen, ends=ends, end_sizes=sizes)
    x, y, radius, start, turn = values
    return Arc((x, y), radius, start, start + turn, pen, ends=ends, end_sizes=sizes)


def text_of(element):
    x, y, angle, height = element.numbers(0, 4)
    text = element.text
    if not text or height <= 0:
        return None
    capital = tables.CAPITAL * height
    width, up = tables.width_of(capital), tables.BELOW * height
    place = x - math.sin(angle) * up, y + math.cos(angle) * up
    pen = Pen(colour=colour_of(element.colour))
    return Text(place, text, "Arial", capital, width, angle, pen=pen, length=tables.length_of(text) * width)


def dimension_of(element, document):
    label = element.numbers(4, 2)
    direction, line, (x, y, radius, start, turn) = element.measured
    if element.measures > raw.ANGLE:
        raise FormatError("There's a kind of dimension that oldcad doesn't know")
    if element.measures == raw.LINEAR:
        a, b = line[:2], line[2:]
        size = math.dist(a, b) or 1
        points = [a, b, label, (a[0] + size * math.cos(direction), a[1] + size * math.sin(direction))]
        radius = 0
    else:
        ends = ((x + radius * math.cos(at), y + radius * math.sin(at)) for at in (start, start + turn))
        points = [(x, y), label, *ends]
        if turn >= math.tau * (1 - 1e-12):
            points[3] = points[2]
    style = dimensions.Style(document.arrow if document.arrow > 0 else 1, element.text)
    kind = dimensions.KINDS[element.measures]
    pen, roles = Pen(colour=dimensions.COLOUR), dimensions.ROLES[kind]
    return Dimension(kind, named(roles, points), radius, pen=pen, style=style)


def _ends(shape):
    if isinstance(shape, Line):
        return shape.places[0], shape.places[-1]
    (x, y), radius = shape.centre, shape.radius
    return tuple((x + radius * math.cos(at), y + radius * math.sin(at)) for at in (shape.start, shape.end))


def _backwards(shape):
    if isinstance(shape, Line):
        return Line(shape.places[::-1], shape.pen)
    return Arc(shape.centre, shape.radius, shape.end, shape.start, shape.pen)


def outline(elements):
    """The elements around a region, end to end. The file can have them in any order, and either way round."""
    left = dict(enumerate(stroke_of(element) for element in elements))
    ends = {number: _ends(shape) for number, shape in left.items()}
    size = max(abs(value) for pair in ends.values() for point in pair for value in point) * NEAR or 1

    def cell(point):
        return round(point[0] / size), round(point[1] / size)

    meeting = {}
    for number, pair in ends.items():
        for last, point in enumerate(pair):
            meeting.setdefault(cell(point), []).append((number, last))
    parts, here = [], None
    while left:
        number, last = next(iter(left)), 0
        if here:
            x, y = cell(here)
            near = ((x + a, y + b) for a in (0, -1, 1) for b in (0, -1, 1))
            number, last = next(
                (found for place in near for found in meeting.get(place, ()) if found[0] in left), (number, last)
            )
        shape = left.pop(number)
        parts.append(_backwards(shape) if last else shape)
        here = ends[number][1 - last]
    return Outline(parts, Pen(), closed=True)
