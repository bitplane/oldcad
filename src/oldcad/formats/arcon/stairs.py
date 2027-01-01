"""The steps of stairs, which the file only has settings for. Everything is in centimetres."""

import itertools
import math
from dataclasses import dataclass

from oldcad.formats.arcon.document import Damaged
from oldcad.formats.arcon.planes import level, unit

WOOD, CONCRETE, L_LANDING, U_LANDING, L_WINDING, CURVED, SPIRAL, RAMP = 0, 1, 2, 4, 6, 8, 12, 13
KINDS = {
    WOOD: "straight",
    CONCRETE: "straight",
    L_LANDING: "L with a landing",
    U_LANDING: "U with a landing",
    L_WINDING: "L with winding steps",
    CURVED: "curved",
    SPIRAL: "spiral",
    RAMP: "ramp",
}
MOST_STEPS = 500
# Where each setting is, from the end of the outline.
PLACES = {
    WOOD: {"start": 181, "thick": 397, "height": 325, "width": 165, "steps": 381, "tread": 389},
    L_LANDING: {
        "thick": 421,
        "height": 325,
        "first": 333,
        "second": 341,
        "width": 165,
        "steps": 397,
        "more": 405,
        "tread": 413,
    },
    U_LANDING: {
        "thick": 421,
        "height": 325,
        "first": 333,
        "second": 341,
        "width": 165,
        "steps": 397,
        "more": 405,
        "tread": 413,
        "landing": 453,
    },
    L_WINDING: {"thick": 421, "height": 333, "first": 341, "second": 349, "width": 165, "steps": 405, "tread": 413},
    CURVED: {"thick": 405, "height": 333, "width": 165, "steps": 389, "tread": 397, "radius": 413, "angle": 421},
    SPIRAL: {"thick": 373, "height": 333, "angle": 341, "begin": 349, "width": 165, "steps": 413, "tread": 421},
    RAMP: {"thickness": 341, "covering": 349, "length": 357, "width": 165, "height": 437},
}
PLACES[CONCRETE] = {**PLACES[WOOD]}
del PLACES[CONCRETE]["start"]


@dataclass
class Stairs:
    kind: str
    steps: int
    rise: float
    tread: float
    height: float
    treads: list  # an outline for each step, with the slopes under it and on top of it


def outline_of(record):
    """The start and the end of the first flight, and how far it goes to the side."""
    return [tuple(value * 100 for value in point) for point in record.points(28, 3)]


def stairs(record):
    """The steps, whose heights are from the floor."""
    kind, points = record.number(24), outline_of(record)
    if kind not in KINDS:
        raise Damaged("Stairs are of a kind that isn't known")
    after = record.part(28 + record.number(16))
    setting = {name: after.setting(place) for name, place in PLACES[kind].items()}
    if min(setting["width"], setting["height"]) <= 0:
        raise Damaged("Stairs have no size")
    way = unit(points[0], points[1])
    left = -way[1], way[0]
    turn = 1 if sum((a - b) * c for a, b, c in zip(points[2], points[1], left, strict=True)) >= 0 else -1
    path = _Path(points[0], way, tuple(value * turn for value in left))
    if kind == RAMP:
        return _ramp(path, setting)
    number = setting["steps"] + setting.get("more", 0)
    if not 1 <= number <= MOST_STEPS:
        raise Damaged("Stairs have too many steps")
    number = round(number)
    start = setting.get("start", 0)
    rise = setting["height"] / number
    outlines = _OUTLINES[kind](path, setting, number, points)
    treads = []
    for index, outline in enumerate(outlines):
        top = start + rise * (index + 1)
        low = top - setting["thick"] if kind != CONCRETE else max(0, top - 2 * rise)
        treads.append((outline, level(low), level(top)))
    return Stairs(KINDS[kind], number, rise, setting["tread"], setting["height"], treads)


@dataclass
class _Path:
    """Places along the first part of some stairs, and across them."""

    start: tuple
    way: tuple
    side: tuple

    def at(self, along, across):
        return tuple(a + b * along + c * across for a, b, c in zip(self.start, self.way, self.side, strict=True))

    def box(self, left, right, low, high):
        return [self.at(left, low), self.at(right, low), self.at(right, high), self.at(left, high)]


def _ramp(path, setting):
    length, width, high = setting["length"], setting["width"], setting["height"]
    if length <= 0:
        raise Damaged("A ramp has no length")
    a, b = (value * high / length for value in path.way)
    top = a, b, -a * path.start[0] - b * path.start[1]
    low = a, b, top[2] - setting["thickness"] - setting["covering"]
    return Stairs(KINDS[RAMP], 0, 0, 0, high, [(path.box(0, length, 0, width), low, top)])


