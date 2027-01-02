"""Draws dimensions, notes and what's on the ends of lines, which are only some points and sizes in the file.

The rules are from what the program shows and exports for them.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.cadintosh import tables
from oldcad.model.shapes import Arc, Area, Fill, Line, Text

HORIZONTAL, VERTICAL, ALONG, DIAMETER, RADIUS, ANGLE, REFERENCE = range(7)
KINDS = {
    HORIZONTAL: "horizontal",
    VERTICAL: "vertical",
    ALONG: "along",
    DIAMETER: "diameter",
    RADIUS: "radius",
    ANGLE: "angle",
    REFERENCE: "reference",
}
LINEAR = HORIZONTAL, VERTICAL, ALONG
ROLES = {
    HORIZONTAL: ("first", "second", "line"),
    VERTICAL: ("first", "second", "line"),
    ALONG: ("first", "second", "line"),
    DIAMETER: ("far", "edge", ""),
    RADIUS: ("edge", "centre", ""),
    ANGLE: ("start", "end", "corner", ""),
    REFERENCE: ("first", "second", "line", "line end"),
}
ROOM = 3  # arrows that a length needs to have them between its lines
TAIL = 1.5  # arrows from one to the end of its line, when it's outside
ASIDE = 2  # how far the line of a reference is from where it was put, in gaps
NOTE, ITEM = 0x02, 0x04  # flags of a text that points at something
FRAMED, CIRCLED, ROUNDED, RULED = 0x4000, 0x8000, 0x2000, 0x1000  # and of what's around one
MARGIN = 1.0  # millimetres between a text and its frame


@dataclass(frozen=True)
class Style:
    """What a drawing says about its dimensions, and one of them says about itself. Lengths are real ones."""

    kind: int
    box: tuple  # the corners of the text, anticlockwise from its start
    height: float  # of the font
    places: int = 1  # after the decimal point
    arrow: float = 3.5  # how long one is
    half: float = tables.ARROW_HALF  # half of its angle
    under: float = 1.0  # from the text down to the line
    over: float = 1.0  # how far the lines at its sides go past the line
    gap: float = 1.0  # and how far from what's measured they start
    side: float = 0.0  # from the corner of an angle to what's measured


def along(point, way, length):
    return point[0] + way[0] * length, point[1] + way[1] * length


def way(start, end, usual=(1.0, 0.0)):
    """The direction from one point to another, or the usual one if they're in the same place."""
    x, y = end[0] - start[0], end[1] - start[1]
    length = math.hypot(x, y)
    return (x / length, y / length) if length else usual


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def level_with(base, point, box):
    """Where something is as far up from a base as a point is, for a text in a box."""
    up = way(box[0], box[3])
    return along(base, up, dot((point[0] - base[0], point[1] - base[1]), up))


def polar(centre, angle, radius):
    return centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)


def head(tip, back, length, colour, half=tables.ARROW_HALF):
    """A filled arrow, given the way from its tip to its tail."""
    base, wide = along(tip, back, length), length * math.tan(half)
    side = -back[1], back[0]
    return Area([[tip, along(base, side, wide), along(base, side, -wide)]], Fill(colour))


def text_in(box, text, font, height, pen, angle=None, **more):
    """A text that fills the bottom of a box."""
    start, end = box[0], box[1]
    angle = math.atan2(end[1] - start[1], end[0] - start[0]) if angle is None else angle
    length = math.dist(start, end) or height * tables.width(text, font)
    sizes = height * tables.capital(font), height * tables.letter(font)
    return Text(start, text, font, *sizes, angle, pen=pen, length=length, **more)


def dimension(shape):
    """The lines, arrows and text of a dimension."""
    return _Dimension(shape).draw()


