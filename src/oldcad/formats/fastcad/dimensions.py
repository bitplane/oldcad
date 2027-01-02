"""Makes FastCAD's own dimensions from another program's.

Each has all its settings. The program works out the number, but it can have another one and words around it. The text
is always in the middle of the line, in a gap.
"""

import math
import struct
from dataclasses import dataclass, replace

from oldcad.formats.fastcad import document as raw
from oldcad.formats.fastcad import labels, tables
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
HEADS = {
    "arrow": labels.FILLED,
    "open": labels.OPEN,
    "slash": labels.SLASH,
    "circle": labels.RING,
    "dot": labels.DISC,
}
ROUND = labels.SLASH, labels.RING, labels.DISC  # which are as wide as they're long
WORDS = 31  # letters around the number
MOST_DECIMALS = 15
NOTHING = 0xFFFFFFFF  # where the number of an object would be
CLOSE = 1e-6


@dataclass
class Ours:
    """The settings of one, whose lengths are in heights of its letters."""

    head: int = labels.NONE
    long: float = 0  # of an arrow, and how wide that is
    wide: float = 0
    gap: float = 0
    past: float = 0
    sides: tuple = (False, False)  # whether there's a line from each thing that's measured
    flags: int = 0
    before: str = ""
    number: str = ""
    after: str = ""
    font: str = ""
    proportional: bool = True


def remade(original, same, millimetre):
    """A drawing with this program's dimensions."""
    usual = LETTERS * millimetre
    return dimensions.remade(original, same, lambda item: _ours(item, usual))


def words_of(look, most=WORDS):
    """The number and what's round it, or None if the program can't write it. It adds the sign of a radius itself."""
    text, measure = look.text.strip(), look.measure
    said = dimensions.without_sign(text, measure)
    found = dimensions.around_number(said, measure)
    if not found or any(letter in found.number for letter in ",/ "):
        return None
    if measure.type in (RADIUS, DIAMETER) and said == text and not dimensions.reading(said, measure):
        return None
    words = (found.before + found.after).encode("cp1252", "replace")
    return found if len(words) <= most and dimensions.places_of(found.number) <= MOST_DECIMALS else None


def _ours(item, usual):
    look = dimensions.look_of(item, usual, one_arm=True)
    if not look:
        return None
    shape, measure, size = item.shapes[0], look.measure, look.height
    margin, loose = margin_of(look), []
    said = words_of(look)
    if not said:
        return None
    a, b = measure.tips
    (kind, long), *_ = look.heads[::-1]
    made = Ours(
        HEADS.get(kind, labels.FILLED) if long else labels.NONE, long / size, gap=look.gap / size, past=look.past / size
    )
    made.wide = made.long * (1 if made.head in ROUND else look.thin)
    made.before, made.number, made.after = said.before, said.number, said.after
    made.font, made.proportional = look.font, look.proportional
    if look.straight:
        points = [measure.points[13][:2], a, measure.points[14][:2], b]
        along, _ = dimensions.beside(look.middle, a, b)
        length = look.length + 2 * margin
        turned = abs(math.sin(look.angle)) > CLOSE
        way = (b[0] - a[0], b[1] - a[1])
        level, upright = (abs(one) <= CLOSE * math.hypot(*way) for one in way[::-1])
        if not turned and not level:
            # How much of the line a level text needs.
            length = min(length, (size + 2 * margin) * math.hypot(*way) / (abs(way[1]) or 1))
        if not 0 < along < math.dist(a, b) or length + 2 * long > math.dist(a, b):
            return None  # as the text goes over the arrows
        made.flags = labels.ALONG * turned | labels.SLANTED * (
            measure.type == dimensions.ALIGNED or not level and not upright
        )
        made.sides = tuple(found is not None for found in look.extensions)
        name, roles = "linear", ("first", "line", "second", "line end")
    elif measure.type in (RADIUS, DIAMETER):
        whole = measure.type == DIAMETER
        centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
        made.flags = labels.DIAMETER if whole else labels.RADIAL
        points = [centre, b, leader(look, centre, b, long)]
        name, roles = "diameter" if whole else "radius", ("centre", "edge", "")
    else:
        points = corners_of(look)
        centre, middle = points[0], points[2]
        reach, _ = dimensions.beside(look.middle, centre, middle)
        points.append(dimensions.towards(centre, math.atan2(middle[1] - centre[1], middle[0] - centre[0]), reach))
        loose = [
            Line([dimensions.towards(centre, way, along) for along in arm], shape.pen)
            for way, arm in zip(measure.arc[1:], dimensions.arms(item.drawn or (), measure, size / 5), strict=True)
            if arm
        ]
        name, roles = "angle", ("corner", "start", "arc at", "end", "")
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Dimension(name, named(roles, points), size, look.text, pen, made, layer=shape.layer)
    return replace(item, shapes=[made, *loose], drawn=None)


