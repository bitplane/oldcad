"""Makes MaxonCAD's own dimensions from those of any drawing.

One of them is a group of plain lines, a text, and a line with arrows that knows the places that it measures. So nearly
everything can stay where it was. All its places are points of the new shape, so that they move together.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.maxoncad import document as raw
from oldcad.formats.maxoncad import tables
from oldcad.formats.maxoncad.convert import Ours
from oldcad.formats.maxoncad.document import Measure
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Line, Pen, Text, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

HEADS = {"arrow": tables.ARROW, "open": tables.ARROW, "slash": tables.SLASH}
HEADS |= dict.fromkeys(("dot", "circle", "bullet"), tables.DOT)
MOST_PLACES = 3
IN_LINE = 0.6  # heights from the line to the middle of a number that's in it
ABOVE = 0.3  # heights from the line to a number that's above it
ON_TOP = "dimension-changed: A number that was in its line is above it"


@dataclass(frozen=True)
class Made:
    """One that isn't in a file yet."""

    kind: int
    ends: int
    measure: Measure  # without its places
    number: str  # the part of its text that the program works out, or ""


def made(item, look, unit, zoom, note):
    """An object with a dimension of the program for another one, or None if there's no such thing.

    `unit` is the drawing's, and `zoom` how many times smaller things are drawn than they are.
    """
    measure, drawn = look.measure, item.drawn or []
    if look.straight:
        found = _straight(look, drawn)
    elif measure.type in (DIAMETER, RADIUS):
        found = _across(look, drawn)
    else:
        found = _angle(look, drawn)
    if not found or not look.text.strip() or "\n" in look.text:
        return None
    kind, roles, points, lines, outside = found
    if kind == raw.LEVEL and isinstance(item.shapes[0].style, Ours) and item.shapes[0].style.kind == raw.DIAMETER:
        kind = raw.DIAMETER  # with its line beside the circle
    heads = look.heads
    ends = [HEADS.get(head, tables.NOTHING) for head, _ in heads]
    if kind == raw.RADIUS:
        ends[0] = tables.NOTHING
    sizes = [size / (math.sqrt(2) if head == "slash" else 1) for head, size in heads if head in HEADS]
    size = max(sizes, default=0) or look.height
    written, number = _written(look, unit, zoom)
    if kind in (raw.LEVEL, raw.DIAMETER):
        written = replace(written, sides=sum(1 << place for place in range(2) if place in lines))
    elif kind == raw.RADIUS:
        written = replace(written, sides=0)
    middle = look.middle
    if not isinstance(item.shapes[0].style, Ours) and (up := _up(kind, points, look)):
        middle = up
        note(ON_TOP)
    colour = next((part.pen.colour for part in drawn if isinstance(part, Line)), look.colour)
    thin = replace(item.shapes[0].pen, colour=colour, dashes=(), dots=())
    place = dimensions.towards(middle, look.angle - math.pi / 2, look.height / 2)
    wide = look.length / max(1, len(look.text))
    text = Text(place, look.text, look.font, look.height, wide, look.angle, align="centre",
                proportional=look.proportional, pen=Pen(colour=look.colour), length=look.length)  # fmt: skip
    known = [*lines.values(), (points[-2], points[-1])]
    points = [*points, (points[0][0] + size, points[0][1])]  # so that the size is moved with the rest
    roles = *roles, *[""] * (len(points) - len(roles))
    style = Made(kind, ends[0] | ends[1] << 4 | tables.OUTSIDE * bool(outside), written, number)
    shape = Dimension("", named(roles, points), 0, look.text, thin, style, layer=item.shapes[0].layer)
    if kind != raw.ANGLE:
        others = dimensions.other_lines(look, drawn, known)
        near = 1.5 * max(sizes, default=0)  # as there are the lines of a slash there
        others = [
            pair for pair in others if all(max(math.dist(end, tip) for end in pair) > near for tip in points[2:4])
        ]
        lines = [*lines.values(), *others]
    else:
        lines = list(lines.values())
    return replace(
        item, shapes=[shape, *(Line(list(pair), thin) for pair in lines), text], drawn=None, worked_out=False
    )


def _written(look, unit, zoom):
    """How the program writes the number as it is, and which part of the text that is. Otherwise it's all typed."""
    measure = look.measure
    kind = tables.MILLIMETRES
    found = dimensions.reading(look.text, measure)
    if not found or "/" in found.number or "," in found.number:
        return Measure((), ()), ""
    places, factor, value = dimensions.places_of(found.number), 1, measure.value
    first = tables.MILLIMETRES
    if look.straight or measure.type in (DIAMETER, RADIUS):
        if unit == "m" and zoom == 1:
            kind = first = tables.METRES
        else:
            factor = zoom / UNITS.get(unit, 1)
    else:
        kind, value = tables.DEGREES, math.degrees(value)
    if places > MOST_PLACES or f"{value:.{places}f}" != found.number:
        return Measure((), ()), ""
    return Measure((), (), kind, first - places, factor=factor), found.number


