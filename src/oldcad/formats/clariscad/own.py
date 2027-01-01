"""Makes Claris CAD's own dimensions from another program's.

Each is a group of lines and a text with a number that says what it is, so it can look just as it did, apart from its
arrows, which are the program's. But when somebody moves its text, the program lays it out again, and then it goes by
the order of the lines. So those that it always has are there even if they weren't drawn, without a pen, and any others
are loose ones beside it.
"""

import itertools
import math
import struct
from dataclasses import dataclass, replace

from oldcad.formats.clariscad import document as raw
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Text
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS, beside, towards

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
MARGIN = 2.5  # points around a text, for the box that the program has there
LINEAR, ANGULAR, RADIAL, DIAMETRAL = "linear dimension", "angular dimension", "radius", "diameter"
CODES = {LINEAR: 0xC8604200, ANGULAR: 0xC820A200, RADIAL: 0xE8606800, DIAMETRAL: 0xE8608800}
ROLES = {
    LINEAR: ("first", "second", "line", "line end"),
    ANGULAR: ("corner", "first", "second", "line"),
    RADIAL: ("centre", "edge"),
    DIAMETRAL: ("far", "edge"),
}
IN_GROUP = 0x180  # what the start and end of a group have as their word
# Each part has a number that says what it is.
BOX, FIRST, SECOND, ARROWS, EDGE = 1, 1, 0.125, 0.0625, 0.25
LENGTH_TEXT, ANGLE_TEXT, ROUND_TEXT = 0.125, 0.5, 0.0625
LAST = {ANGULAR: (-0.5, 0)}  # and of the points that come last
USUAL_LAST = 0.25, 0.005, -0.005, 0


@dataclass
class Part:
    """A line or an arc, whose points are some of the dimension's."""

    count: int  # of its points. An arc has three: its centre, its start and its end
    ends: tuple = ("", "")
    seen: bool = True
    number: float = 0
    late: bool = False  # it comes after the text
    loose: bool = False  # it isn't in the group, as the program has no line like it


@dataclass
class Ours:
    """One that isn't in a file yet. After what it measures, its points are those of its parts, and of its text: where
    that starts, and how far across and up it goes."""

    parts: list
    text: Text


def remade(original, same, millimetre):
    """A drawing with this program's dimensions."""
    return dimensions.remade(original, same, lambda item: _ours(item, LETTERS * millimetre))


def _ours(item, usual):
    look, left = dimensions.look_of(item, usual), []
    if not look or not look.head:
        return None
    if look.straight:
        # The program measures from one point to the other, whichever way the line goes.
        item, left = dimensions.along_itself(item)
        look = dimensions.look_of(item, usual)
        if not look:
            return None
    shape, measure = item.shapes[0], look.measure
    drawn = item.drawn or dimensions.picture(measure, shape.text, usual, shape.pen)
    texts = [part for part in drawn if isinstance(part, Text)]
    if len(texts) > 1 or not texts[0].text.strip() or "\n" in texts[0].text or texts[0].mirrored:
        return None
    if texts[0].text.encode("mac_roman", "replace").decode("mac_roman") != texts[0].text:
        return None
    if not look.straight and measure.type not in (RADIUS, DIAMETER) and measure.value >= math.pi:
        return None  # as it's between two lines
    make = _straight if look.straight else _circle if measure.type in (RADIUS, DIAMETER) else _angle
    word, points, parts = make(look, drawn)
    if not any(any(part.ends) for part, _ in parts):
        return None
    parts += [(Part(2, loose=True), list(pair)) for pair in dimensions.segments(left)]
    pen = replace(shape.pen, dashes=(), dots=())
    others = [_drawn(part, places, pen, shape.layer) for part, places in parts if part.loose]
    parts = [(part, places) for part, places in parts if not part.loose]
    text = texts[0]
    level = towards((0, 0), text.angle, text.length or look.length)
    up = towards((0, 0), text.angle + math.pi / 2, text.height)
    x, y = text.position[:2]
    points = [*points, *(point for _, places in parts for point in places)]
    points += [(x, y), (x + level[0], y + level[1]), (x + up[0], y + up[1])]
    roles = ROLES[word] + ("",) * (len(points) - len(ROLES[word]))
    style = Ours([part for part, _ in parts], text)
    made = Dimension(word, points, 0, text.text, pen, style, roles=roles, layer=shape.layer)
    return replace(item, shapes=[made, *others], drawn=None)


