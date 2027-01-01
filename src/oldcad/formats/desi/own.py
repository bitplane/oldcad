"""Makes DESI-III's own dimensions from another program's.

Each has what it says as a text. Its arrows and its letters only have the program's sizes, in millimetres on the paper,
and its text goes above the middle of the line or after one of the ends. So every way is tried, and the one that puts
the text nearest to where it was is used.
"""

import itertools
import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.formats.desi import dimensions as ours
from oldcad.formats.desi import document as raw
from oldcad.formats.desi import letters, tables
from oldcad.model.shapes import Arc, Dimension
from oldcad.shared import dimensions
from oldcad.shared.dimensions import ALIGNED, DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
FAR = 3  # how many heights a text can move
BIGGER = 1.7  # how many times bigger or smaller its letters can get
ARROWS = {"arrow": ours.FILLED, "open": ours.OPEN, "slash": ours.TICK, "dot": ours.POINT}
SIGNS = {"Ø": ours.DIAMETER, "±": "+-"}


@dataclass
class Ours:
    """A dimension that isn't in a file yet. Its points are in the order that the file has them in."""

    kind: int
    settings: int  # the bits for them
    font: int = 0

    def element(self, points, text, layer=1, pen=1):
        points = points if len(points) == 3 else [(0, 0), *points]
        first, second, third = (tuple(point[:2]) for point in points)
        said = raw.encode(text).ljust(raw.IN_DIMENSION)
        looks = {"font": self.font, "settings": self.settings, "points": said}
        return raw.element(self.kind, layer, pen, first=first, second=second, third=third, **looks)


def remade(original, same, paper):
    """A drawing with this program's dimensions. `paper` gives how many millimetres on the paper a unit is, in a view."""

    def make(item):
        return _ours(item, paper(original.views.get(item.view)))

    return dimensions.remade(original, same, make, placed=False)  # as some are always level or upright


def letters_of(original):
    """How tall the letters of most dimensions are, or 0 if there aren't any."""
    found = Counter()

    def see(item):
        look = item.drawn and dimensions.look_of(item, 1)
        if look:
            found[float(f"{look.height:.6g}")] += 1

    dimensions.remade(original, (), see, placed=False)
    return found.most_common(1)[0][0] if found else 0


def _ours(item, zoom):
    shape = item.shapes[0]
    look = dimensions.look_of(item, LETTERS / zoom)
    said = look and look.text.strip()
    for sign, plain in SIGNS.items():
        said = said and said.replace(sign, plain)
    if not said or not raw.encode(said) or len(raw.encode(said)) > raw.IN_DIMENSION or "\n" in said:
        return None
    if any(letters.length_of(letter + "I") <= letters.length_of("I") for letter in said if letter != " "):
        return None  # as the program doesn't have that letter
    arrow = ARROWS.get(look.heads[1][0])
    large = look.height * zoom > (tables.size(ours.TEXTS[0]) + tables.size(ours.TEXTS[1])) / 2
    height = tables.size(ours.TEXTS[large])
    if not arrow or not 1 / BIGGER < height / (look.height * zoom) < BIGGER:
        return None
    best = None
    for kind, points, bits in _choices(look, item.drawn or (), zoom):
        made = Ours(kind, bits | arrow | large << 22)
        drawn = ours.drawn(made.element([(x * zoom, y * zoom) for x, y in points], said))
        off = _off(drawn, look, zoom, height)
        if best is None or off < best[0]:
            best = off, made, points
    if best is None or best[0] > FAR * max(height, look.height * zoom):
        return None
    _, style, points = best
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Dimension("length", points, text=said, pen=pen, style=style, layer=shape.layer)
    return replace(item, shapes=[made], drawn=None)


