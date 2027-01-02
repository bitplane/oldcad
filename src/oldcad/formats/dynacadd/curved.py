"""The sums behind DynaCADD's curves and types of line."""

import itertools
import math

from oldcad.model.shapes import Arc
from oldcad.shared import curves

FINE = 1000  # how many times smaller than a curve the pieces are that say how long it is


def pulled(points):
    """All the corners of a B-spline, which starts at the first of its points and ends at the last.

    It's an even one of the third degree. There's another corner before the first, as far from it as the second is on
    the other side, and the last one is there three times.
    """
    first, second = points[:2]
    return [tuple(2 * a - b for a, b in zip(first, second, strict=True)), *points, points[-1], points[-1]]


def knots(count):
    return tuple(float(number) for number in range(count + 3 + 4))


def stored(corners):
    """The points of a curve that `pulled` made, or None if it's any other."""
    if len(corners) < 6 or corners[-1] != corners[-2] or corners[-1] != corners[-3]:
        return None
    points = corners[1:-2]
    size = max(abs(value) for point in points for value in point) or 1
    return points if math.dist(pulled(points)[0], corners[0]) <= 1e-9 * size else None


def runs(style):
    """The dashes and gaps of a type of line in inches on paper, or nothing if it has no gaps."""
    pattern = style.pattern if style else ""
    if "+" not in pattern or " " not in pattern:
        return ()
    lengths = [(sign == "+", len([*same])) for sign, same in itertools.groupby(pattern)]
    if not lengths[0][0]:
        lengths = [(True, 0), *lengths]
    if len(lengths) % 2:
        lengths.append((False, 0))
    return tuple(length * style.scale / len(pattern) for _, length in lengths)


def fitted(dashes, length):
    """The dashes of a line, stretched so that it has a whole number of patterns. A short one has no gaps."""
    pattern = sum(dashes)
    if length < pattern or not pattern > 0:
        return ()
    size = length / max(1, round(length / pattern)) / pattern
    return tuple(dash * size for dash in dashes)


def length(shape):
    if isinstance(shape, Arc):
        return abs(shape.end - shape.start) * shape.radius
    rough = max(getattr(shape, "radii", (0,))) / FINE
    return sum(math.dist(a, b) for a, b in itertools.pairwise(curves.flatten(shape, rough or 1)))
