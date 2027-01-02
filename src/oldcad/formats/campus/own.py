"""Makes Campus CAD's own dimensions from those of any drawing.

The file has every line of a dimension and its text, so nearly all of them can look as they did. Everything here is in the
unit of the drawing, and all its places are points of the new shape, so that they move together.
"""

import math
import re
from dataclasses import dataclass, replace

from oldcad.formats.campus import document as raw
from oldcad.formats.campus import figures
from oldcad.model.shapes import Dimension, Line, Pen, Text
from oldcad.shared import dimensions
from oldcad.shared.dimensions import towards, way_to

HEADS = {"arrow": figures.ARROW, "open": figures.ARROW, "slash": figures.SLASH, "dot": figures.DOT}
HEADS |= {"circle": figures.DOT, "bullet": figures.DOT}
LIMIT = re.compile(r"\s*([+-]?[\d.,]+)?\s*")


@dataclass(frozen=True)
class Made:
    """Which of the program's dimensions something is. Its last two points are where the text starts, and the way it goes
    from there by as much as it's high."""

    kind: int
    ends: tuple
    texts: tuple
    turn: float = 0  # how far an angle goes round


def made(item, usual, paper, fitted, note):
    """An object with a dimension of the program for another one, or None if it doesn't have such a thing.

    `usual` is how high the text is if there's none, `paper` how long a millimetre on the sheet is, and `fitted` gives the
    height for a text that has to be as long as another.
    """
    look = dimensions.look_of(item, usual)
    if not look or "\n" in look.text:
        return None
    measure, drawn = look.measure, item.drawn or []
    if look.straight:
        found = _straight(look, drawn, paper)
    elif measure.type == dimensions.DIAMETER:
        found = _across(look, drawn, paper)
    elif measure.type == dimensions.RADIUS:
        found = _radius(look, drawn)
    else:
        found = _angle(look, drawn)
    if not found:
        return None
    kind, points, ends, known, turn = found
    limits, others = _limits(item, look)
    height = fitted(look.text, look.height, look.length)
    start = towards(look.middle, look.angle, -height * len(look.text) / 2)
    start = towards(start, look.angle - math.pi / 2, height / 2)
    points += [start, towards(start, look.angle, height)]
    colour = next((part.pen.colour for part in drawn if isinstance(part, Line)), look.colour)
    if look.head and abs(look.head / paper / figures.LENGTH - 1) > 0.2:
        note("dimension-changed: The arrows of dimensions have the size that the program gives them")
    left = [
        Line(list(pair), Pen(colour=colour))
        for pair in dimensions.other_lines(look, drawn, known)
        if not any(
            kind == "slash" and max(math.dist(point, tip) for point in pair) < 1.1 * size
            for (kind, size), tip in zip(look.heads, measure.tips, strict=True)
        )
    ]
    style = Made(kind, ends, (look.text, *limits), turn)
    shape = Dimension("", points, pen=Pen(colour=colour), style=style, roles=("",) * len(points))
    return replace(item, shapes=[shape, *others, *left], drawn=None)


def _limits(item, look):
    """The two small texts after the number, if it has those, and all of its other texts."""
    texts = [part for part in item.drawn or () if isinstance(part, Text) and part.text.strip()]
    others = [part for part in texts[1:] if part.text.strip() not in look.text]
    if len(others) == 2 and all(LIMIT.fullmatch(part.text) and part.height < look.height for part in others):
        middles = [dimensions.middle_of(part) for part in others]
        ups = [dimensions.beside(place, look.middle, towards(look.middle, look.angle, 1)) for place in middles]
        if all(along > 0 for along, _ in ups) and min(up for _, up in ups) < 0 < max(up for _, up in ups):
            order = sorted(zip(ups, others, strict=True), key=lambda found: -found[0][1])
            return tuple(part.text.strip() for _, part in order), []
    return (), others


