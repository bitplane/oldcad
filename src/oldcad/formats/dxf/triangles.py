"""Cuts areas and faces into pieces with three or four corners, for files that have nothing bigger."""

import itertools
import math

MOST_PIECES = 50000  # in one area


def pieces(boundaries):
    """An area with holes as pieces with level tops and bottoms, or None if it needs too many.

    What's inside an even number of the boundaries is a hole, and they can cross each other.
    """
    edges = []
    for points in boundaries:
        for a, b in zip(points, [*points[1:], points[0]], strict=True):
            if a[1] != b[1]:
                edges.append((a[:2], b[:2]) if a[1] < b[1] else (b[:2], a[:2]))
    if not edges:
        return []
    edges.sort(key=lambda edge: edge[0][1])
    heights = sorted({point[1] for edge in edges for point in edge})
    least = (heights[-1] - heights[0]) * 1e-9
    found, growing, active, waiting = [], {}, [], 0
    levels = [heights[0], *(b for a, b in itertools.pairwise(heights) if b - a > least)]
    bands = [pair for pair in reversed(list(itertools.pairwise(levels)))]
    while bands:
        low, high = bands.pop()
        middle = (low + high) / 2
        while waiting < len(edges) and edges[waiting][0][1] < middle:
            active.append(waiting)
            waiting += 1
        active = [number for number in active if edges[number][1][1] > low + least / 2]
        here = sorted(
            (number for number in active if edges[number][1][1] > middle), key=lambda n: _at(edges[n], middle)
        )
        if crossing := _crossing([edges[number] for number in here], low, high, least):
            bands += [(crossing, high), (low, crossing)]
            if len(bands) > MOST_PIECES:
                return None
            continue
        sides = set(zip(here[::2], here[1::2], strict=False))
        for pair in [pair for pair in growing if pair not in sides]:
            found.append(_piece(edges, pair, growing.pop(pair), low))
        for pair in sides:
            growing.setdefault(pair, low)
        if len(found) > MOST_PIECES:
            return None
    found += [_piece(edges, pair, start, levels[-1]) for pair, start in growing.items()]
    return [piece for piece in found if len(piece) > 2]


def _at(edge, height):
    (ax, ay), (bx, by) = edge
    return ax + (bx - ax) * min(1, max(0, (height - ay) / (by - ay)))


def _crossing(edges, low, high, least):
    """The height of the lowest place where two neighbours cross, well inside a band."""
    found = None
    for a, b in itertools.pairwise(edges):
        for edge, other in ((low, high), (high, low)):
            apart, across = _at(b, edge) - _at(a, edge), _at(b, other) - _at(a, other)
            if apart < 0 < across:
                height = edge + (other - edge) * apart / (apart - across)
                if low + 2 * least < height < high - 2 * least and (found is None or height < found):
                    found = height
    return found


def _piece(edges, pair, low, high):
    left, right = (edges[number] for number in pair)
    corners = [(_at(left, low), low), (_at(right, low), low), (_at(right, high), high), (_at(left, high), high)]
    size = max(high - low, corners[1][0] - corners[0][0], corners[2][0] - corners[3][0]) * 1e-9
    return [a for a, b in zip(corners, [corners[-1], *corners], strict=False) if math.dist(a, b) > size]


def fan(points, normal):
    """The corners of a face in space as triangles and squares, with whether each side is one of its own.

    Corners are numbers. Faces with up to four corners are left as they are.
    """
    count = len(points)
    if count <= 4:
        return [(list(range(count)), [True] * count)]
    drop = max(range(3), key=lambda axis: abs(normal[axis]))
    flat = [tuple(value for axis, value in enumerate(point) if axis != drop) for point in points]
    turn = sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(flat, [*flat[1:], flat[0]], strict=True))
    if turn < 0:
        flat = [(-x, y) for x, y in flat]
    left, found = list(range(count)), []
    place, tries = 0, 0
    while len(left) > 3:
        before, here, after = (left[(place + step) % len(left)] for step in (-1, 0, 1))
        if tries >= len(left) or _is_ear(flat, left, before, here, after):
            corners = [before, here, after]
            found.append(
                (corners, [_beside(a, b, count) for a, b in zip(corners, corners[1:] + corners[:1], strict=True)])
            )
            left.pop(place % len(left))
            tries = 0
        else:
            place, tries = place + 1, tries + 1
        place %= len(left)
    found.append((left, [_beside(a, b, count) for a, b in zip(left, left[1:] + left[:1], strict=True)]))
    return found


def _beside(a, b, count):
    return (b - a) % count == 1


def _side(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _is_ear(flat, left, before, here, after):
    a, b, c = flat[before], flat[here], flat[after]
    if _side(a, b, c) <= 0:
        return False
    for number in left:
        point = flat[number]
        if point in (a, b, c):
            continue
        if _side(a, b, point) >= 0 and _side(b, c, point) >= 0 and _side(c, a, point) >= 0:
            return False
    return True
