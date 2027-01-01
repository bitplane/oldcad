"""Works out what dimensions and the ends of lines look like, as the program doesn't write that. All in millimetres."""

import math

from oldcad.errors import FormatError
from oldcad.formats.malzkassner import document as raw
from oldcad.formats.malzkassner import tables
from oldcad.model.shapes import Arc, Area, Fill, Line, Pen, Text

DISTANCE, RADIUS, DIAMETER, ANGLE, ARC = "DimDist", "DimRad", "DimDia", "DimAngle", "DimArc"
KINDS = DISTANCE, RADIUS, DIAMETER, ANGLE, ARC
SETTINGS = 18  # numbers after the sizes of the text
BEYOND = 1  # how much further than the dimension line the lines from the ends go
OVER = 0.4  # how far over the line the text is, in sizes of that
UPPER = 0.6  # how far over the text the upper tolerance is
GAP = 0.25  # between the text and the tolerances
ARCH = 1.2  # how high the line over the length of an arc is


def _along(point, way, length):
    return point[0] + way[0] * length, point[1] + way[1] * length


def _across(way):
    return -way[1], way[0]


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def _from(a, b):
    return b[0] - a[0], b[1] - a[1]


def _way(a, b):
    """Which way it is from one point to another, or to the right if they're the same."""
    x, y = _from(a, b)
    length = math.hypot(x, y)
    return (x / length, y / length) if length else (1, 0)


def _crossing(a, a_end, b, b_end):
    """Where two lines would meet, or None if they're parallel."""
    one, other = _from(a, a_end), _from(b, b_end)
    size = one[0] * other[1] - one[1] * other[0]
    if abs(size) <= 1e-12 * math.hypot(*one) * math.hypot(*other):
        return None
    x, y = _from(a, b)
    return _along(a, one, (x * other[1] - y * other[0]) / size)


def _turned(angle):
    return math.cos(angle), math.sin(angle)


def _readable(way):
    """A way to write in, that isn't upside down."""
    x, y = way
    return (-x, -y) if x < -1e-9 or abs(x) <= 1e-9 and y < 0 else (x, y)


class Lettering:
    """A font at a size, given by how long and which way its letters go across and up."""

    def __init__(self, font, colour, across, up):
        _, flags, weight, name = (*font, *[""] * 4)[:4]
        flags = raw.whole(flags)
        self.name = raw.letters(name)
        self.bold = raw.number(weight) >= tables.BOLD
        self.underlined = bool(flags & tables.UNDERLINED)
        self.italic = bool(flags & tables.ITALIC)
        self.pen = Pen(colour=colour)
        self.across, self.up = across, up

    def text(self, place, words, align="left", spacing=0, between=1):
        wide = math.hypot(*self.across)
        size = self.across[0] * self.up[1] - self.across[1] * self.up[0]
        if not words.strip() or not wide or abs(size) < 1e-9 * wide * wide:
            return None
        lean = _dot(self.across, self.up) / abs(size)
        longest = max(tables.length_of(row) + spacing * max(0, len(row) - 1) for row in words.split("\n"))
        return Text(
            tuple(place),
            words,
            self.name,
            abs(size) / wide * tables.CAPITAL,
            wide * tables.LETTER,
            math.atan2(self.across[1], self.across[0]),
            math.atan(lean + (math.tan(tables.LEAN) if self.italic else 0)),
            align,
            letter_spacing=spacing / tables.LETTER,
            line_spacing=between / tables.CAPITAL,
            mirrored=size < 0,
            underlined=self.underlined and tables.even(self.across, self.up),
            bold=self.bold,
            pen=self.pen,
            length=max(0, longest * wide),
        )


def _head(tip, back, kind, size, pen):
    """An arrow or another sign, given the way from its tip to its tail."""
    plain = Pen(width=pen.width, on_paper=True, colour=pen.colour)
    angle, head = math.atan2(back[1], back[0]), size * tables.HEAD
    if kind in (tables.ARROW, tables.HOLLOW, tables.OPEN):
        half = tables.WIDE if kind == tables.OPEN else tables.SHARP
        sides = [_along(tip, _turned(angle + turn), head) for turn in (half, -half)]
        if kind == tables.OPEN:
            return [Line([sides[0], tip, sides[1]], plain)]
        corners = [tip, *sides]
        return [Area([corners], Fill(pen.colour), plain) if kind == tables.ARROW else Line(corners, plain, closed=True)]
    if kind == tables.SLASH:
        way = _turned(angle + math.pi / 4)
        return [Line([_along(tip, way, -size * tables.STROKE), _along(tip, way, size * tables.STROKE)], plain)]
    if kind == tables.DOT:
        return [Area([Arc(tip, size * tables.DOT_SIZE, 0, math.tau, plain)], Fill(pen.colour), plain)]
    if kind == tables.CIRCLE:
        return [Arc(tip, size * tables.CIRCLE_SIZE, 0, math.tau, plain)]
    return []


