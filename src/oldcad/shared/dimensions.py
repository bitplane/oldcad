"""What a dimension measures, in the way that DXF files say it, and a picture for one that has none."""

import math
from dataclasses import dataclass, replace

from oldcad.model.shapes import Arc, Fill, Line, Pen, Text
from oldcad.shared import parts

ROTATED, ALIGNED, ANGULAR, DIAMETER, RADIUS, THREE_POINT, ORDINATE = range(7)
KINDS = ("linear", "aligned", "angle between lines", "diameter", "radius", "angle", "ordinate")
ANGLES = {"horizontal": 0, "vertical": math.pi / 2}
STRAIGHT = ("linear", "aligned", "along", "level")
STRAIGHTEST = 1e-6  # how much a line can lean and still count as level, or as along another
SIDES = {13: "first", 10: "second end", 15: "second", 14: "first end", 16: "line"}
# What the points of a dimension are if it doesn't say, by its kind and how many there are.
USUAL = {
    **{(kind, 2): ("first", "second") for kind in STRAIGHT},
    **{(kind, 3): ("first", "second", "line") for kind in (*STRAIGHT, *ANGLES, "turned")},
    ("radius", 2): ("centre", "edge"),
    ("radius", 3): ("centre", "edge", ""),
    ("diameter", 2): ("far", "edge"),
    ("diameter", 3): ("centre", "edge", ""),
    ("radial", 1): ("centre",),
    ("radial", 2): ("centre", "edge"),
    ("diametric", 1): ("centre",),
    ("diametric", 2): ("far", "edge"),
    ("angle", 3): ("corner", "first", "second"),
    ("angle", 4): ("corner", "first", "second", "line"),
    ("angle", 5): tuple(SIDES.values()),
}
# How far it is from the start of a letter to the start of the next, in heights of a capital,
# for the font that a program without the right one is likely to use.
NARROW, WIDE = "il!|.:;,'`ijI", "mwMW@%"
LETTER = 0.8  # how wide a letter is, in heights


def length_of(text):
    """How long a text is, in heights of its capitals."""
    return sum(0.5 if letter in NARROW else 1.2 if letter in WIDE else 1 for letter in text)


@dataclass
class Measure:
    """The kind of a dimension, and its points by the codes that they have in a file."""

    type: int
    points: dict
    angle: float = 0
    across: bool = False  # it measures along x and not y, if it's an ordinate

    @property
    def value(self):
        points = self.points
        if self.type == ROTATED:
            (ax, ay), (bx, by) = points[13][:2], points[14][:2]
            return abs((bx - ax) * math.cos(self.angle) + (by - ay) * math.sin(self.angle))
        if self.type == ALIGNED:
            return math.dist(points[13][:2], points[14][:2])
        if self.type in (DIAMETER, RADIUS):
            return math.dist(points[10][:2], points[15][:2])
        if self.type == ORDINATE:
            return abs(points[13][0 if self.across else 1] - points[10][0 if self.across else 1])
        _, start, end = self.arc
        return end - start

    @property
    def arc(self):
        """The middle, start and end of an angle, which goes past the point on its arc."""
        points = {code: point[:2] for code, point in self.points.items()}
        if self.type == THREE_POINT:
            middle, ways = points[15], [_way(points[15], points[code]) for code in (13, 14)]
            on = points[10]
        else:
            middle = _meet(points[13], points[14], points[15], points[10])
            on = points.get(16, points[14])
            ways = [_way(middle, max(points[a], points[b], key=lambda point: math.dist(middle, point)))
                    for a, b in ((13, 14), (15, 10))]  # fmt: skip
        at = _way(middle, on)
        found = [ways, ways[::-1]]
        if self.type == ANGULAR:
            # The arc is in any of the four parts that two lines make, and never goes round more than half a turn.
            (a, b), half = ways, math.pi
            found += [(b, a + half), (a + half, b), (a, b + half), (b + half, a), (a + half, b + half)]
            found += [(b + half, a + half)]
            found = [(start, end) for start, end in found if (end - start) % math.tau <= half + 1e-9]
        for start, end in found:
            if (at - start) % math.tau <= (end - start) % math.tau:
                return middle, start, start + (end - start) % math.tau
        return middle, ways[0], ways[0] + (ways[1] - ways[0]) % math.tau


