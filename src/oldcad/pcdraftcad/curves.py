"""The shapes that PC-Draft-CAD works out from an element. All of it was measured in its prints."""

import itertools
import math

ROUND = math.sqrt(0.5)  # how hard the third point pulls a bent curve. With a square corner it's part of a circle
LEVEL, RIGHT_SHORT, RIGHT_LONG, SHORT = range(4)  # how the two sides of a double line end


def double_line(start, end, half, ends):
    """The two sides of a double line, with y going down. The ends have two bits each, the first in the lowest."""
    length = math.dist(start, end)
    if not length:
        return []
    x, y = ((b - a) / length for a, b in zip(start, end, strict=True))
    sides = []
    for side in (1, -1):  # the one on the right, as somebody who walks along it sees it, and the left
        reach = []
        for code in (ends & 3, ends >> 2 & 3):
            if not x and code in (RIGHT_SHORT, RIGHT_LONG):
                code = RIGHT_LONG if code == RIGHT_SHORT else RIGHT_SHORT  # as it is on upright lines
            longer = {LEVEL: 0, RIGHT_SHORT: -side, RIGHT_LONG: side, SHORT: -1}[code]
            reach.append(longer * half)
        away = -y * half * side, x * half * side
        first, last = -reach[0], length + reach[1]
        sides.append([(start[0] + x * along + away[0], start[1] + y * along + away[1]) for along in (first, last)])
    return sides


def smooth(points):
    """The points of the Bézier curves through some others.

    It bends by how far apart they are, and the first two pieces are parts of one curve, as the last two are.
    """
    points = [points[0], *(b for a, b in itertools.pairwise(points) if a != b)]
    if len(points) < 3:
        return []
    steps = [math.dist(a, b) for a, b in itertools.pairwise(points)]
    slopes = _slopes(points, steps)
    found = [points[0]]
    for a, b, one, other, step in zip(points, points[1:], slopes, slopes[1:], steps, strict=False):
        found.append(tuple(p + m * step / 3 for p, m in zip(a, one, strict=True)))
        found.append(tuple(p - m * step / 3 for p, m in zip(b, other, strict=True)))
        found.append(b)
    return found


def _slopes(points, steps):
    """Which way the curve goes at each point, from equations that each have three of them next to each other."""
    rises = [tuple((b - a) / step for a, b in zip(*pair, strict=True))
             for pair, step in zip(itertools.pairwise(points), steps, strict=True)]  # fmt: skip
    if len(points) == 3:
        # One curve for all of it, which is a parabola.
        one, other = steps
        middle = _mixed((rises[0], other), (rises[1], one), one + other)
        return [tuple(2 * r - m for r, m in zip(rise, middle, strict=True)) for rise in rises[:1]] + [
            middle,
            tuple(2 * r - m for r, m in zip(rises[1], middle, strict=True)),
        ]
    rows = [(0, *_end(steps[0], steps[1], rises[0], rises[1]))]
    for (a, b), (one, other) in zip(itertools.pairwise(steps), itertools.pairwise(rises), strict=True):
        rows.append((b, 2 * (a + b), a, _mixed((one, 3 * b), (other, 3 * a), 1)))
    middle, before, sums = _end(steps[-1], steps[-2], rises[-1], rises[-2])
    rows.append((before, middle, 0, sums))
    done = []
    for before, middle, after, sums in rows:
        if done:
            share, last = done[-1]
            middle -= before * share
            sums = tuple(value - before * old for value, old in zip(sums, last, strict=True))
        done.append((after / middle, tuple(value / middle for value in sums)))
    slopes = [done[-1][1]]
    for share, sums in reversed(done[:-1]):
        slopes.append(tuple(value - share * later for value, later in zip(sums, slopes[-1], strict=True)))
    return slopes[::-1]


def _end(near, far, rise, next_rise):
    """The equation for a point at the end, from the lengths and slopes of the two pieces next to it."""
    whole = near + far
    return far, whole, _mixed((rise, (near + 2 * whole) * far), (next_rise, near * near), whole)


def _mixed(one, other, whole):
    (a, much), (b, more) = one, other
    return tuple((p * much + q * more) / whole for p, q in zip(a, b, strict=True))