def _drawn(part, points, pen, layer=None):
    """The line or arc for a part."""
    if part.count == 2:
        return Line(points, pen, ends=part.ends, layer=layer)
    centre, *ends = points
    low, high = (math.atan2(y - centre[1], x - centre[0]) for x, y in ends)
    radius = math.dist(*points[:2])
    return Ellipse(centre, (radius, radius), 0, low, low + (high - low) % math.tau, pen, layer=layer)


def _rest(look, drawn, known):
    """The lines that aren't along any of some others."""
    near, found = look.height / 20, []
    for pair in dimensions.segments(drawn):
        if any(max(abs(beside(point, a, b)[1]) for point in pair) < near for a, b in known if a != b):
            continue
        if any(max(math.dist(point, tip) for point in pair) < look.head * 1.5 for tip in look.measure.tips):
            continue  # as it's part of an arrow
        found.append((Part(2, loose=True), list(pair)))
    return found


def _along(look, drawn, a, b):
    """The lines along the one between two points, cut where those are, and with an arrow on each that goes up to one."""
    near, long, spans = look.height / 20, math.dist(a, b), []
    for pair in dimensions.segments(drawn):
        sides = [beside(point, a, b) for point in pair]
        if max(abs(across) for _, across in sides) < near:
            spans.append(sorted(along for along, _ in sides))
    start = [] if look.measure.type == RADIUS else [0]
    first, last = ([long], start) if _outside(look, drawn, a, b) else (start, [long])
    way, found = math.atan2(b[1] - a[1], b[0] - a[0]), []
    for low, high in (part for span in _joined(spans, near) for part in _cut(span, (0, long), near)):
        ends = tuple(
            "arrow" if any(abs(end - place) < near for place in places) else ""
            for end, places in ((low, first), (high, last))
        )
        found.append((Part(2, ends, number=ARROWS), [towards(a, way, low), towards(a, way, high)]))
    return sorted(found, key=lambda part: not any(part[0].ends))


def _unseen(point, **more):
    return Part(2, seen=False, **more), [point, point]


def _loose(parts):
    return [(replace(part, loose=True), points) for part, points in parts]


def _outside(look, drawn, a, b):
    """Whether its arrows point at each other from outside."""
    way = math.atan2(b[1] - a[1], b[0] - a[0])
    ends = [(b, way)] if look.measure.type == RADIUS else [(a, way + math.pi), (b, way)]
    return dimensions.goes_on(drawn, *ends, look.head)


def _joined(spans, near):
    found = []
    for low, high in sorted(spans):
        if found and low < found[-1][1] + near:
            found[-1][1] = max(found[-1][1], high)
        else:
            found.append([low, high])
    return found


def _cut(span, places, near):
    low, high = span
    stops = [low, *(place for place in places if low + near < place < high - near), high]
    return list(itertools.pairwise(stops))


def _straight(look, drawn):
    first, second = (look.measure.points[code][:2] for code in (13, 14))
    a, b = look.measure.tips
    parts = []
    for point, tip, found, number in zip((first, second), (a, b), look.extensions, (FIRST, SECOND), strict=True):
        gap, past = found or (0, 0)
        way = math.atan2(tip[1] - point[1], tip[0] - point[0])
        gap = min(gap, math.dist(point, tip))
        ends = [towards(point, way, gap), towards(tip, way, past)]
        parts.append((Part(2, seen=found is not None and ends[0] != ends[1], number=number), ends))
    lines = _along(look, drawn, a, b)
    lines = lines if len(lines) > 1 else [*lines, _unseen(b, number=ARROWS)]
    known = [(a, b), (first, a), (second, b)]
    return LINEAR, [first, second, a, b], [*parts, *lines[:2], *_loose(lines[2:]), *_rest(look, drawn, known)]


