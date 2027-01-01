"""Which side of a wall is the inside, as that's the side that a door of an outer wall opens to unless it's turned.

In a wall with rooms on both sides, or with none, a door goes by the way that the wall was drawn.
"""

import math
from itertools import pairwise

CLOSE = 0.003  # metres between places that are the same one
MOST_WALLS = 1500


def inside_on_right(walls):
    """Each stretch of a wall with the inside on its right and the outside on its left.

    `walls` are pairs of ends, and a stretch is the index of its wall, and how far along it starts and ends. Walls that
    touch are a building of their own, even if they're in a room of another.
    """
    if len(walls) > MOST_WALLS:
        return []
    nodes, sides = _Nodes(), {}
    for index, (start, end) in enumerate(walls):
        cuts = sorted({0.0, math.dist(start, end), *_meetings(walls, index)})
        for a, b in pairwise(cuts):
            one, other = (nodes.at(_along(start, end, cut)) for cut in (a, b))
            if one != other:
                sides.setdefault((one, other), []).append((index, a, b))
                sides.setdefault((other, one), [])
    outside = _outside(sides, nodes.places)
    return [part for side, parts in sides.items() for part in parts if side in outside and side[::-1] not in outside]


class _Nodes:
    """Places where walls meet or end, by number."""

    def __init__(self):
        self.places, self.cells = [], {}

    def at(self, place):
        x, y = (math.floor(value / CLOSE) for value in place)
        for cell in ((x + a, y + b) for a in (0, -1, 1) for b in (0, -1, 1)):
            for number in self.cells.get(cell, ()):
                if math.dist(self.places[number], place) <= CLOSE:
                    return number
        self.cells.setdefault((x, y), []).append(len(self.places))
        self.places.append(place)
        return len(self.places) - 1


def _along(start, end, along):
    part = along / math.dist(start, end)
    return start[0] + (end[0] - start[0]) * part, start[1] + (end[1] - start[1]) * part


def _meetings(walls, index):
    """How far along a wall others meet it or cross it."""
    (x, y), end = walls[index]
    long = math.dist((x, y), end)
    way = (end[0] - x) / long, (end[1] - y) / long
    for number, other in enumerate(walls):
        if number == index:
            continue
        (a, up), (b, down) = (
            ((u - x) * way[0] + (v - y) * way[1], (v - y) * way[0] - (u - x) * way[1]) for u, v in other
        )
        if max(a, b) < -CLOSE or min(a, b) > long + CLOSE or min(up, down) > CLOSE or max(up, down) < -CLOSE:
            continue
        found = [place for place, off in ((a, up), (b, down)) if abs(off) <= CLOSE]
        if not found:
            found = [a + (b - a) * up / (up - down)]
        yield from (place for place in found if CLOSE < place < long - CLOSE)


def _outside(sides, places):
    """The sides that have the outside on their left, which go round a building the other way from those of a room."""
    after = {}
    for a, b in sides:
        (x, y), (u, v) = places[a], places[b]
        after.setdefault(a, []).append((math.atan2(v - y, u - x), b))
    following = {}
    for node, ways in after.items():
        ways.sort()
        for (_, one), (_, other) in pairwise([ways[-1], *ways]):
            following[other, node] = node, one
    found, seen = set(), set()
    for first in sides:
        ring, side, area = [], first, 0
        while side not in seen:
            seen.add(side)
            ring.append(side)
            (x, y), (u, v) = places[side[0]], places[side[1]]
            area += x * v - u * y
            side = following[side]
        if area <= CLOSE * CLOSE:
            found.update(ring)
    return found
