"""Works out the lines, arrows and text of AutoSketch 5's dimensions, as its files only have what's measured."""

import math
from dataclasses import dataclass

from oldcad.formats.autosketch import tables
from oldcad.model.shapes import Arc, Line, Text

KINDS = {
    1: "horizontal",
    2: "vertical",
    3: "rotated",
    4: "angular",
    5: "radius",
    6: "diameter",
    7: "centre",
    8: "ordinate",
    9: "aligned",
}
ANGULAR, RADIUS, DIAMETER, CENTRE, ORDINATE = 4, 5, 6, 7, 8
# What the points are, where a straight one has one more that says which way it goes.
STRAIGHT = "first", "second", "line", "", "way"
ROUND = "centre", "towards", ""
ROLES = {
    **dict.fromkeys(KINDS, STRAIGHT),
    ANGULAR: ("first", "first end", "second", "second end", "line", ""),
    RADIUS: ROUND,
    DIAMETER: ROUND,
    CENTRE: (),
    ORDINATE: (),
}
# Bits of the settings. The lowest five are the number of the marker that's its arrow.
MARKER = 0x1F
ABOVE, BELOW, ALONG, SIGN = 0x20, 0x40, 0x80, 0x100  # above and below only count for a text that's along the line
AT_FIRST, AT_SECOND = 0x800, 0x1000  # or both, if the text was put somewhere by hand
FROM_OUTSIDE, ONE_ARROW = 0x2000, 0x4000  # of a radius, and of a diameter
NO_FIRST, NO_SECOND = 0x10000, 0x20000  # lines from what's measured
ROOM = 0.75  # above and below the middle of a text, in heights
AWAY = 1.125  # how far a text is from the line that it's above or below, in heights
NOTHING = 1e-9
GONS = 5  # the unit of an angle that's in those, and not in degrees


@dataclass
class Settings:
    """How a dimension looks, with its lengths in the drawing's unit."""

    letter: float
    height: float
    font: str
    unit: int  # the number of the one that it's written in
    digits: int
    gap: float  # between what's measured and the lines from there
    beyond: float  # how far those go past the dimension line
    leader: float
    arrow: float
    flags: int
    text: str  # with <> where the measurement goes
    inch: float  # how many of the drawing's units there are in one

    @property
    def tail(self):
        """How long the line behind an arrow is, when that's outside."""
        return max(self.leader, 2 * self.arrow)


def drawn(kind, points, numbers, settings, pen):
    """The parts of a dimension, or none if its points don't make sense."""
    maker = _Maker(settings, pen)
    if kind == ANGULAR:
        maker.angular(points)
    elif kind in (RADIUS, DIAMETER):
        maker.round(points, numbers[0], kind == DIAMETER)
    elif kind == CENTRE:
        maker.centre(points[0], numbers[0])
    elif kind == ORDINATE:
        maker.ordinate(points)
    else:
        maker.straight(points, numbers[0])
    return maker.found


def _along(point, way, distance):
    return point[0] + way[0] * distance, point[1] + way[1] * distance


def _way(angle):
    return math.cos(angle), math.sin(angle)


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def _from(a, b):
    return b[0] - a[0], b[1] - a[1]


def _towards(a, b):
    """Which way it is from one point to another, or nothing if they're the same."""
    length = math.dist(a, b)
    return ((b[0] - a[0]) / length, (b[1] - a[1]) / length) if length > NOTHING else None


def _upright(angle):
    """The same line, with its text the right way up."""
    angle = math.remainder(angle, math.tau)
    if angle > math.pi / 2 + 1e-6:
        return angle - math.pi
    return angle + math.pi if angle <= -math.pi / 2 + 1e-6 else angle


