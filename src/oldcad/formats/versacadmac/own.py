"""Makes dimensions from other programs into VersaCAD's.

Its own are a length along, across or up, and an angle. They have no number in them, as that's a text which comes right
after, so it can say anything. The arrows always have the program's size, and the lines beside an angle are loose ones.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.versacadmac import document as raw
from oldcad.model.shapes import Dimension, Line, Text
from oldcad.shared import dimensions
from oldcad.shared.dimensions import beside, towards

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
STRAIGHT, ANGLE = ("first", "second", "line", "line end"), ("corner", "first", "second", "line")
ARROW, SLASHES, LONG = 1, (2, 3), 2  # what can be on its ends: one of two slashes, or two more that the line goes past
LEVEL, UPRIGHT, FIRST, SECOND, BROKEN, OUTSIDE = 1, 2, 4, 8, 0x10, 0x20  # bits of a length, and the mark comes next
BROKEN_ARC, CLOCKWISE, USUAL_ANGLE = 4, 0x80, 3  # bits of an angle
LEAST = 1e-6  # radians
FURTHEST = 6  # heights of its letters that a text can be from where the line has room for it


@dataclass
class Ours:
    """One that isn't in a file yet. The last two of its points are the start and the end of the room for its text."""

    mark: int
    flags: int


def remade(original, same, millimetre):
    """A drawing with this program's dimensions."""
    return dimensions.remade(original, same, lambda item: _ours(item, LETTERS * millimetre))


def _ours(item, usual):
    look, left = dimensions.look_of(item, usual), []
    if not look or not look.straight and look.measure.type not in (dimensions.ANGULAR, dimensions.THREE_POINT):
        return None
    if look.straight and not _is_square(look.measure):
        item, left = dimensions.along_itself(item)
        look = dimensions.look_of(item, usual)
        if not look:
            return None
    kinds = {kind for kind, _ in look.heads}
    if kinds & {"dot", "circle"}:
        return None
    shape = item.shapes[0]
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, usual, shape.pen)
    make = _length if look.straight else _angle
    word, points, roles, flags, others = make(look, drawn)
    mark = ARROW if kinds & {"arrow", "open"} else 0
    if "slash" in kinds:
        slashes = _slashes(look, drawn)
        others = [pair for pair in others if pair not in slashes]
        mark = SLASHES[_leans_forward(look, slashes)] + (LONG if look.straight and _goes_past(look, drawn) else 0)
    half = look.length / 2 + look.height / 2
    room = [towards(look.middle, look.angle, way * half) for way in (-1, 1)]
    points, roles = [*points, *room], (*roles, "", "")
    made = Dimension(word, points, 0, shape.text, pen, Ours(mark, flags), roles=roles, layer=shape.layer)
    others = [Line([*pair], pen, layer=shape.layer) for pair in (*others, *dimensions.segments(left))]
    texts = [part for part in drawn if isinstance(part, Text) and part.text.strip()]
    if not look.straight:
        # Its letters have no sign for degrees, and it doesn't write one either.
        texts = [replace(part, text=part.text.replace("°", "")) for part in texts if part.text.strip() != "°"]
    return replace(item, shapes=[made, *texts, *others], drawn=None)


def _is_square(measure):
    """Whether a length goes straight across or up."""
    a, b = measure.tips
    way = dimensions.way_to(a, b) % (math.pi / 2)
    return min(way, math.pi / 2 - way) < LEAST


def _slashes(look, drawn):
    """The short lines across the ends."""
    tips, size = look.measure.tips, max(size for _, size in look.heads)
    return [
        pair
        for pair in dimensions.segments(drawn)
        if any(
            math.dist([sum(ends) / 2 for ends in zip(*pair, strict=True)], tip) < size / 4
            and math.dist(*pair) < size * 4
            for tip in tips
        )
    ]


def _leans_forward(look, slashes):
    """Whether they go up towards the end of the line, and not back."""
    a, b = look.measure.tips
    way = dimensions.way_to(a, b)
    return not slashes or math.sin(2 * (dimensions.way_to(*slashes[0]) - way)) > 0


def _goes_past(look, drawn):
    a, b = look.measure.tips
    way = dimensions.way_to(a, b)
    return dimensions.goes_on(drawn, (a, way + math.pi), (b, way), look.height / 10)


