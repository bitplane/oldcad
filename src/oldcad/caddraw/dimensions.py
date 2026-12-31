"""Works out what a dimension or a line with arrows looks like, as the file only has its points and settings.

Everything's in millimetres on the paper.
"""

import math
from dataclasses import replace

from oldcad.caddraw import document as raw
from oldcad.caddraw import letters, tables
from oldcad.shapes import Arc, Area, Dimension, Fill, Line, Pen, Text

RADIUS_SIGN, DIAMETER_SIGN = "R", "Ø"  # that the program puts before the number


def _along(point, angle, length):
    return point[0] + math.cos(angle) * length, point[1] + math.sin(angle) * length


def _way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def sweep(start, end):
    """The angles of an arc, which always goes anticlockwise."""
    turn = (end - start) % math.tau
    return start, start + (turn or math.tau)


def _head(tip, angle, kind, size, pen):
    """What's on the end of a line, given the way from there along the line."""
    plain = replace(pen, dashes=())
    if kind in (tables.ARROW, tables.HOLLOW, tables.OPEN):
        half = tables.WIDE if kind == tables.OPEN else tables.SHARP
        sides = [_along(tip, angle + turn, size * tables.HEAD) for turn in (half, -half)]
        if kind == tables.OPEN:
            return [Line([sides[0], tip, sides[1]], plain)]
        corners = [tip, *sides]
        return [Area([corners], Fill(pen.colour), plain) if kind == tables.ARROW else Line(corners, plain, closed=True)]
    if kind == tables.SLASH:
        ends = [_along(tip, angle + math.pi / 4, size * length) for length in (-tables.STROKE, tables.STROKE)]
        return [Line(ends, plain)]
    if kind == tables.DOT:
        return [Area([Arc(tip, size * tables.DOT_SIZE, 0, math.tau, plain)], Fill(pen.colour), plain)]
    if kind == tables.CIRCLE:
        return [Arc(tip, size * tables.CIRCLE_SIZE, 0, math.tau, plain)]
    return []


def _split(kind):
    """A kind of end as the one that's like it but without any more line, and how much more there is."""
    if kind in tables.OUTSIDE:
        return kind - 1, tables.TAIL
    if kind in tables.LONGER:
        return kind - 1, tables.BIT
    return kind, 0


def with_ends(points, kinds, pen):
    """A straight line with what's on its ends."""
    points, tips, found = list(points), list(points), []
    for place, kind in zip((0, -1), kinds, strict=True):
        back = _way(points[place], points[-1 - place])
        plain, more = _split(kind)
        tips[place] = _along(points[place], back, -more * pen.width)
        found += _head(points[place], back + math.pi * (kind in tables.OUTSIDE), plain, pen.width, pen)
    return [Line(tips, pen), *found]


def arc_with_ends(arc, kinds, pen):
    """The same for an arc. Its arrowheads point the way that it goes at its ends."""
    ends, found = [arc.start, arc.end], []
    for place, kind in enumerate(kinds):
        side = -1 if place else 1
        plain, more = _split(kind)
        tip = _along(arc.centre, ends[place], arc.radius)
        if plain in (tables.ARROW, tables.HOLLOW, tables.OPEN) and arc.radius and kind not in tables.OUTSIDE:
            # The tail of an arrowhead is on the arc too.
            half = math.asin(min(1, tables.HEAD * pen.width / (2 * arc.radius)))
        else:
            half = 0
        back = ends[place] + side * (math.pi / 2 + half) + math.pi * (kind in tables.OUTSIDE)
        found += _head(tip, back, plain, pen.width, pen)
        if arc.radius:
            ends[place] -= side * min(more * pen.width / arc.radius, math.pi / 2)
    return [Arc(arc.centre, arc.radius, *ends, pen), *found]


def names_of(kinds, pen):
    """The nearest that a general line has for the ends, and their sizes."""
    names, sizes = [], []
    for kind in kinds:
        plain, _ = _split(kind)
        if plain in (tables.ARROW, tables.HOLLOW, tables.OPEN):
            names.append("arrow")
            sizes.append(tables.HEAD * pen.width)
        elif plain in (tables.DOT, tables.CIRCLE):
            names.append("bullet")
            sizes.append(2 * pen.width * (tables.DOT_SIZE if plain == tables.DOT else tables.CIRCLE_SIZE))
        else:
            names.append("")
            sizes.append(0)
    return tuple(names), tuple(sizes)


