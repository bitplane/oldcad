"""Draws dimensions and arrowheads as FastCAD does, since the file only has the points and the settings."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.fastcad import document as raw
from oldcad.formats.fastcad import tables
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Fill, Line, Text, named
from oldcad.shared import geometry

ALONG, TOLERANCE, SLANTED = 0x10, 0x40, 0x1000  # flags of a dimension: how its text goes, and what it measures
RADIAL, DIAMETER = 0x8000, 0xC000
QUARTERS = 12  # which bits of the flags of an ordinate say how many quarter turns its lines go from the right
MARGIN = 0.4  # around a text, in its heights
MOST_PLACES = 20  # after the point
FILLED, TRIANGLE, OPEN, RIGHT, LEFT, FILLED_RIGHT, FILLED_LEFT, SLASH, RING, DISC, NONE = range(11)


def head(kind, tip, angle, length, height, pen):
    """An arrowhead, whose angle is the way from its tip to the rest of the line."""
    cos, sin, half = math.cos(angle), math.sin(angle), height / 2

    def at(along, across):
        return tip[0] + along * cos - across * sin, tip[1] + along * sin + across * cos

    top, bottom, tail = at(length, half), at(length, -half), at(length, 0)
    if kind == TRIANGLE:
        return [Line([tip, top, bottom], pen, True)]
    if kind == OPEN:
        return [Line([top, tip, bottom], pen)]
    if kind in (RIGHT, LEFT):
        return [Line([tip, bottom if kind == RIGHT else top], pen)]
    if kind == SLASH:
        return [Line([at(-length / 2, -half), at(length / 2, half)], pen)]
    if kind == NONE:
        return []
    fill = Fill(pen.colour)
    if kind in (RING, DISC):
        ring = Ellipse(tip, (length / 2, half), angle, 0, math.tau, pen)
        return [ring if kind == RING else Area([ring], fill, pen)]
    corners = {FILLED_RIGHT: [tip, tail, bottom], FILLED_LEFT: [tip, top, tail]}.get(kind, [tip, top, bottom])
    return [Area([corners], fill, pen)]


def text(letters, fonts, pen):
    """A text, given the numbers in the file, or None if there's nothing to see of it."""
    rows = letters.text.replace("\r", "").rstrip("\n").split("\n")
    if letters.style & raw.DOWN:
        rows = list("".join(rows))  # below each other
    height, stretch = abs(letters.height), abs(letters.stretch)
    if not height or not stretch or not any(row.strip() for row in rows):
        return None
    font = fonts.get(letters.font, "Arial")
    spacing = letters.spacing / 100
    block = (len(rows) - 1) * spacing * height
    column = letters.place % 3
    down = {0: 0, 1: (block + height) / 2, 2: block + height}.get(letters.place // 3, 0)
    if letters.place > 8:
        column, down = 1, block + tables.ABOVE * height
    # The point is on the last line, and a text in the model starts from its first.
    up = block - down
    x, y = letters.position
    cos, sin = math.cos(letters.angle), math.sin(letters.angle)
    length = max(tables.length_of(row, font) for row in rows) * height * stretch
    fixed = font == tables.COURIER
    capital = tables.COURIER_CAPITAL if fixed else tables.CAPITAL
    wide = tables.STEP * (1 - tables.BETWEEN) if fixed else tables.LETTER
    return Text(
        (x - up * sin, y + up * cos),
        "\n".join(rows),
        font,
        capital * height,
        wide * height * stretch,
        letters.angle,
        tables.ITALIC if letters.style & raw.ITALIC else 0,
        ("left", "centre", "right")[column],
        tables.BETWEEN / (1 - tables.BETWEEN) if fixed else 0,
        spacing / capital,
        not fixed,
        underlined=bool(letters.style & raw.UNDERLINED),
        bold=bool(letters.style & raw.BOLD),
        pen=pen,
        length=length,
    )


def dimension(entity, fonts, pen):
    """A dimension, and the lines and texts that it's drawn with."""
    label = raw.label(entity.body)
    values = [label.height, label.arrow_length, label.gap, label.past, label.arrow_height, label.plus, label.minus]
    if not all(abs(value) < raw.FURTHEST for value in values):
        raise FormatError("There's a number that makes no sense in a dimension")
    draw = {raw.LENGTH: _length, raw.ANGLE: _angle, raw.RADIUS: _radius, raw.ORDINATE: _ordinate}[entity.kind]
    return draw(Drawer(label, fonts, pen))


class Drawer:
    def __init__(self, label, fonts, pen):
        self.label = label
        self.fonts = fonts
        self.pen = pen

    def words(self, value, fixed=0, before="", after=""):
        label = self.label
        places = min(label.places, MOST_PLACES)
        number = f"{before}{fixed or value:.{places}f}{after}"
        if label.flags & TOLERANCE:
            plus, minus = f"{label.plus:.{places}f}", f"{label.minus:.{places}f}"
            number += f" ±{plus}" if plus == minus else f" +{plus} -{minus}"
        return f"{label.before}{number}{label.after}"

    def fixed(self, value):
        """What to use in place of the measurement, if somebody typed that."""
        return self.words(value, value) if value else ""

    def text(self, words, position, place=4, angle=0):
        label = self.label
        found = raw.Letters(label.font, position, label.height, 1, angle, tables.LINE * 100, 0, place, words)
        return text(found, self.fonts, self.pen)

    def head(self, tip, angle):
        label = self.label
        return head(label.arrow, tip, angle, label.arrow_length, label.arrow_height, self.pen)

    def line(self, a, b):
        return [Line([a, b], self.pen)] if a != b else []

    def around(self, found, position):
        """The corners of the space that a text in the middle of a line gets."""
        if not found:
            return []
        wide, high = found.length / 2, self.label.height / 2
        margin = MARGIN * self.label.height
        cos, sin = math.cos(found.angle), math.sin(found.angle)
        corners = [(x * (wide + margin), y * (high + margin)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        return [(position[0] + x * cos - y * sin, position[1] + x * sin + y * cos) for x, y in corners]


def towards(point, angle, length):
    return point[0] + length * math.cos(angle), point[1] + length * math.sin(angle)


def way_to(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def outside(points, corners):
    """The parts of a line that aren't in the space for a text."""
    if not corners:
        return [points]
    edges = list(zip(corners, [*corners[1:], corners[0]], strict=True))
    found = []
    for a, b in itertools.pairwise(points):
        cuts = sorted({0, 1, *(place for part in geometry._inside(a, b, edges) for place in _places(a, b, part))})
        for start, end in itertools.pairwise(cuts):
            middle = tuple(p + (q - p) * (start + end) / 2 for p, q in zip(a, b, strict=True))
            if geometry.within(middle, edges):
                continue
            ends = [tuple(p + (q - p) * place for p, q in zip(a, b, strict=True)) for place in (start, end)]
            if found and found[-1][-1] == ends[0]:
                found[-1].append(ends[1])
            else:
                found.append(ends)
    return found


def _places(a, b, part):
    """How far along a line the ends of a part of it are."""
    size = math.dist(a, b)
    return [math.dist(a, end) / size for end in part] if size else []


def _length(self):
    label = self.label
    if len(label.rest) < 34:
        raise FormatError("A dimension ends too soon")
    values = raw.numbers("8f", label.rest, 2)
    fixed = struct.unpack_from("<f", label.rest, 42)[0] if len(label.rest) >= 46 else 0
    first, line, second, line_end = points = [values[place : place + 2] for place in range(0, 8, 2)]
    value = math.dist(line, line_end)
    way = way_to(line, line_end)
    found = []
    for start, end in ((first, line), (second, line_end)):
        if math.dist(start, end) > label.gap:
            up = way_to(start, end)
            found += self.line(towards(start, up, label.gap), towards(end, up, label.past))
    middle = middle_of(line, line_end)
    turn = 0
    if label.flags & ALONG:
        turn = math.remainder(way, math.pi)
        turn = math.pi / 2 if math.isclose(turn, -math.pi / 2) else turn
    words = self.text(self.words(value, fixed), middle, angle=turn)
    found += [Line(part, self.pen) for part in outside([line, line_end], self.around(words, middle))]
    found += self.head(line, way) + self.head(line_end, way + math.pi)
    kind = "aligned" if label.flags & SLANTED else "linear"
    roles = "first", "line", "second", "line end"
    return Dimension(kind, named(roles, points), text=self.fixed(fixed), pen=self.pen), [*found, *filter(None, [words])]


def middle_of(a, b):
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def _angle(self):
    label = self.label
    x, y, radius, start, turn, reach = raw.numbers("6f", label.rest, 6)
    fixed = struct.unpack_from("<f", label.rest, 38)[0] if len(label.rest) >= 42 else 0
    centre, end = (x, y), start + turn
    middle = towards(centre, start + turn / 2, reach)
    said = self.words(math.degrees(abs(turn)), fixed, after="°")
    words = self.text(said, middle)
    steps = 64
    arc = [towards(centre, start + turn * step / steps, radius) for step in range(steps + 1)]
    found = []
    for part in outside(arc, self.around(words, middle)):
        ends = [start + math.remainder(way_to(centre, point) - start - turn / 2, math.tau) + turn / 2
                for point in (part[0], part[-1])]  # fmt: skip
        found.append(Arc(centre, radius, *ends, self.pen))
    way = math.copysign(1, turn)
    # An arrowhead goes straight from its tip to where the arc is one length further.
    lean = label.arrow_length / (2 * radius) if radius else 0
    found += self.head(arc[0], start + way * (math.pi / 2 + lean))
    found += self.head(arc[-1], end - way * (math.pi / 2 + lean))
    points = [centre, arc[0], arc[-1], middle]
    roles = ("corner", "start", "end", "") if turn >= 0 else ("corner", "end", "start", "")
    shape = Dimension("angle", named(roles, points), radius, said if fixed else "", self.pen)
    return shape, [*found, *filter(None, [words])]


def _radius(self):
    label = self.label
    x, y, radius, angle, length = raw.numbers("5f", label.rest, 12)
    (fixed,) = raw.numbers("f", label.rest, 8)
    whole = label.flags & DIAMETER == DIAMETER
    centre, edge = (x, y), towards((x, y), angle, radius)
    tip = towards(edge, angle, length)
    side = 1 if (math.cos(angle) >= 0) == (length >= 0) else -1
    tail = tip[0] + side * label.arrow_length, tip[1]
    words = self.words(radius * 2 if whole else radius, fixed, "Ø" if whole else "R")
    start = tail[0] + side * MARGIN * label.height, tail[1]
    text = self.text(words, start, 3 if side > 0 else 5)
    found = [Line([edge, tip, tail], self.pen), *self.head(edge, angle if length >= 0 else angle + math.pi)]
    kind = "diameter" if whole else "radius"
    said = words if fixed else ""
    shape = Dimension(kind, named(("centre", "edge", ""), [centre, edge, tip]), radius, said, self.pen)
    return shape, [*found, *filter(None, [text])]


def _ordinate(self):
    label = self.label
    count, x, y, reach = raw.numbers("H3f", label.rest)
    values = raw.numbers(f"{2 * count}f", label.rest, 14)
    out = (label.flags >> QUARTERS & 3) * math.pi / 2
    across = out + math.pi / 2  # which way the values go
    found, points = [], [(x, y)]
    turn = math.pi / 2 if label.flags >> QUARTERS & 1 else 0
    for value, away in [(0, reach), *zip(values[::2], values[1::2], strict=True)]:
        end = towards((x, y), across, value)
        start = towards(end, out, -away)
        points.append(start)
        if away > label.gap:
            found += self.line(towards(start, out, label.gap), end)
        # The text is on the far side of the line, and reads from the left or from below.
        place = 3 if label.flags >> QUARTERS & 3 < 2 else 5
        words = self.text(self.words(abs(value)), towards(end, out, MARGIN * label.height), place, turn)
        found += [words] if words else []
    return Dimension("ordinate", named(("origin",), points), pen=self.pen), found


def plain(pen):
    """The pen for the parts of something that are never dashed or wide."""
    return replace(pen, dashes=(), on_paper=False, width=0)
