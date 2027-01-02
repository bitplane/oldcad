"""How CadStd draws its dimensions and arrows, as the file only has their points.

Everything here is in the units of the drawing. A dimension is drawn level, from a place on its line, and then put where
it belongs.
"""

import math
from dataclasses import dataclass, field
from fractions import Fraction

from oldcad.formats.cadstd import letters, tables
from oldcad.model.shapes import Arc, Area, Fill, Line, Pen, Text

_CLOSE = 1e-9
FINEST = 32  # parts of an inch


@dataclass(frozen=True)
class Look:
    """What a whole drawing has for all its dimensions."""

    size: float  # how long one of the units that the tables are in is
    height: float  # of the numbers
    words: int = tables.ACROSS
    head: int = tables.CLOSED
    font: str = letters.FONT
    slant: float = 0
    pen: Pen = field(default_factory=Pen)
    unit: int = tables.MILLIMETRES
    places: tuple = (3, 2, 1)  # how many decimals a length has, and a radius and an angle
    decimal: bool = True  # the angles, which are in degrees, minutes and seconds otherwise


def arrow(tip, angle, look, kind):
    """The head at the end of something that goes away from it at an angle."""
    cos, sin = math.cos(angle), math.sin(angle)
    places = (tables.HEAD, tables.HALF), (0, 0), (tables.HEAD, -tables.HALF)
    points = [(tip[0] + (x * cos - y * sin) * look.size, tip[1] + (x * sin + y * cos) * look.size) for x, y in places]
    if kind == tables.FILLED:
        return Area([points], Fill(look.pen.colour), look.pen)
    return Line(points, look.pen, closed=kind != tables.OPEN)


def _head(tip, angle, look):
    """What's at the end of a dimension that goes away from it at an angle."""
    if look.head != tables.SLASHES:
        return arrow(tip, angle, look, look.head)
    long = math.sqrt(2) * tables.SLASH * look.size
    x, y = long * math.cos(angle + math.pi / 4), long * math.sin(angle + math.pi / 4)
    return Line([(tip[0] - x, tip[1] - y), (tip[0] + x, tip[1] + y)], look.pen)


def direction(points, way):
    """Which way a dimension measures, from its first point to its second."""
    (ax, ay), (bx, by) = points[:2]
    if way == 1:
        return 0 if bx >= ax else math.pi
    if way == 2:
        return math.pi / 2 if by >= ay else -math.pi / 2
    return math.atan2(by - ay, bx - ax)


def readable(angle):
    """The way that a text goes along a line. An upright one is read from the right."""
    angle = math.remainder(angle, math.tau)
    return angle if -math.pi / 2 + 1e-6 < angle <= math.pi / 2 + 1e-6 else math.remainder(angle + math.pi, math.tau)


def line_of(points, angle):
    """The two ends of the line of a dimension."""
    cos, sin = math.cos(angle), math.sin(angle)
    x, y = points[2]
    found = []
    for a, b in points[:2]:
        along = (a - x) * cos + (b - y) * sin
        found.append((x + along * cos, y + along * sin))
    return found


def length(points, way):
    """What a dimension measures."""
    return math.dist(*line_of(points, direction(points, way)))