def _outside(sides, length, size):
    """Which arrowheads are outside the line, and how much longer that makes each end."""
    short = length < tables.TAIL * tables.HEAD * size * (1 - 1e-9)
    found = []
    for kind, side in sides:
        out = kind != tables.NOTHING and (side == tables.OUTSIDE or side == tables.AUTOMATIC and short)
        found.append((kind, out, tables.TAIL * tables.HEAD * size if out else 0))
    return found


def _sides(fields):
    first, one, second, other = (raw.whole(field) for field in (*fields, *[""] * 4)[:4])
    return (first, one), (second, other)


def ends(points, fields, pen):
    """A line with what's on its ends, and how far that makes it go."""
    size = max(pen.width, tables.THINNEST)
    length = sum(map(math.dist, points, points[1:]))
    points, found = list(points), []
    for place, (kind, out, more) in zip((0, -1), _outside(_sides(fields), length, size), strict=True):
        tip = points[place]
        back = _way(tip, points[1 if place == 0 else -2])
        if out:
            back = -back[0], -back[1]
            points[place] = _along(tip, back, more)
        found += _head(tip, back, kind, size, pen)
    return Line(points, pen), found


def arc_ends(arc, fields, pen):
    """The same for an arc."""
    size = max(pen.width, tables.THINNEST)
    start, end, found = arc.start, arc.end, []
    turn = 1 if end >= start else -1
    length = abs(end - start) * arc.radius
    for last, (kind, out, more) in enumerate(_outside(_sides(fields), length, size)):
        angle = arc.end if last else arc.start
        tip = _along(arc.centre, _turned(angle), arc.radius)
        # The tail is further along the arc, but it's drawn as if that was straight there.
        side = turn * (-1 if last else 1) * (-1 if out else 1)
        back = _across(_turned(angle))
        back = back[0] * side, back[1] * side
        if arc.radius and more:
            more = turn * min(more / arc.radius, math.pi / 2)
            start, end = (start, end + more) if last else (start - more, end)
        found += _head(tip, back, kind, size, pen)
    return Arc(arc.centre, arc.radius, start, end, pen), found


