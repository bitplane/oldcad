"""The program's curve through some points, as Bézier curves."""

import itertools
import math


def curve(points, start, end):
    """The points of the Bézier curves that join some points, given the directions at each end, in radians.

    It's a cubic spline, where the lengths of the straight lines between the points say how fast it goes.
    The program leaves out a 3 in the sum for each point in the middle, so its curve isn't as smooth as
    most are. The points and directions of a drawing only give the same curve with the same mistake.
    """
    points = [point for before, point in zip([None, *points], points) if point != before]
    if len(points) < 2:
        return points
    lengths = [math.dist(a, b) for a, b in itertools.pairwise(points)]
    speeds = _speeds(points, lengths, (math.cos(start), math.sin(start)), (math.cos(end), math.sin(end)))
    found = [points[0]]
    for place, length in enumerate(lengths):
        (x, y), (dx, dy) = points[place], speeds[place]
        (right, top), (ex, ey) = points[place + 1], speeds[place + 1]
        third = length / 3
        found += [(x + dx * third, y + dy * third), (right - ex * third, top - ey * third), (right, top)]
    return found


def _speeds(points, lengths, first, last):
    """Which way the curve goes at each point, and how fast."""
    # Each row says that before * speed[n - 1] + 2 * (before + after) * speed[n] + after * speed[n + 1] is a sum.
    shares, sums = [0], [first]
    for place in range(1, len(points) - 1):
        before, after = lengths[place - 1], lengths[place]
        middle = 2 * (before + after) - after * shares[-1]
        shares.append(before / middle)
        total = []
        for a, b, c, done in zip(*points[place - 1 : place + 2], sums[-1], strict=True):
            total.append((after / before * (b - a) + 3 * before / after * (c - b) - after * done) / middle)
        sums.append(tuple(total))
    speeds = [last]
    for share, done in zip(reversed(shares), reversed(sums)):
        speeds.append(tuple(value - share * later for value, later in zip(done, speeds[-1], strict=True)))
    return speeds[::-1]


def through(points):
    """The points and directions that give some Bézier curves, or None if they aren't one of these."""
    if len(points) < 4 or len(points) % 3 != 1:
        return None
    corners = points[::3]
    start, end = (math.atan2(b[1] - a[1], b[0] - a[0]) for a, b in (points[:2], points[-2:]))
    near = 1e-5 * max(max(values) - min(values) for values in zip(*points, strict=True))
    same = curve(corners, start, end)
    if len(same) != len(points) or any(math.dist(a, b) > near for a, b in zip(points, same, strict=True)):
        return None
    return corners, start, end
