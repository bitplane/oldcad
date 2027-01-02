"""Makes CADintosh's own dimensions from another program's.

Each has its text and a box for that, so it can go anywhere along its line. But how long the arrows are, and the gaps
around the line, are the same for a whole drawing.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.cadintosh import labels, tables
from oldcad.model.shapes import Dimension, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
FAR = 3  # how many heights a text can move
LEAST = 0.3  # of a height, between the text and the line
WIDER = 1.2  # how much longer a text can be than it was
FONT = "Chicago"
NAMES = "arrow", "under", "over", "gap"


@dataclass
class Ours:
    """One that isn't in a file yet. Its last two points are the middle and the end of its text, and its lengths are in
    the unit that the points had at first."""

    kind: int
    height: float  # of a capital
    places: int
    sizes: dict  # what the settings should be for it to look the same
    reach: float  # how far its first two points were from each other
    side: float = 0  # from the corner of an angle to what's measured


def remade(original, same, millimetre):
    """A drawing with this program's dimensions."""

    def make(item):
        return _ours(item, LETTERS * millimetre)

    return dimensions.remade(original, same, make, placed=False)  # as some are always level or upright


def settings(shapes):
    """The sizes that most dimensions have, in the unit of their points."""
    found = {name: [] for name in NAMES}
    for shape in shapes:
        if isinstance(shape.style, Ours):
            for name, length in shape.style.sizes.items():
                found[name].append(length * _bigger(shape))
    return {name: sorted(lengths)[len(lengths) // 2] for name, lengths in found.items() if lengths}


def _bigger(shape):
    return math.dist(*shape.places[:2]) / shape.style.reach


def ready(shape, sizes):
    """One as the file has it, with the box of its text, for the sizes that the drawing has."""
    style, size = shape.style, _bigger(shape)
    *points, middle, end = shape.places
    half, height = math.dist(middle, end), style.height * size / tables.capital(FONT)
    level = labels.way(middle, end)
    up = -level[1], level[0]
    long = tables.width(shape.text, FONT)
    height = min(height, 2 * half * WIDER / long)
    low = -height * tables.capital(FONT) / 2
    if style.kind in labels.LINEAR:
        low = labels.dot((points[2][0] - middle[0], points[2][1] - middle[1]), up) + sizes["under"]
    elif style.kind != labels.ANGLE:
        low = 0  # as it's on the line
    start = labels.along(labels.along(middle, up, low), level, -long * height / 2)
    end = labels.along(start, level, long * height)
    box = start, end, labels.along(end, up, height), labels.along(start, up, height)
    radius, side = 0, max(0, style.side * size - sizes["gap"])
    if style.kind not in (*labels.LINEAR, labels.ANGLE):
        radius = math.dist(*points) / (2 if style.kind == labels.DIAMETER else 1)
    style = labels.Style(style.kind, box, height, style.places, side=side)
    return replace(shape, points=points, radius=radius, style=style)


def _ours(item, usual):
    shape = item.shapes[0]
    if isinstance(shape.style, labels.Style):
        return item
    look = dimensions.look_of(item, usual)
    text = look and look.text.strip()
    if not text or "\n" in text or not look.head or not look.whole:
        return None
    data = text.encode("mac_roman", "replace")
    if len(data) > 255 or data.decode("mac_roman") != text:
        return None
    found = _straight(look) if look.straight else _round(look)
    if not found:
        return None
    kind, points, middle, angle = found
    number = dimensions.around_number(text, look.measure)
    places = dimensions.places_of(number.number) if number and "/" not in number.number else 1
    sizes, side = {"arrow": look.head}, 0
    if look.straight:
        across = abs(dimensions.beside(middle, points[2], dimensions.towards(points[2], angle, 1))[1])
        sizes |= {"under": max(across - look.height / 2, LEAST * look.height), "over": look.past, "gap": look.gap}
    elif kind == labels.ANGLE:
        arms = dimensions.arms(item.drawn or (), look.measure, look.height / 5)
        arc = math.dist(points[0], points[2])
        side = min(arm[0] if arm else arc for arm in arms) if item.drawn else 0
    end = dimensions.towards(middle, angle, look.length / 2)
    style = Ours(kind, look.height, places, sizes, math.dist(*points[:2]), side)
    pen = replace(shape.pen, dashes=(), dots=())
    roles = labels.ROLES[kind][: len(points)] + ("", "")
    made = Dimension(labels.KINDS[kind], named(roles, [*points, middle, end]), 0, text, pen, style, layer=shape.layer)
    return replace(item, shapes=[made], drawn=None)


def _way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def _readable(angle, like=None):
    """The way along a line that a text should go: the one that it had, or else one that isn't upside down."""
    if like is not None and abs(math.sin(angle - like)) < 0.1:
        return angle if math.cos(angle - like) > 0 else angle + math.pi
    angle = math.remainder(angle, math.pi)
    return math.pi / 2 if math.isclose(angle, -math.pi / 2, abs_tol=1e-6) else angle


def _straight(look):
    """The kind of a length, its points, and where the middle of its text goes and how that's turned."""
    first, second = (look.measure.points[code][:2] for code in (13, 14))
    a, b = look.measure.tips
    flat = look.height / 50
    rotated = look.measure.type == dimensions.ROTATED
    if rotated and abs(a[1] - b[1]) < flat:
        kind = labels.HORIZONTAL
    elif rotated and abs(a[0] - b[0]) < flat:
        kind = labels.VERTICAL
    elif abs(math.dist(first, second) - math.dist(a, b)) < flat:
        kind = labels.ALONG
    else:
        return None
    up = dimensions.beside(look.middle, a, b)[1]
    if abs(up) > FAR * look.height:
        return None
    return kind, [first, second, a], look.middle, _readable(_way(a, b), look.angle)


def _round(look):
    """The same for a circle or an angle. The text of a circle is on the line with the arrows."""
    measure, (a, b) = look.measure, look.measure.tips
    if measure.type not in (RADIUS, DIAMETER):
        return labels.ANGLE, [a, b, measure.arc[0]], look.middle, look.angle
    whole = measure.type == DIAMETER
    centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
    if whole and math.cos(_readable(_way(a, b)) - _way(a, b)) < 0:
        a, b = b, a  # as the program's text goes from the first to the second
    along, up = dimensions.beside(look.middle, centre, b)
    if abs(up) > FAR * look.height:
        return None
    way = _way(centre, b)
    points = [a, b] if whole else [b, a]
    kind = labels.DIAMETER if whole else labels.RADIUS
    return kind, points, dimensions.towards(centre, way, along), _readable(way)
