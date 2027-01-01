"""What DESI-III draws for a dimension. All of it is in millimetres on the paper, and was measured in its plots.

The file only has the points that are measured and a level, which says how many rows away the line is.
"""

import math
from dataclasses import dataclass, field

from oldcad.formats.desi import document as raw
from oldcad.formats.desi import letters, tables

GAPS = 0, 1, 2, 3, 5, 10, 15, 20  # in front of the lines at the side
ROWS = (10, 7), (10, 10)  # how far away the first line is, and each one after that, for both sizes of text
TEXTS = 2, 3  # the numbers of both sizes
PAST = 1  # how far the lines at the side go past the line
CLEAR = 1  # between the text and the line
STUB = 4  # how long the line is outside an arrow
FILLED, HOLLOW, OPEN, POINT, TICK = range(1, 6)
HEAD = 3  # the length of an arrow
HALVES = {FILLED: 0.5, HOLLOW: 0.75, OPEN: 1}  # and half its width
ROUND = 0.5  # the radius of a point
SLASH = 0.7  # how far a tick goes each way
LEVEL, UPRIGHT, ALONG = 1, 2, 3
BETWEEN, AFTER, BEFORE = range(3)
DIAMETER = "φ"
# Before version 7 the kinds said where the text was, and a 2 in the place of that was for ticks.
OLD_KINDS = {
    14: (raw.LENGTH, BETWEEN),
    15: (raw.LENGTH, BEFORE),
    16: (raw.LENGTH, AFTER),
    17: (raw.ANGLE, BETWEEN),
    18: (raw.ANGLE, AFTER),
    19: (raw.ARROW, BETWEEN),
    20: (raw.ARROW, AFTER),
}


@dataclass(frozen=True)
class Settings:
    """What's in the 32 bits of a dimension's settings."""

    kind: int
    arrow: int
    gap: int
    place: int  # of the text
    inside: bool  # the text is in the line, not above it
    large: bool
    last: bool  # of several from one start, which gets a 0
    direction: int
    first: bool  # a line at the side
    second: bool
    level: int
    clockwise: bool = False  # from the first line of an angle to the second
    outside: bool = False  # an angle's arrows point at its arc from outside

    @classmethod
    def of(cls, element, old):
        bits = element.settings
        level, direction = bits >> 28, bits >> 24 & 3
        kind, arrow, place = element.kind, bits & 7, bits >> 19 & 3
        if old:
            arrow = TICK if place & 2 else FILLED
            kind, place = OLD_KINDS.get(kind, (raw.ARROW, BETWEEN))
        return cls(
            kind,
            arrow,
            GAPS[bits >> 16 & 7],
            place,
            bool(bits >> 21 & 1),
            bool(bits >> 22 & 1),
            bool(bits >> 23 & 1),
            direction,
            bool(bits >> 26 & 1),
            bool(bits >> 27 & 1),
            level - 16 if level > 7 else level,
            clockwise=kind == raw.ANGLE and not old and not direction,
            outside=kind == raw.ANGLE and not old and place != BEFORE,
        )


@dataclass
class Drawn:
    lines: list = field(default_factory=list)
    arcs: list = field(default_factory=list)  # a centre, a radius and two angles
    heads: list = field(default_factory=list)  # solid ones, as their corners
    dots: list = field(default_factory=list)
    texts: list = field(default_factory=list)  # the left of the line under each, what it says and its angle
    size: int = TEXTS[0]
    ends: tuple = ()  # of the line


def drawn(element, old=False):
    settings = Settings.of(element, old)
    drawer = _Drawer(element, settings)
    if settings.kind == raw.ANGLE:
        drawer.angle()
    elif settings.kind == raw.ARROW:
        drawer.arrow()
    else:
        drawer.length()
    return drawer.found


def _add(point, way, size):
    return point[0] + way[0] * size, point[1] + way[1] * size


def _dot(one, two):
    return one[0] * two[0] + one[1] * two[1]


def _way(a, b):
    size = math.dist(a, b)
    return ((b[0] - a[0]) / size, (b[1] - a[1]) / size) if size else (1, 0)