def _way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def _meet(a, b, c, d):
    """Where two lines cross."""
    turn = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
    if not turn:
        return a
    along = ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0])) / turn
    return a[0] + (b[0] - a[0]) * along, a[1] + (b[1] - a[1]) * along


def measure_of(shape):
    """What any program's dimension measures, or None if it's not something that DXF has."""
    style = shape.style if isinstance(shape.style, dict) else {}
    if isinstance(found := style.get("measure"), Measure):
        found = replace(found, points=dict(zip(found.points, shape.points, strict=True)))
    else:
        found = _measured(shape, style)
    return found if found and found.value > 0 else None


def _measured(shape, style):
    roles = shape.roles or USUAL.get((shape.kind, len(shape.points)), ())
    if len(roles) != len(shape.points):
        return None
    points = {role: point for role, point in zip(roles, shape.points, strict=True) if role}
    try:
        if "centre" in points or "edge" in points:
            return _across(shape, points)
        if "first end" in points:
            return Measure(ANGULAR, {code: points[role] for code, role in SIDES.items()})
        if "corner" in points:
            return _angle(shape, points)
        return _straight(shape, points, style)
    except KeyError:
        return None  # as one of them isn't there


def _straight(shape, points, style):
    first, second = points["first"], points["second"]
    codes = {13: first, 14: second, 10: points.get("line", second)}
    start, end = (first, points["way"]) if "way" in points else (codes[10], points.get("line end", codes[10]))
    if start[:2] != end[:2]:
        angle = math.remainder(_way(start, end), math.pi)
        lean = math.sin(angle - _way(first, second))
        if min(abs(math.sin(angle)), abs(math.cos(angle))) > STRAIGHTEST and abs(lean) < STRAIGHTEST:
            return Measure(ALIGNED, codes)
        return Measure(ROTATED, codes, angle)
    if shape.kind in ANGLES:
        return Measure(ROTATED, codes, ANGLES[shape.kind])
    if shape.kind in ("along", "turned") and "angle" in style and "line" in points:
        return Measure(ROTATED, codes, style["angle"])
    return Measure(ALIGNED, codes) if shape.kind in STRAIGHT else None


def _across(shape, points):
    """A radius or a diameter."""
    edge, far = points.get("edge"), points.get("far")
    centre = None if edge and far else points["centre"]
    whole = shape.kind in ("diameter", "diametric")
    if "towards" in points or not edge:
        radius = shape.radius or edge and math.dist(centre[:2], edge[:2])
        angle = getattr(shape.text_style, "angle", math.pi / 4)
        if to := next((to for to in (points.get("towards"), edge) if to and to[:2] != centre[:2]), None):
            angle = _way(centre, to)
        edge = centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)
    if not whole:
        return Measure(RADIUS, {10: points["centre"], 15: edge})
    far = far or tuple(2 * a - b for a, b in zip(centre[:2], edge[:2], strict=True))
    return Measure(DIAMETER, {10: far, 15: edge})


def _angle(shape, points):
    middle = points["corner"]
    turns = "start" in points
    start, end = (points[role] for role in (("start", "end") if turns else ("first", "second")))
    on = points.get("line")
    if not on:
        turn = _way(middle, end) - _way(middle, start)
        between = _way(middle, start) + (turn % math.tau if turns else _short(turn)) / 2
        reach = shape.radius or math.dist(middle[:2], start[:2])
        on = middle[0] + reach * math.cos(between), middle[1] + reach * math.sin(between)
    return Measure(THREE_POINT, {13: start, 14: end, 15: middle, 10: on})