def _kind(head, outside=False):
    kind = HEADS.get(head[0], figures.NOTHING)
    return figures.OUTSIDE if outside and kind == figures.ARROW else kind


def _ends(look, drawn, start, end, paper):
    """What's at the two ends of a straight line, and where that has to go to for arrows from outside."""
    way = way_to(start, end)
    outside = bool(look.head and dimensions.goes_on(drawn, (start, way + math.pi), (end, way), look.head))
    ends = tuple(_kind(head, outside) for head in look.heads)
    past = [figures.INSET * paper * (kind == figures.OUTSIDE) for kind in ends]
    return ends, [towards(start, way, -past[0]), towards(end, way, past[1])]


def _straight(look, drawn, paper):
    first, second = (look.measure.points[code][:2] for code in (13, 14))
    start, end = look.measure.tips
    if math.dist(start, end) < 1e-9:
        return None
    ends, line = _ends(look, drawn, start, end, paper)
    points, known = [], [(start, end)]
    for point, tip, reach in zip((first, second), (start, end), look.extensions, strict=True):
        there = tip
        if reach and math.dist(point, tip) > 1e-9:
            there = towards(tip, way_to(point, tip), reach[1])
            known.append((point, tip))
        points += [point if reach else tip, there]
    return raw.LENGTH, [*points, *line], ends, known, 0


def _across(look, drawn, paper):
    start, end = look.measure.tips
    if math.dist(start, end) < 1e-9:
        return None
    ends, line = _ends(look, drawn, start, end, paper)
    for part in drawn:
        if isinstance(part, Line) and len(part.points) == 3 and not part.closed:
            # A line across the circle that goes on to the text, and then along under that.
            first, corner, last = (point[:2] for point in part.points)
            for far, near, kinds, tips in ((start, end, ends, line), (end, start, ends[::-1], line[::-1])):
                aside = max(abs(dimensions.beside(point, far, near)[1]) for point in (first, corner))
                if aside < look.height / 20 and math.dist(corner, near) < math.dist(corner, far):
                    return raw.ROUND, [first, corner, last, *tips[::-1]], kinds[::-1], [(far, near), (corner, last)], 0
    return raw.POINTS, line, ends, [(start, end)], 0


def _radius(look, drawn):
    """An arrow at the edge, and a line from there as far as it went on one side or the other."""
    centre, edge = (look.measure.points[code][:2] for code in (10, 15))
    radius = math.dist(centre, edge)
    if radius < 1e-9:
        return None
    way, near = way_to(centre, edge), look.height / 20
    spans = dimensions.along(drawn, centre, edge, near) or [(0, radius)]
    low, high = min(min(span) for span in spans), max(max(span) for span in spans)
    far = high if high > radius + look.height and high - radius > radius - low else low
    return raw.POINTS, [edge, towards(centre, way, far)], (_kind(look.heads[1]), 0), [(centre, edge)], 0


def _angle(look, drawn):
    measure = look.measure
    centre, start, end = measure.arc
    radius = math.dist(centre, measure.on)
    if not radius > 0:
        return None
    tips = [towards(centre, way, radius) for way in (start, end)]
    known = [(centre, tip) for tip in tips]
    arms = dimensions.arms(drawn, measure, look.height / 5)
    if not any(arms):
        return raw.PLAIN_ANGLE, [centre, *tips], tuple(map(_kind, look.heads)), known, end - start
    past = look.head and dimensions.goes_past(drawn, centre, radius, (start, end), look.head)
    ends = tuple(_kind(head, bool(past)) for head in look.heads)
    known += [(tip, towards(tip, way + math.pi / 2, radius)) for way, tip in zip((start, end), tips, strict=True)]
    sides = []
    for way, arm, tip in zip((end, start), arms[::-1], tips[::-1], strict=True):  # as the program has the end first
        sides += [towards(centre, way, arm[0]) if arm and 0 < arm[0] < radius else tip, tip]
    return raw.ANGLE, [*sides, centre, tips[0]], ends[::-1], known, end - start
