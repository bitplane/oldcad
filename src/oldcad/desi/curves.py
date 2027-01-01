"""The smooth curves that the program puts through points.

It's Akima's method of 1970. The way that a curve goes at a point depends on the four chords around it, and
each piece leaves and arrives as fast as its chord is long.
"""

import math


def _chords(points, closed):
    """The chord after each point, with two more on both sides."""
    if closed:
        points = [*points, points[0]]
    found = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:], strict=False)]
    if closed:
        return [found[-2 % len(found)], found[-1], *found, found[0], found[1 % len(found)]]
    if len(found) == 1:
        return found * 5

    def onwards(one, two):
        return 2 * two[0] - one[0], 2 * two[1] - one[1]

    before = onwards(found[1], found[0])
    after = onwards(found[-2], found[-1])
    return [onwards(found[0], before), before, *found, after, onwards(found[-1], after)]


def _way(a, b, c, d):
    """Which way the curve goes between the second chord and the third."""
    one, two = (math.sqrt(abs(p[0] * q[1] - p[1] * q[0])) for p, q in ((c, d), (a, b)))
    if not one and not two:
        one = two = 1
    x, y = one * b[0] + two * c[0], one * b[1] + two * c[1]
    size = math.hypot(x, y)
    return (x / size, y / size) if size else (0, 0)


def bezier(points, closed):
    """The points of the cubic Bézier curves that make up a curve."""
    chords = _chords(points, closed)
    ways = [_way(*chords[place : place + 4]) for place in range(len(chords) - 3)]
    ends = [*points, points[0]] if closed else points
    found = [ends[0]]
    for place, (a, b) in enumerate(zip(ends, ends[1:], strict=False)):
        third = math.dist(a, b) / 3
        (ax, ay), (bx, by) = ways[place], ways[place + 1]
        found += [(a[0] + ax * third, a[1] + ay * third), (b[0] - bx * third, b[1] - by * third), b]
    return found


def chopped(curve, steps):
    """The corners of a curve that's drawn as so many straight lines for each of its pieces."""
    found = [curve[0]]
    for place in range(0, len(curve) - 1, 3):
        four = curve[place : place + 4]
        for step in range(1, steps + 1):
            t = step / steps
            share = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3
            found.append(
                tuple(sum(a * b for a, b in zip(share, axis, strict=True)) for axis in zip(*four, strict=True))
            )
    return found
