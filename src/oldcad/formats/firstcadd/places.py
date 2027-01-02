"""How the program works out what to draw.

It moves the points of a thing first, and only then finds the circle or curve that goes through them. So circles stay
round in a copy that's stretched, and don't become ellipses.
"""

import itertools
import math
from dataclasses import dataclass

from oldcad.formats.firstcadd import document as raw
from oldcad.formats.firstcadd.tables import SIGN
from oldcad.model.shapes import Arc, Ellipse, Line, Lines
from oldcad.shared import geometry

TURN = 100  # pieces of a curve in a whole turn
LEAST = 5  # pieces between two points of a curve
PARALLEL = 0.001  # it draws a straight line if two directions are closer to each other than this
SHARP = math.radians(30)  # a turn that makes a corner and not a curve
STRAIGHT = 1e-7  # an arc is a line if it bends less than this


@dataclass(frozen=True)
class Copy:
    """Where a copy of a component or letter goes."""

    origin: tuple = (0, 0)
    scale: tuple = (1, 1)
    angle: float = 0  # in degrees
    slant: float = 0

    @classmethod
    def of(cls, record):
        origin, scale, (angle, slant) = record.points
        return cls(origin, scale, angle, slant if record.kind == raw.PLACED_LETTER else 0)

    def point(self, point):
        x, y = point
        if self.slant:
            slant = math.radians(self.slant)
            x = x * math.cos(slant) + y * math.sin(slant)
        x, y = x * self.scale[0], y * self.scale[1]
        cos, sin = math.cos(math.radians(self.angle)), math.sin(math.radians(self.angle))
        return self.origin[0] + x * cos - y * sin, self.origin[1] + x * sin + y * cos

    def inside(self, outer):
        """This copy, when it's in another one. The angles are added up, even if the outer one is stretched."""
        scale = self.scale[0] * outer.scale[0], self.scale[1] * outer.scale[1]
        return Copy(outer.point(self.origin), scale, self.angle + outer.angle, self.slant)

    @property
    def even(self):
        across, up = map(abs, self.scale)
        return math.isclose(across, up, rel_tol=1e-6)


def shape(kind, points, detail, pen):
    """What the program draws from the points of something, or None if that's nothing."""
    if kind == raw.POINT:
        ((x, y),) = points
        return Lines([[(x - SIGN, y), (x + SIGN, y)], [(x, y - SIGN), (x, y + SIGN)]], pen)
    if kind == raw.LINE:
        return Line(points, pen)
    if kind == raw.RECTANGLE:
        return Line(points, pen, True)
    if kind == raw.CURVE:
        return Line(curve(points), pen)
    if kind == raw.ELLIPSE:
        first, last, *short = points
        centre = (first[0] + last[0]) / 2, (first[1] + last[1]) / 2
        radii = math.dist(first, last) / 2, math.dist(*short) / 2
        return Ellipse(centre, radii, _angle(first, last), 0, math.tau, pen) if any(radii) else None
    centre, start = points[:2]
    radius = math.dist(centre, start)
    if kind == raw.CIRCLE:
        return Arc(centre, radius, 0, math.tau, pen) if radius else None
    if kind == raw.POLYGON:
        return Line(polygon(centre, start, detail), pen, detail > 2) if detail > 1 and radius else None
    return _arc(points, pen)


def _angle(start, end):
    return math.atan2(end[1] - start[1], end[0] - start[0])


def polygon(centre, corner, sides):
    """Its corners, anticlockwise from the first."""
    x, y = corner[0] - centre[0], corner[1] - centre[1]
    turns = (math.tau * number / sides for number in range(sides))
    return [
        (centre[0] + x * math.cos(turn) - y * math.sin(turn), centre[1] + x * math.sin(turn) + y * math.cos(turn))
        for turn in turns
    ]


