"""Makes dimensions from other programs into Micro CADAM's.

Each is a list of lines and a note that it keeps together. There are always two lines or arcs from the ends up to the
number, and two that go out to those from what's measured, and the program hides what it doesn't need. What marks the
ends is always the same size, so larger ones are loose lines beside it.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.microcadam import looks
from oldcad.model.shapes import Area, Dimension, Line, Text, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS, beside, towards

LETTERS = 0.164  # inches, for the height of those of a dimension that has none
TO, FIRST, SECOND, FROM = 1, 2, 3, 6  # what each part is: the line to the number, the ones beside it, and the other one
PLAIN, ARROW, FROM_OUTSIDE = 0, 1, 2  # what's at the end of a line
OUTSIDE = looks.ENDS[FROM_OUTSIDE][1]  # inches that the line is longer with that
GAP = -looks.ENDS[looks.GAP][1]
LARGER = 2.5  # times that an arrow can be larger or smaller than the program's
LEVEL, UPRIGHT, ALONG, RADIAL, DIAMETRAL, ANGULAR = 1, 2, 3, 5, 6, 7
KINDS = {LEVEL: "horizontal", UPRIGHT: "vertical", ALONG: "aligned"}
KINDS |= {RADIAL: "radius", DIAMETRAL: "diameter", ANGULAR: "angle"}


@dataclass
class Part:
    """A line that goes between two of the points, or an arc whose centre is the first one."""

    sort: int
    start: int = PLAIN
    end: int = PLAIN
    shown: bool = True
    arc: bool = False


@dataclass
class Ours:
    """One that isn't in a file yet. Its points are those of its parts, and the middle of its text, and how far across
    and up that goes from there."""

    sort: int
    value: tuple  # what it measures and where that starts and ends, if it's an angle
    parts: list
    text: str


def remade(original, same, inch):
    """A drawing with this program's dimensions. `inch` is how long one is in it."""
    return dimensions.remade(original, same, lambda item: _ours(item, inch))


def _ours(item, inch):
    look = dimensions.look_of(item, LETTERS * inch)
    if not look or not look.head or "\n" in look.text:
        return None
    shape, measure = item.shapes[0], look.measure
    drawn = item.drawn or dimensions.picture(measure, shape.text, look.height, shape.pen)
    texts = [part for part in drawn if isinstance(part, Text) and part.text.strip()]
    if len(texts) != 1 or texts[0].mirrored or "\n" in texts[0].text:
        return None
    alike = 1 / LARGER < look.head / (looks.END_SIZES[ARROW] * inch) < LARGER
    marks = (ARROW, FROM_OUTSIDE) if alike else (PLAIN, PLAIN)
    make = _straight if look.straight else _circle if measure.type in (RADIUS, DIAMETER) else _angle
    sort, value, parts, known = make(look, drawn, inch, marks)
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in known]
    if not alike:
        others += _heads(look, drawn)
    points = [point for _, places in parts for point in places]
    middle = look.middle
    points += [middle, towards(middle, look.angle, look.length), towards(middle, look.angle + math.pi / 2, look.height)]
    style = Ours(sort, value, [part for part, _ in parts], texts[0].text.strip())
    made = Dimension(KINDS[sort], named(("",) * len(points), points), 0, style.text, pen, style, layer=shape.layer)
    return replace(item, shapes=[made, *others], drawn=None)


def _heads(look, drawn):
    """What's drawn for the arrows."""
    found = []
    for part in drawn:
        edge = part.boundaries[0] if isinstance(part, Area) else part.points if isinstance(part, Line) else []
        if not isinstance(edge, list) or len(edge) < 2:
            continue
        if any(max(math.dist(point[:2], tip) for point in edge) < look.head * 1.5 for tip in look.measure.tips):
            found.append(part)
    return found


def _straight(look, drawn, inch, marks):
    first, second = (look.measure.points[code][:2] for code in (13, 14))
    a, b = look.measure.tips
    level, upright = abs(a[1] - b[1]), abs(a[0] - b[0])
    small = math.dist(a, b) * 1e-4
    sort = LEVEL if level < small else UPRIGHT if upright < small else ALONG
    parts, others = _along(look, drawn, a, b, inch, marks)
    for point, tip, found, number in zip((first, second), (a, b), look.extensions, (FIRST, SECOND), strict=True):
        gap, past = found or (0, 0)
        far = towards(tip, dimensions.way_to(point, tip), past)
        shown = found is not None and math.dist(point, far) > small
        if point == far:
            far = towards(tip, dimensions.way_to(a, b) + math.pi / 2, look.height)
        parts.append((Part(number, looks.GAP if gap > GAP * inch / 2 else PLAIN, shown=shown), [point, far]))
    known = [(a, b), (first, a), (second, b)]
    others += dimensions.other_lines(look, drawn, known)
    return sort, (math.dist(a, b),), parts, others


