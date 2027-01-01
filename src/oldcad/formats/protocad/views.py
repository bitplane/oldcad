"""How the program turns a drawing to look at it, and a text to stand it up.

These were worked out from its plots. In the file z goes away from you, and here it goes towards you.
"""

import math

from oldcad.model.shapes import Place

ISO, FRONT, RIGHT, TOP, PERSPECTIVE, BACK, LEFT, UNDER = 0, 2, 3, 4, 5, 6, 7, 8
NAMES = {
    ISO: "iso",
    FRONT: "front",
    RIGHT: "right",
    TOP: "top",
    PERSPECTIVE: "perspective",
    BACK: "back",
    LEFT: "left",
    UNDER: "under",
}
ISO_AROUND, ISO_UP = math.radians(15), math.radians(20)  # which the program doesn't let you change
SCREEN = 212.5  # half the height of its window, in dots, which perspective takes to be units
# Where x, y and z go when the drawing is seen from each side.
FLAT = {
    FRONT: ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    RIGHT: ((0, 0, 1), (0, 1, 0), (-1, 0, 0)),
    TOP: ((1, 0, 0), (0, 0, 1), (0, -1, 0)),
    BACK: ((-1, 0, 0), (0, 1, 0), (0, 0, -1)),
    LEFT: ((0, 0, -1), (0, 1, 0), (1, 0, 0)),
    UNDER: ((-1, 0, 0), (0, 0, -1), (0, -1, 0)),
}


def turn(looking, points):
    """The way that a drawing was last looked at, given every place in the file."""
    if looking.view == PERSPECTIVE and points:
        return _perspective(looking, points)
    if looking.view != ISO:
        return Place((0, 0, 0), *FLAT.get(looking.view, FLAT[FRONT]))
    (ax, ay, az), _, (cx, cy, cz) = _axes(ISO_AROUND, ISO_UP)
    # What's upright isn't any shorter than it really is.
    return Place((0, 0, 0), (ax, ay, az), (0, 1, math.sin(ISO_UP)), (cx, cy, cz))


def _axes(around, up):
    """Where x, y and z go if you walk round a drawing and then look down on it."""
    cos, sin, cos_up, sin_up = math.cos(around), math.sin(around), math.cos(up), math.sin(up)
    return (cos, -sin * sin_up, sin * cos_up), (0, cos_up, sin_up), (-sin, -cos * sin_up, cos * cos_up)


def _perspective(looking, points):
    low, high = (tuple(pick(values) for values in zip(*points, strict=True)) for pick in (min, max))
    middle = [(a + b) / 2 for a, b in zip(low, high, strict=True)]
    # The program only has half of the lens angle in whole degrees.
    half = math.radians(min(89, max(1, math.floor(math.degrees(looking.lens) / 2 + 0.5))))
    away = SCREEN / math.tan(half) + max(0, looking.distance) * math.dist(low, high) / 2
    roll = math.atan2(math.sin(looking.tilt), math.cos(looking.tilt) * math.cos(looking.up))
    cos, sin = math.cos(roll), math.sin(roll)
    axes = [(x * cos - y * sin, x * sin + y * cos, z) for x, y, z in _axes(looking.around, looking.up)]
    x, y, z = Place((0, 0, 0), *axes).point((middle[0], middle[1], -middle[2]))
    return Place((-x, -y, -z), *axes, eye=(0, 0, away))


def standing(where, x, y, z):
    """Where a text goes that's turned by these angles: about z first, then x, then y."""

    def spin(a, b, c):
        a, b = a * math.cos(z) - b * math.sin(z), a * math.sin(z) + b * math.cos(z)
        b, c = b * math.cos(x) + c * math.sin(x), c * math.cos(x) - b * math.sin(x)
        a, c = a * math.cos(y) - c * math.sin(y), a * math.sin(y) + c * math.cos(y)
        return a, b, -c

    return Place((*where, 0)[:3], spin(1, 0, 0), spin(0, 1, 0), spin(0, 0, -1))
