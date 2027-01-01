"""Draws dimensions and leaders the way the program does, from the settings that are stored in each of them."""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.formats.visualcadd import document as raw
from oldcad.formats.visualcadd import tables
from oldcad.model.shapes import Arc, Area, Fill, Line, Text

# The properties of a dimension.
SHOULDER, WAY, TEXT, ARROW, SIDES, PARTS, UNITS, LEADER_ARROW = 3, 4, 5, 6, 7, 8, 22, 25
LINE, FIRST_ARROW, SECOND_ARROW, FIRST_SIDE, SECOND_SIDE, LETTERS = range(6)  # what a dimension is made of
TURNED, ALONG, LEVEL, UPRIGHT = range(4)  # which way a linear one goes
GAPPED, ABOVE = 0, 1  # where its text is
OPEN_DELTA, DELTA, WIRE, NOTCH, SLASH, CIRCLE, DOT = range(7)  # arrows
LIMITS, UNEVEN, EVEN, HIDDEN = 1, 2, 3, 4  # kinds of tolerance
STACK_GAP = 0.5  # in heights, before the two parts of an uneven one
TINY = 1e-9


@dataclass
class Style:
    """How a dimension is written, from its property 5."""

    height: float
    gap: float  # from the text to the line
    above: float
    tolerance: int
    level: int  # it's never turned
    more: float
    less: float
    times: float  # to multiply it by
    has_prefix: int
    has_suffix: int
    typed: int  # use the text that's kept with it
    wide: float
    spacing: float
    line_spacing: float
    proportional: int
    strings: tuple

    @classmethod
    def of(cls, entity):
        found = entity.find(TEXT) or raw.Property(TEXT, 0, b"")
        height, gap, above, tolerance, level, more, less = found.unpack("3d2B2d")
        times, has_prefix, has_suffix, typed = found.unpack("d2x3H", 50)
        wide, _, spacing, line_spacing, proportional = found.unpack("4dB", 74)
        strings = strings_of(found.extra)
        strings = (*strings, "", "", "")[:3]
        numbers = height, gap, above, tolerance, level, more, less, times, has_prefix, has_suffix, typed
        return cls(*numbers, wide, spacing, line_spacing, proportional, strings)

    def width(self, text):
        """How long a line of text is."""
        letters = tables.width(text, tables.USUAL_FONT, self.spacing, bool(self.proportional))
        return letters * self.height * self.wide


def strings_of(extra):
    """The strings after a property, which says how many there are."""
    found, place = [], 2
    for _ in range(int.from_bytes(extra[:2], "little")):
        size = int.from_bytes(extra[place : place + 2], "little")
        if place + 2 > len(extra):
            break
        found.append(extra[place + 2 : place + 2 + size].decode("cp1252", "replace").rstrip("\0"))
        place += 2 + size
    return tuple(found)


def arrow(entity, tag, tip, angle, pen, size):
    """An arrowhead whose tail is that way, or nothing if it doesn't have one."""
    found = entity.find(tag)
    if not found:
        return []
    kind, half, length = found.unpack("B2d")
    length *= size
    cos, sin = math.cos(angle), math.sin(angle)
    x, y = length * math.cos(half), length * math.sin(half)

    def at(along, across):
        return tip[0] + along * cos - across * sin, tip[1] + along * sin + across * cos

    if not length:
        return []
    if kind == SLASH:
        return [Line([at(x, y), at(-x, -y)], pen)]
    if kind == WIRE:
        return [Line([at(x, y), tip, at(x, -y)], pen)]
    if kind in (CIRCLE, DOT):
        edge = Arc(tip, abs(length) / 2, 0, math.tau, pen)
        return [edge if kind == CIRCLE else Area([edge], Fill(pen.colour), pen)]
    corners = [tip, at(x, y), at(x, -y)]
    if kind == OPEN_DELTA:
        return [Line(corners, pen, True)]
    if kind == NOTCH:
        corners.insert(2, at(x / 2, 0))
    return [Area([corners], Fill(pen.colour), pen)] if kind in (DELTA, NOTCH) else []


