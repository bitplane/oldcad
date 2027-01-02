"""The ellipses and other conics of CADKEY.

Each has two halves, and x and y in both of them are one quadratic divided by another. The first has t from 1 to 2, and
the second from 2 to 3.
"""

import math
import struct

from oldcad.model.shapes import Conic, Ellipse

HALVES = (1, (0, 1, 2)), (2, (3, 4, 2))  # where each starts, and its numbers for x, y and what they're divided by


def shapes(record, pen):
    """The shape of a record, or several if it isn't an ellipse."""
    depth, first, last = record.numbers(68, 3)
    numbers = record.numbers(92, 15)
    sets = [numbers[start : start + 3] for start in range(0, 15, 3)]
    found, ends = [], []
    for start, which in HALVES:
        low, high = max(first, start) - start, min(last, start + 1) - start
        if high - low > 1e-12:
            half = [sets[number] for number in which]
            found.append(_controls(half, low, high))
            ends.append((half, low, high))
    if not found or any(point is None for point in found):
        return []
    whole = _ellipse(found, last - first >= 2 - 1e-9)
    raised = (depth,) if depth else ()
    if whole:
        centre, *rest = whole
        return [Ellipse((*centre, *raised), *rest, pen)]
    return [
        Conic(*((*point, *raised) for point in (start, corner, end)), weight, pen)
        for start, corner, end, weight in found
        if corner
    ]


def _controls(half, low, high):
    """The start, corner and end of a part of one half, and how hard the corner pulls, or None if it has no end."""

    def blossom(s, t):
        return [a * s * t + b * (s + t) / 2 + c for a, b, c in half]

    spots = [blossom(low, low), blossom(low, high), blossom(high, high)]
    if min(abs(spots[0][2]), abs(spots[2][2])) < 1e-12 or spots[0][2] * spots[2][2] <= 0:
        return None
    start, end = (tuple(value / spot[2] for value in spot[:2]) for spot in (spots[0], spots[2]))
    weight = spots[1][2] / math.sqrt(spots[0][2] * spots[2][2]) * (1 if spots[0][2] > 0 else -1)
    corner = tuple(value / spots[1][2] for value in spots[1][:2]) if abs(spots[1][2]) > 1e-9 else None
    if corner is None:
        # Half an ellipse has its corner as far away as can be. The direction to it is enough.
        size = math.sqrt(abs(spots[0][2] * spots[2][2]))
        return start, None, end, tuple(value / size for value in spots[1][:2])
    return start, corner, end, weight


def _ellipse(parts, whole):
    """The ellipse that some conics are on, with where they start and end, or None."""
    start, corner, end, weight = parts[0]
    middle = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
    if corner is None:
        # The two halves of it are on each side of the line between its ends.
        centre, one, two = middle, (start[0] - middle[0], start[1] - middle[1]), weight
    elif 0 < abs(weight) < 1 - 1e-9:
        # Its points are centre + cos * one + sin * two, with equal steps of the angle on each side of the corner.
        share = weight * weight
        centre = tuple((a - share * b) / (1 - share) for a, b in zip(middle, corner, strict=True))
        # The middle of the curve, on the line from the centre to the corner.
        one = tuple((b - a) * abs(weight) for a, b in zip(centre, corner, strict=True))
        one = tuple(value * (1 if weight > 0 else -1) for value in one)
        side = math.sqrt(1 - share)
        two = tuple((b - a) / 2 / side for a, b in zip(start, end, strict=True))
    else:
        return None
    radii, angle = _axes(one, two)
    if not min(radii) > 0:
        return None

    def turn(point):
        x, y = point[0] - centre[0], point[1] - centre[1]
        cos, sin = math.cos(angle), math.sin(angle)
        return math.atan2((y * cos - x * sin) / radii[1], (x * cos + y * sin) / radii[0])

    way = one[0] * two[1] - one[1] * two[0] > 0
    first = turn(start)
    if whole:
        return centre, radii, angle, 0, math.tau
    last = turn(parts[-1][2])
    sweep = (last - first) % math.tau if way else -((first - last) % math.tau)
    return centre, radii, angle, first, first + sweep


def _axes(one, two):
    """The radii and the angle of an ellipse from any two of its half widths that belong together."""
    (a, b), (c, d) = one, two
    turn = math.atan2(2 * (a * c + b * d), a * a + b * b - c * c - d * d) / 2
    cos, sin = math.cos(turn), math.sin(turn)
    long = a * cos + c * sin, b * cos + d * sin
    short = -a * sin + c * cos, -b * sin + d * cos
    return (math.hypot(*long), math.hypot(*short)), math.atan2(long[1], long[0])


def packed(shape, start, end):
    """What a record has after its first 64 bytes for an ellipse from one angle to another."""
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    wide, high = shape.radii

    def half(turn):
        x, y = wide * math.cos(turn), high * math.sin(turn)
        return x * cos - y * sin, x * sin + y * cos

    # The first half starts at the start, so its middle is a quarter of the way round from there.
    one, two = half(start), half(start + math.pi / 2)
    sweep = end - start
    last = 3 if sweep >= math.tau - 1e-9 else 1 + _place(sweep) if sweep <= math.pi else 2 + _place(sweep - math.pi)
    found = []
    for way in (1, -1):
        for centre, a, b in zip(shape.centre[:2], one, two, strict=True):
            a, b = a * way, b * way
            found += [2 * (centre - b), 2 * (b - a - centre), centre + a]
        if way == 1:
            found += [2, -2, 1]
    depth = (*shape.centre, 0)[2]
    return struct.pack("<4B18d", 3, 0, 15, 0, depth, 1, last, *found)


def _place(turn):
    """How far along a half something is, from 0 to 1."""
    slope = math.tan(min(turn, math.pi) / 2)
    return slope / (1 + slope)