class _Maker:
    def __init__(self, settings, pen):
        self.settings = settings
        self.pen = pen
        self.found = []

    def has(self, flag):
        return self.settings.flags & flag == flag

    def line(self, *points):
        if math.dist(points[0], points[-1]) > NOTHING:
            self.found.append(Line(list(points), self.pen))

    def arrow(self, point, angle):
        """An arrow that points to a place, whose tail is this way."""
        number, size = self.settings.flags & MARKER, self.settings.arrow
        if number <= tables.LAST_MARKER and size > 0:
            self.found += tables.marker(number, point, (size, size), angle, self.pen)

    def length(self, value):
        """The text for a length, in the drawing's unit, and how long that is."""
        settings = self.settings
        text = tables.measure(value / settings.inch, settings.unit, settings.digits, self.has(SIGN))
        return self.written(text)

    def written(self, measured):
        text = self.settings.text.replace("<>", measured)
        return text, tables.width(text, self.settings.letter, self.settings.font)

    def text(self, text, middle, angle=0.0):
        settings = self.settings
        if text.strip() and settings.height > 0 and settings.letter > 0:
            place = _along(middle, (-math.sin(angle), math.cos(angle)), -settings.height / 2)
            length = tables.width(text, settings.letter, settings.font)
            font, height, letter = settings.font, settings.height, settings.letter
            self.found.append(
                Text(place, text, font, height, letter, angle, align="centre", pen=self.pen, length=length)
            )

    def placed(self, way, wide):
        """How a text goes on a line: its angle, how much of the line it needs each way, and where its middle is moved."""
        settings = self.settings
        if not self.has(ALONG):
            room = zip(way, (wide / 2, ROOM * settings.height), strict=True)
            return 0.0, min(half / abs(part) if abs(part) > NOTHING else math.inf for part, half in room), (0, 0)
        angle = _upright(math.atan2(way[1], way[0]))
        up = AWAY * settings.height * (1 if self.has(ABOVE) else -1 if self.has(BELOW) else 0)
        return angle, wide / 2, (-math.sin(angle) * up, math.cos(angle) * up)

    def straight(self, points, angle):
        settings, way = self.settings, _way(angle)
        first, second, line, label = points
        a, b = (
            _along(point, (-way[1], way[0]), _dot(_from(point, line), (-way[1], way[0]))) for point in (first, second)
        )
        for point, end, flag in ((first, a, NO_FIRST), (second, b, NO_SECOND)):
            there = _towards(point, end)
            if there and math.dist(point, end) > settings.gap and not self.has(flag):
                self.line(_along(point, there, settings.gap), _along(end, there, settings.beyond))
        way = _towards(a, b) or (1, 0)
        size = math.dist(a, b)
        text, wide = self.length(size)
        turn, half, moved = self.placed(way, wide)
        if self.has(AT_FIRST | AT_SECOND):
            inside, place = size >= 2 * settings.tail, label
            gap = self.crossing(a, way, label, turn, wide)
        else:
            inside = size >= 2 * (half + settings.tail)
            middle = size / 2 if inside else size + settings.tail + half
            if inside and self.has(AT_FIRST):
                middle = settings.tail + half
            elif inside and self.has(AT_SECOND):
                middle = size - settings.tail - half
            gap = None if any(moved) else (middle - half, middle + half)
            place = _along(a, way, middle)
            place = place[0] + moved[0], place[1] + moved[1]
        if inside:
            for start, end in [(0, gap[0]), (gap[1], size)] if gap else [(0, size)]:
                start, end = max(start, 0), min(end, size)
                if start < end:
                    self.line(_along(a, way, start), _along(a, way, end))
        else:
            under = not self.has(AT_FIRST | AT_SECOND) and any(moved)
            self.line(a, _along(a, way, -settings.tail))
            self.line(b, _along(b, way, settings.tail + (2 * half if under else 0)))
        angle = math.atan2(way[1], way[0])
        self.arrow(a, angle if inside else angle + math.pi)
        self.arrow(b, angle + math.pi if inside else angle)
        self.text(text, place, turn)

    def crossing(self, point, way, middle, turn, wide):
        """Where a line goes into the box around a text and out of it, if it does."""
        start, end = -math.inf, math.inf
        away, across = _from(point, middle), _way(turn)
        for axis, half in ((across, wide / 2), ((-across[1], across[0]), ROOM * self.settings.height)):
            speed, there = _dot(way, axis), _dot(away, axis)
            if abs(speed) < NOTHING:
                if abs(there) >= half:
                    return None
                continue
            near, far = sorted(((there - half) / speed, (there + half) / speed))
            start, end = max(start, near), min(end, far)
        return (start, end) if start < end else None

    def angular(self, points):
        settings = self.settings
        ways = _towards(*points[:2]), _towards(*points[2:4])
        if None in ways:
            return
        turn = ways[0][0] * ways[1][1] - ways[0][1] * ways[1][0]
        if abs(turn) < NOTHING:
            return
        away = _from(points[0], points[2])
        corner = _along(points[0], ways[0], (away[0] * ways[1][1] - away[1] * ways[1][0]) / turn)
        line = points[4]
        radius = math.dist(corner, line)
        if radius < NOTHING:
            return
        # The text is in one of the four parts that the two lines make.
        at = math.atan2(line[1] - corner[1], line[0] - corner[0])
        angles = [math.atan2(way[1], way[0]) + half for way in ways for half in (0, math.pi)]
        start = at - min((at - angle) % math.tau for angle in angles)
        size = min((angle - at) % math.tau for angle in angles) + at - start
        for number, end in enumerate((start, start + size)):
            way = _way(end)
            pair = max((points[:2], points[2:4]), key=lambda pair: abs(_dot(_towards(*pair), way)))
            near = max(_dot(_from(corner, point), way) for point in pair)
            if radius > near + NOTHING and not self.has((NO_FIRST, NO_SECOND)[number]):
                self.line(_along(corner, way, near + settings.gap), _along(corner, way, radius + settings.beyond))
        whole, sign = (400, " g") if settings.unit == GONS else (360, "°")
        text, wide = self.written(f"{size / math.tau * whole:.{settings.digits}f}" + (sign if self.has(SIGN) else ""))
        middle = start + size / 2
        half = self.placed(_way(middle + math.pi / 2), wide)[1] / radius
        tail = settings.tail / radius
        inside = size >= 2 * (half + tail)
        if not inside:
            middle = start - tail - half
        turn, _, moved = self.placed(_way(middle + math.pi / 2), wide)
        if any(moved) and (_dot(moved, _way(middle)) > 0) != self.has(ABOVE):
            moved = -moved[0], -moved[1]  # as above means away from the corner
        spans = [(start, start + size)]
        if not inside:
            spans = [(start - tail, start), (start + size, start + size + tail)]
        elif not any(moved):
            spans = [(start, middle - half), (middle + half, start + size)]
        self.found += [Arc(corner, radius, *span, self.pen) for span in spans]
        # An arrow is straight, so it's turned a little for both its ends to be near the arc.
        lean = settings.arrow / radius
        ends = (start, 1), (start + size, -1)
        for end, side in ends if inside else ((start, -1), (start + size, 1)):
            self.arrow(_along(corner, _way(end), radius), end + side * (math.pi / 2 + lean))
        place = _along(corner, _way(middle), radius)
        self.text(text, (place[0] + moved[0], place[1] + moved[1]), turn)

    def round(self, points, radius, whole):
        """A radius, or a diameter if it's the whole of the way across."""
        settings = self.settings
        centre, label = points[:2]
        way = _towards(centre, label) or (1, 0)
        angle = math.atan2(way[1], way[0])
        near, far = _along(centre, way, radius), _along(centre, way, -radius)
        text, wide = self.length(radius * 2 if whole else radius)
        turn, half, moved = self.placed(way, wide)
        if whole and not self.has(AT_FIRST | AT_SECOND):
            label = _along(near, way, settings.leader)
        if math.dist(centre, label) <= radius:
            begin = far if whole else centre
            if any(moved):
                self.line(begin, near)
            else:
                self.line(begin, _along(label, way, -half))
                self.line(near, _along(label, way, min(half, math.dist(label, near))))
            self.arrow(near, angle + math.pi)
            if whole:
                self.arrow(far, angle)
            self.text(text, (label[0] + moved[0], label[1] + moved[1]), turn)
            return
        if whole and not self.has(ONE_ARROW):
            self.line(far, _along(far, way, -settings.tail))
            self.arrow(far, angle + math.pi)
        inwards = not whole and not self.has(FROM_OUTSIDE)
        self.arrow(near, angle + math.pi if inwards else angle)
        begin = centre if inwards else near
        if self.has(ALONG):
            self.line(begin, _along(label, way, wide if any(moved) else 0))
            place = _along(label, way, wide / 2)
            self.text(text, (place[0] + moved[0], place[1] + moved[1]), turn)
            return
        side = math.copysign(1, way[0])
        end = label[0] + side * settings.leader, label[1]
        self.line(begin, label)
        self.line(label, end)
        self.text(text, (end[0] + side * wide / 2, end[1]))

    def centre(self, centre, radius):
        settings = self.settings
        near, far = settings.gap + settings.arrow / 2, radius + settings.beyond
        for way in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            self.line(_along(centre, way, near), _along(centre, way, far))
        self.arrow(centre, 0)

    def ordinate(self, points):
        """How far a point is from another one, across or up, on a line that can have a step in it."""
        zero, point, label = points[:3]
        away = _from(point, label)
        upright = abs(away[1]) > abs(away[0])
        axis = 1 if upright else 0
        text, wide = self.length(point[1 - axis] - zero[1 - axis])
        side = math.copysign(1, away[axis])
        start = list(point)
        start[axis] += side * self.settings.gap
        if abs(away[1 - axis]) > NOTHING:
            bends = [list(point), list(label)]
            for bend in bends:
                bend[axis] = point[axis] + away[axis] / 2
            for a, b in ((start, bends[0]), bends, (bends[1], label)):
                self.line(tuple(a), tuple(b))
        else:
            self.line(tuple(start), tuple(label))
        if upright and self.has(ALONG):
            self.text(text, (label[0], label[1] + side * wide / 2), math.pi / 2)
            return
        right = away[0] > NOTHING
        self.text(text, (label[0] + (wide if right else -wide) / 2, label[1]))
