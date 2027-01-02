"""What JIL2D draws for a dimension, and how it writes the number.

The file has what's measured, a place, and how to write the number. All the sizes are the program's own, in inches on
paper.
"""

import math
import re
import struct

from oldcad.formats.jil2d import letters
from oldcad.model.shapes import Line, Pen, Text
from oldcad.shared.dimensions import towards, way_to

SLOPING, LEVEL, UPRIGHT, RADIUS, RADIUS_INSIDE, DIAMETER, DIAMETER_INSIDE, ANGLE = range(8)
STRAIGHT, ACROSS = (SLOPING, LEVEL, UPRIGHT), (DIAMETER, DIAMETER_INSIDE)
HEIGHT = 3 / 16  # of the letters
ROW = 1.5  # heights from one row of a text to the next
ARROW = 0.2  # how long one is. It's a third of that wide
INNER = 0.8, 0.08  # how long the arrow inside that one is, and half as wide, compared with that
GAP, PAST = 0.05, 0.1  # between what's measured and the line from there, and how far that goes on past the other
TAIL = 0.3  # how long the lines of arrows from outside are
ROOM = 2.5  # heights that there has to be for the arrows, besides the text
LANDING = 1, 0.5  # heights that the level end of a line to a text is long, and the gap after that
FINEST = 32  # parts of an inch
MILLIMETRES = 25.4
FIELD = re.compile(r"#:([^:\s]*):?|#+(?:\.(#*))?")
SUM = re.compile(r"\s*(-?\d*\.?\d+|dimval)\s*(?:([*/+-])\s*(-?\d*\.?\d+|dimval)\s*)?")


def single(value):
    """The nearest number of those that the program works with, which have about 7 figures."""
    try:
        return struct.unpack(">f", struct.pack(">f", value))[0]
    except (OverflowError, ValueError):
        return value


def measured(kind, points):
    """The number that a dimension shows, in the drawing's unit or degrees."""
    points = [tuple(map(single, point[:2])) for point in points]
    (ax, ay), (bx, by) = points[:2]
    if kind == LEVEL:
        return abs(bx - ax)
    if kind == UPRIGHT:
        return abs(by - ay)
    if kind == ANGLE:
        turn = way_to(points[1], points[2]) - way_to(points[1], points[0])
        return abs(math.degrees(math.remainder(turn, math.tau)))
    return math.dist((ax, ay), (bx, by)) * (2 if kind in ACROSS else 1)


def number(value, places):
    """A number with some decimals. The program leaves out a zero before the point, unless there's nothing else."""
    text = f"{value:.{places}f}"
    return text if not value else re.sub(r"^(-?)0\.", r"\1.", text)


def fraction(value):
    """Inches with the nearest part of one. If that's a whole inch, the program forgets it."""
    whole = int(value)
    part = round((value - whole) * FINEST) % FINEST
    if not part:
        return str(whole)
    below = FINEST // math.gcd(part, FINEST)
    text = f"{part * below // FINEST}/{below}"
    return f"{whole} {text}" if whole else text


def _feet(value):
    inches = fraction(value % 12)
    return int(value / 12), f"0 {inches}" if value % 12 < 1 and "/" in inches else inches


NAMED = {
    "frac": fraction,
    "ft-in": lambda value: "{} FT - {} IN".format(*_feet(value)),
    "'\"": lambda value: "{}' {}\"".format(*_feet(value)),
    "in2mm": lambda value: number(value * MILLIMETRES, 2) + "mm",
    "mm2in": lambda value: number(value / MILLIMETRES, 3) + "in",
    "in2dual": lambda value: f" {number(value, 3)} \n[{number(value * MILLIMETRES, 1)}mm]",
    "mm2dual": lambda value: f" {number(value, 1)} \n[{number(value / MILLIMETRES, 3)}in]",
}


def _worked_out(text, value):
    """A sum with the measurement in it. The program makes nothing of names that it doesn't know."""
    found = SUM.fullmatch(text)
    if not found:
        return 0
    first, sign, second = found.groups()
    first, second = (value if part == "dimval" else float(part or 0) for part in (first, second))
    if sign == "/":
        return first / second if second else 0
    return {None: first, "*": first * second, "+": first + second, "-": first - second}[sign]


def written(words, value):
    """What a dimension says, for how its number is written. Without a place for one it comes at the end."""
    found = FIELD.search(words)
    if not found:
        return words + number(value, 6)
    name, places = found.groups()
    if name is None:
        said = number(value, len(places) if places else 6)
    else:
        said = NAMED[name](value) if name in NAMED else number(_worked_out(name, value), 2)
    return words[: found.start()] + said + words[found.end() :]


def size_of(said, high):
    """How wide and high a text is, with the gap after its last letter."""
    rows = said.split("\n")
    return max(map(len, rows)) * high, high * (1 + ROW * (len(rows) - 1))


def dot(point, way):
    """How far along a direction something is."""
    return point[0] * math.cos(way) + point[1] * math.sin(way)