def _arc(points, pen):
    """The part of a circle that goes through three points, or a line if they're all on one."""
    a, b, c = points
    bx, by, cx, cy = b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1]
    cross = 2 * (bx * cy - by * cx)
    if abs(cross) <= STRAIGHT * math.hypot(bx, by) * math.hypot(cx, cy):
        return Line(points, pen)
    near, far = bx * bx + by * by, cx * cx + cy * cy
    centre = a[0] + (cy * near - by * far) / cross, a[1] + (bx * far - cx * near) / cross
    radius = math.dist(centre, a)
    first, middle, last = (_angle(centre, point) for point in points)
    if (middle - first) % math.tau > (last - first) % math.tau:
        first, last = last, first
    return Arc(centre, radius, first, first + (last - first) % math.tau, pen)


def curve(points, turn=TURN, least=LEAST):
    """The corners of the short lines that the program draws for a curve.

    Between each two points it goes round the place that both of them face, and gets nearer to it or further away.
    At a point it's level with the ones on both sides of it, and at an end it heads straight for the next. It has so
    many pieces in a whole turn, and at least a few between two points.
    """
    found = [points[0]]
    for number in range(len(points) - 1):
        ways = _direction(points, number), _direction(points, number + 1)
        found += _bend(*points[number : number + 2], *ways, turn, least)
    return found


def corners(points):
    """Where the points of a curve are in the list of corners that it gives."""
    pieces = (
        len(_bend(*points[number : number + 2], _direction(points, number), _direction(points, number + 1)))
        for number in range(len(points) - 1)
    )
    return [0, *itertools.accumulate(pieces)]


def _direction(points, number):
    """Which way a curve goes at one of its points."""
    before, after = max(number - 1, 0), min(number + 1, len(points) - 1)
    if len(points) > 2 and points[0] == points[-1] and number in (0, len(points) - 1):
        before, after = -2, 1
    return points[after][0] - points[before][0], points[after][1] - points[before][1]


def _bend(start, end, leaving, arriving, whole=TURN, least=LEAST):
    """The corners between two points of a curve, with the second point."""
    (ax, ay), (bx, by) = leaving, arriving
    cross = ax * by - bx * ay
    if abs(cross) < PARALLEL:
        return [end]
    along, back = ax * start[0] + ay * start[1], bx * end[0] + by * end[1]
    centre = (by * along - ay * back) / cross, (ax * back - bx * along) / cross
    near, far = math.dist(centre, start), math.dist(centre, end)
    if not near or not far:
        return [end]
    first, last = _angle(centre, start), _angle(centre, end)
    first, last = first % math.tau, last % math.tau
    turn = last - first
    if abs(turn) > math.pi:
        turn -= math.copysign(math.tau, turn)
    pieces = max(least, int(abs(turn) * whole / math.tau))
    power = math.log(0.5) / math.log(0.5 + 0.8 * (far / (near + far) - 0.5))
    found = []
    for number in range(1, pieces):
        share = number / pieces
        radius = near + (far - near) * (1 - math.cos(math.pi * share**power)) / 2
        angle = first + turn * share
        found.append((centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)))
    return [*found, end]


def runs(points):
    """The parts of a line between its corners, as a curve would round them off."""
    run = points[:1]
    for number, point in enumerate(points[1:], 1):
        if point[:2] == run[-1][:2]:
            continue
        if len(run) > 1:
            (ax, ay), (bx, by), (cx, cy) = run[-2][:2], run[-1][:2], point[:2]
            turn = math.atan2(cy - by, cx - bx) - math.atan2(by - ay, bx - ax)
            if abs(math.remainder(turn, math.tau)) > SHARP:
                yield run
                run = run[-1:]
        run.append(point[:2])
    if len(run) > 1:
        yield run


def fewest(points, tolerance, turn=TURN, least=LEAST):
    """As few of the points as it takes for the program's curve to be close enough to them all."""
    for step in (32, 16, 8, 4, 2):
        chosen = points[:-1:step] + points[-1:]
        if step < len(points) and geometry.follows(points, curve(chosen, turn, least), tolerance):
            return chosen
    return points
