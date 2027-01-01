"""Draws dimensions, which are only a few points, a text and two sizes in the file.

The rules are from what the program exports for them. Places are in inches, with y going up.
"""

import math
from dataclasses import dataclass

from oldcad.formats.justcad import document as raw
from oldcad.formats.justcad import tables
from oldcad.model.shapes import Arc, Line, Text

KINDS = {raw.LINEAR: "linear", raw.RADIAL: "radius", raw.LEADER: "leader", raw.ANGULAR: "angle"}
ROLES = {
    raw.LINEAR: ("first", "second", "line", "line end", ""),
    raw.RADIAL: ("centre", "", "", "edge", ""),
    raw.ANGULAR: ("corner", "first", "second", "line", ""),
}
GAP = 0.666  # from what's measured to the line that goes up from it, in sizes of an arrow
HALF = 0.25  # half the width of an arrow
BESIDE = 0.2, 0.625  # how far right of a line's end its text is, and how far over it the top is
OVER = 1.5  # how far over the line the top of a text in the middle is


@dataclass(frozen=True)
class Style:
    """What the file says about a dimension besides its points."""

    kind: int
    arrow: int  # closed, open or a slash
    size: float  # of the arrow
    height: float  # of the text, as it's stored
    angle: float  # of the text
    font: str
    line: int = 0  # the style of its lines, which the program draws solid


def text_shape(corner, text, font, height, pen, angle=0, **more):
    """A text, given its top left corner and its height as it's stored."""
    down = height * tables.FONT
    place = corner[0] + down * math.sin(angle), corner[1] - down * math.cos(angle)
    sizes = height * tables.CAPITAL, height * tables.LETTER
    more.setdefault("length", height * tables.width(text))
    return Text(place, text, font, *sizes, angle, pen=pen, **more)


def along(point, angle, length):
    return point[0] + length * math.cos(angle), point[1] + length * math.sin(angle)


def way(start, end, usual=0):
    """The angle from one point to another, or the usual one if they're in the same place."""
    x, y = end[0] - start[0], end[1] - start[1]
    return math.atan2(y, x) if x or y else usual


def sweep(points, radius, style):
    """The first and last angle of the arc for an angle, which stops where a closed arrow starts."""
    start, end = (way(points[0], point) for point in points[1:3])
    room = math.atan2(style.size, radius) if style.arrow == raw.CLOSED else 0
    end = start + ((end - start) % math.tau or math.tau)
    return start + room, end - room


def on_arc(points, radius):
    """A point in the middle of the arc for an angle."""
    start, end = (way(points[0], point) for point in points[1:3])
    return along(points[0], start + ((end - start) % math.tau or math.tau) / 2, radius)


class Drawer:
    def __init__(self, shape):
        self.shape, self.style, self.pen = shape, shape.style, shape.pen
        self.size = shape.style.size
        self.found = []

    def draw(self):
        """The lines and the text."""
        {
            raw.LINEAR: self.linear,
            raw.RADIAL: self.radial,
            raw.LEADER: self.leader,
            raw.ANGULAR: self.angular,
        }[self.style.kind](*self.shape.points)
        if self.shape.text.strip():
            corner, style = self.shape.points[-1], self.style
            self.found.append(text_shape(corner, self.shape.text, style.font, style.height, self.pen, style.angle))
        return self.found

    def line(self, *points, closed=False):
        self.found.append(Line(list(points), self.pen, closed))

    def head(self, tip, back, slash=True):
        """An arrow, given the way from its tip to its tail."""
        side = back + math.pi / 2
        half = HALF * self.size
        if self.style.arrow == raw.SLASH and slash:
            corners = [along(along(tip, back, half * turn), side, -half * turn) for turn in (-1, 1)]
            self.line(*corners)
            return
        base = along(tip, back, self.size)
        self.line(along(base, side, half), tip, along(base, side, -half), closed=self.style.arrow == raw.CLOSED)

    @property
    def room(self):
        """How far from the tip of an arrow its line starts."""
        return self.size if self.style.arrow == raw.CLOSED else 0

    def linear(self, first, last, start, end, _):
        angle = way(start, end, self.style.angle)
        for point, corner in ((last, end), (first, start)):
            up = way(point, corner, angle + math.pi / 2)
            self.line(along(point, up, GAP * self.size), along(corner, up, GAP * self.size))
        self.line(along(end, angle, -self.room), along(start, angle, self.room))
        self.head(end, angle + math.pi)
        self.head(start, angle)

    def radial(self, centre, elbow, end, tip, _):
        out = way(centre, tip)
        # The arrow is always outside of the circle, even if the label's inside.
        inside = math.dist(centre, elbow) < math.dist(centre, tip)
        back = out if inside else way(tip, elbow, out)
        self.line(along(centre, out, self.size), tip)
        self.line(along(tip, back, self.room), elbow)
        self.head(tip, back)
        self.line(elbow, end)
        for turn in range(4):
            self.line(centre, along(centre, turn * math.pi / 2, self.size))

    def leader(self, tip, elbow, end, _):
        back = way(tip, elbow)
        self.line(along(tip, back, self.room), elbow)
        self.line(elbow, end)
        self.head(tip, back, slash=False)  # as it's an open arrow instead

    def angular(self, corner, first, last, *_):
        radius = self.shape.radius
        for point, turn in ((first, 1), (last, -1)):
            out = way(corner, point)
            near = math.dist(corner, point) + GAP * self.size
            self.line(along(corner, out, near), along(corner, out, radius + self.size))
            self.head(along(corner, out, radius), out + turn * math.pi / 2)
        self.found.append(Arc(corner, radius, *sweep(self.shape.points, radius, self.style), self.pen))