def ends_of(record):
    """The kinds of the two ends."""
    return record.settings[5], record.settings[7]


def words(record, pen):
    """The number with what's around it, over the middle of it and with its tolerances one over the other."""
    tall, small = (size / 100 for size in record.settings[:2])
    before, number, after, *tolerances = record.texts[:5]
    text = before + number + after
    angle = record.pairs[0][1] if record.kind == raw.LENGTH else record.pairs[1][0]
    length = letters.length_of(text) * tall / letters.HEIGHT
    ends = [letters.length_of(row) * small / letters.HEIGHT for row in tolerances]
    longest = max(ends)
    place = record.points[4 if record.kind == raw.LENGTH else 6 if record.kind == raw.ANGLE else 7]
    # The tolerances are taller than the number, which goes up to stay level with the middle of them.
    up = max(tables.GAP * tall, tables.UPPER * small - tall / 2)
    start = -(length + longest) / 2
    rows = [(start, up, tall, text)]
    rows += [
        (start + length, (tables.GAP + tables.UPPER * above) * small, small, row)
        for above, row in zip((1, 0), tolerances, strict=True)
    ]
    thin = Pen(colour=pen.colour)
    bar = []
    if record.kind == raw.ARC_LENGTH and text.strip():
        ends = [_along(_along(place, angle, along), angle + math.pi / 2, up + tables.BAR * tall)
                for along in (start, start + length)]  # fmt: skip
        bar = [Line(ends, thin)]
    return bar + [
        Text(
            _along(_along(place, angle, along), angle + math.pi / 2, up),
            row,
            letters.FONT,
            height,
            height * letters.WIDTH / letters.HEIGHT,
            angle,
            pen=thin,
        )
        for along, up, height, row in rows
        if row.strip() and height
    ]


def _up_to(point, on, pen):
    """The line from what's measured to a bit past the dimension line."""
    length = math.dist(point, on)
    return [Line([point, _along(on, _way(point, on), tables.BEYOND)], pen)] if length > 1e-9 else []


def _ends(record):
    """Where the arc of an angle starts and ends."""
    centre, near = record.points[0], record.points[4]
    return [_along(centre, angle, math.dist(centre, near)) for angle in record.pairs[0]]


def picture(record, pen):
    """The lines, arrows and letters of a dimension."""
    points, settings = record.points, record.settings
    found = []
    if record.kind == raw.LENGTH:
        first, second, one, other = points[:4]
        lines = with_ends([one, other], ends_of(record), pen) if one != other else []
    else:
        centre = points[0]
        if record.kind == raw.ANGLE:
            # The program works out the ends of the arc again, and they aren't always where the file has them.
            first, second = points[1:3]
            one, other = _ends(record)
        else:
            first, second, _, one, other = points[2:7]
        arc = Arc(centre, math.dist(centre, one), *sweep(*record.pairs[0]), pen)
        lines = arc_with_ends(arc, ends_of(record), pen)
    for seen, start, end in ((settings[4], first, one), (settings[6], second, other)):
        found += _up_to(start, end, pen) if seen else []
    if settings[3]:
        found += lines
    return found + words(record, pen) if settings[2] else found


def meaning(record, pen):
    """What a dimension measures."""
    points = record.points
    text = "".join(record.texts[:3]).strip()
    if record.kind == raw.LENGTH:
        first, second, one, other = points[:4]
        sign = record.texts[0].strip()
        if sign == RADIUS_SIGN and math.dist(second, one) < 1e-6:
            return Dimension("radius", [first, second], math.dist(first, second), text, pen, roles=("centre", "edge"))
        if sign == DIAMETER_SIGN:
            roles = "far", "edge", "", ""
            radius = math.dist(first, second) / 2
            return Dimension("diameter", [first, second, one, other], radius, text, pen, roles=roles)
        return Dimension("aligned", [first, second, one], 0, text, pen, roles=("first", "second", "line"))
    if record.kind == raw.ANGLE:
        centre = points[0]
        one, other = _ends(record)
        start, end = sweep(*record.pairs[0])
        middle = _along(centre, (start + end) / 2, math.dist(centre, one))
        return Dimension("angle", [centre, one, other, middle], 0, text, pen, roles=("corner", "start", "end", "line"))
    centre, _, first, second, _, one, other = points[:7]
    return Dimension("arc length", [centre, first, second, one, other], 0, text, pen, roles=("",) * 5)
