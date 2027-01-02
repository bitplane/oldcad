"""The edges and patterns of hatches, and other things that are spread over many pairs."""

import itertools
import math
from dataclasses import replace

from oldcad.formats.dxf.document import real
from oldcad.model.shapes import Arc, BSpline, Ellipse, Line, Outline, Rule
from oldcad.shared import curves


def bulged(a, b, bulge, pen):
    """The side of a polyline, which is an arc if it bulges."""
    length = math.dist(a[:2], b[:2])
    if not bulge or not length or abs(bulge) < 1e-9 or abs(bulge) > 1e6:
        return Line([a, b], pen)
    turn = 4 * math.atan(bulge)
    radius = length * (1 + bulge * bulge) / (4 * abs(bulge))
    away = length * (1 - bulge * bulge) / (4 * bulge)
    middle = [(p + q) / 2 for p, q in zip(a[:2], b[:2], strict=True)]
    centre = middle[0] - (b[1] - a[1]) / length * away, middle[1] + (b[0] - a[0]) / length * away
    start = math.atan2(a[1] - centre[1], a[0] - centre[0])
    return Arc((*centre, *a[2:]), radius, start, start + turn, pen)


def dashes(lengths):
    """The lengths of dashes and gaps in turn, starting with a dash."""
    if not any(length < 0 for length in lengths):
        return ()
    dot = sum(map(abs, lengths)) / 100
    joined = []
    for length in lengths:
        solid = length >= 0
        length = abs(length) or (dot if solid else 0)
        if joined and joined[-1][0] == solid:
            joined[-1][1] += length
        else:
            joined.append([solid, length])
    if len(joined) > 1 and joined[0][0] == joined[-1][0]:
        joined[0][1] += joined.pop()[1]
    if not joined[0][0]:
        joined.append(joined.pop(0))
    return tuple(length for _, length in joined) if len(joined) > 1 else ()


def edges(entity, pen):
    """The boundaries of a hatch, and how many of its pairs come before the ones for its pattern."""
    tags, place = entity.tags, 0
    while place < len(tags) and tags[place][0] != 91:
        place += 1
    found, count = [], int(real(tags[place][1])) if place < len(tags) else 0
    place += 1

    def take(code, default=0.0):
        """The value that comes next, if it has the right code."""
        nonlocal place
        if place < len(tags) and tags[place][0] == code:
            place += 1
            return real(tags[place - 1][1])
        return default

    def point(code):
        return take(code), take(code + 10)

    def clockwise(start, end, way):
        """An edge that goes clockwise has its angles measured that way too."""
        turn = (end - start) % math.tau or math.tau
        return (start, start + turn) if way else (-start, -start - turn)

    def side():
        """One side of an edge, or None if there isn't one."""
        kind = int(take(72))
        if kind == 1:
            return Line([point(10), point(11)], pen)
        if kind == 2:
            centre, radius = point(10), take(40)
            start, end = math.radians(take(50)), math.radians(take(51))
            return Arc(centre, radius, *clockwise(start, end, take(73, 1)), pen)
        if kind == 3:
            centre, long, ratio = point(10), point(11), take(40)
            start, end = math.radians(take(50)), math.radians(take(51))
            radii = math.hypot(*long), math.hypot(*long) * ratio
            return Ellipse(centre, radii, math.atan2(long[1], long[0]), *clockwise(start, end, take(73, 1)), pen)
        if kind != 4:
            return None
        degree, _rational, _periodic, knots, corners = (int(take(code)) for code in (94, 73, 74, 95, 96))
        knots = tuple(take(40) for _ in range(min(knots, len(tags))))
        points, weights = [], []
        for _ in range(min(corners, len(tags))):
            points.append(point(10))
            weights.append(take(42, 1))
        weights = tuple(weights) if len(set(weights)) > 1 and min(weights) > 0 else ()
        return BSpline(points, pen, max(1, degree), knots, weights) if len(points) > 1 else None

    if tags[place : place + 1] and tags[place][0] == 72:
        # An early draft of the format, with the sides of every edge in one list.
        parts = []
        while place < len(tags) and tags[place][0] == 72:
            parts.append(side())
        return [_edge(parts, pen) for parts in _loops(filter(_wide, parts))], place
    for _ in range(min(count, len(tags))):
        while place < len(tags) and tags[place][0] != 92:
            if tags[place][0] in (75, 76, 98):
                return found, place
            place += 1
        flags = int(take(92))
        parts = []
        if flags & 2:
            bulges, _closed, number = take(72), take(73, 1), int(take(93))
            corners = []
            for _ in range(min(number, len(tags))):
                x, y = point(10)
                corners.append(((x, y), take(42) if bulges else 0))
            if any(bulge for _, bulge in corners):
                sides = zip(corners, corners[1:] + corners[:1], strict=True)
                parts = [bulged(a, b, bulge, pen) for (a, bulge), (b, _) in sides if a != b]
            elif len(corners) > 2:
                found.append([corner for corner, _ in corners])
        else:
            parts = [side() for _ in range(min(int(take(93)), len(tags)))]
        parts = list(filter(_wide, parts))
        if parts:
            found.append(_edge(parts, pen))
    return found, place


