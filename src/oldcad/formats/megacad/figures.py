"""Draws the dimensions of a MegaCAD file, as the file has their points and texts but not their lines."""

import itertools
import math
from dataclasses import replace

from oldcad.formats.megacad import document as raw
from oldcad.formats.megacad import labels, letters, tables
from oldcad.model.shapes import Arc, Dimension, Line, Lines, Pen, Text, named

NO_HEAD, FILLED, HOLLOW, SLASH, OPEN, CIRCLE, BAR, BASE = range(8)
PAST = 2 / 3.5  # how far a line to what's measured goes past the dimension, in heights of its text, if nothing says so
SMALL = 0.7  # how big the letters of a tolerance are, compared with the number
RAISED = 0.8  # how far the upper one's place is above that of the number, in heights of a capital
SIDES, BELOW, OVER = 0.35, 0.2, 1.65  # how far from the letters a line stops, in heights, from the place of the text
MIDDLE = letters.UNDER + 0.5  # of a letter, in heights from the place of the text
CLOSE = 1e-4  # millimetres
IN_LINE, INSIDE, TYPED = 0x80, 0x80, 0x40  # bits of the second switch, and two of the fourth
# What's drawn of a dimension, in the last three bits of the fourth switch. Anything after these is like all of it, but
# without the line if the arrows are inside.
PARTS, ALL, FIRST, SECOND, ONLY_FEET, NO_FEET = 7, 0, 1, 2, 3, 4
FRAMED, EDGE = 1, b"\xff"  # a bit of the fifth switch, and the letter that's a line between two parts of a frame


