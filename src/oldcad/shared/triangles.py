"""Cuts faces and areas in space into triangles, and finds which side of a solid's faces is outside."""

import itertools
import math

from oldcad.formats.dxf.triangles import fan, pieces
from oldcad.shared.hiding import normal_of

MOST_CORNERS = 2000  # in a face, for the slower way of cutting that adds no corners
MOST_AROUND = 100  # faces that meet at a corner, for them to be smoothed
SAME = 1e-9  # of the size of a solid, for corners that are in the same place
WRONG = 1e-6  # how much bigger than a face its triangles can be together


def _less(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def _cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def unit(way):
    """The same way with a length of one, or None if it goes nowhere."""
    size = math.hypot(*way)
    return tuple(length / size for length in way) if size > 0 and math.isfinite(size) else None


def normal(points):
    """Which way a face looks, however big or far away it is, or None if it has no size."""
    size = max((abs(a - b) for point in points for a, b in zip(point, points[0], strict=True)), default=0)
    if not size > 0:
        return None
    return normal_of([tuple((a - b) / size for a, b in zip(point, points[0], strict=True)) for point in points])


class Plane:
    """A flat place in space, with x and y along it. They're the drawing's own if it's level."""

    def __init__(self, points, facing):
        self.origin = points[0]
        level = math.hypot(*facing[:2]) < 1e-9
        self.x = (1, 0, 0) if level else unit((-facing[1], facing[0], 0))
        self.y = (0, 1, 0) if level else _cross(facing, self.x)
        if level:
            self.origin = 0, 0, points[0][2]
        self.facing = (0, 0, 1) if level else facing

    def down(self, point):
        away = _less(point, self.origin)
        return dot(away, self.x), dot(away, self.y)

    def up(self, point):
        return tuple(o + point[0] * x + point[1] * y for o, x, y in zip(self.origin, self.x, self.y, strict=True))

    def off(self, points):
        """How far the furthest of some points is from it."""
        return max(abs(dot(_less(point, self.origin), self.facing)) for point in points)


def area(boundaries):
    """Triangles for a flat area with holes, or None if it needs too many. They go round anticlockwise."""
    boundaries = [points for points in boundaries if len(points) > 2]
    if len(boundaries) == 1 and _is_convex(boundaries[0]):
        found = [boundaries[0]]
    else:
        found = pieces(boundaries)
    if found is None:
        return None
    triangles = [(part[0], b, c) for part in found for b, c in itertools.pairwise(part[1:])]
    sizes = [_size(*triangle) for triangle in triangles]
    return [(a, b, c) if size > 0 else (a, c, b) for (a, b, c), size in zip(triangles, sizes, strict=True) if size]


def _size(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _is_convex(points):
    """Whether it always bends the same way, and only goes round once."""
    ways = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, [*points[1:], points[0]], strict=True) if a != b]
    turns = [
        math.atan2(a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1])
        for a, b in zip(ways, [*ways[1:], *ways[:1]], strict=True)
    ]
    return abs(abs(sum(turns)) - math.tau) < 1e-6 and (min(turns) >= 0 or max(turns) <= 0)


def face(points, facing):
    """The corners of a face as triangles that go round the same way as it does. They're new if it crosses itself."""
    if len(points) == 3:
        return [tuple(points)]
    found = []
    if len(points) == 4:
        # The cut has to start at a corner that goes in, if there is one.
        for a, b, c, d in ((0, 1, 2, 3), (1, 2, 3, 0)):
            found = [(points[a], points[b], points[c]), (points[a], points[c], points[d])]
            if all(dot(_around(triangle), facing) >= 0 for triangle in found):
                return found
    elif len(points) <= MOST_CORNERS:
        found = [tuple(points[number] for number in corners) for corners, _ in fan(points, facing)]
        whole = abs(dot(_around(points), facing))
        if abs(sum(abs(dot(_around(triangle), facing)) for triangle in found) - whole) <= whole * WRONG:
            return found
    plane = Plane(points, facing)
    flat = area([[plane.down(point) for point in points]])
    if flat is None:
        return found
    turned = dot(plane.facing, facing) < 0
    return [tuple(plane.up(point) for point in (triangle[::-1] if turned else triangle)) for triangle in flat]