def _edge(parts, pen):
    return parts[0] if len(parts) == 1 else Outline(_joined(parts), pen, True)


def _loops(parts):
    """Lists of sides that each end where they start."""
    found, current = [], []
    for part in parts:
        current.append(part)
        ends = [curves.flatten(side, math.inf) for side in current]
        first, last = ends[0][0], ends[-1][-1]
        if math.dist(first, last) <= 1e-6 * (1 + math.hypot(*first)):
            found.append(current)
            current = []
    return [*found, current] if current else found


def _wide(part):
    """Whether the side of an edge is there, and has a size if it's round."""
    if isinstance(part, Arc):
        return part.radius > 0
    return part is not None and (not isinstance(part, Ellipse) or min(part.radii) > 0)


def _joined(parts):
    """The sides of an edge, each going on from the one before. Some programs write them the other way round."""
    ends = [curves.flatten(part, 1e9) for part in parts]
    ends = [(points[0], points[-1]) for points in ends]
    found, at = [], None
    for part, (start, end) in zip(parts, ends, strict=True):
        if at is None and len(parts) > 1:
            after = ends[1]
            turned = min(math.dist(start, point) for point in after) < min(math.dist(end, point) for point in after)
        else:
            turned = at is not None and math.dist(at, end) < math.dist(at, start)
        found.append(_backwards(part) if turned else part)
        at = start if turned else end
    return found


def _backwards(part):
    if isinstance(part, Line):
        return replace(part, points=part.points[::-1])
    if isinstance(part, (Arc, Ellipse)):
        return replace(part, start=part.end, end=part.start)
    knots = tuple(part.knots[0] + part.knots[-1] - knot for knot in reversed(part.knots)) if part.knots else ()
    return replace(part, points=part.points[::-1], knots=knots, weights=part.weights[::-1])


def families(tags, pen=None):
    """Each set of lines in a pattern, as a rule."""
    found, current = [], {}

    def finish():
        if 53 in current:
            angle = math.radians(current[53])
            x, y = current.get(45, 0), current.get(46, 0)
            cos, sin = math.cos(angle), math.sin(angle)
            spacing, shift = y * cos - x * sin, x * cos + y * sin
            if spacing:
                lengths = current.get(49, [])
                parts = dashes(lengths)
                # They start with a dash here, which can come after a gap in the file.
                first = sum(map(abs, itertools.takewhile(lambda length: length < 0, lengths)))
                if parts and lengths[0] >= 0 and lengths[-1] >= 0 and len(lengths) > 1:
                    first = -sum(itertools.takewhile(lambda length: length >= 0, reversed(lengths)))
                origin = current.get(43, 0) + first * cos, current.get(44, 0) + first * sin
                shift = shift if spacing > 0 else -shift
                found.append(Rule(angle, abs(spacing), pen, parts, shift if parts else 0, origin))

    for code, value in tags:
        if code == 53:
            finish()
            current = {}
        if code == 49:
            current.setdefault(49, []).append(real(value))
        elif code in (53, 43, 44, 45, 46):
            current[code] = real(value)
    finish()
    return found