class _Drawer:
    def __init__(self, element, settings):
        self.element, self.settings = element, settings
        self.found = Drawn(size=TEXTS[settings.large])
        self.height = tables.size(self.found.size)
        self.said = element.text.strip()
        self.wide = letters.length_of(self.said, element.font) * self.height if self.said else 0

    def head(self, tip, way):
        """What's on an end of the line, where the rest of the line goes that way."""
        arrow, found = self.settings.arrow, self.found
        across = -way[1], way[0]
        if arrow in HALVES:
            back = _add(tip, way, HEAD)
            one, two = (_add(back, across, side * HALVES[arrow]) for side in (1, -1))
            if arrow == FILLED:
                found.heads.append([tip, one, two])
            else:
                found.lines.append([one, tip, two] if arrow == OPEN else [tip, one, two, tip])
        elif arrow == POINT:
            found.dots.append(tip)
        elif arrow == TICK:
            slope = (way[0] + across[0]) * SLASH, (way[1] + across[1]) * SLASH
            found.lines.append([_add(tip, slope, 1), _add(tip, slope, -1)])

    def start(self, tip, way):
        """Where the line begins behind its arrow, as it isn't seen through a hollow one."""
        return _add(tip, way, HEAD) if self.settings.arrow == HOLLOW else tip

    def write(self, middle, way, clear=None, said=None):
        """A text whose middle is there along the line, which is above the line or in it."""
        said = self.said if said is None else said
        if not said:
            return
        wide = letters.length_of(said, self.element.font) * self.height
        up = -way[1], way[0]
        if clear is None:
            clear = -self.height / 2 if self.settings.inside else CLEAR
        self.found.texts.append((_add(_add(middle, way, -wide / 2), up, clear), said, math.atan2(way[1], way[0])))

    def line(self, a, b, way, place):
        """The line between two points with its arrows and its text, where the text is read that way."""
        found, settings = self.found, self.settings
        out = _way(a, b) if math.dist(a, b) else way
        back = -out[0], -out[1]
        inside = settings.inside and self.said
        if place == BETWEEN:
            self.head(a, out)
            self.head(b, back)
            ends = self.start(a, out), self.start(b, back)
            middle = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            self.write(middle, way)
            free = self.wide / 2 + CLEAR
            if inside and 2 * free < math.dist(*ends):
                found.lines += [[ends[0], _add(middle, out, -free)], [_add(middle, out, free), ends[1]]]
            else:
                found.lines.append([*ends])
            return
        found.lines.append([a, b])
        for tip, there, text in ((a, back, place == BEFORE), (b, out, place == AFTER)):
            self.outside(tip, there, way, text)

    def outside(self, tip, out, way, text):
        """An arrow that points at the line from outside, and maybe the text after it."""
        self.head(tip, out)
        stub = STUB
        if text and self.said:
            self.write(_add(tip, out, STUB + self.wide / 2), way)
            stub += 0 if self.settings.inside else self.wide
        self.found.lines.append([self.start(tip, out), _add(tip, out, stub)])

    def length(self):
        element, settings = self.element, self.settings
        reference, a, b = element.first, element.second, element.third
        way = {LEVEL: (1, 0), UPRIGHT: (0, 1)}.get(settings.direction) or _way(a, b)
        if way[0] < -1e-6 or abs(way[0]) <= 1e-6 and way[1] < 0:
            way = -way[0], -way[1]  # so that it's read from below or from the right
        up = -way[1], way[0]
        start, step = ROWS[settings.large]
        level = settings.level
        away = math.copysign(settings.gap + start + step * (abs(level) - 1), level) if level else 0
        height = _dot(reference, up) + away
        ends = [_add(point, up, height - _dot(point, up)) for point in (a, b)]
        self.found.ends = tuple(ends)
        sides = []
        for point, end, there in zip((a, b), ends, (settings.first, settings.second), strict=True):
            far = height - _dot(point, up)
            side = math.copysign(1, far or away or 1)
            sides.append(_add(end, up, side * PAST))
            if there and abs(far) + PAST > settings.gap:
                self.found.lines.append([_add(point, up, side * settings.gap), sides[-1]])
        if settings.kind != raw.COORDINATE:
            self.line(*ends, way, min(settings.place, BEFORE))
            return
        out = _way(*ends)
        self.head(ends[1], (-out[0], -out[1]))
        self.found.lines.append([_add(ends[1], out, -HEAD), ends[1]])
        side = math.copysign(1, away or 1)
        # The numbers stand on the ends of the lines at the side, and are read along those.
        along = up if up[0] > 1e-6 or abs(up[0]) <= 1e-6 and up[1] > 0 else (-up[0], -up[1])
        said = [(sides[1], self.said)]
        if settings.last:
            self.found.lines.append(list(ends))
            self.found.dots.append(ends[0])
            said.append((sides[0], "0"))
        for end, text in said:
            wide = letters.length_of(text, element.font) * self.height
            self.write(_add(end, up, side * (CLEAR + wide / 2)), along, -self.height / 2, text)

    def arrow(self):
        """A line with one arrow at its end, which is for a radius too."""
        a, b = self.element.second, self.element.third
        self.found.ends = a, b
        out = _way(a, b)
        back = -out[0], -out[1]
        way = back if out[0] < -1e-6 or abs(out[0]) <= 1e-6 and out[1] < 0 else out
        if self.settings.place != BETWEEN:
            self.found.lines.append([a, b])
            self.outside(b, out, way, True)
            return
        self.head(b, back)
        self.found.lines.append([a, self.start(b, back)])
        self.write(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), way, CLEAR)

    def angle(self):
        """An arc round a corner."""
        corner, a, b = self.element.first, self.element.second, self.element.third
        sides = self.settings.first, self.settings.second
        radius = math.dist(corner, a)
        if self.settings.clockwise:
            a, b, sides = b, a, sides[::-1]
        start, end = (math.atan2(point[1] - corner[1], point[0] - corner[0]) for point in (a, b))
        end = start + (end - start) % math.tau
        self.found.ends = a, b
        outside = self.settings.outside and radius > 0
        stub = STUB / radius if outside else 0
        self.found.arcs.append((corner, radius, start - stub, end + stub))
        for angle, there, turn in ((start, sides[0], 1), (end, sides[1], -1)):
            turn = -turn if outside else turn
            out = math.cos(angle), math.sin(angle)
            if there:
                self.found.lines.append([_add(corner, out, self.settings.gap), _add(corner, out, radius + PAST)])
            self.head(_add(corner, out, radius), (-out[1] * turn, out[0] * turn))
        middle = (start + end) / 2
        out = math.cos(middle), math.sin(middle)
        way = out[1], -out[0]
        if way[0] < -1e-6 or abs(way[0]) <= 1e-6 and way[1] < 0:
            way = -way[0], -way[1]  # so the text is inside the arc there
        # Its middle is that of the number alone, without the sign for degrees.
        number = letters.length_of(self.said.rstrip("°"), self.element.font) * self.height
        self.write(_add(_add(corner, out, radius), way, (self.wide - number) / 2), way, CLEAR)
