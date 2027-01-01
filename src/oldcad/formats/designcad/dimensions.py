"""How DesignCAD writes and draws a dimension, from the points that it keeps of it."""

import math
from dataclasses import dataclass, field
from fractions import Fraction

from oldcad.formats.designcad import tables

LINEAR, ANGLE, ACROSS, ALONG_ARC, FROM_CENTRE, FROM_ORIGIN, CHAMFER, COORDINATE = 75, 74, 76, 77, 78, 79, 80, 81
KINDS = {
    LINEAR: "linear",
    ANGLE: "angle",
    ALONG_ARC: "arc length",
    FROM_CENTRE: "radius",
    FROM_ORIGIN: "linear",
    CHAMFER: "chamfer",
    COORDINATE: "coordinate",
}
SIZES = {ANGLE: 9, LINEAR: 12, ACROSS: 12, ALONG_ARC: 11, FROM_CENTRE: 7, FROM_ORIGIN: 9, CHAMFER: 7, COORDINATE: 6}
DECIMAL, FRACTION, FEET, FEET_AND_FRACTION = range(4)
ALIGNS = {"L": "left", "C": "centre", "R": "right"}
SMALL = 0.5  # how big the limits of a tolerance are, next to the number
SPREAD, RAISED = 1.1, 0.1  # how much wider its text is than it would be, and how far up it goes, in heights


@dataclass
class Style:
    """The settings in front of a dimension's text."""

    decimals: int = 2
    head: int = tables.ARROW
    form: int = DECIMAL
    before: str = ""
    after: str = ""
    above: str = ""  # a tolerance's limits, or only the second if it's the same both ways
    below: str = ""
    align: str = "centre"
    gap: float = 1  # between the text and the line, in heights

    @classmethod
    def parse(cls, text):
        head, *parts = _split(text)
        codes = [ord(letter) - ord("(") for letter in head[:3]]
        if len(codes) < 3 or min(codes) < 0:
            return cls()
        found = cls(min(codes[0], 10), codes[1], codes[2])
        for part in parts:
            code, value = part[0], part[1:]
            if code == "\x07":
                found.gap = int(value) / 100 if value.isdigit() and len(value) < 5 else 1
            elif code == "\x05":
                found.align = ALIGNS.get(value[:1], "centre")
            elif name := {"\x01": "before", "\x02": "after", "\x03": "above", "\x04": "below"}.get(code):
                setattr(found, name, value)
        return found

    def write(self, value):
        """A length or an angle, as the program shows it."""
        if self.form == DECIMAL:
            return _rounded(value, self.decimals)
        if self.form == FRACTION:
            return _fraction(value, self.decimals)
        feet, inches = divmod(value * 12, 12)
        written = (_rounded if self.form == FEET else _fraction)(inches, self.decimals)
        if written.split(".")[0] == "12":
            feet, inches = feet + 1, 0
            written = (_rounded if self.form == FEET else _fraction)(inches, self.decimals)
        return f"{feet:.0f}' {written}\""


def _split(text):
    parts = [""]
    for letter in text:
        if letter < " ":
            parts.append("")
        parts[-1] += letter
    return parts


def _rounded(value, decimals):
    """A half goes up."""
    size = 10**decimals
    return f"{math.floor(value * size + 0.5 + 1e-7) / size:.{decimals}f}"


def _fraction(value, decimals):
    """To the nearest half, quarter, eighth and so on."""
    size = 2**decimals
    whole, part = divmod(math.floor(value * size + 0.5 + 1e-7), size)
    if not part:
        return str(whole)
    return f"{whole} {Fraction(part, size)}" if whole else str(Fraction(part, size))


@dataclass
class Picture:
    """What a dimension measures, and the lines, arcs and arrowheads that it's drawn with."""

    kind: str
    points: list
    roles: tuple
    value: float
    bottom: tuple  # of its text
    top: tuple
    lines: list = field(default_factory=list)
    arcs: list = field(default_factory=list)  # each is a centre, a radius and two angles, anticlockwise
    heads: list = field(default_factory=list)  # each is a tip and the way it points
    circles: list = field(default_factory=list)  # centres


def way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def picture(kind, points, size):
    """What there is to draw, given how long an arrowhead is."""
    found = _MADE[kind](points)
    if kind in (ANGLE, ALONG_ARC):
        _arc_heads(found, size)
    found.lines = [line for line in found.lines if math.dist(*line) > 1e-9 * (1 + math.hypot(*line[0]))]
    return found


def _arrow(found, a, b):
    """A line with an arrowhead, or neither if there was no room for them."""
    if math.dist(a, b) > 1e-6:
        found.lines.append((a, b))
        found.heads.append((b, way(a, b)))


