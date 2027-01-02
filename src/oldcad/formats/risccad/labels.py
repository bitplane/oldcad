"""The program's dimensions and pointers, which are only a few points and a style in the file.

Everything here is in millimetres on the paper. The sizes and angles are from the program's own plots.
"""

import math
import struct
from dataclasses import dataclass

from oldcad.formats.risccad import tables
from oldcad.model.shapes import Arc, Line, Text
from oldcad.shared.fonts import risccad

# What each code stands for, and how it's drawn: with the arrows inside, outside, or only at one end.
INSIDE, OUTSIDE, FIRST, LAST = range(4)
VERTICAL_OUTSIDE = 0x5B
STRAIGHT = {
    0x46: ("linear", INSIDE),
    0x47: ("linear", OUTSIDE),
    0x48: ("linear", FIRST),
    0x49: ("linear", LAST),
    0x50: ("horizontal", INSIDE),
    0x51: ("horizontal", OUTSIDE),
    0x5A: ("vertical", INSIDE),
    VERTICAL_OUTSIDE: ("vertical", OUTSIDE),
}
DIAMETER, RADIUS = 0x64, 0x6E  # with 4 more after each, for the text outside the circle
ROUND = {DIAMETER + way: ("diameter", way) for way in range(5)} | {RADIUS + way: ("radius", way) for way in range(5)}
ARROW, TWO_ARROWS, BUBBLE, BENT_BUBBLE = range(0x82, 0x86)
POINTERS = {ARROW: "pointer", TWO_ARROWS: "pointer", BUBBLE: "bubble", BENT_BUBBLE: "bubble"}
KINDS = {code: kind for code, (kind, _) in (STRAIGHT | ROUND).items()}

ALIGNS = {1: "left", 2: "centre", 3: "right"}
GAP = 1  # between a point and the lines for it, or a line and its text
BARB = 15  # degrees from an arrow to each side of its head
NOTCH = 0.7  # how far back the head goes in the middle
SLASH = 60  # degrees from the line to the slash across it
BELOW = 1.25  # how far down a text goes if it is under its line, in heights
MARGIN, HANGING, ABOVE = 0.25, 0.75, 1.3125  # how far a box goes past its text, in heights


@dataclass
class Style:
    """How a dimension or pointer is drawn."""

    code: int
    size: float  # of its text
    arrow: float  # the length of its arrows, or of slashes if it's less than 0
    decimals: int = 0
    align: int = 2
    boxed: bool = False
    typed: float | None = None  # to show in place of the measurement, in micrometres
    before: str = ""
    after: str = ""


def length_of(text, size):
    """How long a text is, without the gap after its last letter."""
    return max(0, len(text) * risccad.STEP - risccad.STEP + risccad.LETTER) * size / risccad.GRID


def written(value, decimals):
    """A number the way that the program rounds it, where a half goes down."""
    shift = 10**decimals
    value = struct.unpack("<f", struct.pack("<f", value))[0]
    return f"{math.ceil(value * shift - 0.5) / shift:.{decimals}f}"


def measured(points, style):
    """The length that a dimension shows, in the unit of its points."""
    first, last = points[1:] if style.code not in (DIAMETER, RADIUS) else points[:2]
    kind = KINDS[style.code]
    if kind == "horizontal":
        return abs(first[0] - last[0])
    if kind == "vertical":
        return abs(first[1] - last[1])
    return math.dist(first, last) * (2 if kind == "diameter" else 1)


def worded(points, style, scale, unit):
    """The text of a dimension, which isn't in the file. The unit is in micrometres."""
    value = style.typed
    if value is None:
        value = measured(points, style) * 1000 * scale
    return f"{style.before}{written(value / unit, style.decimals)}{style.after}" if value else ""


def names_of(style):
    """What each point of a dimension is."""
    if style.code in STRAIGHT:
        return "line", "first", "second"
    return ("", "centre", "edge") if ROUND[style.code][1] else ("edge", "centre", "")


def _along(point, angle, length):
    return point[0] + math.cos(angle) * length, point[1] + math.sin(angle) * length


def _step(point, way, length):
    return point[0] + way[0] * length, point[1] + way[1] * length


def _degrees(way):
    """The whole degrees in an angle, as the program leaves out the rest."""
    return int(math.degrees(math.atan2(way[1], way[0])) % 360 + 1e-9) % 360


