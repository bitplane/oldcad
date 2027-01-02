"""Flat shapes, lines and solids as triangles, for programs that have nothing else."""

import itertools
import math
from collections import Counter

from oldcad.shared import geometry, triangles
from oldcad.shared.hiding import normal_of

SHARP = -0.3  # the cosine of the turn at a corner that's too sharp to go round in one piece


def three_each(points):
    """The triangles in a face with any number of corners."""
    found = []
    for corners, _ in triangles.fan(points, normal_of(points) or (0, 0, 1)):
        corners = [points[place] for place in corners]
        found += [[corners[0], a, b] for a, b in itertools.pairwise(corners[1:])]
    return found


def upwards(three):
    """A flat triangle that can be seen from above."""
    a, b, c = three
    return three if (b[0] - a[0]) * (c[1] - a[1]) >= (b[1] - a[1]) * (c[0] - a[0]) else three[::-1]


def is_closed(faces):
    """Whether every side of a face is another one's too, the other way round."""
    sides = Counter((a, b) for face in faces for a, b in zip(face, [*face[1:], face[0]], strict=True))
    return all(sides[b, a] == count for (a, b), count in sides.items())


def volume(faces):
    """What's inside some triangles, which is less than nothing if they look inwards."""
    if not faces:
        return 0
    middle = [sum(values) / len(faces) for values in zip(*(three[0] for three in faces), strict=True)]
    total = 0
    for three in faces:
        a, b, c = ([p - q for p, q in zip(point, middle, strict=True)] for point in three)
        total += a[0] * (b[1] * c[2] - b[2] * c[1])
        total += a[1] * (b[2] * c[0] - b[0] * c[2])
        total += a[2] * (b[0] * c[1] - b[1] * c[0])
    return total


def is_convex(points):
    around = zip(points, [*points[1:], points[0]], [*points[2:], *points[:2]], strict=True)
    turns = [(b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) for a, b, c in around]
    if min(turns) < 0 < max(turns):
        return False
    # A star turns the same way at every corner too, but it goes round more than once.
    ways = [a[0] < b[0] for a, b in zip(points, [*points[1:], points[0]], strict=True) if a[0] != b[0]]
    return sum(a != b for a, b in zip(ways, [*ways[1:], *ways[:1]], strict=True)) <= 2


def sharp_parts(points):
    """A line in parts that end where it turns back, as a strip would have a long spike there."""
    parts = [points[:1]]
    for place, point in enumerate(points[1:], 1):
        parts[-1].append(point)
        if place + 1 < len(points) and _is_sharp(*points[place - 1 : place + 2]):
            parts.append([point])
    return parts


def _is_sharp(a, b, c):
    """Whether a line turns back at a corner, which would be a long spike."""
    before, after = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
    along = before[0] * after[0] + before[1] * after[1]
    return along < SHARP * math.hypot(*before) * math.hypot(*after)


def strip(points, width):
    """A flat line with a width, as triangles that can be seen from above."""
    height = points[0][2]
    flat = [point[:2] for point in points]
    closed = len(flat) > 3 and flat[0] == flat[-1]
    around = [flat[-2], *flat, flat[1]] if closed else flat
    left, right = (geometry.offset(around, way * width / 2) for way in (1, -1))
    if closed:
        left, right = left[1:-1], right[1:-1]
    sides = [[(*point, height) for point in side] for side in (left, right)]
    found = []
    for (a, b), (d, c) in zip(itertools.pairwise(sides[0]), itertools.pairwise(sides[1]), strict=True):
        found += [upwards([a, d, c]), upwards([a, c, b])]
    return found


def rod(a, b, width):
    """A line in space as three long sides, which look outwards."""
    length = math.dist(a, b)
    way = [(q - p) / length for p, q in zip(a, b, strict=True)]
    # The side that it's closest to being level with gives the best start for what's square to it.
    least = min(range(3), key=lambda axis: abs(way[axis]))
    across = [(axis == least) - way[least] * value for axis, value in enumerate(way)]
    size = math.hypot(*across)
    across = [value / size for value in across]
    up = (
        way[1] * across[2] - way[2] * across[1],
        way[2] * across[0] - way[0] * across[2],
        way[0] * across[1] - way[1] * across[0],
    )
    rings = []
    for end in (a, b):
        turns = [(math.cos(turn), math.sin(turn)) for turn in (0, math.tau / 3, 2 * math.tau / 3)]
        rings.append(
            [
                tuple(p + width / 2 * (cos * q + sin * r) for p, q, r in zip(end, across, up, strict=True))
                for cos, sin in turns
            ]
        )
    found = []
    for side in range(3):
        after = (side + 1) % 3
        corners = rings[0][side], rings[0][after], rings[1][after], rings[1][side]
        found += [[corners[0], corners[1], corners[2]], [corners[0], corners[2], corners[3]]]
    return found


def flat(edges):
    """The triangles of an area from its boundaries, or None if it's too complicated."""
    heights = {point[2] for edge in edges for point in edge}
    if len(heights) > 1:
        return three_each(geometry.join_holes(edges))
    if len(edges) == 1 and is_convex(edges[0]):
        return [upwards(three) for three in three_each(edges[0])]
    pieces = triangles.pieces([[point[:2] for point in edge] for edge in edges])
    if pieces is None:
        return None
    (height,) = heights
    pieces = [[(*point, height) for point in piece] for piece in pieces]
    return [upwards(three) for piece in pieces for three in three_each(piece)]


class Layers:
    """Flat things in the order that they're drawn, each one a step nearer than what it covers."""

    def __init__(self, cell, step):
        self.cell, self.step = cell, step  # the size of each square that's looked at, to know what covers what
        self.tops = {}  # how near the nearest thing in each square is, and its colour

    def _squares(self, faces):
        squares = set()
        for three in faces:
            (left, right), (low, high) = (
                (math.floor(min(side) / self.cell), math.floor(max(side) / self.cell))
                for side in list(zip(*three, strict=True))[:2]
            )
            squares.update(itertools.product(range(left, right + 1), range(low, high + 1)))
        return squares

    def covers(self, faces):
        """Whether there's anything yet where some flat triangles go."""
        return any(square in self.tops for square in self._squares(faces))

    def over(self, faces, colour):
        """Some flat triangles, moved nearer than whatever they cover that has another colour."""
        squares = self._squares(faces)
        below = [self.tops[square] for square in squares if square in self.tops]
        up = max((height + self.step * (other != colour) for height, other in below), default=0)
        for square in squares:
            self.tops[square] = up, colour
        return [[(x, y, z + up) for x, y, z in three] for three in faces]