def _spans(drawn, a, b, near):
    """The parts of a line that are there, as how far they are from its start, and its two ends."""
    spans = sorted(tuple(sorted(span)) for span in dimensions.along(drawn, a, b, near))
    spans = spans or [(0, math.dist(a, b))]
    way = dimensions.way_to(a, b)
    return spans, [dimensions.towards(a, way, far) for far in (spans[0][0], max(high for _, high in spans))]


def _straight(look, drawn):
    measure = look.measure
    first, second = (tuple(measure.points[code][:2]) for code in (13, 14))
    a, b = (tuple(tip[:2]) for tip in measure.tips)
    if math.dist(a, b) < 1e-9:
        return None
    lines = {}
    for place, (point, tip, reach) in enumerate(zip((first, second), (a, b), look.extensions, strict=True)):
        if reach and math.dist(point, tip) > 1e-9:
            way = dimensions.way_to(point, tip)
            lines[place] = dimensions.towards(point, way, reach[0]), dimensions.towards(tip, way, reach[1])
    _, ends = _spans(drawn, a, b, look.height / 20)
    way = dimensions.way_to(a, b)
    outside = look.head and dimensions.goes_on(drawn, (a, way + math.pi), (b, way), look.head)
    return raw.LEVEL, ("first", "second", "line", "line end"), [first, second, a, b, *ends], lines, outside


def _across(look, drawn):
    """A radius or a diameter."""
    measure = look.measure
    a, b = (tuple(measure.points[code][:2]) for code in (10, 15))
    radius = math.dist(a, b)
    if radius < 1e-9:
        return None
    spans, ends = _spans(drawn, a, b, look.height / 20)
    way = dimensions.way_to(a, b)
    if measure.type == RADIUS:
        outside = look.head and spans[-1][1] > radius + look.head * 1.05 and spans[-1][0] > -look.head
        return raw.RADIUS, ("centre", "edge"), [a, b, a, b, *ends], {}, outside
    outside = look.head and dimensions.goes_on(drawn, (a, way + math.pi), (b, way), look.head)
    return raw.DIAMETER, ("far", "edge"), [a, b, a, b, *ends], {}, outside


def _angle(look, drawn):
    measure = look.measure
    centre, start, end = measure.arc
    centre, radius = tuple(centre[:2]), math.dist(centre[:2], measure.on[:2])
    if not radius > 0 or end - start > math.tau * (1 - 1e-6):
        return None
    lines = {}
    for place, (way, arm) in enumerate(
        zip((start, end), dimensions.arms(drawn, measure, look.height / 5), strict=True)
    ):
        if arm and arm[1] > arm[0]:
            lines[place] = [dimensions.towards(centre, way, far) for far in arm]
    tips = [dimensions.towards(centre, way, radius) for way in (start, end)]
    outside = look.head and dimensions.goes_past(drawn, centre, radius, (start, end), look.head)
    more = 2 * look.head / radius if outside else 0
    ends = [dimensions.towards(centre, way, radius) for way in (start - more, end + more)]
    return raw.ANGLE, ("corner", "start", "end"), [centre, *tips, *ends], lines, outside


def _up(kind, points, look):
    """Where the middle of a number is that was in its line and has to be above it, or None if it wasn't."""
    gap = ABOVE * look.height
    if kind == raw.ANGLE:
        if abs(math.dist(points[0], look.middle) - math.dist(points[0], points[1])) > IN_LINE * look.height:
            return None
        way = dimensions.way_to(points[0], look.middle)
        return dimensions.towards(points[0], way, math.dist(points[0], points[1]) + gap + _half(look, way))
    along, off = dimensions.beside(look.middle, *points[4:6])
    if abs(off) > IN_LINE * look.height or not 0 < along < math.dist(*points[4:6]):
        return None
    way = dimensions.way_to(*points[4:6]) + math.pi / 2
    way += math.pi * (math.cos(way - look.angle - math.pi / 2) < -1e-6)
    return dimensions.towards(look.middle, way, gap + _half(look, way))


def _half(look, way):
    """How far it is from the middle of a text to its edge in some direction."""
    return (abs(math.cos(way - look.angle)) * look.length + abs(math.sin(way - look.angle)) * look.height) / 2