def _along(look, drawn, a, b, inch, marks):
    """The line to the number from each end, and what's left of the one that they're on."""
    near, long, angle = look.height / 20, math.dist(a, b), dimensions.way_to(a, b)
    spans = dimensions.along(drawn, a, b, near)
    inside = [(max(0, low), min(long, high)) for low, high in spans if high > near and low < long - near]
    middle = min(long, max(0, beside(look.middle, a, b)[0]))
    middle = middle if near < middle < long - near else long / 2
    if len(inside) < 2:
        inside = [(0, middle), (middle, long)]
    outside = dimensions.goes_on(drawn, (a, angle + math.pi), (b, angle), look.head)
    mark = marks[outside]
    parts = [
        (Part(TO, start=mark), [a, towards(a, angle, inside[0][1])]),
        (Part(FROM, end=mark), [towards(a, angle, inside[-1][0]), b]),
    ]
    done = OUTSIDE * inch if mark == FROM_OUTSIDE else 0
    left = [*inside[1:-1], *((low, -done) for low, _ in spans), *((long + done, high) for _, high in spans)]
    return parts, [(towards(a, angle, low), towards(a, angle, high)) for low, high in left if high - low > near]


def _circle(look, drawn, inch, marks):
    """A radius or a diameter: the line across it, and the one from there to the number."""
    a, b = look.measure.tips
    near, long, angle = look.height / 20, math.dist(a, b), dimensions.way_to(a, b)
    whole = look.measure.type == DIAMETER
    spans = dimensions.along(drawn, a, b, near)
    within = any(low < long - near and high > near for low, high in spans)
    far = max((high for _, high in spans), default=long)
    outside = not within and far > long + near
    start = marks[0] if whole and within else PLAIN
    parts = [
        (Part(TO, start, marks[0] if within else PLAIN, within), [a, b]),
        (
            Part(FROM, marks[0] if outside else PLAIN, shown=far > long + near),
            [b, towards(b, angle, max(far - long, look.height))],
        ),
    ]
    left = [(towards(a, angle, low), a) for low, _ in spans if low < -near]
    left += dimensions.other_lines(look, drawn, [(a, b)])
    return DIAMETRAL if whole else RADIAL, (long,), parts, left


def _angle(look, drawn, inch, marks):
    measure = look.measure
    centre, *ways = measure.arc
    radius, near = math.dist(centre, measure.on), look.height / 5
    middle = dimensions.way_to(centre, look.middle)
    wide = ways[1] - ways[0]
    at = (middle - ways[0]) % math.tau
    at = at if 0 < at < wide else wide / 2
    arcs = [part for part in drawn if isinstance(part, dimensions.Arc) and math.dist(part.centre[:2], centre) < near]
    spans = sorted(tuple(sorted((arc.start, arc.end))) for arc in arcs if abs(arc.radius - radius) < near)
    turn = look.head / radius
    outside = bool(spans) and all(
        any((way - low) % math.tau < high - low for low, high in spans) for way in (ways[0] - turn, ways[1] + turn)
    )
    to = back = ways[0] + at
    inside = [[(way - ways[0]) % math.tau for way in span] for span in spans]
    stops = [high for low, high in inside if min(low, math.tau - low) * radius < near and high < wide]
    goes = [low for low, high in inside if abs(high - wide) * radius < near and 0 < low]
    if stops and goes and stops[0] <= goes[0]:
        to, back = ways[0] + stops[0], ways[0] + goes[0]
    mark = marks[outside]
    parts = [
        (Part(number, arc=True, **{end: mark}), [centre, *(towards(centre, way, radius) for way in span)])
        for number, end, span in ((TO, "start", (ways[0], to)), (FROM, "end", (back, ways[1])))
    ]
    arms = dimensions.arms(drawn, measure, near)
    for way, arm, number in zip(ways, arms, (FIRST, SECOND), strict=True):
        low, high = arm or (0, radius)
        parts.append((Part(number, shown=arm is not None), [towards(centre, way, reach) for reach in (low, high)]))
    value = math.degrees(wide), *ways
    known = [(centre, tip) for tip in measure.tips]
    return ANGULAR, value, parts, list(dimensions.other_lines(look, drawn, known))
