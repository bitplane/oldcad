"""How ST-CAD draws its dimensions and points, as the file only has their places.

Everything here is in millimetres of the drawing.
"""

import math
from dataclasses import dataclass, field

from oldcad.formats.stcadkrutz import document as raw
from oldcad.formats.stcadkrutz import tables
from oldcad.model.shapes import Arc, Line, Pen, Text

# In millimetres on paper.
PAST = 2  # how far the lines at the sides go past the dimension line
TAIL = 4  # how long the line is behind an arrow that's outside
GAP = 1.2  # between a number and the line that it's in
# In heights of the number.
HEAD, HALF, DOT = 0.7, 0.1, 0.09
INSIDE, OUTSIDE, DOTTED, PLAIN = range(4)  # the ends of a line
STEPS = 36  # lines in a whole circle
CLOSE = 1e-4


@dataclass(frozen=True)
class Look:
    """What a whole drawing has for its dimensions."""

    size: float = 1  # how long a millimetre on the paper is
    high: float = 3.5  # on paper
    in_line: bool = False  # the number is in the line and not above it
    font: int = tables.SANS
    unit: int = 0
    scientific: bool = False
    angles: int = 0  # degrees, or degrees with minutes and seconds, or radians
    pen: Pen = field(default_factory=Pen)

    @property
    def height(self):
        return self.high * self.size


def readable(angle):
    """The way that a text goes along a line. An upright one is read from the right."""
    angle = math.remainder(angle, math.tau)
    return angle if -math.pi / 2 + 1e-6 < angle <= math.pi / 2 + 1e-6 else math.remainder(angle + math.pi, math.tau)


def at(point, angle, far):
    return point[0] + math.cos(angle) * far, point[1] + math.sin(angle) * far


def tips(numbers):
    """Where the line of a straight dimension starts and ends."""
    ax, ay, bx, by, away, angle = numbers[:6]
    start = at((ax, ay), angle + math.pi / 2, away)
    return start, at(start, angle, (bx - ax) * math.cos(angle) + (by - ay) * math.sin(angle))


def measured(kind, numbers):
    """How long something is in millimetres, or how big an angle."""
    if kind == raw.LENGTH:
        return math.dist(*tips(numbers))
    if kind == raw.RADIUS:
        return math.dist(numbers[:2], numbers[2:4])
    return (numbers[5] - numbers[3]) % math.tau


def written(kind, value, style, look):
    """The number of a dimension."""
    places = style & 3
    if style & raw.NO_NUMBER:
        return ""
    if kind == raw.ANGLE:
        said = _angle(value, places, look.angles)
    else:
        value /= tables.LONG[look.unit]
        said = f"{value:.{places}e}" if look.scientific else f"{value:.{places}f}"
        said = said.replace(".", ",") + (tables.SIGNS[look.unit] if style & raw.WITH_UNIT else "")
        said = "R" * (kind == raw.RADIUS) + said
    said = "ø" * bool(style & raw.DIAMETER_SIGN) + said
    return f"({said})" if style & raw.BRACKETS else said


def _angle(value, places, way):
    if way == 2:
        return f"{value:.{places}f}".replace(".", ",")
    if way == 1:
        seconds = round(math.degrees(value) * 3600)
        return f"{seconds // 3600}°{seconds // 60 % 60}'{seconds % 60}\""
    return f"{math.degrees(value):.{places}f}°".replace(".", ",")


def number(said, place, angle, look):
    """The text of a dimension, and how long it is."""
    if not said:
        return [], 0
    points = look.high * tables.POINTS
    long = tables.length(said, points, points, look.font) * look.size
    up = -look.height / 2 if look.in_line else -tables.UP[tables.UNDER] * look.height
    place = at(place, angle + math.pi / 2, up)
    font = tables.FONTS.get(look.font, "")
    wide = look.height * tables.LETTER
    return [Text(place, said, font, look.height, wide, angle, align="centre", pen=look.pen, length=long)], long


def _end(tip, angle, kind, look):
    """What's at the end of a line that goes away from it at an angle."""
    if kind == DOTTED:
        return [Arc(tip, DOT * look.height, 0, math.tau, look.pen)]
    if kind == PLAIN:
        return []
    back, long, half = angle + math.pi * (kind == OUTSIDE), HEAD * look.height, HALF * look.height
    far = at(tip, back, long)
    return [Line([tip, at(far, back + math.pi / 2, half), at(far, back - math.pi / 2, half)], look.pen, closed=True)]


def _tail(tip, angle, kind, look):
    return [Line([tip, at(tip, angle + math.pi, TAIL * look.size)], look.pen)] if kind == OUTSIDE else []