class Label:
    """Draws one dimension. The points are in the drawing's unit, and `size` is how many of them an inch is."""

    def __init__(self, entity, points, size, pens):
        self.entity = entity
        self.points = points
        self.size = size
        self.style = Style.of(entity)
        self.pens = [
            pens(*values) if shown else None
            for shown, *values in (
                (entity.find(PARTS) or raw.Property(PARTS, 0, bytes(48))).unpack("4H", 8 * place) for place in range(6)
            )
        ]
        self.shapes = []

    @property
    def measure(self):
        """What it says, if it's the measurement."""
        return {raw.LINEAR: self.linear, raw.ANGULAR: self.angular}.get(self.entity.kind, self.radial)

    def draw(self):
        self.measure()
        return self.shapes

    def line(self, a, b, part=LINE):
        if self.pens[part]:
            self.shapes.append(Line([a, b], self.pens[part]))

    def arrow(self, tip, angle, part):
        if self.pens[part]:
            self.shapes += arrow(self.entity, ARROW, tip, angle, self.pens[part], self.size)

    def rows(self, value, sign=""):
        """The lines of the text, as pairs of what it says and where it starts, and how long and high it all is.

        They start from the left end of the text and from the bottom of its first line.
        """
        style = self.style
        units = self.entity.find(UNITS) or raw.Property(UNITS, 0, b"")
        write = tables.angle_text if self.entity.kind == raw.ANGULAR else tables.length_text
        prefix, suffix, typed = style.strings
        prefix = prefix if style.has_prefix else ""
        suffix = suffix if style.has_suffix else ""
        step = style.line_spacing * style.height
        if style.tolerance == HIDDEN:
            return [], 0
        if style.typed:
            rows = (sign + typed).replace("\r", "").rstrip("\n").split("\n")
            return [(row, 0, -number * step) for number, row in enumerate(rows)], max(map(style.width, rows))
        more, less = (math.radians(end) if self.entity.kind == raw.ANGULAR else end for end in (style.more, style.less))
        value *= style.times
        if style.tolerance == LIMITS:
            rows = [prefix + sign + write(end, units) + suffix for end in (value - less, value + more)]
            low = -step / 2
            return [(rows[0], 0, low), (rows[1], 0, low + step)], max(map(style.width, rows))
        text = prefix + sign + write(value, units)
        if style.tolerance == EVEN:
            text += "±" + write(less, units)
        text += suffix
        if self.entity.kind != raw.ANGULAR and units.unpack("B", 16):
            other = replace(units, data=units.data[:10] + units.data[18:20] + units.data[12:])
            text += f" ({write(value, other)})"
        if style.tolerance != UNEVEN:
            return [(text, 0, 0)], style.width(text)
        ends = "-" + write(less, units), "+" + write(more, units)
        start = style.width(text) + STACK_GAP * style.height
        rows = [(text, 0, 0), (ends[0], start, -step / 2), (ends[1], start, step / 2)]
        return rows, start + max(map(style.width, ends))

    def text(self, value, middle, angle=0, sign="", along=0, up=None):
        """Write it with its middle somewhere, or beside that. Gives how long it is."""
        rows, length = self.rows(value, sign)
        height = self.style.height
        up = -height / 2 if up is None else up
        cos, sin = math.cos(angle), math.sin(angle)
        if self.style.level:
            # It has its middle where it would have been.
            x, y = along * self.size, (up + height / 2) * self.size
            middle = middle[0] + x * cos - y * sin, middle[1] + x * sin + y * cos
            angle, along, up, cos, sin = 0, 0, -height / 2, 1, 0
        pen = self.pens[LETTERS]
        for row, start, rise in rows if pen and height > 0 else ():
            if not row.strip():
                continue
            # Spaces before it still take up room.
            before = self.style.width(row) - self.style.width(row.lstrip())
            x, y = (along - length / 2 + start + before) * self.size, (up + rise) * self.size
            where = middle[0] + x * cos - y * sin, middle[1] + x * sin + y * cos
            self.shapes.append(self.letters(where, row.strip(), angle, pen))
        return length * self.size

    def letters(self, where, text, angle, pen, font=tables.USUAL_FONT, align="left"):
        style = self.style
        height = style.height * self.size
        return Text(
            where,
            text,
            font,
            height,
            tables.LETTER * height * style.wide,
            angle,
            align=align,
            line_spacing=style.line_spacing,
            proportional=bool(style.proportional),
            pen=pen,
            length=max(map(style.width, text.split("\n"))) * self.size,
        )

    def broken(self, a, b, length, gap):
        """A line with room for the text in its middle, if the text is shorter than it."""
        whole = math.dist(a, b)
        if length > whole:
            self.line(a, b)
            return
        part = (whole - length) / 2 - gap
        if part > 0:
            ends = [
                tuple(p + (q - p) * share / whole for p, q in zip(a, b, strict=True)) for share in (part, whole - part)
            ]
            self.line(a, ends[0])
            self.line(ends[1], b)

    @property
    def angle(self):
        """Which way the line of a straight one goes."""
        (a, b), (way, angle) = self.points[:2], self.way.unpack("B2xd")
        if way == ALONG:
            return math.atan2(b[1] - a[1], b[0] - a[0])
        return angle if way == TURNED else math.pi / 2 if way == UPRIGHT else 0

    @property
    def way(self):
        return self.entity.find(WAY) or raw.Property(WAY, 0, b"\1")

    def linear(self):
        a, b, place = self.points[:3]
        angle, where = self.angle, self.way.unpack("2B")[1]
        cos, sin = math.cos(angle), math.sin(angle)
        if cos < -TINY or abs(cos) <= TINY and sin < 0:
            cos, sin = -cos, -sin
        angle = math.atan2(sin, cos)

        def level(point):
            return point[0] * cos + point[1] * sin, point[1] * cos - point[0] * sin

        def back(along, up):
            return along * cos - up * sin, along * sin + up * cos

        ends = sorted(map(level, (a, b)))
        fixed, starts, offset, under, beyond = (self.entity.find(SIDES) or raw.Property(SIDES, 0, b"")).unpack("2B3d")
        up = level(place)[1]
        if fixed:
            height = level(a)[1]
            up = height + math.copysign(offset + under, up - height) * self.size
        for (along, height), part in zip(ends, (FIRST_SIDE, SECOND_SIDE), strict=True):
            to = math.copysign(self.size, up - height)
            first = height + to * offset if starts else up - to * under
            self.line(back(along, first), back(along, up + to * beyond), part)
        left, right = (back(along, up) for along, _ in ends)
        self.arrow(left, angle, FIRST_ARROW)
        self.arrow(right, angle + math.pi, SECOND_ARROW)
        middle = back((ends[0][0] + ends[1][0]) / 2, up)
        value = (ends[1][0] - ends[0][0]) / self.size
        length = self.text(value, middle, angle, up=self.style.above if where == ABOVE else None)
        if where == GAPPED:
            self.broken(left, right, length, self.style.gap * self.size)
        else:
            self.line(left, right)

    def radial(self):
        centre, edge, place = self.points[:3]
        radius, away = math.dist(centre, edge), math.dist(centre, place)
        across = self.entity.kind == raw.DIAMETER
        towards = place if away else edge
        angle = math.atan2(towards[1] - centre[1], towards[0] - centre[0])
        cos, sin = math.cos(angle), math.sin(angle)

        def at(along):
            return centre[0] + along * cos, centre[1] + along * sin

        flipped = cos < -TINY or abs(cos) <= TINY and sin < 0
        upright = angle + math.pi if flipped else angle
        shoulder, gap = (self.entity.find(SHOULDER) or raw.Property(SHOULDER, 0, b"")).unpack("2d")
        sign = "Ø" if across else "R"
        value = (2 * radius if across else radius) / self.size
        if away > radius:
            self.arrow(at(radius), angle + math.pi if across else angle, FIRST_ARROW)
            self.line(at(-radius if across else radius), place)
            along = gap + self.rows(value, sign)[1] / 2
            if self.style.level:
                flipped = place[0] <= centre[0]
                upright = 0
                along += shoulder
                self.line(place, (place[0] + (-shoulder if flipped else shoulder) * self.size, place[1]))
            self.text(value, place, upright, sign, along=-along if flipped else along)
        else:
            self.arrow(at(radius), angle + math.pi, FIRST_ARROW)
            length = self.text(value, at(0 if across else radius / 2), upright, sign)
            self.broken(at(-radius if across else 0), at(radius), length, gap * self.size)
        if across:
            self.arrow(at(-radius), angle, SECOND_ARROW)

    def angular(self):
        corner, first, second, place = self.points[:4]

        def way(point):
            return math.atan2(point[1] - corner[1], point[0] - corner[0])

        radius = math.dist(corner, place)
        start, turn = way(first), (way(second) - way(first)) % math.tau
        ends = [first, second]
        if (way(place) - start) % math.tau > turn:
            ends.reverse()
            start, turn = way(second), math.tau - turn
        starts, offset, under, beyond = (self.entity.find(SIDES) or raw.Property(SIDES, 0, b"")).unpack("xB3d")

        def at(angle, distance=radius):
            return corner[0] + distance * math.cos(angle), corner[1] + distance * math.sin(angle)

        for point, angle, part in zip(ends, (start, start + turn), (FIRST_SIDE, SECOND_SIDE), strict=True):
            distance = math.dist(corner, point)
            to = math.copysign(self.size, radius - distance)
            near = distance + to * offset if starts else radius - to * under
            self.line(at(angle, near), at(angle, radius + to * beyond), part)
        self.arrow(at(start), start + math.pi / 2, FIRST_ARROW)
        self.arrow(at(start + turn), start + turn - math.pi / 2, SECOND_ARROW)
        middle = at(start + turn / 2)
        length = self.text(turn, middle)
        pen = self.pens[LINE]
        if not pen or not radius:
            return
        # The arc stops where it gets near the text.
        gap = self.style.gap * self.size
        wide, high = (length + gap) / 2, (self.style.height * self.size + gap) / 2
        left, bottom = middle[0] - wide - corner[0], middle[1] - high - corner[1]
        cuts = [0, turn]
        for x in (left, left + 2 * wide):
            if abs(x) < radius:
                angle = math.acos(x / radius)
                cuts += [
                    way
                    for way in ((angle - start) % math.tau, (-angle - start) % math.tau)
                    if way < turn and bottom <= radius * math.sin(start + way) <= bottom + 2 * high
                ]
        for y in (bottom, bottom + 2 * high):
            if abs(y) < radius:
                angle = math.asin(y / radius)
                cuts += [
                    way
                    for way in ((angle - start) % math.tau, (math.pi - angle - start) % math.tau)
                    if way < turn and left <= radius * math.cos(start + way) <= left + 2 * wide
                ]
        cuts.sort()
        for a, b in itertools.pairwise(cuts):
            x, y = radius * math.cos(start + (a + b) / 2), radius * math.sin(start + (a + b) / 2)
            hidden = left < x < left + 2 * wide and bottom < y < bottom + 2 * high
            if b - a > TINY and (len(cuts) == 2 or not hidden):
                self.shapes.append(Arc(corner, radius, start + a, start + b, pen))


