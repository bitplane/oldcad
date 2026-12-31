"""What a dimension measures, in the way that DXF files say it, and a picture for one that has none."""

import math
from dataclasses import dataclass, replace

from oldcad import parts
from oldcad.dxf import tables
from oldcad.shapes import Arc, Fill, Line, Text

ROTATED, ALIGNED, ANGULAR, DIAMETER, RADIUS, THREE_POINT, ORDINATE = range(7)
KINDS = ("linear", "aligned", "angle between lines", "diameter", "radius", "angle", "ordinate")
ANGLES = {"horizontal": 0, "vertical": math.pi / 2}
STRAIGHT = ("linear", "aligned", "along", "level")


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
        for start, end in (ways, ways[::-1]):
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
    found = _measured(shape, shape.style if isinstance(shape.style, dict) else {})
    return found if found and found.value > 0 else None


def _measured(shape, style):
    kind, points, count = shape.kind, shape.points, len(shape.points)
    if isinstance(found := style.get("measure"), Measure):
        return replace(found, points=dict(zip(found.points, points, strict=True)))
    if kind in ANGLES and count == 3 or "angle" in style and count == 3 and kind in ("along", "turned"):
        codes = dict(zip((13, 14, 10), points, strict=True))
        return Measure(ROTATED, codes, ANGLES.get(kind, style.get("angle", 0)))
    if count in (2, 3) and kind in STRAIGHT:
        return Measure(ALIGNED, {13: points[0], 14: points[1], 10: points[-1]})
    if kind in ("radius", "diameter") and count == 3:
        # The middle comes first, and the last is where the text is.
        far = tuple(2 * a - b for a, b in zip(points[0], points[1], strict=True))
        points = [points[0] if kind == "radius" else far, points[1]]
    elif kind in ("radial", "diametric") and count == 1 and shape.radius > 0:
        angle = getattr(shape.text_style, "angle", math.pi / 4)
        x, y = points[0][:2]
        across, up = shape.radius * math.cos(angle), shape.radius * math.sin(angle)
        points = [(x, y) if kind == "radial" else (x - across, y - up), (x + across, y + up)]
    if kind in ("radius", "diameter", "radial", "diametric") and len(points) == 2:
        return Measure(RADIUS if kind in ("radius", "radial") else DIAMETER, {10: points[0], 15: points[1]})
    if kind != "angle":
        return None
    if count == 5:
        return Measure(ANGULAR, dict(zip((13, 10, 15, 14, 16), points, strict=True)))
    if count == 4:
        return Measure(THREE_POINT, dict(zip((15, 13, 14, 10), points, strict=True)))
    if count != 3:
        return None
    middle, start, end = points
    between = _way(middle, start) + _short(_way(middle, end) - _way(middle, start)) / 2
    reach = shape.radius or math.dist(middle, start)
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
    length = tables.length_of(text) * height
    found.append(Text(place, text, "", height, tables.LETTER * height, angle, align="centre", pen=pen, length=length))
    return found
