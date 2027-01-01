"""Works out the curves, dashes and hatches that a FastCAD file only has the numbers for."""

import bisect
import itertools
import math
from dataclasses import replace

from oldcad.formats.fastcad import document as raw
from oldcad.model.shapes import Arc, Bezier, BSpline, Line
from oldcad.shared import curves, geometry

MOST_DASHES = 20000  # in one object
MOST_LINES = 50000  # in one hatch
MOST_NEAR = 500  # parts of an outline to look through for the next one
MOST_WORK = 5000000  # sides to look at, for all of the lines in one
FINE = 5000  # how many times smaller than a curve the errors of the lines that stand for it are


def curve(path, pen):
    """The line or curve of a path, in a list that's empty if it has none."""
    points, count = path.points, len(path.points)
    if count < 2:
        return []
    pieces = count if path.closed else count - 1
    start, end = max(0, path.start), min(pieces, path.end)
    # A closed one that came from another program can end at its last point, and its last side is still there.
    whole = start == 0 and (end == pieces or path.closed and end >= count - 1)
    if path.type == raw.STRAIGHT:
        if whole:
            return [Line(points, pen, path.closed)]
        return [Line(_part(points, start, end), pen)] if end > start else []
    if path.type == raw.BEZIER:
        return _bezier(path, pen)
    if path.type not in (raw.B_SPLINE, raw.THROUGH):
        return []
    if path.type == raw.B_SPLINE and whole:
        around = [points[-1], *points, *points[:2]] if path.closed else [past(*points[1::-1]), *points]
        return [BSpline(around if path.closed else [*around, past(*points[-2:])], pen)]
    if whole:
        end = pieces
    if end <= start:
        return []
    found = []
    for number in range(math.floor(start), math.ceil(end)):
        four = _around(points, path.closed, number)
        piece = (_b_spline if path.type == raw.B_SPLINE else _through)(*four)
        piece = _cut(piece, max(0, start - number), min(1, end - number))
        found += piece[1:] if found else piece
    return [Bezier(found, pen)]


def _bezier(path, pen):
    """One curve, as the program doesn't draw any more of them, which can be cut short."""
    points, last = path.points[:4], len(path.points) - 1
    if len(points) < 4:
        return [Line(path.points, pen, path.closed)]
    if 0 <= path.start < path.end < last == 3:
        points = _cut(points, path.start / 3, path.end / 3)
    return [Bezier(points, pen)]


def _mix(points, *shares):
    return tuple(sum(share * value for share, value in zip(shares, values, strict=True)) for values in zip(*points))


def past(before, last):
    """As far past the last point as the one before is from it."""
    return _mix((before, last), -1, 2)


def _around(points, closed, number):
    """The points that a piece of a curve depends on, with ones added past the ends."""
    count = len(points)
    if closed:
        return [points[place % count] for place in range(number - 1, number + 3)]
    points = [past(*points[1::-1]), *points, past(*points[-2:])]
    return points[number : number + 4]


def _b_spline(a, b, c, d):
    ends = _mix((a, b, c), 1 / 6, 4 / 6, 1 / 6), _mix((b, c, d), 1 / 6, 4 / 6, 1 / 6)
    return [ends[0], _mix((b, c), 2 / 3, 1 / 3), _mix((b, c), 1 / 3, 2 / 3), ends[1]]


def _through(a, b, c, d):
    return [b, _mix((a, b, c), -1 / 6, 1, 1 / 6), _mix((b, c, d), 1 / 6, 1, -1 / 6), c]


def _cut(points, start, end):
    """The part of one Bézier curve between two places on it, which go from 0 to 1."""
    if end < 1:
        points = _halves(points, end)[0]
    if start > 0:
        points = _halves(points, start / end)[1]
    return list(points)


def _halves(points, place):
    first, last = [], []
    while points:
        first.append(points[0])
        last.append(points[-1])
        points = [_mix(pair, 1 - place, place) for pair in itertools.pairwise(points)]
    return first, last[::-1]


def _part(points, start, end):
    """The part of a line between two places on it, which count its sides. It can go on past the last point."""

    def at(place):
        number = min(math.floor(place), math.ceil(end) - 1)
        share = place - number
        return _mix((points[number % len(points)], points[(number + 1) % len(points)]), 1 - share, share)

    between = range(math.floor(start) + 1, math.ceil(end))
    return [at(start), *(points[number % len(points)] for number in between), at(end)]


def size_of(shapes):
    """How far apart the furthest corners of some lines and curves are."""
    box = raw.corners([point[:2] for shape in shapes for point in curves.flatten(shape, math.inf)])
    return math.hypot(box[2] - box[0], box[3] - box[1]) if box else 0


def flat(shapes):
    """The points along each of some shapes, close enough to be drawn at any likely size."""
    tolerance = (size_of(shapes) or 1) / FINE
    return [curves.flatten(shape, tolerance) for shape in shapes]


def in_turn(style):
    """The dashes and gaps of a line style in its own units, from the first dash on.

    One that starts and ends with a dash has only one there, as each time it's repeated they join up.
    """
    parts, drawn = [], bool(style.flags & raw.DRAWN_FIRST)
    for part in style.parts:
        parts.append([drawn, max(0, part)])
        drawn = not drawn
    if len(parts) % 2 and len(parts) > 1:
        parts[0][1] += parts.pop()[1]
    if len(parts) < 2 or not any(part for _, part in parts):
        return ()
    if not parts[0][0]:
        parts.append(parts.pop(0))
    return tuple(part * style.length for _, part in parts)


