"""The figures of furniture that the program has, traced from pictures of its screen where they're five times as big.

They're in inches from the middle of each one, with y going down as it does on the screen.
"""

import itertools
import math
from functools import cache

from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Lines, Pen, Place

NAMES = (
    *("sofa", "love seat", "dining set", "chair", "coffee table", "TV", "wood stove", "bath tub", "shower"),
    *("commode", "bath sink", "wash & dry", "desk", "dresser", "king size", "queen size", "full size", "twin size"),
    *("kitchen sink", "cook top", "refrigerator"),
)
REFRIGERATOR = NAMES.index("refrigerator")
# Which way right and up go on the page for each way that the program turns a figure, where up is positive. The first
# and third quarters also come out mirrored, and are the other way round for the refrigerator.
TURNS = ((1, 0), (0, 1)), ((0, 1), (1, 0)), ((-1, 0), (0, -1)), ((0, -1), (-1, 0))
POST = 4  # inches, that the posts of a bed are across from their middle


def place_of(figure, turn, position, size):
    """Where a figure goes if it's turned some quarters."""
    right, up = TURNS[-turn % 4 if figure == REFRIGERATOR else turn]
    return Place((*position, 0), (*(size * way for way in right), 0), (*(size * way for way in up), 0))


def turn_of(figure, place):
    """How a figure has to be turned to go in a place, and its size. It's None if the program can't do that."""
    size = math.hypot(*place.x)
    for turn in range(4):
        other = place_of(figure, turn, place.origin[:2], size)
        if all(math.dist(a, b) <= 1e-6 * size for a, b in ((other.x, place.x), (other.y, place.y))):
            return turn, size
    return None


@cache
def shapes(figure):
    """The shapes in one of the figures, by its number from 0, in inches with y going up."""
    return tuple(_up(shape) for shape in _DRAWN[NAMES[figure]])


def _up(shape):
    match shape:
        case Lines():
            return Lines([[(x, -y) for x, y in line] for line in shape.lines], shape.pen)
        case Area():
            return Area([_up(edge) for edge in shape.boundaries], shape.fill, shape.pen)
    x, y = shape.centre
    return type(shape)((x, -y), *(getattr(shape, name) for name in list(shape.__match_args__)[1:]))


def _lines(*lines):
    return Lines([list(line) for line in lines], Pen())


def _box(left, top, right, bottom):
    return [(left, top), (right, top), (right, bottom), (left, bottom), (left, top)]


def _both(*lines):
    """Some lines, and the same on the other side."""
    return [*lines, *([(-x, y) for x, y in line] for line in lines)]


def _ring(x, y, *radii):
    return [Arc((x, y), radius, 0, math.tau, Pen()) for radius in radii]


def _oval(x, y, across, down, start=0, end=360):
    return Ellipse((x, y), (across, down), 0, math.radians(start), math.radians(end), Pen())


def _arc(x, y, radius, half):
    """The bottom of a circle, some degrees to each side."""
    return Arc((x, y), radius, math.radians(270 - half), math.radians(270 + half), Pen())


def _dot(x, y, across, down):
    return Area([_oval(x, y, across, down)], Fill(), Pen())


def _clear(line, rings):
    """The parts of a line that aren't in any of some circles."""
    (x, y), (right, bottom) = line
    across, down = right - x, bottom - y
    cuts = {0, 1}
    for cx, cy, radius in rings:
        a, b = across**2 + down**2, across * (x - cx) + down * (y - cy)
        inside = b * b - a * ((x - cx) ** 2 + (y - cy) ** 2 - radius**2)
        if inside > 0:
            cuts |= {min(1, max(0, (way * math.sqrt(inside) - b) / a)) for way in (-1, 1)}
    found = []
    for start, end in itertools.pairwise(sorted(cuts)):
        middle = x + across * (start + end) / 2, y + down * (start + end) / 2
        if all(math.dist(middle, (cx, cy)) > radius for cx, cy, radius in rings):
            found.append([(x + across * at, y + down * at) for at in (start, end)])
    return found


def _bed(wide, high):
    """A bed with a post on each corner, whose sizes are to the middles of the top two."""
    posts = (-wide, -high), (wide, -high), (3 - wide, high), (wide - 2, high)
    rings = [(*post, POST) for post in posts]
    side = wide - 3
    edges = [
        *itertools.pairwise(_box(-wide, -high - 3, wide, high + 3)),
        *(((-wide, y), (wide, y)) for y in (-high, high)),
        *itertools.pairwise([(-side, -high), (-side, 18 - high), (side, 18 - high), (side, -high)]),
    ]
    return [
        _lines(*(part for edge in edges for part in _clear(edge, rings))),
        *(r for p in posts for r in _ring(*p, POST)),
    ]