def margin_of(look):
    """The room around a text."""
    return labels.MARGIN * look.height / (tables.CAPITAL if look.proportional else tables.COURIER_CAPITAL)


def leader(look, centre, edge, long):
    """Where the line from the edge of a circle turns level, for the text to be about where it was."""
    way = math.atan2(edge[1] - centre[1], edge[0] - centre[0])
    outside = math.dist(look.middle, centre) > math.dist(edge, centre)
    side = 1 if (math.cos(way) >= 0) == outside else -1
    room = long + margin_of(look) + look.length / 2
    along, _ = dimensions.beside((look.middle[0] - side * room, look.middle[1]), centre, edge)
    radius = math.dist(centre, edge)
    return dimensions.towards(centre, way, max(along, radius) if outside else min(along, radius * (1 - CLOSE)))


def corners_of(look):
    """The corner of an angle, and the start, the middle and the end of its arc."""
    centre, start, end = look.measure.arc
    radius = math.dist(centre, look.measure.on)
    return [tuple(centre), *(dimensions.towards(centre, way, radius) for way in (start, (start + end) / 2, end))]


def turn_of(points):
    """The radius of an angle, where it starts and how far it goes, given its corner, start, middle and end."""
    (x, y), *rest = points
    start, middle, end = (math.atan2(point[1] - y, point[0] - x) for point in rest[:3])
    turn = (middle - start) % math.tau
    turn = turn + (end - middle) % math.tau if turn <= math.pi else turn - math.tau - (middle - end) % math.tau
    return math.dist(points[0], points[1]), start, turn


def _gap(style, height, points):
    """How far the lines from what's measured start from there. Without those lines, it's as far as they'd go."""
    if any(style.sides):
        return style.gap * height
    return 1.01 * max(math.dist(points[0], points[1]), math.dist(points[2], points[3]))


def entity(shape, font):
    """The kind and the body of one, given the number of its font."""
    style, points = shape.style, [tuple(point[:2]) for point in shape.places]
    capital = tables.CAPITAL if style.proportional else tables.COURIER_CAPITAL
    height, size = shape.radius / capital, shape.radius
    places, number, gap = dimensions.places_of(style.number), float(style.number), style.gap * size
    if shape.kind == "linear":
        kind, gap = raw.LENGTH, _gap(style, size, points)
        values = struct.unpack("<8f", struct.pack("<8f", *(value for point in points for value in point)))
        value = math.dist(values[2:4], values[6:8])
        rest = struct.pack("<H8f2If", 1, *values, NOTHING, NOTHING, _typed(number, value, places))
    elif shape.kind == "angle":
        radius, start, turn = turn_of(points)
        reach = math.dist(points[0], points[4])
        values = struct.unpack("<6f", struct.pack("<6f", *points[0], radius, start, turn, reach))
        value = math.degrees(abs(values[4]))
        kind = raw.ANGLE
        rest = struct.pack("<IH6f2If", 0, 1, *values, NOTHING, NOTHING, _typed(number, value, places))
    else:
        kind, (centre, edge, tip) = raw.RADIUS, points
        way = math.atan2(edge[1] - centre[1], edge[0] - centre[0])
        along, _ = dimensions.beside(tip, centre, edge)
        radius = math.dist(centre, edge)
        (value,) = struct.unpack("<f", struct.pack("<f", radius))
        typed = _typed(number, 2 * value if shape.kind == "diameter" else value, places)
        rest = struct.pack("<2I6f", NOTHING, NOTHING, typed, *centre, radius, way, along - radius)
    long, high = style.long * size, style.wide * size
    head = struct.pack(
        "<3H8fB", font, style.head, style.flags, height, style.past * size, gap, long, high, 0, 0, 0.5, places
    )
    words = b"".join(word.encode("cp1252", "replace") + b"\0" for word in (style.before, style.after))
    return kind, head + words.ljust(33, b"\0") + rest


def _typed(number, value, places):
    """What to write in place of the measurement, or 0 if that's the same."""
    return 0 if f"{value:.{places}f}" == f"{number:.{places}f}" else number
