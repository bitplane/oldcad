"""Draws dimensions, which are only a few points, some angles and a text in the file.

The rules are from what the program exports for them. Everything here is in the units of the drawing, and
`Drawer.inch` is how long an inch on the paper is.
"""

import math
import re
from dataclasses import dataclass, replace

from oldcad.model.shapes import USUAL, Arc, Area, Fill, Line, Text
from oldcad.shared import arial

HORIZONTAL, VERTICAL, SLOPING, OBLIQUE, POINTER, DIAMETER, RADIUS, ANGLE = range(8)
KINDS = "horizontal", "vertical", "linear", "oblique", "pointer", "diameter", "radius", "angle"
# Bits of what's in the place of the weight of a line.
ALONG, OUTSIDE, NOT_FIRST, NOT_LAST = 2, 4, 8, 16
LEVEL = 1e-3  # radians that a line can slope by and still be level


@dataclass(frozen=True)
class Style:
    """What the file says about a dimension besides its points."""

    kind: int
    flags: int
    subtype: int
    angles: tuple  # in degrees: of the line and of the ones that go up to it, or the first and last of an arc
    points: tuple  # as they were when those were its angles
    size: float  # of its text, in the units of the drawing
    width: float  # of its text, the same way
    font: str
    text: str  # with its codes for fractions
    bold: bool = False


def plain(text):
    """The text of a dimension without the codes for fractions, which its program draws as they are in other texts."""
    return re.sub(r"\\\\FR\((.*?)\)", r"\1", text)


def turned(style, points, turn, flipped):
    """The points and the style of a dimension that's turned over from left to right if it's flipped, and then turned.

    `turn` is a complex number, which has how much bigger it gets too.
    """
    size, angle = abs(turn), math.degrees(math.atan2(turn.imag, turn.real))
    if abs(turn - 1) < 1e-9 and not flipped:
        return points, style
    kind, (start, end) = style.kind, style.angles
    start, end = (angle - start, angle - end) if flipped else (angle + start, angle + end)
    if kind == ANGLE and flipped:
        # It goes anticlockwise from the first of its lines.
        start, end, points = end, start, [points[1], points[0], points[2]]
    kind = SLOPING if kind in (HORIZONTAL, VERTICAL) else kind
    angles = start % 360, end % 360
    more = {"points": tuple(points), "size": style.size * size, "width": style.width * size}
    return points, replace(style, kind=kind, angles=angles, **more)


def measured(points, style):
    """More points that say what's measured, from the angles that it has, and what they all are."""
    first, last, label = points
    start, end = (math.radians(degrees) for degrees in style.angles)
    if style.kind == SLOPING:
        return [_along(first, start, math.dist(first, last) or 1)], ("first", "second", "line", "way")
    if style.kind == ANGLE:
        corner = corner_of(points, start, end)
        sides = [_along(corner, way, math.dist(corner, label)) for way in (start, end)]
        return [corner, *sides], ("", "", "", "corner", "start", "end")
    if style.kind == DIAMETER:
        return [], ("far", "edge", "")
    return [], USUAL.get((KINDS[style.kind], len(points))) or USUAL[len(points)]


def corner_of(points, start, end):
    """Where the sides of an angle meet, given the two points that they go through and which way they go."""
    first, last = points[:2]
    across = math.sin(end - start)
    x, y = last[0] - first[0], last[1] - first[1]
    return _along(first, start, (x * math.sin(end) - y * math.cos(end)) / across) if abs(across) > 1e-6 else first


def text_shape(position, text, font, size, pen, angle=0, **more):
    """A text, given the size of its font in the units of the drawing."""
    slant = arial.SLANT if font.endswith("Italic") else 0
    return Text(position, text, font, size * arial.CAPITAL, size * arial.LETTER, angle, slant, pen=pen, **more)


def _along(point, angle, length):
    return point[0] + length * math.cos(angle), point[1] + length * math.sin(angle)