def _middle(a, b):
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def _back(way):
    return -way[0], -way[1]


def text(position, letters, size, degrees, pen, font, **more):
    return Text(
        position,
        letters,
        font,
        size,
        size * risccad.LETTER / risccad.GRID,
        math.radians(degrees),
        letter_spacing=risccad.STEP / risccad.LETTER - 1,
        proportional=False,
        pen=pen,
        length=length_of(letters, size),
        **more,
    )


def box(start, letters, size, degrees, pen):
    """The box round a text that starts at a point."""
    low = HANGING if tables.HANGING & set(letters) else MARGIN
    right = len(letters) * risccad.STEP / risccad.GRID
    corners = [(-MARGIN, -low), (right, -low), (right, ABOVE), (-MARGIN, ABOVE)]
    angle = math.radians(degrees)
    return Line([_along(_along(start, angle, x * size), angle + math.pi / 2, y * size) for x, y in corners], pen, True)


class Drawer:
    """Draws a dimension with a pen and a font."""

    def __init__(self, style, pen, font):
        self.style, self.pen, self.font = style, pen, font
        self.found = []

    def line(self, *points):
        self.found.append(Line(list(points), self.pen))

    def head(self, tip, way):
        """An arrow, or a slash in place of one."""
        size, degrees = self.style.arrow, _degrees(way)
        if size < 0:
            angle = math.radians(degrees + SLASH)
            self.line(_along(tip, angle, -size / 2), _along(tip, angle, size / 2))
        elif size:
            sides = [_along(tip, math.radians(degrees + turn), -size) for turn in (BARB, -BARB)]
            notch = _along(tip, math.radians(degrees), -size * NOTCH)
            self.found.append(Line([tip, sides[0], notch, sides[1]], self.pen, True))

    def text(self, start, way, letters, up=GAP, below=False):
        """A text above or below a line, given where the line is under its first letter."""
        up += GAP * self.style.boxed
        if below:
            up = GAP - up - BELOW * self.style.size
        start = _step(start, (-way[1], way[0]), up)
        self.found.append(text(start, letters, self.style.size, _degrees(way), self.pen, self.font))
        if self.style.boxed:
            self.found.append(box(start, letters, self.style.size, _degrees(way), self.pen))


def dimension(points, style, letters, pen, font):
    """The shapes of a dimension. The points are where its text goes, and the two that it measures."""
    drawer = Drawer(style, pen, font)
    if style.code in STRAIGHT:
        _straight(drawer, points, letters)
    else:
        _round(drawer, points, letters)
    return drawer.found


def _straight(drawer, points, letters):
    style = drawer.style
    place, first, last = points
    kind, how = STRAIGHT[style.code]
    if kind == "linear":
        size = math.dist(first, last)
        way = ((last[0] - first[0]) / size, (last[1] - first[1]) / size) if size else (1, 0)
        out = -way[1], way[0]
        apart = (place[0] - first[0]) * out[0] + (place[1] - first[1]) * out[1]
        ends = [_step(point, out, apart) for point in (first, last)]
    elif kind == "horizontal":
        way, out = (1 if first[0] <= last[0] else -1, 0), (0, 1)
        ends = [(point[0], place[1]) for point in (first, last)]
    else:
        # The first is the top one, if it was the second to be measured.
        first, last = last, first
        way, out = (0, -1 if last[1] <= first[1] else 1), (1, 0)
        ends = [(place[0], point[1]) for point in (first, last)]
    sides = [
        GAP if (end[0] - point[0]) * out[0] + (end[1] - point[1]) * out[1] >= 0 else -GAP
        for point, end in zip((first, last), ends, strict=True)
    ]
    starts = list(sides)
    if style.code == VERTICAL_OUTSIDE:
        # The program starts the line from the top point on the same side as the other one, even if it goes across.
        top = first[1] < last[1]
        starts[top] = sides[not top]
    for point, end, start, side, only in zip((first, last), ends, starts, sides, (FIRST, LAST), strict=True):
        if how in (INSIDE, OUTSIDE, only):
            drawer.line(_step(point, out, start), _step(end, out, side))
    length, back = length_of(letters, style.size), _back(way)
    level = kind != "linear"
    stub, shown = style.arrow + GAP, bool(letters)
    middle = _step(_middle(*ends), way, -length / 2)
    align = ALIGNS.get(style.align, "centre")
    if how == INSIDE:
        drawer.line(*ends)
        drawer.head(ends[0], back)
        drawer.head(ends[1], way)
        start = {
            "left": _step(ends[0], way, stub),
            "centre": middle,
            "right": _step(ends[1], back, stub + length),
        }[align]
        if shown:
            drawer.text(start, way, letters)
        return
    # The text is on a stub that's made longer for it, unless it's in the middle.
    longer = [stub, stub]
    above = GAP
    if how in (FIRST, LAST):
        longer[how == LAST] += length
        start = _step(ends[0], back, longer[0]) if how == FIRST else _step(ends[1], way, stub)
    elif align == "centre":
        start = middle
        above = GAP if level else 2 * GAP
    else:
        near = stub if level else style.arrow
        longer[align == "right"] = near + length
        start = _step(ends[0], back, near + length) if align == "left" else _step(ends[1], way, near)
    if how != LAST:
        drawer.head(ends[0], way)
    if how != FIRST:
        drawer.head(ends[1], back)
    if level:
        drawer.line(_step(ends[0], back, longer[0]), _step(ends[1], way, longer[1]))
    else:
        if how != LAST:
            drawer.line(ends[0], _step(ends[0], back, longer[0]))
        if how != FIRST:
            drawer.line(ends[1], _step(ends[1], way, longer[1]))
    if shown:
        drawer.text(start, way, letters, above, below=not level and apart < 0)