def _choices(look, drawn, zoom):
    """The kinds, the points and the settings that could be for a dimension."""
    measure = look.measure
    a, b = measure.tips
    if look.straight:
        first, second = (measure.points[code][:2] for code in (13, 14))
        flat = look.height / 50
        if abs(math.dist(first, second) - math.dist(a, b)) < flat and (
            measure.type == ALIGNED or min(abs(a[0] - b[0]), abs(a[1] - b[1])) > flat
        ):
            direction = ours.ALONG
        elif abs(a[1] - b[1]) < flat:
            direction = ours.LEVEL
        elif abs(a[0] - b[0]) < flat:
            direction = ours.UPRIGHT
        else:
            return
        sides = [found is not None for found in look.extensions]
        gap = min(ours.GAPS, key=lambda gap: abs(gap - look.gap * zoom))
        bits = direction << 24 | sides[0] << 26 | sides[1] << 27 | ours.GAPS.index(gap) << 16
        way = math.atan2(b[1] - a[1], b[0] - a[0])
        outside = look.head and dimensions.goes_on(drawn, (a, way + math.pi), (b, way), look.head)
        for place, inside in itertools.product(_places(look, outside, zoom), (0, 1)):
            yield raw.LENGTH, [a, first, second], bits | place << 19 | inside << 21
    elif measure.type == RADIUS:
        outside = math.dist(a, look.middle) > math.dist(a, b)
        yield raw.ARROW, [a, b], (ours.AFTER if outside else ours.BETWEEN) << 19
    elif measure.type == DIAMETER:
        way = math.atan2(b[1] - a[1], b[0] - a[0])
        outside = look.head and dimensions.goes_on(drawn, (a, way + math.pi), (b, way), look.head)
        for place, inside in itertools.product(_places(look, outside, zoom), (0, 1)):
            yield raw.LENGTH, [a, a, b], ours.ALONG << 24 | place << 19 | inside << 21
    else:
        centre, *angles = measure.arc
        radius = math.dist(centre, measure.on)
        arms = dimensions.arms(drawn, measure, look.height / 5)
        outside = look.head and _past(drawn, centre, radius, angles, look.head)
        bits = ours.LEVEL << 24 | (ours.BETWEEN if outside else ours.BEFORE) << 19
        bits |= (arms[0] is not None) << 26 | (arms[1] is not None) << 27
        gaps = [arm[0] * zoom for arm in arms if arm]
        gap = min(ours.GAPS, key=lambda gap: abs(gap - max(gaps, default=0)))
        points = [centre, *(dimensions.towards(centre, angle, radius) for angle in angles)]
        yield raw.ANGLE, points, bits | ours.GAPS.index(gap) << 16


def _past(drawn, centre, radius, angles, long):
    """Whether the arc of an angle goes on past both its ends, for arrows outside. That can be in short lines too."""
    start, end = angles
    ends = [
        (dimensions.towards(centre, way, radius), way + turn)
        for way, turn in ((start, -math.pi / 2), (end, math.pi / 2))
    ]
    if dimensions.goes_on(drawn, *ends, long):
        return True
    arcs = [item for item in drawn if isinstance(item, Arc) and math.dist(item.centre, centre) < long / 10]
    arcs = [arc for arc in arcs if abs(arc.radius - radius) < long / 10]
    step = long * 1.05 / radius
    return all(
        any((way - min(arc.start, arc.end)) % math.tau < abs(arc.end - arc.start) for arc in arcs)
        for way in (start - step, end + step)
    )


def _places(look, outside, zoom):
    """Where the text could go. The arrows can only be outside if it's there too."""
    between = not outside or math.dist(*look.measure.tips) > look.length + 2 * ours.HEAD / zoom
    return [*([ours.BETWEEN] if between else ()), *([ours.AFTER, ours.BEFORE] if outside else ())]


def _off(drawn, look, zoom, height):
    """How far its text is from where it was, in millimetres on the paper. One that's turned counts as further."""
    ((start, said, angle), *_) = drawn.texts
    half = letters.length_of(said) * height / 2
    middle = dimensions.towards(dimensions.towards(start, angle, half), angle + math.pi / 2, height / 2)
    turned = abs(math.sin(angle - look.angle)) > 0.1 or math.cos(angle - look.angle) < 0
    return math.dist(middle, [value * zoom for value in look.middle]) + turned * height