def _readable(angle):
    """The same direction or its opposite, so that a text isn't upside down."""
    turn = math.degrees(angle) % 180
    return math.radians(turn if turn <= 90 + 1e-6 else turn - 180)


class Drawer:
    def __init__(self, settings, inch, above, pen):
        self.settings, self.inch, self.pen = settings, inch, pen
        self.above = above  # how far the letters go above their line, in sizes
        self.found = []

    def draw(self, points, style, text):
        self.style, self.text, self.points = style, text, points
        self.high = style.size
        self.space = self.settings.space * self.inch
        if style.kind == POINTER:
            self.pointer()
        elif style.kind in (DIAMETER, RADIUS):
            self.across()
        elif style.kind == ANGLE:
            self.round()
        else:
            self.straight()
        return self.found

    def line(self, *points):
        if math.dist(*points):
            self.found.append(Line(list(points), self.pen))

    def head(self, tip, angle):
        """An arrowhead that points this way."""
        length = self.settings.arrow * self.inch
        half = length / self.settings.ratio / 2 if self.settings.ratio > 0 else 0
        back = _along(tip, angle, -length)
        side = angle + math.pi / 2
        corners = [tip, _along(back, side, half), _along(back, side, -half)]
        self.found.append(Area([corners], Fill(self.pen.colour), self.pen))

    def label(self, middle, angle=0):
        down = self.above * self.high / 2
        start = _along(middle, angle - math.pi / 2, down)
        looks = self.style.font, self.high, self.pen, angle
        self.found.append(
            text_shape(start, self.text, *looks, align="centre", length=self.style.width, bold=self.style.bold)
        )

    def beside(self, point, angle):
        """A text that starts at a point, or that ends there if this is the way to the left."""
        self.label(_along(point, angle, self.style.width / 2), _readable(angle))

    def room(self, angle):
        """How far a line that goes this way has to stop from the middle of the text."""
        if self.style.flags & ALONG:
            return self.style.width / 2 + self.space
        across, up = abs(math.cos(angle)), abs(math.sin(angle))
        wide, high = self.style.width / 2, self.high / 2
        return min(wide / across if across > 1e-9 else math.inf, high / up if up > 1e-9 else math.inf) + self.space

    def side(self, point, end, last):
        """The line from a point that's measured, past the arrow for it."""
        if self.style.flags & (NOT_LAST if last else NOT_FIRST):
            return
        length = math.dist(point, end)
        angle = math.atan2(end[1] - point[1], end[0] - point[0])
        near, far = self.settings.before * self.inch, self.settings.after * self.inch
        if length:
            self.line(_along(point, angle, near), _along(end, angle, far))

    def straight(self):
        first, last, label = self.points
        angle, up = (math.radians(degrees) for degrees in self.style.angles)
        across = math.sin(up - angle)
        if abs(across) < 1e-9:
            up, across = angle + math.pi / 2, 1
        ends = []
        for point in (first, last):
            x, y = label[0] - point[0], label[1] - point[1]
            # Where the way up from the point meets the line that the label is on.
            height = (y * math.cos(angle) - x * math.sin(angle)) / across
            ends.append(_along(point, up, height))
        way = math.atan2(ends[1][1] - ends[0][1], ends[1][0] - ends[0][0]) if math.dist(*ends) else angle
        size = math.dist(*ends)
        place = (label[0] - ends[0][0]) * math.cos(way) + (label[1] - ends[0][1]) * math.sin(way)
        level = abs(math.sin(way)) < LEVEL or self.style.flags & ALONG
        if 0 <= place <= size:
            self.label(label, _readable(way) if self.style.flags & ALONG else 0)
            if not self.style.flags & OUTSIDE:
                room = self.room(way)
                if place > room:
                    self.line(ends[0], _along(label, way, -room))
                if size - place > room:
                    self.line(_along(label, way, room), ends[1])
        else:
            out = way if place > size else way + math.pi
            near, far = (ends[1], ends[0]) if place > size else ends
            start = near if self.style.flags & OUTSIDE else far
            if level:
                self.line(start, _along(label, out, -self.space))
                self.beside(label, out)
            else:
                self.line(start, label)
                self.leader(label, 0 if math.cos(out) > 1e-6 else math.pi)
        inwards = bool(self.style.flags & OUTSIDE)
        for number, end in enumerate(ends):
            out = way + math.pi * (number == 0)
            self.head(end, out + math.pi * inwards)
            busy = place > size if number else place < 0
            if inwards and not busy:
                self.line(end, _along(end, out, self.settings.outside * self.inch))
            self.side((first, last)[number], end, number)

    def leader(self, point, way):
        """A short level line, and then the text."""
        end = _along(point, way, self.settings.leader * self.inch)
        self.line(point, end)
        self.beside(_along(end, way, self.space), way)

    def across(self):
        """The size of a circle, which has one line through it or out from its edge."""
        first, last, label = self.points
        whole = self.style.kind == DIAMETER
        way = math.atan2(last[1] - first[1], last[0] - first[0])
        inwards = bool(self.style.flags & OUTSIDE)
        self.head(last, way + math.pi * inwards)
        if whole and not inwards:
            self.head(first, way + math.pi)
        side = int(abs(math.sin(way)) > abs(math.cos(way)) - 1e-6)
        low, high = sorted((first[side], last[side]))
        if low <= label[side] <= high:
            self.label(label, _readable(way) if self.style.flags & ALONG else 0)
            room = self.room(way)
            for end, out in ((first, way + math.pi), (last, way)):
                if inwards:
                    self.line(end, _along(end, out, self.settings.outside * self.inch))
                elif abs(end[side] - label[side]) > room * abs((math.cos(way), math.sin(way))[side]):
                    self.line(end, _along(label, out, room))
            return
        after = abs(last[side] - label[side]) < abs(first[side] - label[side])
        self.line(last if after == inwards else first, label)
        self.leader(label, 0 if math.cos(way) * (1 if after else -1) > 1e-6 else math.pi)

    def pointer(self):
        tip, elbow, label = self.points
        self.line(tip, elbow)
        self.head(tip, math.atan2(tip[1] - elbow[1], tip[0] - elbow[0]))
        way = 0 if label[0] >= elbow[0] else math.pi
        if abs(label[0] - elbow[0]) > self.space:
            self.line((elbow[0], label[1]), _along(label, way, -self.space))
        self.beside(label, way)

    def round(self):
        """An arc from one line to another, anticlockwise."""
        first, last, label = self.points
        start, end = (math.radians(degrees) for degrees in self.style.angles)
        centre = corner_of(self.points, start, end)
        radius = math.dist(centre, label)
        if not radius:
            return
        end = start + ((end - start) % math.tau or math.tau)
        middle = start + (math.atan2(label[1] - centre[1], label[0] - centre[0]) - start) % math.tau
        ends = [_along(centre, angle, radius) for angle in (start, end)]
        self.label(label, _readable(middle + math.pi / 2) if self.style.flags & ALONG else 0)
        inwards = bool(self.style.flags & OUTSIDE)
        if inwards:
            stub = self.settings.outside * self.inch / radius
            self.found.append(Arc(centre, radius, end, end + stub, self.pen))
            self.found.append(Arc(centre, radius, start - stub, start, self.pen))
        else:
            room = self.room(middle + math.pi / 2) / radius
            if middle < end:
                parts = [(start, middle - room), (middle + room, end)]
            elif middle - end < start + math.tau - middle:
                parts = [(start, middle - room)]
            else:
                parts = [(middle + room - math.tau, end)]
            self.found += [Arc(centre, radius, low, high, self.pen) for low, high in parts if high > low]
        half = self.settings.arrow * self.inch / radius / 2
        self.head(ends[0], start - math.pi / 2 + half + inwards * (math.pi - 2 * half))
        self.head(ends[1], end + math.pi / 2 - half - inwards * (math.pi - 2 * half))
        for number, (point, tip) in enumerate(zip((first, last), ends, strict=True)):
            self.side(point, tip, number)