def dimension(points, way, long, look):
    """The lines, arrows and text of a dimension that says how long something is."""
    size, angle = look.size, direction(points, way)
    ends = line_of(points, angle)
    said = written(long, look)
    shapes = [_up(point, end, look) for point, end in zip(points[:2], ends, strict=True)]
    shapes = [shape for shape in shapes if shape]
    cos, sin = math.cos(angle), math.sin(angle)
    start, long = ends[0], math.dist(*ends)

    def at(along):
        return start[0] + along * cos, start[1] + along * sin

    turned = 0 if look.words == tables.ACROSS else readable(angle)
    wide, high = letters.length(said) * look.height, look.height
    # How far the number goes each way along the line.
    half = wide / 2 + tables.AROUND * size
    if look.words == tables.ACROSS:
        half = _cut(wide, high, angle, size)
    x, y = points[2]
    middle = (x - start[0]) * cos + (y - start[1]) * sin
    above = look.words == tables.ABOVE
    room = min(middle - half, long - middle - half)  # between the number and the nearer end
    head, tail = tables.HEAD * size, tables.TAIL * size
    inward = long < 2 * head if above else room < tail  # the arrows are outside and point in
    lines = [(-tail, 0), (long, long + tail)] if inward else []  # from how far along the line to where
    if room >= -_CLOSE:
        if above or not inward:
            lines += [(0, long)] if above else [(0, middle - half), (middle + half, long)]
    elif above:
        last, reach = middle > long / 2 + _CLOSE, wide / 2 + head
        middle = max(middle, long + reach) if last else min(middle, -reach)
        lines += [(0, long), (long, middle + wide / 2) if last else (middle - wide / 2, 0)]
    elif middle > long / 2 + _CLOSE:
        middle = max(middle, long + tail + half)
        lines = [(-tail, 0), (long, middle - half)]
    else:
        middle = min(middle, -tail - half)
        lines = [(middle + half, 0), (long, long + tail)]
    shapes += [Line([at(a), at(b)], look.pen) for a, b in lines if b - a > _CLOSE]
    for end, out in zip(ends, (angle + math.pi, angle), strict=True):
        shapes.append(_head(end, out if inward else out + math.pi, look))
    shapes.append(_number(at(middle), said, turned, high if above else 0, wide, look))
    return shapes


def _cut(wide, high, angle, size):
    """How far a level number goes each way along a line through its middle, with the space round it."""
    sides = (wide / 2, math.cos(angle)), (high / 2, math.sin(angle))
    return min((side + tables.AROUND * size) / abs(part) if abs(part) > _CLOSE else math.inf for side, part in sides)


def round_dimension(points, diameter, size_of, look):
    """The cross, line, arrow and text of a radius or a diameter. It says the radius if it's inside the circle."""
    size, high = look.size, look.height
    centre, edge, place = points[:3]
    radius, away = math.dist(centre, edge), math.dist(centre, place)
    angle = math.atan2(place[1] - centre[1], place[0] - centre[0])
    cos, sin = math.cos(angle), math.sin(angle)

    def at(along):
        return centre[0] + along * cos, centre[1] + along * sin

    inside = away < radius
    diameter = diameter and not inside
    said = written(size_of * (2 if diameter else 1), look, 1)
    if diameter or look.unit not in tables.IN_INCHES:
        said = f"{letters.DIAMETER if diameter else 'R'} {said}"
    else:
        said = f"{said} R"
    wide, start = letters.length(said) * high, tables.FROM_CENTRE * size
    before = radius + 1 if diameter else start  # which side of the circle its line comes from
    if inside:
        shapes = []
        turned = 0 if look.words == tables.ACROSS else readable(angle)
        half = wide / 2 + tables.AROUND * size
        if look.words == tables.ACROSS:
            half = _cut(wide, high, angle, size)
        lines = [[at(start), at(away - half)], [at(away + half), at(radius)]]
        if look.words == tables.ABOVE:
            lines = [[at(start), at(radius)]]
        else:
            before = away + half
        shapes.append(_number(place, said, turned, high if look.words == tables.ABOVE else 0, wide, look))
    else:
        side = -1 if cos < -_CLOSE else 1
        end = place[0] + side * tables.TAIL * size, place[1]
        lines = [[at(radius if diameter else start), place, end]]
        middle = end[0] + side * (tables.AROUND * size + wide / 2), end[1]
        shapes = [_number(middle, said, 0, 0, wide, look)]
    shapes += [Line(points, look.pen) for points in lines]
    head = tables.FILLED if look.head == tables.SLASHES else look.head
    shapes.append(arrow(at(radius), angle if before > radius else angle + math.pi, look, head))
    (x, y), arm = centre, tables.GAP * size
    return [Line([(x - arm, y), (x + arm, y)], look.pen), Line([(x, y - arm), (x, y + arm)], look.pen), *shapes]


def corner(points):
    """An angle from its four points: where it starts, how far it turns, and where its number is from the start.

    It's on the other side of the corner if the number is there.
    """
    (x, y), *others = points[:4]
    first, second, place = (math.atan2(b - y, a - x) for a, b in others)
    turn, number = (second - first) % math.tau, (place - first) % math.tau
    if number > turn:
        other = (number - math.pi) % math.tau
        ends = [min(value - turn, math.tau - value) for value in (number, other)]
        if other <= turn or ends[1] < ends[0]:
            first, number = first + math.pi, other
    return first, turn, number - math.tau if number > turn and math.tau - number < number - turn else number