def _up(point, tip, look):
    """The line from what's measured to past the dimension line."""
    far = math.dist(point, tip)
    if far < CLOSE * look.size:
        return []
    way = math.atan2(tip[1] - point[1], tip[0] - point[0])
    return [Line([point, at(tip, way, PAST * look.size)], look.pen)]


def _ends(flags):
    return flags >> 4 & 3, flags >> 6 & 3


def length(numbers, flags, said, look):
    """A straight dimension."""
    start, end = tips(numbers)
    angle, (first, second) = numbers[5], _ends(flags)
    way = math.atan2(end[1] - start[1], end[0] - start[0]) if math.dist(start, end) > CLOSE else angle
    shapes = [] if first == PLAIN else _up(numbers[:2], start, look)
    shapes += [] if second == PLAIN else _up(numbers[2:4], end, look)
    text, long = number(said, numbers[6:8], readable(angle), look)
    whole = math.dist(start, end)
    spans = [(0, whole)]
    if look.in_line and text:
        middle = (numbers[6] - start[0]) * math.cos(way) + (numbers[7] - start[1]) * math.sin(way)
        half = long / 2 + GAP * look.size
        spans = [(0, min(whole, middle - half)), (max(0, middle + half), whole)]
    shapes += [Line([at(start, way, a), at(start, way, b)], look.pen) for a, b in spans if b - a > 0]
    shapes += _tail(start, way, first, look) + _tail(end, way + math.pi, second, look)
    return [*shapes, *_end(start, way, first, look), *_end(end, way + math.pi, second, look), *text]


def radius(numbers, flags, said, look):
    """A radius. Its line starts in the middle of the circle, or near the edge, or it's outside."""
    centre, edge, long = numbers[:2], numbers[2:4], abs(numbers[4])
    way = math.atan2(edge[1] - centre[1], edge[0] - centre[0])
    first, second = _ends(flags)
    shapes = []
    if first == PLAIN:
        shapes.append(Line([centre, edge], look.pen))
    if second == OUTSIDE:
        shapes.append(Line([edge, at(edge, way, long)], look.pen))
    elif first != PLAIN:
        shapes.append(Line([at(edge, way + math.pi, long), edge], look.pen))
    text, _ = number(said, numbers[6:8], readable(way), look)
    return [*shapes, *_end(edge, way + math.pi, second, look), *text]


def angle(numbers, flags, said, look):
    """An angle, whose arc is as far from the corner as its number is."""
    corner, sides, far = numbers[:2], (numbers[2:4], numbers[4:6]), numbers[6]
    shapes = []
    first, second = _ends(flags)
    start, end = sides[0][1], sides[0][1] + measured(raw.ANGLE, numbers)
    for (near, way), kind in zip(sides, (first, second), strict=True):
        past = PAST * look.size
        if kind != PLAIN and (near or far):
            shapes.append(
                Line([at(corner, way, near), at(corner, way, far + (past if far > near else -past))], look.pen)
            )
    lean = HEAD * look.height / far / 2 if far > 0 else 0  # as the other end of an arrow is on the arc too
    spread = TAIL * look.size / far if far > 0 else 0
    if far > 0:
        shapes.append(Arc(corner, far, start, end, look.pen))
        shapes += [Arc(corner, far, start - spread, start, look.pen)] if first == OUTSIDE else []
        shapes += [Arc(corner, far, end, end + spread, look.pen)] if second == OUTSIDE else []
    middle = at(corner, numbers[7], far)
    lean = -lean if first == OUTSIDE else lean
    shapes += _end(at(corner, start, far), start + math.pi / 2 + lean, first, look)
    lean = abs(lean) * (-1 if second == OUTSIDE else 1)
    shapes += _end(at(corner, end, far), end - math.pi / 2 - lean, second, look)
    return [*shapes, *number(said, middle, readable(numbers[7] - math.pi / 2), look)[0]]


DRAW = {raw.LENGTH: length, raw.RADIUS: radius, raw.ANGLE: angle}


def point(place, shape, size, pen):
    """A point, in the shape and size that all those in a drawing have."""
    kind, half = shape & 15, size / 2
    x, y = place
    lines = {
        0: [[(x, y), (x, y)]],
        2: [[(x - half, y), (x + half, y)], [(x, y - half), (x, y + half)]],
        3: [[(x - half, y - half), (x + half, y + half)], [(x - half, y + half), (x + half, y - half)]],
        4: [[(x, y), (x, y + half)]],
    }.get(kind, [])
    found = [Line(line, pen) for line in lines]
    if shape & 32:
        found.append(Arc(place, half, 0, math.tau, pen))
    if shape & 64:
        corners = [(x - half, y - half), (x + half, y - half), (x + half, y + half), (x - half, y + half)]
        found.append(Line(corners, pen, closed=True))
    return found