def _couch(wide, high, top, foot, seat):
    """A sofa or a love seat: half its width, its top and bottom, and the bottom and half the width of its seats."""
    arm = wide - 6
    return _lines(
        *_both(
            [
                (0, top),
                (arm, top),
                (wide, top + 6),
                (wide, high),
                (arm, high),
                (arm, top + 9),
                (arm - 3, top + 6),
                (0, top + 6),
            ],
            [(0, foot - 3), (3, foot), (seat - 3, foot), (seat, foot - 3)],
        ),
        [(0, top + 8), (0, foot - 3)],
    )


_DRAWN = {
    "sofa": [_couch(34, 16, -16, 15, 27)],
    "love seat": [_couch(24, 15, -15, 14, 17)],
    "dining set": [
        _oval(0, 0, 30, 20),
        _lines(_box(-37, -8, -35, 8), _box(35, -8, 37, 8), _box(-7, -25, 7, -23), _box(-7, 23, 7, 25)),
    ],
    "chair": [
        _lines(
            _box(-12, -15, 12, -9),
            *_both([(-12, -13), (-16, -13), (-18, -11), (-18, 15), (-12, 15), (-12, -9)]),
            [(-12, 9), (-9, 12), (8, 12), (11, 9)],
        )
    ],
    "coffee table": [_oval(0, 0, 22, 11), _oval(0, 0, 21, 10)],
    "TV": [
        _lines(_box(-15, -10, 15, 10), *_both([(-10, -5), (-2, -1)])),
        _dot(-10, -5, 2, 1),
        _dot(10, -5, 2, 1),
        _arc(0, -21, 34, 20),
    ],
    "wood stove": [_lines(_box(-18, -12, 18, 12), [(-18, 8), (18, 8)]), *_ring(0, -3, 6, 5)],
    "bath tub": [
        _lines(
            _box(-30, -15, 30, 15),
            [(-22, -11), (22, -11), (26, -7), (26, 7), (22, 11), (-22, 11), (-26, 7), (-26, -7), (-22, -11)],
        ),
        *_ring(-18, -1, 2),
    ],
    "shower": [
        _lines(
            *(_box(-18, -18, 18, 18), _box(-16, -16, 16, 16), _box(-1, -16, 1, -10)),
            *([(-16, -16), (16, 16)], [(-16, 16), (16, -16)]),
        ),
        *(*_ring(0, 0, 3), *_ring(-8, -14, 2), *_ring(8, -14, 2), *_ring(0, -10, 2)),
    ],
    "commode": [_lines(_box(6, -12, 15, 12), _box(4, -10, 6, -8)), _oval(-5, 0, 11, 8), _oval(-5, 0, 9, 6)],
    "bath sink": [
        _lines(_box(-10, -8, 10, 8), [(-1.8, -5.8), (-1, -3), (1, -3), (1.8, -5.8)]),
        *(_dot(-5, -7, 1, 1), _dot(5, -7, 1, 1)),
        _oval(0, 0, 8, 6, 103, 437),
        *_ring(0, 0, 1),
    ],
    "wash & dry": [
        _lines(
            *(_box(-28, -13, 28, 13), _box(-22, -1, -6, 9), _box(12, 13, 18, 15)),
            *([(-28, -11), (28, -11)], [(-28, -7), (28, -7)], [(0, -13), (0, 13)]),
        )
    ],
    "desk": [
        _lines(
            *([(-22, -13), (-24, -13), (-24, -8)], [(-16, -13), (24, -13), (24, 11), (-24, 11), (-24, 3)]),
            [(-22, -15), (-16, -15), (-16, -11), (-11, -4), (-11, 2), (-27, 2), (-27, -4), (-22, -11), (-22, -15)],
            *(_box(-11, 3, 7, 9), _box(-23, 11, -9, 13), _box(9, 11, 23, 13), _box(-8, 15, 8, 17)),
        ),
        Lines([[(-9, 5), (5, 5)], [(-9, 7), (5, 7)]], Pen(dots=(2, 2))),
        _arc(-19, -17, 21, 19.5),
        *_ring(18, -8, 2, 1),
    ],
    "dresser": [
        _lines(_box(-16, -8, 16, 8), [(-16, 6), (16, 6)], [(0, 6), (0, 8)]),
        *(*_ring(-8, 10, 1), *_ring(8, 10, 1)),
    ],
    "king size": _bed(37, 39),
    "queen size": _bed(28, 36),
    "full size": _bed(24, 36),
    "twin size": _bed(18, 35),
    "kitchen sink": [
        _lines(_box(-16, -11, 16, 11), _box(-14, -9, -1, 9), _box(1, -9, 14, 9)),
        *(part for x in (-8, 8) for part in (*_ring(x, 0, 2, 1), _oval(x, -8, 1, 3))),
    ],
    "cook top": [
        _lines(_box(-15, -11, 15, 11), [(-9, -11), (-9, 11)]),
        *(ring for y in (-5, -1, 3, 7) for ring in _ring(-12, y, 1)),
        *(ring for x in (-3, 9) for y in (-5, 5) for ring in _ring(x, y, 3, 1)),
    ],
    "refrigerator": [_lines(_box(-14, -16, 14, 16), [(11, -16), (11, 16)], _box(14, 9, 16, 14))],
}