class Measure:
    """A dimension. What it measures comes from the points in the file, and so do its lines and its text."""

    def __init__(self, kind, parts, pen, colour):
        self.kind, self.parts, self.pen, self.colour = kind, parts, pen, colour
        self.points = parts.points
        settings = [raw.number(field) for field in parts.style[14 : 14 + SETTINGS]]
        if len(settings) < SETTINGS or len(self.points) < (6 if kind in (RADIUS, DIAMETER) else 7):
            raise FormatError("A dimension is cut short")
        self.settings = settings
        self.sides = _sides(parts.style[19:23])
        self.first, self.second = bool(settings[9]), bool(settings[10])  # whether it has the lines from the ends
        self.size, self.small = (abs(raw.number(field)) for field in parts.style[9:11])
        self.spacing = raw.number(parts.style[11])

    @property
    def text(self):
        return "".join(self.parts.texts[:3])

    def snapped(self, length):
        """How far away the program puts a line. It can keep to steps of a size."""
        step = self.settings[15]
        if self.settings[14] not in (1, 2):
            return length
        return round(length / step) * step if step else 0

    def line(self):
        """The ends of a straight dimension line, and where the lines to it start."""
        if self.kind == DISTANCE:
            a, b = self.points[:2]
            place = self.points[3]
            way = _way(a, b)
            up = _across(way)
            away = self.snapped(_dot(_from(a, place), up))
            slope = _way(a, place)
            if self.settings[13] == 1 and abs(_dot(slope, up)) > 1e-6:
                # The lines from the ends lean.
                along = away / _dot(slope, up)
                return _along(a, slope, along), _along(b, slope, along), a, b
            one, other = _along(a, up, away), _along(b, up, away)
            if self.settings[13] == 2:
                # Only one half of it is there, as far as somebody pointed.
                other = _along(one, way, _dot(_from(a, self.points[4]), way))
                b = None
            return one, other, a, b
        centre, edge, to, place = self.points[:4]
        radius = math.dist(centre, edge)
        way = _way(centre, to if self.settings[12] else edge)
        if self.kind == RADIUS:
            start = {1: -radius, 2: radius}.get(self.settings[13], 0)
            end = _dot(_from(centre, place), way)
            if abs(end - start) < 1e-9 * max(radius, 1):
                end = 0 if start else radius
            return _along(centre, way, start), _along(centre, way, end), None, None
        up = _across(way)
        far, near = _along(centre, way, radius), _along(centre, way, -radius)
        if self.settings[13] == 2:
            return far, _along(centre, way, _dot(_from(centre, place), way)), None, None
        away = self.snapped(_dot(_from(centre, place), up))
        return _along(near, up, away), _along(far, up, away), near, far

    def arc(self):
        """The middle, radius and two angles of an arc with a dimension, and where the lines to it start."""
        if self.kind == ANGLE:
            a, a_end, b, b_end, place = self.points[:5]
            centre = _crossing(a, a_end, b, b_end) or a
            first, second = _way(a, a_end), _way(b, b_end)
            one, other = a_end, b_end
        else:
            centre, edge, one, other, place = self.points[:5]
            first, second = _way(centre, one), _way(centre, other)
            one, other = (_along(centre, way, math.dist(centre, edge)) for way in (first, second))
        start, end, at = (math.atan2(y, x) for x, y in (first, second, _from(centre, place)))
        turn = (end - start) % math.tau
        if (at - start) % math.tau > turn:
            # It goes the other way round, past where somebody pointed.
            turn -= math.tau
        furthest = max(math.dist(centre, one), math.dist(centre, other))
        radius = max(0, furthest + self.snapped(math.dist(centre, place) - furthest))
        return centre, radius, start, start + turn, one, other

    def meaning(self):
        """What kind of measurement it is, with its points, what those are, and the radius of a circle."""
        points = self.points
        if self.kind == DISTANCE:
            one, other, *_ = self.line()
            return "aligned", [points[0], points[1], one], ("first", "second", "line"), 0
        if self.kind in (RADIUS, DIAMETER):
            centre, edge, to = points[:3]
            radius = math.dist(centre, edge)
            to = to if self.settings[12] and to != centre else edge
            name = "radius" if self.kind == RADIUS else "diameter"
            return name, [centre, _along(centre, _way(centre, to), radius)], ("centre", "edge"), radius
        centre, radius, start, end, one, other = self.arc()
        on = _along(centre, _turned((start + end) / 2), radius)
        if self.kind == ANGLE:
            sides = [points[1], points[3]] if end > start else [points[3], points[1]]
            return "angle", [centre, *sides, on], ("corner", "start", "end", "line"), 0
        return "arc length", [centre, one, other, on], ("", "", "", ""), 0

    def picture(self):
        """The lines, arrows and text."""
        if not self.settings[11]:
            return self.words(self.points[-1], (1, 0))
        if self.kind in (ANGLE, ARC):
            return self.round_picture()
        a, b, first, second = self.line()
        found = []
        for point, on, seen in ((first, a, self.first), (second, b, self.second)):
            if point and seen:
                found += self.up_to(point, on)
        sides = self.sides
        if self.kind == RADIUS or second is None:
            sides = sides[0], (tables.NOTHING, 0)
        fields = [str(value) for side in sides for value in side]
        line, heads = ends([a, b], fields, self.pen)
        way = _way(a, b)
        middle = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        return [*found, *heads, line, *self.words(middle, way)]

    def up_to(self, point, on):
        """The line from what's measured to a bit past the dimension line."""
        length = math.dist(point, on)
        if length < 1e-9:
            return []
        way, gap = _way(point, on), self.settings[16]
        return [Line([_along(point, way, gap), _along(on, way, BEYOND)], self.pen)]

    def round_picture(self):
        centre, radius, start, end, one, other = self.arc()
        found = []
        for angle, point, seen in ((start, one, self.first), (end, other, self.second)):
            on = _along(centre, _turned(angle), radius)
            if seen:
                found += self.up_to(point, on)
        fields = [str(value) for side in self.sides for value in side]
        arc, heads = arc_ends(Arc(centre, radius, start, end, self.pen), fields, self.pen)
        middle = (start + end) / 2
        if not self.settings[2]:
            place = self.points[5]
            if place != centre:
                middle = math.atan2(*reversed(_from(centre, place)))
        out = _turned(middle)
        return [*found, *heads, arc, *self.words(_along(centre, out, radius), _across(out), centred=True)]

    def words(self, middle, way, centred=False):
        """The text and its tolerances, over the middle of the line or where somebody put them."""
        way, place = _readable(way), self.points[-1]
        up = _across(way)
        along = 0 if centred or self.settings[2] else _dot(_from(middle, place), way)
        above = OVER * self.size if self.settings[3] else _dot(_from(middle, place), up)
        at = _along(_along(middle, way, along), up, above)
        if not self.settings[11]:
            at = place
        elif self.settings[4]:
            way = _readable(_across(way))
        up = _across(way)
        main = Lettering(self.parts.font, self.colour, _along((0, 0), way, self.size), _along((0, 0), up, self.size))
        found = [main.text(at, self.text, "centre", self.spacing)]
        half = found[0].length / 2 if found[0] else 0
        small = Lettering(self.parts.font, self.colour, _along((0, 0), way, self.small), _along((0, 0), up, self.small))
        start = _along(at, way, half + GAP * self.size)
        for words, height in zip(
            self.parts.texts[3:5], (UPPER * self.size, OVER * self.size - self.small), strict=False
        ):
            found.append(small.text(_along(start, up, height), words, "left", self.spacing))
        if self.kind == ARC and half:
            top = _along(at, up, ARCH * self.size)
            found.append(Line([_along(top, way, -half), _along(top, way, half)], self.pen))
        return [part for part in found if part]
