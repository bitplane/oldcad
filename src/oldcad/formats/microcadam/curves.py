"""Micro CADAM's curves: cubic pieces, each with a point, a slope and a weight at both ends."""

import itertools
import math

from oldcad.errors import FormatError
from oldcad.model.shapes import Bezier, BSpline, Conic, Ellipse, Line
from oldcad.shared.geometry import offset

SPLINE, ELLIPSE, OFFSET, STRAIGHT, CONIC = range(5)
PIECE = 10  # numbers in one, of which the last half belongs to the next as well
MOST_PIECES = 4000
STEPS = 32  # in each piece of a curve that's beside another
CLOSE = 1e-4  # how far from an ellipse a curve can be and still be one, in its own radii


def pieces(element, part=None):
    """Four corners for each piece, as x and y times the weight, and the weight.

    `part` is another curve, if it's that which says how much of this one there is.
    """
    if len(element.data) // 4 > PIECE * MOST_PIECES:
        raise FormatError("A curve in the Micro CADAM drawing is damaged")
    first, begin, last, finish = (part or element).reals(0, 4)
    if not all(map(math.isfinite, (first, begin, last, finish))):
        raise FormatError("A curve in the Micro CADAM drawing is damaged")
    numbers = element.reals(4)
    count = (len(numbers) - 2) // PIECE
    found = []
    places = range(max(0, int(first) - 1), min(count, int(last)))
    alone = first == last and begin < finish
    if first > last or first == last and begin > finish:
        # It goes past where a closed curve starts.
        places = [*range(max(0, int(first) - 1), count), *range(min(count, int(last)))]
    for place in places:
        found.append(_whole(numbers, place))
    if found and finish < 1:
        found[-1] = _cut(found[-1], finish)[0]
    if found and begin > 0:
        share = begin / finish if alone and finish else begin
        found[0] = _cut(found[0], share)[1]
    if not found or any(corner[2] <= 0 for piece in found for corner in (piece[0], piece[3])):
        raise FormatError("A curve in the Micro CADAM drawing is damaged")
    return found


def _whole(numbers, place):
    x, y, across, up, w0, v0, w1, v1, across1, up1, x1, y1 = numbers[PIECE * place : PIECE * place + 12]
    start, end = (x * w0, y * w0, w0), (x1 * w1, y1 * w1, w1)
    leaves = across * w0 + x * v0, up * w0 + y * v0, v0
    arrives = across1 * w1 + x1 * v1, up1 * w1 + y1 * v1, v1
    return [
        start,
        tuple(a + b / 3 for a, b in zip(start, leaves, strict=True)),
        tuple(a - b / 3 for a, b in zip(end, arrives, strict=True)),
        end,
    ]


def _cut(corners, share):
    """Both parts of a piece that's cut somewhere between 0 and 1."""
    left, right = [], []
    while corners:
        left.append(corners[0])
        right.append(corners[-1])
        corners = [
            tuple(p + (q - p) * share for p, q in zip(a, b, strict=True)) for a, b in itertools.pairwise(corners)
        ]
    return left, right[::-1]


def curve(element, pen, known=()):
    """The nearest shape there is for a curve, where `known` has the one that it could be beside."""
    if element.sort == STRAIGHT:
        return Line(straight(element), pen)
    if element.sort == OFFSET:
        return _beside(element, known, pen)
    found = pieces(element)
    plain = all(abs(corner[2] - found[0][0][2]) < 1e-6 for piece in found for corner in piece)
    corners = [corner for number, piece in enumerate(found) for corner in piece[number > 0 :]]
    points = [(x / w, y / w) if w else (x, y) for x, y, w in corners]
    if plain:
        return Bezier(points, pen)
    if element.sort == ELLIPSE:
        ellipse = _ellipse(element, found, pen)
        if ellipse:
            return ellipse
    if len(found) == 1:
        conic = _conic(found[0], pen)
        if conic:
            return conic
    if any(corner[2] <= 0 for corner in corners):
        raise FormatError("A curve in the Micro CADAM drawing is damaged")
    knots = [0] * 4 + [n for n in range(1, len(found)) for _ in range(3)] + [len(found)] * 4
    return BSpline(points, pen, 3, tuple(knots), tuple(corner[2] for corner in corners))


