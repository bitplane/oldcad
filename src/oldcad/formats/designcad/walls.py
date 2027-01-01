"""The two sides of a double line, and which parts of them go where others meet it."""

import itertools
import math
from dataclasses import dataclass, field

from oldcad.model.shapes import Arc, Pen
from oldcad.shared import geometry
from oldcad.shared.curves import flatten
from oldcad.shared.geometry import _distance

LINE, ARC = 92, 95
LEFT, RIGHT = 1, 2  # of its points. Otherwise they're in the middle
STARTS, ENDS, TRIMMED = 2, 4, 16  # bits that say it's closed at each end, and cut where it meets others
FINENESS = 2000  # how many times smaller than an arc the errors of its lines are
NEAR = 1e-6  # of the width, for something that's on an edge and not inside


@dataclass
class Outline:
    lines: list = field(default_factory=list)
    areas: list = field(default_factory=list)  # edges, and the ones in an area are holes in it


def outline(record, points, width):
    if record.kind == ARC:
        centre, start, end = points[:3]
        radius = math.dist(centre[:2], start[:2])
        first = math.atan2(start[1] - centre[1], start[0] - centre[0])
        last = math.atan2(end[1] - centre[1], end[0] - centre[0])
        turn = (last - first) % math.tau
        whole = turn < 1e-7 or math.tau - turn < 1e-7
        # It goes anticlockwise, so its left is towards the middle.
        inner, outer = {LEFT: (-1, 0), RIGHT: (0, 1)}.get(record.side, (-0.5, 0.5))
        last = first + (math.tau if whole else turn)
        left, right = (
            flatten(Arc(centre, max(0, radius + part * width), first, last, Pen()), radius / FINENESS or 1)
            for part in (inner, outer)
        )
    else:
        height = points[0][2:]
        points = [p[:2] for p, before in zip(points, [None, *points], strict=False) if p != before]
        if len(points) < 2:
            raise IndexError
        whole = False
        a, b = {LEFT: (width, 0), RIGHT: (0, -width)}.get(record.side, (width / 2, -width / 2))
        left, right = ([(*p, *height) for p in _beside(points, distance)] for distance in (a, b))
    found = Outline([left, right])
    if record.ends & STARTS:
        found.lines.append([left[0], right[0]])
    if record.ends & ENDS and not whole:
        found.lines.append([left[-1], right[-1]])
    found.areas = [right, left] if whole else [[*left, *reversed(right)]]
    return found


def _beside(points, distance):
    if points[0] != points[-1] or len(points) < 4:
        return geometry.offset(points, distance)
    # One that comes back to its start has a corner there like the others.
    return geometry.offset([points[-2], *points, points[1]], distance)[1:-1]


def without(lines, areas):
    """The parts of lines that aren't inside any of the areas."""
    found = []
    boxes = [(area, *_box(area)) for area in areas]
    for line in lines:
        part = [line[0]]
        for a, b in itertools.pairwise(line):
            hidden = []
            for area, left, low, right, top in boxes:
                if max(a[0], b[0]) < left or min(a[0], b[0]) > right or max(a[1], b[1]) < low or min(a[1], b[1]) > top:
                    continue
                hidden += _inside(a, b, area)
            place = 0
            for start, end in sorted(hidden):
                if start > place:
                    part.append(_at(a, b, start))
                if end > place:
                    if len(part) > 1:
                        found.append(part)
                    part, place = [_at(a, b, end)], end
            if place < 1:
                part.append(b)
        if len(part) > 1:
            found.append(part)
    return found


def _box(points):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    return min(xs), min(ys), max(xs), max(ys)


def _at(a, b, part):
    return tuple(p + (q - p) * part for p, q in zip(a, b, strict=True))


def _inside(a, b, area):
    """The parts of a line in an area, from 0 to 1 along it, leaving out any that's only on the edge."""
    x, y = b[0] - a[0], b[1] - a[1]
    length = math.hypot(x, y)
    if not length:
        return []
    places = {0, 1}
    for p, q in zip(area, [*area[1:], area[0]], strict=True):
        one, other = ((x * (r[1] - a[1]) - y * (r[0] - a[0])) / length for r in (p, q))
        if (one > 0) != (other > 0):
            meet = _at(p, q, one / (one - other))
            places.add(min(1, max(0, ((meet[0] - a[0]) * x + (meet[1] - a[1]) * y) / length**2)))
    found = []
    for start, end in itertools.pairwise(sorted(places)):
        long = (end - start) * length > NEAR * max(1, length)
        if long and _deep_in(_at(a, b, (start + end) / 2), area, length * NEAR):
            found.append((start, end))
    return found


def _deep_in(point, area, near):
    inside = False
    x, y = point[:2]
    for p, q in zip(area, [*area[1:], area[0]], strict=True):
        if _distance((x, y), p[:2], q[:2]) <= near:
            return False
        if (p[1] > y) != (q[1] > y) and x < p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]):
            inside = not inside
    return inside