def _round(drawer, points, letters):
    style = drawer.style
    kind, how = ROUND[style.code]
    whole = kind == "diameter"
    place, centre, edge = points if how else (points[0], points[1], points[0])
    radius = math.dist(centre, edge)
    way = ((edge[0] - centre[0]) / radius, (edge[1] - centre[1]) / radius) if radius else (1, 0)
    back, far = _back(way), _step(centre, way, -radius)
    length, shown = length_of(letters, style.size), bool(letters)
    turned = 90 < _degrees(way) < 270
    if how == 0:
        drawer.line(edge, far if whole else centre)
        drawer.head(edge, way)
        if whole:
            drawer.head(far, back)
        along = back if turned and not whole else way
        middle = centre if whole else _middle(centre, edge)
        if shown:
            drawer.text(_step(middle, along, -length / 2), along, letters)
        return
    level = how in (1, 2)
    reach = max(math.dist(place, centre), radius if level else radius + length)
    end = _step(centre, way, reach)
    if how in (1, 3):
        drawer.line(edge, end)
        drawer.head(edge, back)
        if whole:
            drawer.line(far, _step(far, back, style.arrow + GAP))
            drawer.head(far, way)
    else:
        drawer.line(far if whole else centre, end)
        drawer.head(edge, way)
        if whole:
            drawer.head(far, back)
    if level:
        left = way[0] < 0
        drawer.line(end, _step(end, (-1 if left else 1, 0), length))
        start, along = _step(end, (1, 0), -length if left else 0), (1, 0)
    else:
        start, along = (end, back) if turned else (_step(end, back, length), way)
    if shown:
        drawer.text(start, along, letters)


def pointer(points, style, letters, pen, font):
    """An arrow, or one with a bubble on its other end."""
    drawer = Drawer(style, pen, font)
    start, tip = points[:2]
    if style.code in (ARROW, TWO_ARROWS):
        way = tip[0] - start[0], tip[1] - start[1]
        drawer.line(start, tip)
        drawer.head(tip, way)
        if style.code == TWO_ARROWS:
            drawer.head(start, _back(way))
        return drawer.found
    radius = length_of(letters.ljust(2), style.size) / 2 + 2 * GAP
    bend = points[2] if style.code == BENT_BUBBLE else tip
    if style.code == BENT_BUBBLE:
        drawer.line(tip, bend)
        drawer.head(tip, (tip[0] - bend[0], tip[1] - bend[1]))
    else:
        drawer.head(tip, (tip[0] - start[0], tip[1] - start[1]))
    drawer.found.append(Arc(start, radius, 0, math.tau, pen))
    away = math.dist(start, bend)
    if away:
        drawer.line(bend, tuple(a + (b - a) * radius / away for a, b in zip(start, bend, strict=True)))
    if letters:
        corner = start[0] - length_of(letters, style.size) / 2, start[1] - style.size / 2
        drawer.found.append(text(corner, letters, style.size, 0, pen, font))
    return drawer.found
