"""Works out the text and the parts of dimensions, which the file only has the main numbers of.

The rules are from the program's own pictures, listings and DXF files. Sizes in the file are in tenths of a millimetre
on paper, and `mm` is how long a millimetre on the paper is in the drawing's unit.
"""

import math
import re
from dataclasses import dataclass, replace

from oldcad.formats.allycad import document as raw
from oldcad.formats.allycad import tables
from oldcad.model.shapes import Arc, Area, Fill, Line, Outline, Text
from oldcad.shared import typefaces

LINE = 1.1  # from one line of text to the next, in heights
MARGIN = 0.047  # beside a text that's put by its left side
# How far the first line's letters are above its place, in heights, for each row of origins: bottom, middle and top.
FAR = 0.25, -0.383, -0.883
NEAR = -0.027, -0.383, -0.776  # for the origins from 11, which are closer to the letters
MIDDLE = 0.38  # from the bottom of the letters to the line that's kept for the text of a dimension
ROOM = 2.5  # how long a dimension's line has to be for its arrows to go inside, in lengths of an arrow
SPACE = 1 / 3  # between a line and the text at its end
SLANT = math.radians(12)
UNDER, THROUGH = -0.04, 0.25  # where the lines for text are, in heights
BLOB = 0.5  # the radius of a blob on an arrow, in lengths
ARROW, SPOT, SLASH = range(3)


@dataclass
class Sizes:
    """The settings for dimensions, in millimetres on paper."""

    style: raw.Style
    gap: float = 2.5  # between what's measured and its line
    over: float = 2.5  # how far the line goes on
    length: float = 3  # of an arrow
    width: float = 1

    @classmethod
    def parse(cls, record):
        if record is None:
            return cls(raw.Style(pen=5))
        return cls(raw.Style.parse(record, 66), *(size / 10 for size in record.all("4d", 22)))


def length_of(text, style):
    """How long a line of text is on paper, in millimetres."""
    size = style.width / tables.AVERAGE if style.width > 0 else style.height * tables.EM
    return typefaces.length_of(text, style.font) * size / 10


def written(position, text, style, mm, pen):
    """Text, with any line or bubble that belongs to it."""
    lines = re.split(r"\\[nN]|\n", text)
    height = style.height / 10
    longest = max((length_of(line, style) for line in lines), default=0)
    column, row = divmod(max(style.origin % 10, 1) - 1, 3) if style.origin % 10 else (0, 0)
    near = style.origin > 10 or not style.origin % 10
    # From its place to the left of the first line.
    along = [0 if near else MARGIN * height, -longest / 2, 2 * MARGIN * height * near - longest][column]
    if not style.origin:
        along = -length_of(lines[0].replace(",", ".").partition(".")[0], style)
    more = (len(lines) - 1) * LINE * style.spacing * height
    up = (NEAR if near else FAR)[row] * height + more * (1 - row / 2)
    side = style.flags >> 12 & 3
    align = {1: "centre", 2: "right"}.get(side, "left")
    along += longest * {"left": 0, "centre": 0.5, "right": 1}[align]
    angle = math.radians(style.angle / 10)
    cos, sin = math.cos(angle), math.sin(angle)

    def at(x, y):
        return position[0] + (x * cos - y * sin) * mm, position[1] + (x * sin + y * cos) * mm

    capital = tables.capital(style.font)
    shape = Text(
        at(along, up),
        "\n".join(lines),
        style.font,
        capital * height,
        longest / max(map(len, lines)) if longest else 0,
        angle,
        SLANT if style.flags & raw.ITALIC else 0,
        align,
        line_spacing=LINE * style.spacing / capital,
        bold=bool(style.flags & raw.BOLD),
        pen=pen,
        on_paper=True,
        length=longest,
    )
    more_lines = []
    for flag, place in ((raw.UNDERLINE, UNDER), (raw.STRUCK_OUT, THROUGH)):
        for number, line in enumerate(lines if style.flags & flag else ()):
            length = length_of(line, style)
            left = along - length * {"left": 0, "centre": 0.5, "right": 1}[align]
            y = up + place * height - number * LINE * style.spacing * height
            more_lines.append(
                Line([at(left, y), at(left + length, y)], replace(pen, width=0.05 * height, on_paper=True))
            )
    if style.flags & raw.BUBBLE:
        left = along - longest * {"left": 0, "centre": 0.5, "right": 1}[align]
        more_lines.append(bubble(left, left + longest, up - more, up + capital * height, height, angle, at, mm, pen))
    return shape, more_lines


def bubble(left, right, bottom, top, height, angle, at, mm, pen):
    """A box with round ends."""
    low, high = bottom - 0.1 * height, top + 0.15 * height
    radius, middle = (high - low) / 2, (high + low) / 2
    quarter = math.pi / 2
    parts = [
        Line([at(left, low), at(right, low)], pen),
        Arc(at(right, middle), radius * mm, angle - quarter, angle + quarter, pen),
        Line([at(right, high), at(left, high)], pen),
        Arc(at(left, middle), radius * mm, angle + quarter, angle + 3 * quarter, pen),
    ]
    return Outline(parts, pen, True)


def arrow(tip, way, length, width, kind, pen):
    """What's on the end of a line that arrives this way, and how much of the line it takes the place of."""
    x, y = tip
    cos, sin = way
    if kind == SPOT:
        return Area([Arc(tip, length * BLOB, 0, math.tau, pen)], Fill(pen.colour)), 0
    if kind == SLASH:
        across, up = (cos - sin) * width / 2, (cos + sin) * width / 2
        return Line([(x - across, y - up), (x + across, y + up)], pen), 0
    base = x - length * cos, y - length * sin
    corners = [tip, *((base[0] + side * sin * width / 2, base[1] - side * cos * width / 2) for side in (1, -1))]
    return Area([corners], Fill(pen.colour)), length