class Figure:
    """A dimension, or a text in a frame, which is made like one."""

    def __init__(self, item, size, pen, rounds):
        self.item, self.size, self.pen, self.rounds = item, size, pen, rounds
        self.points = item.measured
        self.arrow, self.broad, self.slash, self.round, self.pointer, self.value = item.sizes
        self.words = item.words
        self.texts = item.texts
        self.switches = item.switches
        ink = self.switches[0]
        self.plain = replace(pen, dots=())
        self.ink = Pen(tables.weight((ink >> 4) or 1), colour=tables.INKS[ink & 15]) if ink else self.plain

    def into(self, item):
        """Put what it is and what it looks like into an object."""
        drawn = self.drawn()
        measured = self.measured(drawn)
        if measured:
            item.shapes, item.drawn, item.worked_out = [measured], drawn, True
        else:
            item.shapes = drawn

    def at(self, point):
        return tuple(labels.plain(value * self.size, self.item.version) for value in point)

    # What it measures.

    def measured(self, drawn):
        """What it says about the drawing, or None if that's only a text with a line to something."""
        a, b, c, d = (self.at(point) for point in self.points)
        kind, text = self.item.kind, self.text(drawn)
        if kind == raw.LABEL or not text or a == b:
            return None
        if kind == raw.ANGLE:
            # The arc starts at the third point, and the corner is the last.
            way, other = _way(d, c), _way(d, b)
            turn, radius = (other - way) % math.tau, math.dist(c, d)
            if not radius or not turn or b == d:
                return None
            middle = way + turn / 2
            on = d[0] + radius * math.cos(middle), d[1] + radius * math.sin(middle)
            text = "" if says(text.removesuffix("°"), math.degrees(turn)) else text
            return Dimension("angle", named(("start", "end", "line", "corner"), [a, b, on, d]), text=text, pen=self.pen)
        text = "" if says(text, self.long(a, b, c, d)) else text
        if kind == raw.RADIUS:
            return self.across(a, b, text)
        name = {raw.ACROSS: "horizontal", raw.UP: "vertical"}.get(kind, "along")
        if c == d:
            return None
        return Dimension(name, named(("first", "second", "line", "line end"), [a, b, c, d]), text=text, pen=self.pen)

    def long(self, a, b, c, d):
        return math.dist(a, b) if self.item.kind == raw.RADIUS else math.dist(c, d)

    def across(self, a, b, text):
        """A radius or a diameter. The file doesn't say which, so that's from the circle that it's on."""
        first, second = self.points[:2]
        long = math.dist(first, second)
        middle = tuple((x + y) / 2 for x, y in zip(first, second, strict=True))
        whole = (
            text.startswith("Ø")
            or any((x, y, r) in self.rounds for x, y, r in _places(*middle, long / 2))
            and not any(place in self.rounds for place in _places(*first, long))
        )
        if text.endswith("°"):
            return None  # it's of a cut corner
        if whole:
            return Dimension("diameter", named(("far", "edge"), [a, b]), text=text, pen=self.pen)
        return Dimension("radius", named(("centre", "edge"), [a, b]), text=text, pen=self.pen)

    def text(self, drawn):
        """All that it says: the number, and the tolerances after that."""
        return " ".join(part.text.strip() for part in drawn if isinstance(part, Text) and part.text.strip())

    # What it looks like.

    def drawn(self):
        """Its lines, arrows and texts."""
        a, b, c, d = self.points
        texts = self.labels()
        kind, first, second = self.item.kind, self.switches[2] & 7, self.switches[2] >> 3 & 7
        found = []
        if kind == raw.LABEL:
            way = next((_way(a, point) for point in (b, c, d) if math.dist(a, point) > CLOSE), 0)
            bends = [point for point in (b, c, d) if math.dist(a, point) > CLOSE]
            start = self.short(a, way, first)
            lines = self.lines(list(itertools.pairwise([start, *bends])))
            return [*lines, *self.head(first, a, way), *self.frame(), *texts]
        if kind == raw.RADIUS:
            found += self.pointer_lines(a, b, c, d, first or second)
        elif kind == raw.ANGLE:
            found += self.arc(a, b, c, d, first, second)
        else:
            way = _way(c, d)
            in_line = bool(self.switches[1] & IN_LINE)
            outside = math.pi if not self.switches[3] & INSIDE and c != d else 0
            part = self.switches[3] & PARTS
            ends = [(a, c, way, first), (b, d, way + math.pi, second)]
            if part in (FIRST, SECOND):
                ends = ends[part - 1 : part]
            for foot, tip, ahead, kind in ends:
                if part != ONLY_FEET:
                    found += self.head(kind, tip, ahead + outside)
                if part != NO_FEET:
                    found += self.lines([self.past(foot, tip)])
                if part != ONLY_FEET and outside:
                    back = ahead + outside
                    found += self.lines([(self.short(tip, back, kind), _off(tip, back, self.pointer))])
            if outside and part != ONLY_FEET:
                found += self.lines([(c, d)], cut=in_line)
            elif part in (ALL, NO_FEET) and c != d:
                line = self.short(c, way, first), self.short(d, way + math.pi, second)
                found += self.lines([line], cut=in_line)
        return [*found, *texts]

    def lines(self, lines, cut=False):
        """Some lines, without the ones that go nowhere and without what's behind the text."""
        lines = [line for line in lines if line and math.dist(*line) > CLOSE]
        if cut:
            lines = [part for line in lines for part in self.around_text(*line)]
        return [Lines([[self.at(point) for point in line] for line in lines], self.pen)] if lines else []

    def past(self, foot, tip):
        """The line from what's measured to a bit beyond the end of a dimension."""
        long = math.dist(foot, tip)
        if long <= CLOSE:
            return None
        high, _, past = self.words.numbers[3:6]
        far = 1 + (past or PAST * high) / long
        return foot, tuple(p + (q - p) * far for p, q in zip(foot, tip, strict=True))

    def short(self, tip, way, kind):
        """Where the line of a dimension ends, which is at the back of a hollow arrow."""
        return _off(tip, way, self.arrow if kind == HOLLOW else self.broad) if kind in (HOLLOW, BASE) else tip

    def head(self, kind, tip, way):
        """What's at an end of a dimension. The way is that from there to the other end."""
        if kind in (FILLED, HOLLOW, OPEN):
            back = _off(tip, way, self.arrow)
            sides = [_off(back, way + turn, self.broad / 2) for turn in (math.pi / 2, -math.pi / 2)]
            points = [self.at(point) for point in (sides[0], tip, sides[1])]
            return [Line(points, self.plain, closed=kind != OPEN)]
        if kind == BASE:
            sides = [_off(tip, way + turn, self.arrow / 2) for turn in (math.pi / 2, -math.pi / 2)]
            return [
                Line(
                    [self.at(point) for point in (sides[0], _off(tip, way, self.broad), sides[1])],
                    self.plain,
                    closed=True,
                )
            ]
        if kind == SLASH:
            turn = (way % math.pi) + math.pi / 4
            return [Line([self.at(_off(tip, turn, side * self.slash)) for side in (-1, 1)], self.plain)]
        if kind == CIRCLE:
            return [Arc(self.at(tip), labels.plain(self.round * self.size), pen=self.plain)]
        return []

    def arc(self, a, b, start, centre, first, second):
        radius, way = math.dist(start, centre), _way(centre, start)
        if not radius:
            return []
        turn = (_way(centre, b) - way) % math.tau or math.tau
        end = _off(centre, way + turn, radius)
        # An arrow goes along the chord of its own length.
        bend = math.asin(min(1, self.arrow / 2 / radius))
        found = self.head(first, start, way + math.pi / 2 + bend)
        found += self.head(second, end, way + turn - math.pi / 2 - bend)
        pen = self.pen
        found.append(Arc(self.at(centre), labels.plain(radius * self.size), way, way + turn, pen))
        return found + self.lines([self.past(a, start), self.past(b, end)])

    def pointer_lines(self, a, b, c, d, kind):
        """A line through a circle, or from its edge to the text."""
        if (a, b) == (c, d):
            way = _way(b, a)
            x, y = self.words.numbers[6:8]
            cos, sin = math.cos(way), math.sin(way)
            end = (x - b[0]) * cos + (y - b[1]) * sin
            far = math.hypot(*self.words.numbers[8:10])
            reach = min(0, end, end - far, end + far)
            found = self.head(kind, b, way)
            return found + self.lines([(b, _off(b, way, self.pointer)), (b, _off(b, way, reach))])
        found = self.head(kind, b, _way(b, c))
        shelf = [] if self.switches[1] & IN_LINE else [(c, d)]
        return found + self.lines([(a, b), *shelf]) + self.lines([(b, c)], cut=True)

    # Texts.

    def labels(self):
        """The number, and the tolerances, which are smaller and after it."""
        if self.item.kind == raw.LABEL:
            return self.cells()
        texts = [letters.measured(text).rstrip() for text in self.texts]
        found, angle = [], self.words.numbers[1]
        wide, high, gap = self.words.numbers[2:5]
        x, y = self.words.numbers[6:8]
        first, *others = texts or [""]
        if first.strip():
            found.append(self.label(first, x, y))
        along = len(first) * (wide + gap)
        for number, text in enumerate(others[:2]):
            if text.strip():
                up = RAISED * high - number * labels.BETWEEN * SMALL * high
                place = _off(_off((x, y), angle, along), angle + math.pi / 2, up)
                found.append(self.label(text, *place, SMALL))
        return found

    def label(self, text, x, y, small=1):
        lean, angle, wide, high, gap, _, *rest = self.words.numbers
        sizes = wide * small, high * small, gap * small
        words = replace(self.words, numbers=(lean, angle, *sizes, 1, x, y, *rest[2:]))
        text = labels.made(words, [text], self.size, self.ink)
        return text if labels.is_own(words.font) else replace(text, length=0)

    def around_text(self, start, end):
        """A line without the part of it that's behind the number."""
        angle, _, high = self.words.numbers[1:4]
        x, y = self.words.numbers[6:8]
        long = math.hypot(*self.words.numbers[8:10])
        cos, sin = math.cos(angle), math.sin(angle)
        a, b = (((px - x) * cos + (py - y) * sin, (py - y) * cos - (px - x) * sin) for px, py in (start, end))
        low, far = 0, 1
        box = ((-SIDES * high, long + SIDES * high), (-BELOW * high, OVER * high))
        for (least, most), p, q in zip(box, a, b, strict=True):
            if p == q:
                if not least < p < most:
                    return [(start, end)]
                continue
            enters, leaves = sorted(((least - p) / (q - p), (most - p) / (q - p)))
            low, far = max(low, enters), min(far, leaves)
        if low >= far:
            return [(start, end)]
        cuts = [tuple(p + (q - p) * at for p, q in zip(start, end, strict=True)) for at in (low, far)]
        return [(start, cuts[0]), (cuts[1], end)]

    def along(self, letters, up=0):
        """A place so many letters after the start of a framed text, and so many heights up."""
        angle, wide, high, gap = self.words.numbers[1:5]
        x, y = self.words.numbers[6:8]
        return _off(_off((x, y), angle, letters * (wide + gap)), angle + math.pi / 2, up * high)

    def cells(self):
        """The text in each part of a frame. The place that the file has is the middle of the first letter."""
        found, at = [], -0.5
        for part in self.texts[0].split(EDGE) if self.texts else []:
            text = letters.said(part).rstrip()
            if text.strip():
                found.append(self.label(text, *self.along(at)))
            at += len(part) + 1
        return found

    def frame(self):
        if not self.texts or not self.switches[4] & FRAMED:
            return []
        text = self.texts[0].rstrip(b"\0")
        low, high = MIDDLE - 1, MIDDLE + 1
        lines = [(self.along(0, up), self.along(len(text) - 1, up)) for up in (low, high)]
        lines += [(self.along(at, low), self.along(at, high)) for at, byte in enumerate(text) if byte == EDGE[0]]
        return self.lines(lines)


def _way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def _off(point, way, far):
    return point[0] + far * math.cos(way), point[1] + far * math.sin(way)


def says(said, length):
    """Whether a text is a number, to as many decimals as it has."""
    try:
        return abs(float(said) - length) <= 0.51 * 10 ** -len(said.partition(".")[2])
    except ValueError:
        return False


def _places(x, y, radius):
    """The names that a circle can have in a set, as its numbers are never quite the same."""
    steps = [(math.floor(value / NEAR), math.ceil(value / NEAR)) for value in (x, y, radius)]
    return itertools.product(*steps)


NEAR = 1e-3  # millimetres, for circles that are the same