def _linear(p):
    along = way(p[7], p[9]) if math.dist(p[7], p[9]) > 1e-6 else way(p[0], p[1])
    value = abs((p[1][0] - p[0][0]) * math.cos(along) + (p[1][1] - p[0][1]) * math.sin(along))
    roles = "first", "second", "line", "line end", "", ""
    found = Picture("linear", [p[0], p[1], p[7], p[9], p[10], p[11]], roles, value, p[10], p[11])
    found.lines = [(p[2], p[3]), (p[4], p[5])]
    _arrow(found, p[6], p[7])
    _arrow(found, p[8], p[9])
    return found


def _angle(p):
    corner, first, second = p[:3]
    start, end = way(corner, first), way(corner, second)
    middle = tuple((a + b) / 2 for a, b in zip(p[7], p[8], strict=True))
    on = way(corner, middle)
    # The text is on the arc, which says which way round it goes.
    if (on - start) % math.tau > (end - start) % math.tau:
        start, end = end, start
    end = start + (end - start) % math.tau
    found = Picture(
        "angle", [corner, first, second, middle], ("corner", "first", "second", "line"), end - start, *p[7:]
    )
    found.value = math.degrees(found.value)
    found.lines = [(p[3], p[4]), (p[5], p[6])]
    found.arcs = [(corner, math.dist(corner, first), start, end)]
    return found


def _across(p):
    if math.dist(p[0], p[1]) < 1e-6:
        found = Picture("radius", [p[4], p[5], p[10], p[11]], ("centre", "edge", "", ""), 0, p[10], p[11])
    else:
        found = Picture("diameter", [p[4], p[5], p[10], p[11]], ("far", "edge", "", ""), 0, p[10], p[11])
    found.value = math.dist(p[4], p[5])
    _arrow(found, p[0], p[1])
    _arrow(found, p[2], p[3])
    found.lines.append((p[8], p[9]))
    return found


def _along_arc(p):
    centre, start, end = p[0], way(p[0], p[7]), way(p[0], p[8])
    radius = math.dist(centre, p[7])
    end = start + ((end - start) % math.tau or math.tau)
    found = Picture("arc length", [p[0], p[7], p[8]], (), radius * (end - start), p[9], p[10])
    found.lines = [(p[3], p[4]), (p[5], p[6])]
    first, last = way(centre, p[1]), way(centre, p[2])
    found.arcs = [(centre, math.dist(centre, p[1]), first, first + ((last - first) % math.tau or math.tau))]
    return found


def _from_centre(p):
    found = Picture("radius", [p[0], p[1], p[5], p[6]], ("centre", "edge", "", ""), math.dist(p[0], p[1]), p[5], p[6])
    start, end = sorted((way(p[0], p[1]), way(p[0], p[2])))
    if end - start > math.pi:
        start, end = end, start + math.tau
    found.arcs = [(p[0], found.value, start, end)]
    _arrow(found, p[3], p[4])
    if math.dist(p[3], p[0]) < 1e-6:
        found.circles.append(p[0])
    return found


def _from_origin(p):
    points = [p[0], p[2], p[7], p[8]]
    found = Picture("linear", points, ("first", "second", "", ""), math.dist(p[0], p[2]), p[7], p[8])
    found.lines = [(p[3], p[4]), (p[5], p[6])]
    _arrow(found, p[1], p[2])
    if math.dist(p[0], p[1]) < 1e-6:
        found.circles.append(p[0])
    return found


def _chamfer(p):
    level = p[1][0], p[0][1]
    roles = "first", "second", "way", "", ""
    found = Picture("chamfer", [p[0], p[1], level, p[5], p[6]], roles, abs(p[1][0] - p[0][0]), p[5], p[6])
    found.lines = [(p[2], p[3])]
    _arrow(found, p[3], p[4])
    return found


def _coordinate(p):
    upright = abs(p[1][1] - p[0][1]) >= abs(p[1][0] - p[0][0])
    value = p[3][0] - p[2][0] if upright else p[3][1] - p[2][1]
    found = Picture("coordinate", [p[2], p[3], p[0], p[1]], (), abs(value), p[4], p[5])
    found.lines = [(p[0], p[1])]
    return found


_MADE = {
    LINEAR: _linear,
    ANGLE: _angle,
    ACROSS: _across,
    ALONG_ARC: _along_arc,
    FROM_CENTRE: _from_centre,
    FROM_ORIGIN: _from_origin,
    CHAMFER: _chamfer,
    COORDINATE: _coordinate,
}


def _arc_heads(found, size):
    """An arrowhead on each end of an arc."""
    [(centre, radius, start, end)] = found.arcs
    if not radius:
        found.arcs = []
        return
    lean = size / radius / 2
    for angle, turn in ((start, -1), (end, 1)):
        tip = centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)
        found.heads.append((tip, angle + turn * (math.pi / 2 - lean)))