def dashed(points, style):
    """The dashes along a line, or None if they'd be the same without looking at how long it is."""
    parts, drawn = style.parts, bool(style.flags & raw.DRAWN_FIRST)
    if not style.flags & raw.FITTED and drawn and len(parts) % 2 == 0:
        return None
    starts = [0, *itertools.accumulate(itertools.starmap(math.dist, itertools.pairwise(points)))]
    size, repeat = starts[-1], sum(parts) * style.length
    if not size > 0 or not repeat > 0 or size / repeat * len(parts) > MOST_DASHES:
        return None
    if style.flags & raw.FITTED:
        repeat = size / max(1, round(size / repeat))
    scale, found, place, begin = repeat / sum(parts), [], 0, 0
    while begin < size * (1 - 1e-9):
        solid, place = drawn, begin
        for part in parts:
            end = min(place + part * scale, size)
            if solid and end > place:
                if found and place - found[-1][1] <= 1e-9 * size:
                    found[-1][1] = end
                else:
                    found.append([place, end])
            solid, place = not solid, end
        begin += repeat
    return [_between(points, starts, *ends) for ends in found]


def _between(points, starts, first, last):
    """The part of a line between two distances along it."""

    def at(distance):
        place = min(max(bisect.bisect_right(starts, distance) - 1, 0), len(points) - 2)
        share = (distance - starts[place]) / ((starts[place + 1] - starts[place]) or 1)
        return _mix((points[place], points[place + 1]), 1 - share, share)

    inside = range(bisect.bisect_right(starts, first), bisect.bisect_left(starts, last))
    return [at(first), *(points[place] for place in inside), at(last)]


def corner_of(angle, box):
    """Where a hatch starts, which is a corner of the box around its area, and the angle that its lines get."""
    angle %= 360
    angle = 360 - angle if angle > 180 else angle
    left, bottom, right, top = box
    if angle <= 90:
        return angle, (left, bottom)
    return angle, (left, top) if angle < 135 else (right, bottom)


def hatch(boundaries, angle, spacing, shift):
    """The lines of a hatch, given the corners of what it's in, or None if there are too many."""
    box = raw.corners([point for points in boundaries for point in points])
    if not box:
        return []
    angle, corner = corner_of(angle, box)
    cos, sin = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    x, y = corner[0] + shift[0], corner[1] + shift[1]
    turned = [[((a - x) * cos + (b - y) * sin, (b - y) * cos - (a - x) * sin) for a, b in p] for p in boundaries]
    heights = [height for points in turned for _, height in points]
    first, last = min(heights) / spacing, max(heights) / spacing
    if last - first > min(MOST_LINES, MOST_WORK / len(heights)):
        return None
    found = []
    for row in range(math.ceil(first), math.floor(last) + 1):
        height = row * spacing
        crossings = []
        for points in turned:
            for (ax, ay), (bx, by) in zip(points, [*points[1:], points[0]], strict=True):
                if (ay <= height) != (by <= height):
                    crossings.append(ax + (bx - ax) * (height - ay) / (by - ay))
        crossings.sort()
        for ends in zip(crossings[::2], crossings[1::2], strict=True):
            if ends[1] > ends[0]:
                found.append([(x + a * cos - height * sin, y + a * sin + height * cos) for a in ends])
    return found


def inside(points, edges):
    """The parts of a line that are in an area, given all of its sides."""
    return [
        part for a, b in itertools.pairwise(points) for part in geometry._inside(a, b, edges) if math.dist(*part) > 0
    ]


def band(shape, width):
    """Both edges of a wide line that goes all the way round something."""
    if isinstance(shape, Arc):
        radii = [shape.radius + width / 2, shape.radius - width / 2]
        return [Arc(shape.centre, radius, 0, math.tau, shape.pen) for radius in radii if radius > 0]
    (points,) = flat([shape])
    points = [p[:2] for p, q in itertools.pairwise(points) if p[:2] != q[:2]]
    if len(points) < 3:
        return None
    around = [points[-1], *points, points[0]]
    try:
        return [Line(geometry.offset(around, side)[1:-1], shape.pen, True) for side in (width / 2, -width / 2)]
    except ZeroDivisionError:
        return None


def is_closed(shape):
    if isinstance(shape, Line):
        return shape.closed
    if hasattr(shape, "radius") or hasattr(shape, "radii"):
        return abs(shape.end - shape.start) >= math.tau * (1 - 1e-6)
    ends = curves.flatten(shape, math.inf)
    return len(ends) > 2 and math.dist(ends[0], ends[-1]) <= 1e-6 * size_of([shape])


def loops(shapes):
    """Lists of the shapes that make a closed line together, joined at the ends that are nearest to each other."""
    found, left = [[shape] for shape in shapes if is_closed(shape)], [shape for shape in shapes if not is_closed(shape)]
    ends = {}
    for shape in left:
        points = curves.flatten(shape, math.inf)
        ends[id(shape)] = points[0], points[-1]
    close = 1e-4 * size_of(shapes)
    while left:
        chain = [left.pop(0)]
        first, last = ends[id(chain[0])]
        while left and math.dist(first, last) > close:
            away, number, turn = min(
                (math.dist(last, end), number, turn)
                for number, shape in enumerate(left[:MOST_NEAR])
                for turn, end in enumerate(ends[id(shape)])
            )
            if away > max(close, math.dist(first, last)):
                break
            shape = left.pop(number)
            last = ends[id(shape)][1 - turn]
            chain.append(turned(shape) if turn else shape)
        found.append(chain)
    return found


def turned(shape):
    """A line or curve that goes the other way."""
    if hasattr(shape, "start"):
        return replace(shape, start=shape.end, end=shape.start)
    return replace(shape, points=shape.points[::-1])