class _Dimension:
    def __init__(self, shape):
        self.shape, self.style, self.pen, self.found = shape, shape.style, shape.pen, []
        self.colour = shape.pen.colour
        box = self.style.box
        self.level = way(box[0], box[1])
        self.up = way(box[0], box[3], (-self.level[1], self.level[0]))

    def draw(self):
        kind = self.style.kind
        if kind in LINEAR:
            self.linear(*self.shape.places[:2])
        elif kind == ANGLE:
            self.angle(*self.shape.places[:3])
        elif kind == REFERENCE:
            self.reference(*self.shape.places[:3])
        else:
            self.radial(self.shape.places[0])
        if self.shape.text.strip():
            self.found.append(text_in(self.style.box, self.shape.text, "Chicago", self.style.height, self.pen))
        return self.found

    def line(self, *points):
        self.found.append(Line(list(points), self.pen))

    def head(self, tip, back):
        self.found.append(head(tip, back, self.style.arrow, self.colour, self.style.half))

    def side(self, point, foot):
        """The line from what's measured to a bit past the line with the arrows."""
        out = way(point, foot, self.up)
        self.line(along(point, out, self.style.gap), along(foot, out, self.style.over))

    def linear(self, first, second):
        style = self.style
        ahead = {HORIZONTAL: (1.0, 0.0), VERTICAL: (0.0, 1.0)}.get(style.kind) or way(first, second)
        on = along(style.box[0], self.up, -style.under)
        start, end = (dot((point[0] - on[0], point[1] - on[1]), ahead) for point in (first, second))
        for point, place in ((first, start), (second, end)):
            self.side(point, along(on, ahead, place))
        start, end = sorted((start, end))
        inside = end - start >= ROOM * style.arrow
        for place, turn in ((start, 1), (end, -1)):
            back = turn if inside else -turn
            self.head(along(on, ahead, place), (ahead[0] * back, ahead[1] * back))
        # The line goes on under the text if that's to one side.
        words = [dot((corner[0] - on[0], corner[1] - on[1]), ahead) for corner in style.box[:2]]
        tail = 0 if inside else TAIL * style.arrow
        low, high = min(start, min(words)), max(end, max(words))
        self.line(along(on, ahead, min(low, start - tail)), along(on, ahead, max(high, end + tail)))

    def radial(self, tip):
        ends = self.style.box[:2]
        if self.style.kind == DIAMETER:
            edge = self.shape.places[1]
            ahead = way(tip, edge)
            # The line goes from one side to the other, and on to the text if that's further.
            places = sorted((tip, edge, *ends), key=lambda point: dot(point, ahead))
            self.line(places[0], places[-1])
            self.head(tip, ahead)
            self.head(edge, way(edge, tip))
            return
        far = max(ends, key=lambda corner: math.dist(corner, tip))
        self.line(tip, far)
        self.head(tip, way(tip, far))

    def angle(self, first, second, corner):
        style, radius = self.style, math.dist(first, corner)
        start, end = (math.atan2(point[1] - corner[1], point[0] - corner[0]) for point in (first, second))
        end = start + ((end - start) % math.tau or math.tau)
        for angle, point in ((start, first), (end, second)):
            out = math.cos(angle), math.sin(angle)
            from_ = along(corner, out, style.side)
            self.side(from_, point)
        inside = (end - start) * radius >= ROOM * style.arrow
        for angle, point, turn in ((start, first, 1), (end, second, -1)):
            back = angle + (turn if inside else -turn) * math.pi / 2
            self.head(point, (math.cos(back), math.sin(back)))
        tail = 0 if inside or not radius else TAIL * style.arrow / radius
        self.found.append(Arc(corner, radius, start - tail, end + tail, self.pen))

    def reference(self, point, _, base):
        """How far something is from a line, with an arrow that comes from there."""
        style = self.style
        off = dot((point[0] - base[0], point[1] - base[1]), self.level)
        across = self.level if off > 0 else (-self.level[0], -self.level[1])
        foot = along(base, across, ASIDE * style.gap)
        tip = along(foot, self.up, dot((point[0] - base[0], point[1] - base[1]), self.up))
        self.line(foot, tip)
        self.head(tip, way(tip, foot))
        self.line(along(point, across, -style.gap), along(tip, across, -style.over))


def ends(line, sizes):
    """What's on the start and end of a line, given pairs of a kind and a size."""
    found = []
    for (kind, size), tip, other in zip(sizes, line.points, line.points[::-1], strict=True):
        found += _end(kind, size, tip, way(tip, other), line.pen)
    return found


def _end(kind, size, tip, back, pen):
    plain = replace(pen, dots=())
    if kind == tables.ARROW:
        return [head(tip, back, size, pen.colour)]
    if kind == tables.REVERSED:
        return [head(tip, (-back[0], -back[1]), size, pen.colour)]
    if kind == tables.TRIANGLE:
        points = [polar(tip, math.radians(angle), size / math.sqrt(3)) for angle in (90, 210, 330)]
        return [Line(points, plain, True)]
    if kind == tables.SQUARE:
        half = size / 2
        corners = ((-half, -half), (half, -half), (half, half), (-half, half))
        return [Line([(tip[0] + x, tip[1] + y) for x, y in corners], plain, True)]
    if kind == tables.STAR:
        ways = [math.radians(angle) for angle in (0, 60, 120)]
        return [Line([polar(tip, angle, size), polar(tip, angle + math.pi, size)], pen) for angle in ways]
    if kind == tables.CIRCLE:
        return [Arc(tip, size, 0, math.tau, pen)]
    return []


def zigzag(line, dot_size):
    """A break line, which has a zigzag every so often."""
    (start, end), step, size = line.points, 60 * dot_size, 10 * dot_size
    ahead, length = way(start, end), math.dist(start, end)
    side = -ahead[1], ahead[0]
    count = min(int(length / step), 10000)
    points = [start]
    for number in range(count):
        middle = length / 2 + (number - (count - 1) / 2) * step
        for off, up in ((-0.6, 0), (-0.3, 1), (0.3, -1), (0.6, 0)):
            points.append(along(along(start, ahead, middle + off * size), side, up * size))
    return Line([*points, end], line.pen)


def around(box, flags, arrow, pen, size):
    """The frame of a text and the line to what it's about, where a millimetre is this long."""
    start, end, top = box[0], box[1], box[3]
    level, up = way(start, end), way(start, top, (0.0, 1.0))
    margin = MARGIN * size
    corners = [
        along(along(corner, level, across * margin), up, high * margin)
        for corner, across, high in zip(box, (-1, 1, 1, -1), (-1, -1, 1, 1), strict=True)
    ]
    middle = tuple(sum(values) / 4 for values in zip(*box, strict=True))
    points_at = bool(flags & (NOTE | ITEM))
    found, reach = [], corners[0]
    if flags & CIRCLED:
        radius = math.dist(start, box[2]) / 2
        found.append(Arc(middle, radius, 0, math.tau, pen))
        reach = along(middle, way(middle, arrow), radius)
    elif flags & ROUNDED:
        radius = math.dist(corners[0], corners[3]) / 2
        turn = math.atan2(up[1], up[0])
        for ends, angle in ((corners[1:3], turn - math.pi), ((corners[3], corners[0]), turn)):
            centre = tuple(sum(values) / 2 for values in zip(*ends, strict=True))
            found.append(Arc(centre, radius, angle, angle + math.pi, pen))
        found += [Line(corners[:2], pen), Line(corners[2:], pen)]
    elif flags & FRAMED:
        found.append(Line(corners, pen, True))
    elif flags & RULED or points_at:
        found.append(Line([corners[0] if points_at else along(corners[0], level, margin), corners[1]], pen))
    if points_at:
        found.append(Line([arrow, reach], pen))
    return found
