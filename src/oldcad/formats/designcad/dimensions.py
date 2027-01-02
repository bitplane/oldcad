"""How DesignCAD writes and draws a dimension, from the points that it keeps of it."""

import math
from dataclasses import dataclass, field, replace
from fractions import Fraction

from oldcad.formats.designcad import tables
from oldcad.model.shapes import Text, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import ALIGNED, DIAMETER, ORDINATE, RADIUS, ROTATED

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


# Another program's dimensions, as ones of its own.

OURS = {"arrow": 4, "open": tables.ARROW, "slash": tables.SLASH, "dot": tables.DOT, "circle": 7, "": tables.NO_HEAD}
USUAL = {ANGLE: "(((+000050", LINEAR: "(((((((((,000050", ACROSS: "(((+000050"}  # what's after the first two codes
MOST_DECIMALS = 8


@dataclass
class Made:
    """What goes with a dimension that has the points that DesignCAD needs."""

    kind: int
    style: Style
    head: float  # how long the arrowheads are, in heights of its letters

    @property
    def text(self):
        """Its settings, as the file has them."""
        style = self.style
        found = "".join(chr(code + ord("(")) for code in (style.decimals, style.head, style.form))
        found += USUAL[self.kind][1:]
        found += "".join(f"{code}{part}" for code, part in (("\x01", style.before), ("\x02", style.after)) if part)
        return f"{found}\x05C\x07100"


def as_ours(item, usual):
    """An object whose dimension is one of DesignCAD's, or None if it can't be, or would look quite different.

    `usual` is how tall letters are if there's no picture to say.
    """
    shape = item.shapes[0]
    measure = dimensions.measure_of(shape)
    if not measure or measure.type == ORDINATE:
        return None
    drawn = item.drawn or dimensions.picture(measure, shape.text, usual, shape.pen)
    tips = measure.tips
    text = next((part for part in drawn if isinstance(part, Text) and not part.along and part.height > 0), None)
    ends = tips[1:] if measure.type == RADIUS else tips
    if not text or not dimensions.reaches(drawn, ends, text.height / 5):
        return None
    heads = [dimensions.head_at(drawn, tip, measure, text.height / 5) for tip in ends]
    said = (shape.text or dimensions.wording(drawn)).replace("<>", dimensions.written(measure))
    kind = {ROTATED: LINEAR, ALIGNED: LINEAR, RADIUS: ACROSS, DIAMETER: ACROSS}.get(measure.type, ANGLE)
    value = math.degrees(measure.value) if kind == ANGLE else measure.value
    style = _style(said, value, "°" if kind == ANGLE else "")
    if not style or len({name for name, _ in heads}) > 1:
        return None
    style.head = OURS[heads[0][0]]
    head = max(long for _, long in heads)
    points = _points(kind, measure, drawn, text, head)
    if not points or not math.isclose(picture(kind, points, 0).value, value, rel_tol=1e-6):
        return None
    made = Made(kind, style, head / text.height or 1)
    # Nothing here needs a radius, so that's how tall the letters are.
    shape = replace(shape, points=named((), points), radius=text.height, text=said, style=made)
    return replace(item, shapes=[shape])


def _style(said, value, sign):
    """The settings that write a number the same way, with whatever is around it. None if it isn't in there."""
    best = None
    for form in (DECIMAL, FRACTION, FEET, FEET_AND_FRACTION):
        for decimals in range(MOST_DECIMALS + 1):
            style = Style(decimals, form=form)
            number = style.write(value)
            before, found, after = said.partition(number)
            odd = before[-1:].isdigit() or before[-1:] in tuple(".,/-") or after[:1].isdigit()
            if found and not odd and not (after[:1] in tuple(".,/") and after[1:2].isdigit()):
                style.before, style.after = before, after.removeprefix(sign)
                if not best or len(number) > best[0]:
                    best = len(number), style
    return best and best[1]


def _points(kind, measure, drawn, text, head):
    """Where the lines, arrows and text are, in the order that the program has them."""
    a, b = measure.tips
    middle, half = dimensions.middle_of(text), text.height / 2
    up = -math.sin(text.angle), math.cos(text.angle)
    low = half + 2 * half * RAISED
    places = [tuple(m + u * far for m, u in zip(middle, up, strict=True)) for far in (-low, 2 * half - low)]
    if kind == ANGLE:
        centre, start, end = measure.arc
        between = (_turn(centre, middle) - start) % math.tau
        if between > end - start:
            return None  # the program would take it for the other side of the angle
        sides = [_side(drawn, centre, tip, half) or (tip, tip) for tip in (a, b)]
        return [centre, a, b, *sides[0], *sides[1], *places]
    first, second = _round_text(a, b, middle, text, half)
    if kind == LINEAR:
        ends = [measure.points[code][:2] for code in (13, 14)]
        if 2 * head > (long := math.dist(a, b)) > 0:
            # There's no room for both arrows, so they're outside.
            first, second = (
                tuple(p + (q - p) * far / long for p, q in zip(a, b, strict=True))
                for far in (-2 * head, long + 2 * head)
            )
        sides = [_side(drawn, point, tip, half) or (tip, tip) for point, tip in zip(ends, (a, b), strict=True)]
        return [*ends, *sides[0], *sides[1], first, a, second, b, *places]
    out = b
    if math.dist(a, middle) > math.dist(a, b) < math.dist(b, middle) + math.dist(a, b):
        out = _edge(b, middle, text, half)
    if measure.type == RADIUS:
        return [a, a, second if first != second else a, b, a, b, a, a, b, out, *places]
    return [first, a, second, b, a, b, a, a, b, out, *places]


def _turn(centre, point):
    return math.atan2(point[1] - centre[1], point[0] - centre[0])


def _side(drawn, point, tip, half):
    """The line from what's measured to one end of a dimension."""
    found, long = dimensions.extension(drawn, point, tip, half * 0.4), math.dist(point, tip)
    if not found or not long:
        return None
    return [
        tuple(p + (q - p) * far / long for p, q in zip(point, tip, strict=True)) for far in (found[0], long + found[1])
    ]


def _extent(text, way, half):
    """How far a text goes from its middle, in some direction. It's in the program's font, which can be wider."""
    long = max(text.length or 0, tables.length_of(text.text) * text.height * SPREAD)
    lean, wide = way - text.angle, (long + half) / 2
    along, across = abs(math.cos(lean)), abs(math.sin(lean))
    return min(wide / along if along > 1e-9 else math.inf, 1.5 * half / across if across > 1e-9 else math.inf)


def _round_text(a, b, middle, text, half):
    """Where the line between two points stops for the text and goes on, or its middle twice if they aren't near."""
    long, way = math.dist(a, b), _turn(a, b)
    cos, sin = math.cos(way), math.sin(way)
    along = (middle[0] - a[0]) * cos + (middle[1] - a[1]) * sin
    off = abs((middle[1] - a[1]) * cos - (middle[0] - a[0]) * sin)
    free = _extent(text, way, half)
    gap = (along - free, along + free) if off < half and free < along < long - free else (long / 2, long / 2)
    return [(a[0] + far * cos, a[1] + far * sin) for far in gap]


def _edge(start, middle, text, half):
    """Where a line to the middle of a text gets to it."""
    long, way = math.dist(start, middle), _turn(start, middle)
    far = max(0, long - _extent(text, way, half))
    return start[0] + far * math.cos(way), start[1] + far * math.sin(way)