def _short(turn):
    return (turn + math.pi) % math.tau - math.pi


def written(measure, places=4):
    """What a dimension says if it only has its measurement."""
    if measure.type in (ANGULAR, THREE_POINT):
        return f"{math.degrees(measure.value):.{places}f}".rstrip("0").rstrip(".") + "°"
    text = f"{measure.value:.{places}f}"
    text = text.rstrip("0").rstrip(".") if "." in text else text
    return {RADIUS: "R", DIAMETER: "Ø"}.get(measure.type, "") + text


def line_of(measure):
    """The ends of the dimension line of something straight."""
    points = {code: point[:2] for code, point in measure.points.items()}
    a, b, on = points[13], points[14], points[10]
    angle = measure.angle if measure.type == ROTATED else _way(a, b)
    cos, sin = math.cos(angle), math.sin(angle)

    def put(point):
        away = (on[1] - point[1]) * cos - (on[0] - point[0]) * sin
        return point[0] - away * sin, point[1] + away * cos

    return put(a), put(b)


def in_parts(shape, height):
    """The lines and text of any dimension, given how tall its letters are. They're plain if it's an odd one."""
    measure = measure_of(shape)
    if not measure:
        return parts.dimension(shape, height)
    return [replace(part, layer=shape.layer) for part in picture(measure, shape.text, height, shape.pen or Pen())]


def picture(measure, text, height, pen, middle=None):
    """The lines, arrows and text of a dimension, given how tall its letters are."""
    text = written(measure) if text in ("", "<>") else text.replace("<>", written(measure))
    points = {code: point[:2] for code, point in measure.points.items()}
    found, half = [], height / 5
    fill = Fill(pen.colour)

    def arrow(tip, angle):
        found.append(parts.arrow(tip, angle, height, half, "delta", None, fill))

    if measure.type in (ROTATED, ALIGNED):
        a, b = line_of(measure)
        angle = _way(a, b)
        found.append(Line([a, b], pen))
        for start, end in ((points[13], a), (points[14], b)):
            if length := math.dist(start, end):
                over = 1 + height / 2 / length
                far = tuple(p + (q - p) * over for p, q in zip(start, end, strict=True))
                found.append(Line([start, far], pen))
        arrow(a, angle)
        arrow(b, angle + math.pi)
        place = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    elif measure.type in (RADIUS, DIAMETER):
        a, b = points[10], points[15]
        angle = _way(a, b)
        found.append(Line([a, b], pen))
        arrow(b, angle + math.pi)
        if measure.type == DIAMETER:
            arrow(a, angle)
        place = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    elif measure.type == ORDINATE:
        a, b = points[13], points[14]
        found.append(Line([a, b], pen))
        place, angle = b, math.pi / 2 if measure.across else 0
    else:
        centre, start, end = measure.arc
        radius = math.dist(centre, points[10] if measure.type == THREE_POINT else points.get(16, points[14]))
        if not radius:
            return []
        found.append(Arc(centre, radius, start, end, pen))
        for at, way in ((start, 1), (end, -1)):
            tip = centre[0] + radius * math.cos(at), centre[1] + radius * math.sin(at)
            arrow(tip, at + way * math.pi / 2)
        between = (start + end) / 2
        place = centre[0] + radius * math.cos(between), centre[1] + radius * math.sin(between)
        angle = between - math.pi / 2
    if math.cos(angle) < -1e-9 or abs(math.cos(angle)) <= 1e-9 and math.sin(angle) < 0:
        angle += math.pi  # so that it can be read
    if middle:
        place, up = middle, -height / 2
    else:
        up = height / 2
    place = place[0] - up * math.sin(angle), place[1] + up * math.cos(angle)
    length = length_of(text) * height
    found.append(Text(place, text, "", height, LETTER * height, angle, align="centre", pen=pen, length=length))
    return found
