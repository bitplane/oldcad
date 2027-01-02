"""How the program draws a dimension, which it only keeps the measurement of."""

import math
from dataclasses import dataclass

from oldcad.formats.tigercad import tables
from oldcad.model.shapes import Arc, Colour, Line, Pen, Text

COLOUR = Colour(tables.PALETTE.index(tables.MEASURES), tables.MEASURES)
KINDS = "linear", "radius", "diameter", "angle"
ROUND = "centre", "towards", "", ""
ROLES = {
    "linear": ("first", "second", "line", "way"),
    "radius": ROUND,
    "diameter": ROUND,
    "angle": ("corner", "", "start", "end"),
}


@dataclass(frozen=True)
class Style:
    """What a dimension from this program has besides its points.

    They start with the two points measured, the label, and one more that says which way to
    measure. For a circle they're its centre, the label, and the ends of the part of it that
    there is. For an angle they're the corner, the label, and the ends of the arc.
    """

    arrow: float  # how long its arrows are, and how tall its text is
    added: str = ""  # which comes after the number


def number(value):
    """A number as the program writes it."""
    return f"{value:.3f}".rstrip("0").rstrip(".")


def text_of(shape):
    """What it says."""
    points, text = shape.places, ""
    if shape.kind == "linear":
        cos, sin = _direction(points)
        (ax, ay), (bx, by) = points[:2]
        text = number(abs((bx - ax) * cos + (by - ay) * sin))
    elif shape.kind == "radius":
        text = f"R {number(shape.radius)}"
    elif shape.kind == "diameter":
        text = f"{number(2 * shape.radius)} DIA."
    else:
        text = number(math.degrees(turn_of(points)[1]))
    return f"{text} {shape.style.added}".rstrip()


def turn_of(points):
    """Where the arc of a dimension starts, and how far it goes."""
    (x, y), _, start, end = points
    first, last = (math.atan2(point[1] - y, point[0] - x) for point in (start, end))
    return first % math.tau, (last - first) % math.tau or math.tau


def _direction(points):
    (x, y), way = points[0], points[3]
    length = math.dist((x, y), way)
    return ((way[0] - x) / length, (way[1] - y) / length) if length else (1, 0)


def drawn(shape):
    """The lines, arrows and text of a dimension."""
    return {"linear": _linear, "angle": _angle}.get(shape.kind, _round)(shape, _Parts(shape))


class _Parts:
    def __init__(self, shape):
        self.arrow = shape.style.arrow
        self.pen = Pen(tables.WEIGHTS[0], colour=COLOUR)
        self.height = tables.CAPITAL * self.arrow
        self.width = tables.width_of(self.height)
        self.text = text_of(shape)
        self.length = tables.length_of(self.text) * self.width

    def line(self, start, end, ends=("", "")):
        return Line([start, end], self.pen, ends=ends, end_sizes=tuple(self.arrow if end else 0 for end in ends))

    def label(self, place, angle):
        """The text at a place, and the way that it goes, which is never upside down."""
        angle = _upright(angle)
        up = tables.BELOW * self.arrow
        x, y = place[0] - math.sin(angle) * up, place[1] + math.cos(angle) * up
        look = Pen(colour=COLOUR)
        return Text((x, y), self.text, "Arial", self.height, self.width, angle, pen=look, length=self.length)


def _upright(angle):
    angle = math.remainder(angle, math.tau)
    if angle > math.pi / 2 + 1e-9:
        return angle - math.pi
    return angle + math.pi if angle <= -math.pi / 2 + 1e-9 else angle


def _linear(shape, parts):
    angle = _upright(math.atan2(*_direction(shape.places)[::-1]))
    cos, sin = math.cos(angle), math.sin(angle)

    def at(along, up):
        return along * cos - up * sin, along * sin + up * cos

    a, b, label = ((x * cos + y * sin, y * cos - x * sin) for x, y in shape.places[:3])
    level = label[1]
    found = []
    for along, up in (a, b):
        gap = math.copysign(tables.GAP * parts.arrow, level - up)
        if abs(level - up) > abs(gap):
            found.append(parts.line(at(along, up + gap), at(along, level + gap)))
    (low, high), start = sorted((a[0], b[0])), label[0]
    tail = tables.TAIL * parts.arrow
    if low <= start <= high:
        found.append(parts.line(at(low, level), at(high, level), ("arrow", "arrow")))
    else:
        left = low - tail if start > high else min(start, low - tail)
        right = high + tail if start < low else max(start + parts.length, high + tail)
        found.append(parts.line(at(left, level), at(low, level), ("", "arrow")))
        found.append(parts.line(at(high, level), at(right, level), ("arrow", "")))
    return [*found, parts.label(shape.places[2], angle)]


def _round(shape, parts):
    centre, label = shape.places[:2]
    away, angle = math.dist(centre, label), math.atan2(label[1] - centre[1], label[0] - centre[0])

    def at(length):
        return centre[0] + length * math.cos(angle), centre[1] + length * math.sin(angle)

    outward = math.cos(angle - _upright(angle)) > 0
    ends = sorted((away, away + (parts.length if outward else -parts.length)))
    radius = shape.radius
    if away < radius:
        found = [parts.line(at(min(ends[0], radius)), at(radius), ("", "arrow"))]
    else:
        found = [parts.line(at(radius), at(max(ends[1], radius)), ("arrow", ""))]
        tail = tables.TAIL * parts.arrow
        if tail < radius:
            found.insert(0, parts.line(at(radius - tail), at(radius)))
    return [*found, parts.label(label, angle)]


def _angle(shape, parts):
    centre, label = shape.places[:2]
    radius = shape.radius
    start, turn = turn_of(shape.places)
    place = math.atan2(label[1] - centre[1], label[0] - centre[0])
    # The middle of the text is at the label, where the others start there.
    angle = _upright(place - math.pi / 2)
    cos, sin, half = math.cos(angle), math.sin(angle), parts.length / 2
    # If it's outside the arc, it goes up until the ends of it are clear.
    outside = math.cos(angle + math.pi / 2 - place) > 0
    up = radius - math.sqrt(max(0, radius**2 - half**2)) if outside else 0
    text = parts.label((label[0] - cos * half - sin * up, label[1] - sin * half + cos * up), angle)
    if not radius:
        return [text]

    def arc(first, last, ends):
        sizes = tuple(parts.arrow if end else 0 for end in ends)
        return Arc(centre, radius, first, last, parts.pen, ends=ends, end_sizes=sizes)

    after = (place - start) % math.tau
    if after <= turn:
        found = [arc(start, start + turn, ("arrow", "arrow"))]
    else:
        # The arc goes on to the label from whichever end is nearer.
        tail, reach = (min(1, length / radius) for length in (tables.TAIL * parts.arrow, parts.length / 2))
        before, more = math.tau - after, after - turn
        first = start - (max(tail, before + reach) if before < more else tail)
        last = start + turn + (tail if before < more else max(tail, more + reach))
        found = [
            arc(first, start, ("", "arrow")),
            arc(start, start + turn, ("", "")),
            arc(start + turn, last, ("arrow", "")),
        ]
    return [*found, text]
