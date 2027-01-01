"""The outlines of walls, with their corners joined as the program joins them, and their bodies with holes in them.

Everything is in centimetres. The file has the two faces of each wall, cut where another wall meets them.
"""

import math
from collections import Counter
from itertools import pairwise

from oldcad.arcon.planes import Solid, area, cut, height, is_inside, less, level, side, unit

MOST_SIDES = 100000  # of all the walls on a storey, to look for rooms
NEAR = 1  # centimetre between two corners that are the same one


def joints(every):
    """How many walls end at each place."""
    return Counter(place(point) for wall in every if not wall.virtual for point in (wall.start, wall.end))


def place(point):
    return tuple(round(value / NEAR) for value in point)


def outline_of(wall, joints):
    """The corners of a wall, and the lines of it that show, where no other wall meets it."""
    start, end, sides = wall.start, wall.end, wall.sides
    across, up = unit(start, end)

    def off(point):
        return across * (point[1] - start[1]) - up * (point[0] - start[0])

    if len(sides) < 2 or any(abs(off(point)) > 20 * wall.thickness + 1 for pair in sides for point in pair):
        half = wall.thickness / 2
        x, y = -up * half, across * half
        corners = [
            (start[0] - x, start[1] - y),
            (end[0] - x, end[1] - y),
            (end[0] + x, end[1] + y),
            (start[0] + x, start[1] + y),
        ]
        return corners, [[a, b] for a, b in pairwise([*corners, corners[0]])]
    corners = []
    for (first, last), (after, _) in pairwise([*sides, sides[0]]):
        corners += [first, last]
        if math.dist(last, after) > NEAR and off(last) * off(after) < 0:
            # Where more than two walls meet, each of them goes as far as the middle.
            middle = min(start, end, key=lambda point: math.dist(point, last) + math.dist(point, after))
            if joints[place(middle)] > 2:
                corners.append(middle)
    return corners, [list(pair) for pair in sides if math.dist(*pair) > NEAR / 100]


def along(wall, left, right):
    """Two slopes that are above 0 between two places along a wall."""
    x, y = unit(wall.start, wall.end)
    begin = x * wall.start[0] + y * wall.start[1]
    return (x, y, -begin - left), (-x, -y, begin + right)


def pieces(wall, corners, openings):
    """A wall cut up beside its openings: an area for each piece, and the openings that it's above and below."""
    length = math.dist(wall.start, wall.end)
    places = {value for hole in openings for value in (hole.along, hole.along + hole.width) if 0 < value < length}
    reach = length + 100 * wall.thickness + 100
    for left, right in pairwise([-reach, *sorted(places), reach]):
        if right - left < 1e-3:
            continue
        part = corners
        for limit in along(wall, left, right):
            part = cut(part, limit) if part else part
        if part:
            middle = (max(left, 0) + min(right, length)) / 2
            yield part, [hole for hole in openings if hole.along < middle < hole.along + hole.width]


def body(wall, parts, low, high, roofs):
    """The solid of a wall, with a hole for each opening, which goes no higher than the roofs over it.

    The sills and heads of the openings are slopes, since some of them lean.
    """
    blocks = []
    for outline, holes in parts:
        bottom = level(low)
        gaps = sorted((hole.slopes for hole in holes), key=lambda pair: pair[0][2])
        for under, over in [*gaps, (level(high), None)]:
            under = under if under[2] < high or any(under[:2]) else level(high)
            blocks.append((outline, bottom, under))
            bottom = over
    blocks = [block for block in blocks if _is_open(*block)]
    for roof in roofs:
        cut_blocks = []
        for outline, bottom, top in blocks:
            middle = tuple(sum(values) / len(outline) for values in zip(*outline, strict=True))
            found = False
            for face, slope in roof:
                part = _shared(outline, face)
                if not part:
                    continue
                found = True
                under = (
                    cut(cut(part, less(top, slope)) or [], less(slope, bottom)) if cut(part, less(top, slope)) else []
                )
                if under:
                    cut_blocks.append((under, bottom, slope))
                whole = cut(part, less(slope, top))
                if whole:
                    cut_blocks.append((whole, bottom, top))
            if not found or not any(is_inside(middle, face) for face, _ in roof) and not found:
                cut_blocks.append((outline, bottom, top))
        blocks = cut_blocks
    solid = Solid()
    seen, inner = {}, set()
    for outline, bottom, top in blocks:
        for a, b in pairwise([*outline, outline[0]]):
            shape = tuple(round(height(slope, point), 2) for slope in (bottom, top) for point in sorted((a, b)))
            name = side(a, b)
            if seen.get(name) == shape:
                inner.add(name)
            seen[name] = shape
    for outline, bottom, top in blocks:
        solid.block(outline, bottom, top, inner)
    return solid


def _is_open(outline, bottom, top):
    return all(height(top, point) - height(bottom, point) > -1e-6 for point in outline) and any(
        height(top, point) - height(bottom, point) > 1e-3 for point in outline
    )


def _shared(outline, face):
    """The part of an area that's in another one, which has no corners that go in."""
    turn = 1 if area(face) > 0 else -1
    for a, b in pairwise([*face, face[0]]):
        if math.dist(a, b) < 1e-6:
            continue
        x, y = unit(a, b)
        x, y = -y * turn, x * turn
        outline = cut(outline, (x, y, -x * a[0] - y * a[1]))
        if not outline:
            break
    return outline


def loops(walls):
    """The closed lines that the faces of walls make, each with its corners. Those round a room go clockwise."""
    lines = [pair for wall in walls for pair in wall.sides if math.dist(*pair) > NEAR / 100]
    if len(lines) > MOST_SIDES:
        return []
    cells = {}
    for index, (start, _) in enumerate(lines):
        cells.setdefault((round(start[0] / NEAR), round(start[1] / NEAR)), []).append(index)
    used, found = set(), []

    def after(point):
        x, y = (round(value / NEAR) for value in point)
        near = [i for a in (-1, 0, 1) for b in (-1, 0, 1) for i in cells.get((x + a, y + b), ()) if i not in used]
        near = [i for i in near if math.dist(lines[i][0], point) < NEAR]
        return min(near, key=lambda i: math.dist(lines[i][0], point), default=None)

    for index, (start, _) in enumerate(lines):
        if index in used:
            continue
        corners, place = [], index
        while place is not None:
            used.add(place)
            corners.append(lines[place][0])
            last = lines[place][1]
            if math.dist(last, start) < NEAR:
                break
            place = after(last)
        if place is not None and len(corners) > 2:
            found.append(_straightened(corners))
    return found


def _straightened(corners):
    """Without the corners that are only where another wall meets a straight one."""
    kept = [
        here
        for before, here, after in zip([corners[-1], *corners], corners, [*corners[1:], corners[0]], strict=False)
        if abs(area([before, here, after])) > 1e-3 * math.dist(before, after)
    ]
    return kept if len(kept) > 2 else corners