def draw(kind, points, said, scale=1, pen=None):
    """The lines and the text of a dimension. `scale` is how long an inch on paper is in the drawing."""
    drawer = _Drawer(said, scale, pen or Pen())
    points = [tuple(point[:2]) for point in points]
    if kind in STRAIGHT:
        drawer.straight(kind, *points[:3])
    elif kind == ANGLE:
        drawer.angle(*points[:4])
    else:
        drawer.round(kind, *points[:3])
    return drawer.found


def arrow(tip, way, size, pen):
    """The program's own arrow, which is the figure with that name. Its body goes on from the tip in the direction."""
    found = []
    for long, half in ((1, 1 / 6), INNER):
        back = towards(tip, way, size * long)
        sides = [towards(back, way + turn, size * half) for turn in (math.pi / 2, -math.pi / 2)]
        found.append(Line([tip, *sides], pen, closed=True))
    return found


class _Drawer:
    def __init__(self, said, scale, pen):
        self.found, self.said, self.scale, self.pen = [], said, scale, pen
        self.high = HEIGHT * scale
        # Only the first row counts for where the text goes.
        self.size = size_of(said.split("\n")[0], self.high)

    def line(self, *points):
        if any(math.dist(points[0], point) > 1e-9 * self.scale for point in points[1:]):
            self.found.append(Line(list(points), self.pen))

    def arrow(self, tip, way):
        self.found += arrow(tip, way, ARROW * self.scale, self.pen)

    def text(self, middle):
        """The text with its middle at a place. It's always level."""
        if not self.said.strip():
            return
        rows = self.said.split("\n")
        place = middle[0] - self.size[0] / 2, middle[1] - self.high / 2
        self.found.append(text(self.said, place, self.high, max(map(len, rows)), self.pen))

    def extension(self, point, tip):
        """The line from what's measured to the end of a dimension line, and past that."""
        far = math.dist(point, tip)
        if far > GAP * self.scale:
            way = way_to(point, tip)
            self.line(towards(point, way, GAP * self.scale), towards(tip, way, PAST * self.scale))

    def straight(self, kind, first, second, on):
        way = {LEVEL: 0, UPRIGHT: math.pi / 2}.get(kind, way_to(first, second))
        cos, sin = math.cos(way), math.sin(way)
        tips = []
        for point in (first, second):
            away = (on[1] - point[1]) * cos - (on[0] - point[0]) * sin
            tips.append((point[0] - away * sin, point[1] + away * cos))
            self.extension(point, tips[-1])
        start, end = tips
        long = math.dist(start, end)
        if not long:
            return
        way = way_to(start, end)
        wide, high = self.size
        room = high if kind == UPRIGHT else wide
        half = (room + self.high) / 2
        if long >= 2 * half + ROOM * self.high:
            middle = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
            self.line(start, towards(middle, way, -half))
            self.line(towards(middle, way, half), end)
            self.arrow(start, way)
            self.arrow(end, way + math.pi)
            self.text(middle)
            return
        for tip, out in ((start, way + math.pi), (end, way)):
            self.line(tip, towards(tip, out, TAIL * self.scale))
            self.arrow(tip, out)
        self.text(towards(start, way, -TAIL * self.scale - (self.high if kind == UPRIGHT else wide / 2)))

    def round(self, kind, centre, rim, label):
        """A radius or diameter, whose line points from the centre to its text."""
        radius, way = math.dist(centre, rim), way_to(centre, label)
        # The arrow of a radius is on the side that the point on the circle is. A diameter's goes to its text.
        back = kind not in ACROSS and abs(math.remainder(way_to(centre, rim) - way, math.tau)) > math.pi / 2
        out = way + math.pi * back
        edge, far = towards(centre, out, radius), towards(centre, out, -radius)
        side = 1 if label[0] > centre[0] else -1
        end = label[0] + side * LANDING[0] * self.high, label[1]
        inside = kind in (RADIUS_INSIDE, DIAMETER_INSIDE)
        others = {DIAMETER_INSIDE: (far,), RADIUS_INSIDE: (centre,)}.get(kind, ())
        places = sorted((edge, label, *others), key=lambda point: dot(point, way))
        self.line(places[0], places[-1])
        self.line(label, end)
        self.arrow(edge, out + math.pi * inside)
        if kind == DIAMETER_INSIDE:
            self.arrow(far, out)
        self.text((end[0] + side * (LANDING[1] * self.high + self.size[0] / 2), label[1]))

    def angle(self, first, corner, second, label):
        """An angle, which has arrows and no arc. They're outside if the sides go round anticlockwise."""
        radius = math.dist(corner, label)
        for side, turn in ((first, -1), (second, 1)):
            way, long = way_to(corner, side), math.dist(corner, side)
            tip = towards(corner, way, radius)
            if radius > long + GAP * self.scale:
                start = towards(corner, way, long + GAP * self.scale)
                self.line(start, towards(tip, way, PAST * self.scale))
            self.arrow(tip, way + turn * math.pi / 2)
        self.text(label)


def text(said, place, high, longest, pen, angle=0, **more):
    """A text with the program's letters, whose lines are as far apart as it puts them."""
    wide = high * letters.WIDTH / letters.HEIGHT
    look = {"proportional": False, "line_spacing": ROW, "length": (longest - 1) * high + wide, "pen": pen}
    return Text(tuple(place), said, letters.FONT, high, wide, angle, **look | more)