def line_with_arrows(start, end, first, last, pen, length, width, kind=ARROW):
    """A straight line with an arrow on either end of it."""
    far = math.dist(start, end)
    if not far:
        return []
    way = (end[0] - start[0]) / far, (end[1] - start[1]) / far
    parts = []
    for wanted, tip, side in ((first, start, -1), (last, end, 1)):
        if wanted:
            head, taken = arrow(tip, (side * way[0], side * way[1]), length, width, kind, replace(pen, dashes=()))
            parts.append(head)
            inner = tip[0] - side * way[0] * taken, tip[1] - side * way[1] * taken
            start, end = (inner, end) if side < 0 else (start, inner)
    return [Line([start, end], pen), *parts]


def in_box(box, text, sizes, mm, pen):
    """The text of a dimension, which goes along a line that the file has."""
    (ax, ay), (bx, by) = box
    angle = math.atan2(by - ay, bx - ax)
    down = MIDDLE * sizes.style.height / 10 * mm
    place = (ax + bx) / 2 + math.sin(angle) * down, (ay + by) / 2 - math.cos(angle) * down
    height = sizes.style.height / 10
    capital = tables.capital(sizes.style.font) * height
    length = length_of(text, sizes.style)
    width = length / (len(text) or 1)
    font = sizes.style.font
    return Text(place, text, font, capital, width, angle, align="centre", pen=pen, on_paper=True, length=length)


def _step(point, way, distance):
    return point[0] + way[0] * distance, point[1] + way[1] * distance


def _witness(point, end, way, gap, over, pen):
    """The line from what's measured to a little past the dimension, which goes this way if there's nowhere to go."""
    far = math.dist(point, end)
    if far > gap * 1e-6:
        way = (end[0] - point[0]) / far, (end[1] - point[1]) / far
    return [Line([_step(point, way, min(gap, far)), _step(end, way, over)], pen)]


def straight(points, place, angle, sizes, mm, pen):
    """The lines of a dimension between two points, along a line at an angle through its text."""
    along = math.cos(angle), math.sin(angle)
    ends = []
    parts = []
    for x, y in points:
        distance = (x - place[0]) * along[0] + (y - place[1]) * along[1]
        ends.append(_step(place, along, distance))
        parts += _witness((x, y), ends[-1], (-along[1], along[0]), sizes.gap * mm, sizes.over * mm, pen)
    length, width = sizes.length * mm, sizes.width * mm
    far = math.dist(*ends)
    if not far:
        return parts
    if far >= ROOM * length:
        return parts + line_with_arrows(*ends, True, True, pen, length, width)
    # There's no room for the arrows, so they point at it from outside.
    way = (ends[1][0] - ends[0][0]) / far, (ends[1][1] - ends[0][1]) / far
    for tip, side in ((ends[0], -1), (ends[1], 1)):
        parts += line_with_arrows(_step(tip, way, 2 * side * length), tip, False, True, pen, length, width)
    return parts


def ordinate(point, box, sizes, mm, pen):
    """A line from a point to the text that says how far along it is."""
    middle = tuple((a + b) / 2 for a, b in zip(*box, strict=True))
    angle = math.atan2(box[1][1] - box[0][1], box[1][0] - box[0][0])
    along = math.cos(angle), math.sin(angle)
    if (middle[0] - point[0]) * along[0] + (middle[1] - point[1]) * along[1] < 0:
        along = -along[0], -along[1]
    distance = (middle[0] - point[0]) * along[0] + (middle[1] - point[1]) * along[1] - math.dist(*box) / 2
    start, end = sizes.gap * mm, distance - SPACE * sizes.style.height / 10 * mm
    return [Line([_step(point, along, start), _step(point, along, end)], pen)] if end > start else []


def radius(centre, tip, place, box, whole, sizes, mm, pen):
    """A line to the edge of a circle, or right across it, and on to the text if that's outside."""
    start = (2 * centre[0] - tip[0], 2 * centre[1] - tip[1]) if whole else centre
    parts = line_with_arrows(start, tip, whole, True, pen, sizes.length * mm, sizes.width * mm)
    if math.dist(tip, place) > 1e-6 * mm:
        # A shelf for the text to stand on.
        far = max(box, key=lambda end: math.dist(end, place))
        angle = math.atan2(box[1][1] - box[0][1], box[1][0] - box[0][0])
        along = math.cos(angle), math.sin(angle)
        distance = (far[0] - place[0]) * along[0] + (far[1] - place[1]) * along[1]
        parts.append(Line([tip, place, _step(place, along, distance)], pen))
    return parts


def curved(centre, start, end, place, sizes, mm, pen):
    """An arc from one side of an angle to the other, through its text."""
    size = math.dist(centre, place)
    first, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, end))
    last += math.tau if last <= first else 0
    if not size:
        return []
    parts = []
    length, width = sizes.length * mm, sizes.width * mm
    turn = length / size
    for point, angle, side in ((start, first, 1), (end, last, -1)):
        way = math.cos(angle), math.sin(angle)
        tip = _step(centre, way, size)
        parts += _witness(point, tip, (-way[0], -way[1]), sizes.gap * mm, sizes.over * mm, pen)
        if 2 * turn < last - first:
            from_angle = angle + side * turn
            base = _step(centre, (math.cos(from_angle), math.sin(from_angle)), size)
            far = math.dist(base, tip)
            to = (tip[0] - base[0]) / far, (tip[1] - base[1]) / far
            parts.append(arrow(tip, to, length, width, ARROW, pen)[0])
    inside = turn if 2 * turn < last - first else 0
    return [Arc(centre, size, first + inside, last - inside, pen), *parts]