def leader(entity, points, size, pen):
    """A line to something, with its text at the other end. The last point only says which side that's on."""
    if len(points) < 2:
        return []
    solid = replace(pen, dashes=(), on_paper=False)
    angle = math.atan2(points[1][1] - points[0][1], points[1][0] - points[0][0])
    shapes = [*arrow(entity, LEADER_ARROW, points[0], angle, solid, size)]
    found = entity.find(SHOULDER)
    if len(points) == 2 or not found:
        return [Line(points, pen), *shapes]
    label = Label(entity, points, size, lambda *_: None)
    shoulder, gap = (length * size for length in found.unpack("2d"))
    side = points[-1][0] - points[-2][0]
    way = -1 if side < 0 else 1
    x, y = points[-2]
    line = points[:-1]
    if side:
        x += way * shoulder
        line = [*line, (x, y)]
    text = "\n".join(strings_of(found.extra)).replace("\r", "").strip("\n")
    if text.strip() and label.style.height > 0:
        font = found.data[16:49].split(b"\0")[0].decode("cp1252", "replace") or tables.USUAL_FONT
        x += way * gap
        if way < 0:
            x -= max(map(label.style.width, text.split("\n"))) * size
        shapes.append(label.letters((x, y - label.style.height * size / 2), text, 0, solid, font.upper()))
    return [Line(line, pen), *shapes]
