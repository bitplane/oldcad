"""Makes AutoSketch's own dimensions from another program's.

Each has all of how it looks, a text with <> where the program puts what it measures, and a place for that text.
"""

import math
import struct
from dataclasses import dataclass, replace

from oldcad.formats.autosketch import dimensions as drawn
from oldcad.formats.autosketch import document as raw
from oldcad.formats.autosketch import tables
from oldcad.model import drawing
from oldcad.model.shapes import Dimension
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
# The marker for each kind of arrow, how long that is compared with its size, and how wide compared with that.
ARROWS = {"open": (17, 2), "slash": (18, math.sqrt(0.5)), "circle": (4, 1), "dot": (26, 1)}
FILLED = (11, 2, 0.5), (12, 2, 0.25), (13, 0.5, 2)
NONE = drawn.MARKER  # a number that no marker has
DIGITS = 8  # the most after a point, or how many times a fraction is halved
CLOSE = 1e-6
NUMBER = "<>"


@dataclass
class Ours:
    """What a dimension has besides its points and the height of its letters, which its lengths are counted in."""

    kind: int
    letter: float  # how wide the letters are
    font: str
    unit: int
    digits: int
    gap: float
    beyond: float
    leader: float
    arrow: float
    flags: int
    text: str


def remade(original, same, millimetre, font):
    """A drawing with this program's dimensions. `font` gives the name of a font that it has for one from elsewhere."""
    usual = LETTERS * millimetre

    def make(item):
        return _ours(item, usual, original.unit, font, dimensions.has_another_size(original, item))

    return dimensions.remade(original, same, make)


def _ours(item, usual, unit, font, typed):
    look = dimensions.look_of(item, usual, one_arm=True)
    if not look or not look.text.strip() or "\n" in look.text.strip():
        return None
    measure, size = look.measure, look.height
    shown, digits, sign, text = (0, 0, 0, look.text.strip()) if typed else _wording(look, unit)
    name = font(look.font) if look.proportional else "Courier New"
    plain = text.replace(NUMBER, "") + look.text if NUMBER in text else text
    letter = look.length / (tables.width(look.text.strip(), 1, name) or 1)
    if not plain or not 0.1 < letter / size < 5:
        letter = size * 0.6
    marker, long = _marker(look)
    flags = marker | sign | drawn.ALONG * (abs(math.sin(look.angle)) > CLOSE)
    style = Ours(
        0, letter / size, name, shown, digits, max(0, look.gap) / size, look.past / size, 0, long / size, flags, text
    )
    points, radius = (_straight if look.straight else _round if measure.type in (RADIUS, DIAMETER) else _angle)(
        item, look, style
    )
    if not points:
        return None
    roles = drawn.ROLES[style.kind]
    pen = replace(item.shapes[0].pen, dashes=(), dots=(), width=0)
    made = Dimension(
        drawn.KINDS[style.kind], points, size, look.text, pen, style, roles=roles, layer=item.shapes[0].layer
    )
    if radius:
        made.points = [*points, dimensions.towards(points[0], 0, radius)]
        made.roles = (*roles, "")
    return replace(item, shapes=[made], drawn=None)


def _wording(look, unit):
    """The unit that the program has to write a dimension in to say the same, its digits, the flag for a sign, and the
    text around that. It's all in the text if there isn't any.
    """
    measure, said = look.measure, look.text.strip()
    found = dimensions.reading(said, measure)
    own = tables.UNITS.index(unit) if unit in tables.UNITS else tables.UNITS.index("mm")
    if not look.straight and measure.type not in (RADIUS, DIAMETER):
        places = dimensions.places_of(found.number) if found else 0
        number = f"{math.degrees(measure.value):.{places}f}"
        for sign in (drawn.SIGN, 0):
            if (number + "°" * bool(sign)) in said:
                return 0, places, sign, said.replace(number + "°" * bool(sign), NUMBER, 1)
        return 0, 0, 0, said
    inches = measure.value * drawing.UNITS.get(unit, 1) / drawing.UNITS["in"]
    best = own, 0, 0, said
    for shown in (own, *(number for number in range(len(tables.UNITS)) if number != own)):
        for digits in range(DIGITS):
            for sign in (drawn.SIGN, 0):
                number = tables.measure(inches, shown, digits, bool(sign))
                place = said.find(number)
                before, after = said[:place], said[place + len(number) :]
                whole = (
                    place >= 0
                    and not before[-1:].isdigit()
                    and before[-1:] not in tuple(".,/")
                    and before.strip() != "-"
                )
                if whole and not (
                    after[:1].isdigit() or after[:1] in tuple(".,/") or after[:1] == " " and after[1:2].isdigit()
                ):
                    left = before + NUMBER + after
                    if best[3] == said or len(left) < len(best[3]):
                        best = shown, digits, sign, left
        if best[3] != said:
            return best
    return best


def _marker(look):
    """The number of the marker at its ends, and how big that has to be."""
    kind, long = look.heads[-1]
    if not long:
        return NONE, 0
    if kind == "arrow":
        number, part, _ = min(FILLED, key=lambda one: abs(math.log(one[2] / (look.thin or 1))))
    else:
        number, part = ARROWS[kind]
    return number, long / part