def _around(points):
    """The normal of a face, as long as twice its size."""
    first = points[0]
    sides = [_less(point, first) for point in points[1:]]
    return tuple(map(sum, zip(*(_cross(a, b) for a, b in itertools.pairwise(sides)), strict=True)))


def solid(points, faces, smooth=0):
    """Triangles for the faces of a solid, and the normals at their corners.

    Faces that share a side are made to look the same way, which is outwards if they close it. Those that
    turn by less than `smooth` look like one curve.
    """
    size = max((abs(a - b) for point in points for a, b in zip(point, points[0], strict=True)), default=0) or 1
    places = {}
    same = [
        places.setdefault(tuple(round(value / (size * SAME)) for value in point), at) for at, point in enumerate(points)
    ]
    flat = []
    for corners in faces:
        corners = [same[corner] for corner in corners]
        corners = [a for a, b in zip(corners, [corners[-1], *corners], strict=False) if a != b] if corners else []
        if len(corners) > 2 and normal([points[corner] for corner in corners]):
            flat.append(corners)
    flat = _outwards(points, flat)
    normals = [normal([points[corner] for corner in corners]) for corners in flat]
    around = {}
    if smooth:
        for number, corners in enumerate(flat):
            for corner in corners:
                around.setdefault(corner, []).append(number)
    found, least = [], math.cos(smooth)
    for corners, facing in zip(flat, normals, strict=True):
        looks = {}
        for corner in corners if smooth else ():
            near = around[corner]
            if len(near) <= MOST_AROUND:
                near = [normals[number] for number in near if dot(normals[number], facing) > least]
                looks[points[corner]] = unit(tuple(map(sum, zip(*near, strict=True)))) if near else None
        for triangle in face([points[corner] for corner in corners], facing):
            found.append((triangle, tuple(looks.get(point) or facing for point in triangle)))
    return found


def _sides(corners):
    return zip(corners, [*corners[1:], corners[0]], strict=True)


def _outwards(points, faces):
    """The faces, with the ones turned over that look another way than those beside them."""
    beside = {}
    for number, corners in enumerate(faces):
        for a, b in _sides(corners):
            beside.setdefault((min(a, b), max(a, b)), []).append((number, a < b))
    turned = [None] * len(faces)
    for first in range(len(faces)):
        if turned[first] is not None:
            continue
        turned[first], group, left = False, [first], [first]
        while left:
            number = left.pop()
            for a, b in _sides(faces[number]):
                pair = beside[min(a, b), max(a, b)]
                if len(pair) != 2:
                    continue
                other, way = pair[0] if pair[1][0] == number else pair[1]
                if turned[other] is None:
                    # Two faces that look the same way go along their side in opposite ways.
                    turned[other] = turned[number] ^ (way == (a < b))
                    group.append(other)
                    left.append(other)
        ways, inside, middle = {}, 0, points[faces[first][0]]
        for number in group:
            corners = faces[number][::-1] if turned[number] else faces[number]
            for a, b in _sides(corners):
                side = min(a, b), max(a, b)
                ways[side] = ways.get(side, 0) + (1 if a < b else -1)
            corners = [_less(points[corner], middle) for corner in corners]
            inside += sum(dot(corners[0], _cross(b, c)) for b, c in itertools.pairwise(corners[1:]))
        closed = not any(ways.values())
        if inside < 0 if closed else 2 * sum(turned[number] for number in group) > len(group):
            for number in group:
                turned[number] = not turned[number]
    return [corners[::-1] if over else corners for corners, over in zip(faces, turned, strict=True)]
