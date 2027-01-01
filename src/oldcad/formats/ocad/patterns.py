"""Hatching and small symbols in an area.

Both are set out from the point 0,0 of the map, so they go on from one area to the next. Everything is in hundredths
of a millimetre.
"""

import math

from oldcad.formats.ocad.lines import Copy
from oldcad.shared import geometry, hatching, triangles

MOST = 20000  # small symbols in an area
MOST_WORK = 20_000_000  # of those times the corners of the area


def hatch(edges, spacing, angle):
    """The lines across an area, or None if there are too many."""
    return hatching.strokes(edges, [hatching.Family(angle, (0, 0), (0, spacing))])


def copies(area, parts, edges, turn):
    """Where the small symbols are that show in an area, and whether all of each is inside. None if it's too many."""
    wide, high = area["wide"], area["high"]
    shift = wide / 2 if area["pattern"] == 2 else 0
    angle = math.radians(area["turn"] / 10) + turn
    cos, sin = math.cos(angle), math.sin(angle)
    reach = max(math.hypot(x, y) + max(part.width, part.diameter) / 2 for part in parts for x, y, _ in part.points)
    turned = [(x * cos + y * sin, y * cos - x * sin) for ring in edges for x, y in ring]
    left, right = min(x for x, _ in turned) - reach, max(x for x, _ in turned) + reach
    bottom, top = min(y for _, y in turned) - reach, max(y for _, y in turned) + reach
    count = (right - left) * (top - bottom) / wide / high
    if count > 2 * MOST or count * len(turned) > MOST_WORK:
        return None
    sides = [side for ring in edges for side in zip(ring, [*ring[1:], ring[0]], strict=True)]
    found = []
    for row in range(math.ceil(bottom / high), math.floor(top / high) + 1):
        off = shift * (row % 2)
        for column in range(math.ceil((left - off) / wide), math.floor((right - off) / wide) + 1):
            x, y = column * wide + off, row * high
            place = x * cos - y * sin, x * sin + y * cos
            near = any(_distance(place, *side) < reach for side in sides)
            if near or geometry.within(place, sides):
                # The symbols themselves stay upright.
                found.append((Copy(parts, place, 0), not near))
    return found


def _distance(point, a, b):
    (x, y), (ax, ay), (bx, by) = point, a, b
    dx, dy = bx - ax, by - ay
    length = dx * dx + dy * dy
    part = min(max(((x - ax) * dx + (y - ay) * dy) / length, 0), 1) if length else 0
    return math.hypot(ax + part * dx - x, ay + part * dy - y)


def inside(line, edges):
    """The parts of a line that are in an area."""
    sides = [side for ring in edges for side in zip(ring, [*ring[1:], ring[0]], strict=True)]
    found = []
    for (ax, ay), (bx, by) in zip(line, line[1:], strict=False):
        cuts = [0, 1]
        for (px, py), (qx, qy) in sides:
            turn = (bx - ax) * (qy - py) - (by - ay) * (qx - px)
            if turn:
                part = ((px - ax) * (qy - py) - (py - ay) * (qx - px)) / turn
                across = ((px - ax) * (by - ay) - (py - ay) * (bx - ax)) / turn
                if 0 < part < 1 and 0 <= across <= 1:
                    cuts.append(part)
        cuts.sort()
        for one, two in zip(cuts, cuts[1:], strict=False):
            middle = (one + two) / 2
            if two > one and geometry.within((ax + (bx - ax) * middle, ay + (by - ay) * middle), sides):
                start, end = ((ax + (bx - ax) * part, ay + (by - ay) * part) for part in (one, two))
                if found and math.dist(found[-1][-1], start) < 1e-6:
                    found[-1].append(end)
                else:
                    found.append([start, end])
    return found


def common(edges, outline):
    """What an area and a small shape share, as edges that leave out what's in an even number of them."""
    if outline[0] == outline[-1]:
        outline = outline[:-1]
    found = []
    for piece in triangles.area([outline]) or ():
        for ring in edges:
            for a, b in zip(piece, [*piece[1:], piece[0]], strict=True):
                ring = _cut(ring, a, b)
            if len(ring) > 2:
                found.append(ring)
    return found


def _turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])


def _cut(ring, a, b):
    """The part of an edge that's to the left of a line."""
    sides = [_turn(a, b, point) for point in ring]
    found = []
    for number, (point, side) in enumerate(zip(ring, sides, strict=True)):
        before, was = ring[number - 1], sides[number - 1]
        if (side >= 0) != (was >= 0):
            part = was / (was - side)
            found.append((before[0] + (point[0] - before[0]) * part, before[1] + (point[1] - before[1]) * part))
        if side >= 0:
            found.append(point)
    return found
