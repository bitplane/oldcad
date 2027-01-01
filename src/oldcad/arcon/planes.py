"""Shapes that are made by cutting others with flat slopes, which is what roofs, dormers and the walls under them are.

A slope is (a, b, c), and its height at a place is a * x + b * y + c.
"""

import math
from itertools import pairwise

CLOSE = 1e-6


def height(slope, point):
    return slope[0] * point[0] + slope[1] * point[1] + slope[2]


def less(one, other):
    return tuple(a - b for a, b in zip(one, other, strict=True))


def rising(start, way, start_height, steepness):
    """The slope that goes up from a line, where it's at a height. The way is a unit vector at right angles to the line."""
    a, b = way[0] * steepness, way[1] * steepness
    return a, b, start_height - a * start[0] - b * start[1]


def cut(points, slope):
    """The part of an area where a slope is above 0."""
    kept = []
    heights = [height(slope, point) for point in points]
    for index, (point, here) in enumerate(zip(points, heights, strict=True)):
        before, last = points[index - 1], heights[index - 1]
        if (here > CLOSE and last < -CLOSE) or (here < -CLOSE and last > CLOSE):
            part = last / (last - here)
            kept.append(tuple(a + (b - a) * part for a, b in zip(before, point, strict=True)))
        if here >= -CLOSE:
            kept.append(point)
    return kept if len(kept) > 2 and abs(area(kept)) > CLOSE else []


def area(points):
    """What's inside some corners, which is less than 0 if they go clockwise."""
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in pairwise([*points, points[0]])) / 2


def lowest(outline, slopes):
    """The part of an area where each slope is the lowest of them, with its slope."""
    for index, slope in enumerate(slopes):
        part = outline
        for place, other in enumerate(slopes):
            if place != index and part and (other != slope or place < index):
                part = cut(part, less(other, slope))
        if part:
            yield part, slope


def is_inside(point, outline):
    x, y = point
    inside = False
    for a, b in pairwise([*outline, outline[0]]):
        if (a[1] > y) != (b[1] > y) and x < a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]):
            inside = not inside
    return inside


def unit(start, end):
    size = math.dist(start, end)
    return (end[0] - start[0]) / size, (end[1] - start[1]) / size


class Solid:
    """Faces with shared corners, for a mesh."""

    def __init__(self):
        self.points, self.faces, self.numbers = [], [], {}

    def face(self, corners):
        face = []
        for corner in corners:
            key = tuple(round(value, 4) for value in corner)
            if key not in self.numbers:
                self.numbers[key] = len(self.points)
                self.points.append(tuple(corner))
            if not face or face[-1] != self.numbers[key]:
                face.append(self.numbers[key])
        if len(face) > 1 and face[0] == face[-1]:
            face.pop()
        if len(face) > 2:
            self.faces.append(face)

    def block(self, outline, low, high, inner=()):
        """What's between two slopes over an area. The sides that are inner ones aren't made."""
        if area(outline) < 0:
            outline = outline[::-1]
        below = [(*point, height(low, point)) for point in outline]
        above = [(*point, height(high, point)) for point in outline]
        self.face(above)
        self.face(below[::-1])
        for index in range(len(outline)):
            after = (index + 1) % len(outline)
            if side(outline[index], outline[after]) not in inner:
                self.face([below[index], below[after], above[after], above[index]])


def side(a, b):
    """A name for a line that's the same in both directions."""
    return frozenset(tuple(round(value, 3) for value in point) for point in (a, b))


def level(value):
    return 0, 0, value