def _beside(element, known, pen):
    """A line that's always as far from another curve."""
    (distance,), (number,) = element.reals(4, 1), element.words(10, 1)
    base = known.get(number, None)
    if not base or base.kind != element.kind or base.sort in (OFFSET, STRAIGHT):
        raise FormatError("A curve in the Micro CADAM drawing is beside one that isn't there")
    found = pieces(base, element)
    points = [at(piece, step / STEPS) for piece in found for step in range(STEPS)] + [at(found[-1], 1)]
    points = [point for number, point in enumerate(points) if not number or point != points[number - 1]]
    if len(points) < 2:
        raise FormatError("A curve in the Micro CADAM drawing has no length")
    return Line(offset(points, distance) if distance else points, pen)


def straight(element):
    """The points of a curve that's only lines."""
    first, begin, last, finish = element.reals(0, 4)
    numbers = element.reals(4)
    points = list(zip(numbers[::2], numbers[1::2], strict=False))
    if not 1 <= first <= last < len(points):
        return points
    found = points[int(first) - 1 : int(last) + 1]
    a, b, c, d = found[0], found[1], found[-2], found[-1]
    if finish < 1:
        found[-1] = tuple(p + (q - p) * finish for p, q in zip(c, d, strict=True))
    if begin > 0:
        found[0] = tuple(p + (q - p) * begin for p, q in zip(a, b, strict=True))
    return found


def at(piece, share):
    """A point on a piece."""
    x, y, w = _cut(piece, share)[0][-1]
    return x / w, y / w


def _conic(piece, pen):
    """A piece with one corner, which is where its ends' slopes meet."""
    (x0, y0, w0), (x1, y1, w1), (x2, y2, w2), (x3, y3, w3) = piece
    # If it's really a square curve, both of these are its middle point.
    middle = (3 * x1 - x0) / 2, (3 * y1 - y0) / 2, (3 * w1 - w0) / 2
    other = (3 * x2 - x3) / 2, (3 * y2 - y3) / 2, (3 * w2 - w3) / 2
    size = max(map(abs, (*middle, w0))) or 1
    if middle[2] <= 1e-6 * w0 or math.dist(middle, other) > 1e-4 * size or w0 <= 0 or w3 <= 0:
        return None
    x, y, w = middle
    return Conic((x0 / w0, y0 / w0), (x / w, y / w), (x3 / w3, y3 / w3), w / math.sqrt(w0 * w3), pen)


def _ellipse(element, found, pen):
    """An ellipse has a piece for each quarter, from the end of one axis to the end of the other."""
    quarter = _conic(_whole(element.reals(4), 0), pen)
    if not quarter:
        return None
    a, b, corner = quarter.start, quarter.end, quarter.corner
    middle = a[0] + b[0] - corner[0], a[1] + b[1] - corner[1]
    radii = math.dist(middle, a), math.dist(middle, b)
    if not min(radii) > 0:
        return None
    angle = math.atan2(a[1] - middle[1], a[0] - middle[0])
    cos, sin = math.cos(angle), math.sin(angle)

    def turn(point):
        """Where a point is on the ellipse, if it was round and as big as 1."""
        x, y = point[0] - middle[0], point[1] - middle[1]
        return (x * cos + y * sin) / radii[0], (y * cos - x * sin) / radii[1]

    checks = [turn(at(piece, share)) for piece in found for share in (0, 0.25, 0.5, 0.75, 1)]
    # A small one that's far away can't be as exact.
    close = CLOSE + 1e-6 * max(map(abs, middle)) / min(radii)
    if any(abs(math.hypot(*check) - 1) > close for check in checks):
        return None
    start = total = math.atan2(*checks[0][::-1])
    for a, b in itertools.pairwise(checks):
        total += math.remainder(math.atan2(*b[::-1]) - math.atan2(*a[::-1]), math.tau)
    if abs(abs(total - start) - math.tau) < 1e-4:
        total = start + math.copysign(math.tau, total - start)
    return Ellipse(middle, radii, angle, start, total, pen)