def _straight(path, setting, number, points):
    tread, width = setting["tread"], setting["width"]
    return [path.box(tread * step, tread * (step + 1), 0, width) for step in range(number - 1)]


def _l_landing(path, setting, number, points):
    """The flight before the landing ends at it, and the landing is as wide as the stairs."""
    width, tread = setting["width"], setting["tread"]
    far = math.dist(points[0], points[1])
    first, second = round(setting["steps"]) - 1, round(setting["more"]) - 1
    edge = far - width
    steps = [
        path.box(edge - tread * (first - step), edge - tread * (first - step - 1), 0, width) for step in range(first)
    ]
    steps.append(path.box(edge, far, 0, width))
    return steps + [path.box(edge, far, width + tread * step, width + tread * (step + 1)) for step in range(second)]


def _u_landing(path, setting, number, points):
    width, tread, landing = setting["width"], setting["tread"], setting["landing"]
    far = math.dist(points[0], points[1])
    first, second = round(setting["steps"]) - 1, round(setting["more"]) - 1
    edge = far - width
    steps = [
        path.box(edge - tread * (first - step), edge - tread * (first - step - 1), 0, width) for step in range(first)
    ]
    steps.append(path.box(edge, far, 0, landing))
    return steps + [
        path.box(edge - tread * step, edge - tread * (step + 1), landing - width, landing) for step in range(second)
    ]


def _l_winding(path, setting, number, points):
    """All the steps are as long in the middle, so the ones in the corner are wedges."""
    width = setting["width"]
    first, second = setting["first"] - width, setting["second"] - width
    if min(first, second) < 0:
        raise Damaged("Stairs are too short to turn")
    bend = math.pi * width / 4
    whole = first + bend + second

    def line(place):
        """The two ends of the line across the stairs at a distance, and whether it's past the outer corner."""
        if place <= first:
            return path.at(place, width), path.at(place, 0), False
        if place >= first + bend:
            up = width + place - first - bend
            return path.at(first, up), path.at(first + width, up), True
        angle = (place - first) / bend * math.pi / 2
        if angle <= math.pi / 4:
            return path.at(first, width), path.at(first + width * math.tan(angle), 0), False
        return path.at(first, width), path.at(first + width, width - width * math.tan(math.pi / 2 - angle)), True

    lines = [line(whole * step / (number - 1)) for step in range(number)]
    steps = []
    for (inner, outer, before), (next_inner, next_outer, past) in itertools.pairwise(lines):
        corner = [path.at(first + width, 0)] if past and not before else []
        steps.append([inner, outer, *corner, next_outer, next_inner])
    return steps


def _ring(centre, inner, outer, start, sweep, number):
    """Parts of a ring, each with enough corners to look round."""
    steps = []
    parts = max(1, math.ceil(abs(sweep) / number / math.radians(7.5)))
    for step in range(number):
        angles = [start + sweep * (step + part / parts) / number for part in range(parts + 1)]
        steps.append(
            [
                (centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle))
                for radius, turns in ((outer, angles), (inner, angles[::-1]))
                for angle in turns
            ]
        )
    return steps


def _curved(path, setting, number, points):
    radius, width = setting["radius"], setting["width"]
    if radius < width:
        raise Damaged("Stairs are wider than they turn")
    centre = path.at(0, radius)
    begin = math.atan2(-path.side[1], -path.side[0])
    turn = path.way[0] * path.side[1] - path.way[1] * path.side[0]
    sweep = math.copysign(math.radians(setting["angle"]), turn)
    return _ring(centre, radius - width, radius, begin, sweep, max(1, number - 1))


def _spiral(path, setting, number, points):
    """The points are round half of it. Its angles are from the way back along the first two."""
    radius = math.dist(points[0], points[1]) / 2
    begin = math.atan2(-path.way[1], -path.way[0]) + math.radians(setting["begin"])
    centre, sweep = path.at(radius, math.dist(points[1], points[2])), math.radians(setting["angle"])
    return _ring(centre, max(0.1, radius - setting["width"]), radius, begin, sweep, max(1, number - 1))


_OUTLINES = {
    WOOD: _straight,
    CONCRETE: _straight,
    L_LANDING: _l_landing,
    U_LANDING: _u_landing,
    L_WINDING: _l_winding,
    CURVED: _curved,
    SPIRAL: _spiral,
}