def _straight(item, look, style):
    measure = look.measure
    a, b = measure.tips
    first, second = (measure.points[code][:2] for code in (13, 14))
    way = math.atan2(b[1] - a[1], b[0] - a[0])
    if measure.type == dimensions.ALIGNED:
        style.kind = 9
    elif abs(math.sin(way)) < CLOSE:
        style.kind, way = 1, 0
    elif abs(math.cos(way)) < CLOSE:
        style.kind, way = 2, math.pi / 2
    else:
        style.kind = 3
    style.flags |= drawn.AT_FIRST | drawn.AT_SECOND
    style.flags |= drawn.NO_FIRST * (look.extensions[0] is None) | drawn.NO_SECOND * (look.extensions[1] is None)
    return [first, second, b, look.middle, dimensions.towards(first, way, math.dist(first, second) or 1)], 0


def _round(item, look, style):
    measure, drawing_of = look.measure, item.drawn
    a, b = measure.tips
    whole = measure.type == DIAMETER
    style.kind = drawn.DIAMETER if whole else drawn.RADIUS
    centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
    way, radius = math.atan2(b[1] - centre[1], b[0] - centre[0]), math.dist(centre, b)
    along, across = dimensions.beside(look.middle, centre, b)
    style.flags |= drawn.AT_FIRST | drawn.AT_SECOND
    if math.dist(look.middle, centre) <= radius:
        if style.flags & drawn.ALONG and abs(across) > look.height / 2:
            right = math.cos(way - look.angle) >= 0
            style.flags |= drawn.ABOVE if (across > 0) == right else drawn.BELOW
        return [centre, dimensions.towards(centre, way, along), centre], radius
    if drawing_of and not dimensions.reaches(drawing_of, [a], look.height / 5):
        style.flags |= drawn.ONE_ARROW if whole else drawn.FROM_OUTSIDE
    side = 1 if math.cos(way) >= 0 else -1
    if style.flags & drawn.ALONG:
        along -= look.length / 2
    else:
        style.leader = max(style.arrow, 0.5)
        room = style.leader * look.height + look.length / 2
        along, _ = dimensions.beside((look.middle[0] - side * room, look.middle[1]), centre, b)
    return [centre, dimensions.towards(centre, way, max(along, radius * (1 + CLOSE))), centre], radius


def _angle(item, look, style):
    measure, style.kind = look.measure, drawn.ANGULAR
    centre, start, end = measure.arc
    radius, turn = math.dist(centre, measure.on), (end - start) % math.tau
    if not radius or turn > math.pi * (1 - 1e-4):
        return None, 0  # as it only measures between two lines
    middle = start + turn / 2
    arms = dimensions.arms(item.drawn or (), measure, look.height / 5)
    style.flags |= drawn.NO_FIRST * (arms[0] is None) | drawn.NO_SECOND * (arms[1] is None)
    style.beyond = min((arm[1] - radius for arm in arms if arm), default=0) / look.height
    points = []
    for way, arm in zip((start, end), arms, strict=True):
        near = min(max(arm[0], radius / 1000), radius) if arm else radius
        points += [centre, dimensions.towards(centre, way, near)]
    if style.flags & drawn.ALONG and abs(away := math.dist(look.middle, centre) - radius) > look.height / 2:
        style.flags |= drawn.ABOVE if away > 0 else drawn.BELOW
    line = dimensions.towards(centre, middle, radius)
    return [*points, line, line], 0


def geometry(shape, size):
    """The bytes of one, given how many inches there are in the drawing's unit."""
    style, height = shape.style, shape.radius * size
    kind, points = style.kind, [point[:2] for point in shape.points]

    def place(point):
        return struct.pack("<3d", point[0] * size, point[1] * size, 0)

    found = [
        struct.pack("<5d", style.letter * height, height, 0, 0, 0),
        raw.text(style.font.encode("cp1252", "replace")),
        struct.pack("<2i3d", style.unit, style.digits, 0, 0, 0.8),
        struct.pack("<4d", *(length * height for length in (style.gap, style.beyond, style.leader, style.arrow))),
        struct.pack("<I", style.flags),
        raw.text(style.text.encode("cp1252", "replace")),
    ]
    if kind == drawn.ANGULAR:
        return b"".join([*found, *map(place, points)])
    if kind in (drawn.RADIUS, drawn.DIAMETER):
        centre, label, _, edge = points
        angle = math.atan2(label[1] - centre[1], label[0] - centre[0])
        return b"".join([*found, *map(place, points[:3]), struct.pack("<2d", math.dist(centre, edge) * size, angle)])
    first, way = points[0], points[4]
    angle = math.atan2(way[1] - first[1], way[0] - first[0])
    return b"".join([*found, *map(place, points[:4]), struct.pack("<d", angle % math.tau)])


KIND = {
    drawn.ANGULAR: "SxDbDimAng",
    drawn.RADIUS: raw.ROUND,
    drawn.DIAMETER: raw.ROUND,
}
STRAIGHT = "SxDbDimLin"