def angle_dimension(points, measured, look):
    """The sides, arc, arrows and text of a dimension that says how big an angle is."""
    size, high = look.size, look.height
    centre, *ends, place = points[:4]
    first, turn, number = corner(points)
    radius = math.dist(centre, place)
    said = degrees(measured, look)
    wide = letters.length(said) * high
    flipped = math.cos(first - math.atan2(ends[0][1] - centre[1], ends[0][0] - centre[0])) < 0
    shapes = []
    for end, angle in zip(ends, (first, first + turn), strict=True):
        start = 0 if flipped else math.dist(centre, end)
        if radius > start:
            cos, sin = math.cos(angle), math.sin(angle)
            near, far = start + tables.GAP * size, radius + tables.BEYOND * size
            shapes.append(Line([(centre[0] + along * cos, centre[1] + along * sin) for along in (near, far)], look.pen))
    half = math.atan(_cut(wide, high, first + number + math.pi / 2, size) / radius) if radius else 0
    arcs = [(0, number - half), (number + half, turn)]
    if not 0 <= number <= turn:
        arcs = [(number + half, turn)] if number < 0 else [(0, number - half)]
    shapes += [Arc(centre, radius, first + a, first + b, look.pen) for a, b in arcs if b > a]
    for angle, way in ((first, 1), (first + turn, -1)):
        tip = centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)
        shapes.append(_head(tip, angle + way * math.pi / 2, look))
    shapes.append(_number(place, said, 0, 0, wide, look))
    return shapes


def _up(point, end, look):
    """The line from close to what's measured to a bit past the end of the other."""
    long = math.dist(point, end)
    if not long:
        return None
    size = look.size
    cos, sin = (end[0] - point[0]) / long, (end[1] - point[1]) / long
    near, far = tables.GAP * size, long + tables.BEYOND * size
    return Line(
        [(point[0] + cos * near, point[1] + sin * near), (point[0] + cos * far, point[1] + sin * far)], look.pen
    )


def _number(middle, said, angle, up, wide, look):
    """A text round a place, or above it."""
    cos, sin = math.cos(angle), math.sin(angle)
    x, y = -wide / 2, up - look.height / 2
    place = middle[0] + x * cos - y * sin, middle[1] + x * sin + y * cos
    return text(place, said, look.height, angle, look)


def text(place, said, height, angle, look):
    length = letters.KNOWN[look.font].starts(said)[1] / letters.CAPITAL * height
    width = height * letters.WIDE / letters.CAPITAL
    return Text(place, said, look.font, height, width, angle, look.slant, pen=look.pen, length=length)


# The numbers.


def written(value, look, places=0):
    """What a dimension says for a length, in the drawing's unit."""
    if look.unit in (tables.FEET_AND_INCHES, tables.FRACTIONS):
        feet, inches = 0, math.floor(value * FINEST + 0.5)
        if look.unit == tables.FEET_AND_INCHES:
            feet, inches = divmod(inches, 12 * FINEST)
        whole, part = divmod(inches, FINEST)
        part = str(Fraction(part, FINEST)) if part else ""
        said = [f"{feet}'"] if feet else []
        said += [str(whole)] if whole or not feet and not part else []
        said += [part] if part else []
        return "-".join(said) + ('"' if whole or part or not feet else "")
    return decimal(value, look.places[places]) + ("'" if look.unit == tables.FEET else "")


def decimal(value, places):
    """A number with so many decimals, and nothing in front of them if it's less than 1."""
    ten = 10**places
    said = f"{math.floor(value * ten + 0.5 + 1e-7) / ten:.{places}f}"
    return said[1:] if said.startswith("0.") else said


def degrees(angle, look):
    """What a dimension says for an angle."""
    if look.decimal:
        return decimal(math.degrees(angle), look.places[2]) + "°"
    whole, rest = divmod(math.degrees(angle) + 1e-9, 1)
    minutes, rest = divmod(rest * 60, 1)
    seconds = math.floor(rest * 60 + 0.5)  # which can be 60
    return f"{whole:.0f}°" + (f"{minutes:.0f}'" if minutes or seconds else "") + (f'{seconds}"' if seconds else "")