def _length(look, drawn):
    first, second = (look.measure.points[code][:2] for code in (13, 14))
    a, b = look.measure.tips
    way, long, size = dimensions.way_to(a, b), math.dist(a, b), look.head
    flags = sum(bit for bit, found in zip((FIRST, SECOND), look.extensions, strict=True) if found)
    if size and dimensions.goes_on(drawn, (a, way + math.pi), (b, way), size):
        flags |= OUTSIDE
    along, across = beside(look.middle, a, b)
    if 0 < along < long and abs(across) < look.height / 2:
        flags |= BROKEN
    others = [*dimensions.other_lines(look, drawn, [(a, b), (first, a), (second, b)])]
    # A text that's outside can have a line to it.
    far = max(4 * size, 2 * look.height)
    for low, high in dimensions.along(drawn, a, b, look.height / 20):
        if low < -far:
            others.append((towards(a, way, low), a))
        if high > long + far:
            others.append((b, towards(a, way, high)))
    return "linear dimension", [first, second, a, b], STRAIGHT, flags, others


def _angle(look, drawn):
    centre, *_ = look.measure.arc
    radius = math.dist(centre, look.measure.on)
    broken = abs(math.dist(centre, look.middle) - radius) < look.height / 2
    points = [centre, *look.measure.tips, look.measure.on]
    others = [*dimensions.other_lines(look, drawn, [])]
    return "angular dimension", points, ANGLE, BROKEN_ARC if broken else 0, others


def round_to(start, sweep, middle, flags):
    """How far round the line of an angle goes, and where the middle of its number is on the way there. One that goes
    clockwise has the size of what's left of the circle."""
    turn = sweep - math.tau if flags & CLOCKWISE else sweep
    return turn, start + math.copysign((middle - start) * (1 if turn > 0 else -1) % math.tau, turn)


def values(shape):
    """What goes in the file for one: its kind, where it starts, and its numbers from 0x50 on with their form."""
    points, style = [point[:2] for point in shape.points], shape.style
    low, high = points[-2:]
    if shape.roles[0] == "corner":
        centre, start, end = dimensions.measure_of(shape).arc
        way = 0
        if end - start > math.pi:
            start, end, way = end, start + math.tau, CLOCKWISE
        on = points[3]
        radius = math.dist(centre, on)
        begin, stop = (towards(centre, turn, radius) for turn in (start, end))
        middle = (low[0] + high[0]) / 2, (low[1] + high[1]) / 2
        flags = USUAL_ANGLE | way | style.flags | style.mark << 4
        numbers = (
            *(stop[0] - begin[0], stop[1] - begin[1], start % math.tau, radius, end - start),
            *(math.dist(low, high) / 2 / radius, dimensions.way_to(centre, middle) % math.tau, flags),
        )
        return raw.ANGULAR, begin, "4d3fH", numbers
    first, second, a, b = points[:4]
    across, up = second[0] - first[0], second[1] - first[1]
    way, flags = dimensions.way_to(a, b), style.flags | style.mark << 6
    if abs(math.sin(way - math.atan2(up, across))) > LEAST:
        flags |= LEVEL if abs(b[0] - a[0]) > abs(b[1] - a[1]) else UPRIGHT
    depth = a[1] - first[1] if flags & LEVEL else a[0] - first[0] if flags & UPRIGHT else beside(a, first, second)[1]
    places = sorted(beside(point, a, b)[0] for point in (low, high))
    numbers = across, up, depth, (places[1] - places[0]) / 2, sum(places) / 2, flags
    return raw.LINEAR, first, "5dH", numbers


def joined(shape, text):
    """The dimension that some lines and the text after them are, or None if the text is about something else."""
    measure = dimensions.measure_of(shape)
    if not measure or measure.value <= 0:
        return None
    found = dimensions.reading(text.text, measure)
    *_, low, high = shape.points
    far = math.dist([sum(pair) / 2 for pair in zip(low, high, strict=True)], dimensions.middle_of(text))
    room = math.dist(low, high) - text.length - text.height
    if far > FURTHEST * text.height or not found and abs(room) > text.height:
        return None
    words = f"{found.before}<>{found.after}".strip() if found else text.text
    return replace(shape, text="" if words == "<>" else words)
