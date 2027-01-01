"""The surface of a patch, which isn't in the file. It's worked out from four edges, as the program does."""

import itertools
import math

from oldcad.formats.protocad import document as raw
from oldcad.shared import geometry

STEPS = 6  # parts that each edge is divided into
FINE = 1000  # how many times smaller than a curve the errors of its length are


def along(record):
    """Enough points along an edge, as they are in the file."""
    if raw.fault(record):
        return []
    points = record.points
    size = max((math.dist(points[0], point) for point in points), default=0) / FINE or 1
    if record.type == raw.BEZIER and len(points) == 3:
        return geometry.flatten_bezier(points, size)
    if record.type == raw.SPLINE and len(points) > 1:
        return geometry.flatten_b_spline([points[0], *points, points[-1]], 2, (), (), size)
    return points


def surface(edges):
    """Rows of points between four edges that each start where the one before ended, or None for other edges."""
    if len(edges) != 4 or not all(edges):
        return None
    if any(edge[-1] != after[0] for edge, after in zip(edges, [*edges[1:], edges[0]], strict=True)):
        return None
    bottom, right, top, left = (_divided(edge) for edge in edges)
    top, left = top[::-1], left[::-1]

    def at(i, j):
        u, v = i / STEPS, j / STEPS
        return tuple(
            (1 - v) * b + v * t + (1 - u) * w + u * e
            - (1 - u) * (1 - v) * p - u * (1 - v) * q - u * v * m - (1 - u) * v * n
            for b, t, w, e, p, q, m, n in zip(
                bottom[i], top[i], left[j], right[j], bottom[0], bottom[-1], top[-1], top[0], strict=True
            )
        )  # fmt: skip

    return [[at(i, j) for i in range(STEPS + 1)] for j in range(STEPS + 1)]


def _divided(points):
    """Places at even distances along an edge, from its start to its end."""
    starts = [0, *itertools.accumulate(math.dist(a, b) for a, b in itertools.pairwise(points))]
    found, place = [], 0
    for step in range(STEPS + 1):
        wanted = starts[-1] * step / STEPS
        while place < len(points) - 2 and starts[place + 1] < wanted:
            place += 1
        size = starts[place + 1] - starts[place]
        share = min(1, max(0, (wanted - starts[place]) / size)) if size else 0
        found.append(tuple(a + (b - a) * share for a, b in zip(points[place], points[place + 1], strict=True)))
    return found
