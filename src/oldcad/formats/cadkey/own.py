"""Makes CADKEY's own dimensions from those of any drawing.

The file has every line, arrow and text of a dimension finished, so they can look just as they did. All of their places
are points of the new shape, and so are the ends of its arrows and texts. That way they all move together.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.cadkey import document as raw
from oldcad.formats.cadkey import letters, tables
from oldcad.model.shapes import Arc, Area, Dimension, Line, Pen, named
from oldcad.shared import dimensions

HEADS = {"arrow": tables.OPEN, "open": tables.OPEN, "slash": tables.SLASH, "dot": tables.DOT, "circle": tables.DOT}
MOST_LINES = 3
ROUND = {dimensions.RADIUS: raw.RADIUS, dimensions.DIAMETER: raw.DIAMETER}


@dataclass(frozen=True)
class Made:
    """What to write for a dimension. Its points have a place for each of these, in this order."""

    kind: tuple
    way: int  # the number for horizontal, vertical or along itself
    said: str
    measured: int  # how many points say what it measures
    sides: int = 0  # how many helping lines there are
    lines: int = 0
    heads: tuple = ()  # the kinds of arrow, or None for no arrow
    value: float = 0  # of an angle
    factor: float = 1
    arcs: tuple = ()  # for an angle, where each part of its arc starts and how far it goes


def made(item, look, factor=1):
    """An object with a dimension of the program for a look at another one, or None if it can't have it.

    The factor is how many times longer things really are than they'll be in the part.
    """
    measure, near = look.measure, look.height / 20
    drawn = item.drawn or []
    if measure.type == dimensions.ORDINATE or not (look.text and look.length > 0):
        return None
    if (look.straight or measure.type in ROUND) and any(
        isinstance(part, Arc) and part.radius > look.height for part in drawn
    ):
        return None  # as its lines are all straight
    if look.straight:
        found = _straight(measure, look, drawn, near)
    elif measure.type in ROUND:
        found = _round(measure, look, drawn, near)
    else:
        found = _angle(measure, look, drawn, near)
    if not found:
        return None
    style, points, known = found
    style = replace(style, factor=factor)
    points[style.measured : style.measured] = _corners(look)
    colour = next((part.pen.colour for part in drawn if isinstance(part, Line)), look.colour)
    shape = Dimension(
        "", named(("",) * len(points), points), pen=Pen(colour=look.colour), style=style, text_style=colour
    )
    others = [Line(list(pair), Pen(colour=colour)) for pair in dimensions.other_lines(look, drawn, known)]
    return replace(item, shapes=[shape, *others], drawn=None)


def _corners(look):
    """The place of the text, which is its bottom left corner, and then the ends of its height and its length."""
    cos, sin = math.cos(look.angle), math.sin(look.angle)
    along, up = look.length / 2, look.height / 2
    middle = look.middle
    corner = middle[0] - along * cos + up * sin, middle[1] - along * sin - up * cos
    return [
        corner,
        (corner[0] - look.height * sin, corner[1] + look.height * cos),
        (corner[0] + look.length * cos, corner[1] + look.length * sin),
    ]


def _heads(look, ends):
    """The kinds of the arrows, and two points for each: its tip, and its other end."""
    kinds, points = [], []
    for (kind, size), tip, angle in ends:
        kinds.append(HEADS.get(kind))
        size = (
            size * tables.HALF / 2
            if kind in ("dot", "circle")
            else size * 3 * math.sqrt(2)
            if kind == "slash"
            else size
        )
        points += [tip, dimensions.towards(tip, angle, size or look.height)]
    return tuple(kinds), points


def _filled(kinds, drawn, tips, look):
    """The same kinds, with arrows that are filled where they were."""
    found = []
    for kind, tip in zip(kinds, tips, strict=True):
        if kind == tables.OPEN and any(
            isinstance(edge, list) and min(math.dist(tip, point[:2]) for point in edge) < look.height / 5
            for part in drawn
            if isinstance(part, Area)
            for edge in part.boundaries
            if edge
        ):
            kind = tables.FILLED
        found.append(kind)
    return tuple(found)


def _spans(drawn, a, b, near):
    """The pieces of the line from one place through another, or all of it if nothing says."""
    spans = dimensions.along(drawn, a, b, near)
    angle = dimensions.way_to(a, b)
    if not spans:
        return [(a, b)]
    return [tuple(dimensions.towards(a, angle, far) for far in span) for span in spans]


def _straight(measure, look, drawn, near):
    first, second = (measure.points[code][:2] for code in (13, 14))
    a, b = measure.tips
    if math.dist(a, b) < 1e-9:
        return None
    angle = dimensions.way_to(a, b)
    turn = angle % math.pi
    if measure.type == dimensions.ROTATED and min(turn, math.pi - turn) < dimensions.STRAIGHTEST:
        way = 1
    elif measure.type == dimensions.ROTATED and abs(turn - math.pi / 2) < dimensions.STRAIGHTEST:
        way = 2
    else:
        way = 3
    outside = look.head and dimensions.goes_on(drawn, (a, angle + math.pi), (b, angle), look.head)
    spans = _spans(drawn, a, b, near)
    if len(spans) > MOST_LINES:
        return None
    sides = []
    for point, tip, reach in zip((first, second), (a, b), look.extensions, strict=True):
        far = math.dist(point, tip)
        if not reach or far < 1e-9:
            continue
        out = dimensions.way_to(point, tip)
        sides += [dimensions.towards(point, out, reach[0]), dimensions.towards(point, out, far + reach[1])]
    kinds, heads = _heads(
        look, [(look.heads[0], a, angle + math.pi * bool(outside)), (look.heads[1], b, angle + math.pi * (not outside))]
    )
    kinds = _filled(kinds, drawn, (a, b), look)
    spans += [(b, b)] * (2 - len(spans))
    style = Made(raw.LENGTH, way, look.text, 2, len(sides) // 2, len(spans), kinds)
    points = [first, second, *sides, *(end for span in spans for end in span), *heads]
    return style, points, [(a, b), (first, a), (second, b)]


def _cut(spans, places, count, near):
    """Lines cut where the arrows are, and then the longest ones in half, until there are enough of them.

    The program drops lines without a length, and the arrows that go with them.
    """
    spans = list(spans)
    while len(spans) < count:
        cuts = [
            (number, place)
            for place in places
            for number, (a, b) in enumerate(spans)
            if min(math.dist(a, place), math.dist(b, place)) > near
            and math.dist(a, place) + math.dist(place, b) < math.dist(a, b) + near / 10
        ]
        if cuts:
            number, place = cuts[0]
        else:
            number = max(range(len(spans)), key=lambda number: math.dist(*spans[number]))
            place = tuple((a + b) / 2 for a, b in zip(*spans[number], strict=True))
        a, b = spans[number]
        spans[number : number + 1] = [(a, place), (place, b)]
    return spans


def _round(measure, look, drawn, near):
    """A radius or a diameter. What it measures is a circle, as its middle and a point on it."""
    start, edge = (measure.points[code][:2] for code in (10, 15))
    whole = measure.type == dimensions.DIAMETER
    centre = tuple((a + b) / 2 for a, b in zip(start, edge, strict=True)) if whole else start
    if math.dist(start, edge) < 1e-9:
        return None
    spans = _spans(drawn, start, edge, near)
    if len(spans) > MOST_LINES - 1 + whole:
        return None
    angle = dimensions.way_to(start, edge)
    ends = [(look.heads[1], edge, angle + math.pi)]
    if dimensions.goes_on(drawn, (edge, angle), look.heads[1][1] or look.height) and not any(
        min(math.dist(end, start) for end in span) < math.dist(start, edge) / 2 for span in spans
    ):
        ends = [(look.heads[1], edge, angle)]
    if whole:
        ends.append((look.heads[0], start, angle))
    kinds, heads = _heads(look, ends)
    kinds = _filled(kinds, drawn, [end[1] for end in ends], look)
    count = 3 if whole else 2
    spans = _cut(spans, (start, edge) if whole else (edge,), count, near)
    style = Made(ROUND[measure.type], 2 if whole else 1, look.text, 2, 0, count, kinds)
    return style, [centre, edge, *(end for span in spans for end in span), *heads], [(start, edge)]


def _angle(measure, look, drawn, near):
    """An angle. What it measures is its corner and where its arc starts and ends."""
    centre, start, end = measure.arc
    radius = math.dist(centre, measure.on)
    if not radius > 0:
        return None
    arcs = []
    for part in drawn:
        if isinstance(part, Arc) and math.dist(part.centre[:2], centre) < near and abs(part.radius - radius) < near:
            arcs.append((min(part.start, part.end), abs(part.end - part.start)))
    if not 0 < len(arcs) < 3:
        arcs = [(start, end - start)]
    if len(arcs) == 1:
        ((first, sweep),) = arcs
        arcs = [(first, sweep / 2), (first + sweep, -sweep / 2)]
    tips = [dimensions.towards(centre, way, radius) for way in (start, end)]
    size = look.head or look.height
    lean = size / radius / 2  # as the other end of an arrow is on the arc too
    kinds, heads = _heads(
        look,
        [(look.heads[0], tips[0], start + math.pi / 2 + lean), (look.heads[1], tips[1], end - math.pi / 2 - lean)],
    )
    kinds = _filled(kinds, drawn, tips, look)
    style = Made(
        raw.ANGLE, 1, look.text, 3, heads=kinds, value=end - start, arcs=tuple((a - start, b) for a, b in arcs)
    )
    return style, [centre, *tips, *heads], []


def letters_wide(text, length, height):
    """How wide each letter of a text has to be for its height, so that it's as long as it was."""
    count = letters.length(text)
    return min(2, max(0.1, length / count / height)) if count and height else tables.TALL