def _circle(look, drawn):
    """A radius or a diameter. There's a line from the centre that nobody sees, and then the one with the arrows."""
    a, b = look.measure.tips
    whole = look.measure.type == DIAMETER
    centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
    parts = [(Part(2, seen=False, number=FIRST), [centre, b])]
    lines = _along(look, drawn, a, b)
    lines = lines if len(lines) > 1 else [*lines, _unseen(b)]
    (line, ends), (to_text, rest), *others = lines
    parts += [(replace(line, number=SECOND), ends), (replace(to_text, number=ARROWS), rest)]
    parts += [_unseen(rest[1], number=SECOND, late=True), *_loose(others)]
    return DIAMETRAL if whole else RADIAL, [a, b], [*parts, *_rest(look, drawn, [(a, b)])]


def _angle(look, drawn):
    """An angle, with the lines beside it first. Its arrows are on short lines of their own."""
    centre, *ways = look.measure.arc
    radius, tips, near = math.dist(centre, look.measure.on), look.measure.tips, look.height / 5
    arms = dimensions.arms(drawn, look.measure, near)
    parts = []
    for way, arm, number in zip(ways, arms, (FIRST, SECOND), strict=True):
        ends = [towards(centre, way, reach) for reach in (arm or (radius * 0.9, radius))]
        parts.append((Part(2, seen=arm is not None, number=number), ends))
    arcs = [part for part in drawn if isinstance(part, Arc) and math.dist(part.centre, centre) < near]
    arcs = [arc for arc in arcs if abs(arc.radius - radius) < near]
    turn = look.head / radius
    outside = all(
        any((way - min(arc.start, arc.end)) % math.tau < abs(arc.end - arc.start) for arc in arcs)
        for way in (ways[0] - turn, ways[1] + turn)
    )
    spans = [sorted((arc.start, arc.end)) for arc in arcs] or [ways]
    if len(spans) == 1:
        (start, end), middle = spans[0], sum(spans[0]) / 2
        spans = [(start, middle), (middle, end)]
    curves = [
        (Part(3, number=number), [centre, *(towards(centre, way, radius) for way in span)])
        for span, number in zip(spans, (SECOND, EDGE, *[ARROWS] * len(spans)), strict=False)
    ]
    for way, tip, sign, number, curve in zip(ways, tips, (1, -1), (ARROWS, SECOND), curves[:2], strict=True):
        back = towards(centre, way + sign * turn * (-1 if outside else 1), radius)
        parts += [(Part(2, ("", "arrow"), number=number), [back, tip]), curve]
    known = [(centre, tip) for tip in tips]
    return ANGULAR, [centre, *tips, look.measure.on], [*parts, *_loose(curves[2:]), *_rest(look, drawn, known)]


def pieces(shape):
    """The lines and arcs of one with what each is, and its text, where they are now."""
    *places, start, along, up = shape.points[len(ROLES[shape.kind]) :]
    found = []
    for part in shape.style.parts:
        points, places = places[: part.count], places[part.count :]
        found.append((_drawn(part, points, shape.pen), part))
    text = shape.style.text
    bigger = math.dist(start, up) / text.height
    angle = math.atan2(along[1] - start[1], along[0] - start[0])
    text = replace(
        text, position=start, angle=angle, height=text.height * bigger, width=text.width * bigger,
        length=math.dist(start, along),
    )  # fmt: skip
    return found, text


def marked(record, number, kind=0):
    """A part of a dimension, with the number that says what it is."""
    data = bytearray(record.data)
    data[17] |= kind
    struct.pack_into(">f", data, 28, number)
    return replace(record, data=bytes(data))


def unseen(record):
    data = bytearray(record.data)
    struct.pack_into(">2H", data, 20, 0, 0)
    return replace(record, data=bytes(data))


def group(word, records):
    """The start and the end of a group, around what's in it."""
    boxes = [struct.unpack_from(">4i", record.data) for record in records]
    tops, lefts, bottoms, rights = zip(*boxes, strict=True)
    box = min(tops), min(lefts), max(bottoms), max(rights)
    first, last = (
        raw.Record(struct.pack(">4i4B2HII", *box, 0, kind, 0, 0, 0, 0, IN_GROUP, CODES[word]))
        for kind in (raw.START, raw.END)
    )
    return [first, *records, last]
