"""Makes Visual CADD's own dimensions from another program's. Each has all its settings, and is drawn from those."""

import math
import struct
from dataclasses import dataclass, field, replace

from oldcad.formats.visualcadd import document as raw
from oldcad.formats.visualcadd import labels, tables
from oldcad.formats.visualcadd.document import Property
from oldcad.model.shapes import Dimension
from oldcad.shared import dimensions
from oldcad.shared.colours import distance
from oldcad.shared.dimensions import ALIGNED, DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
HEADS = {
    "arrow": labels.DELTA,
    "open": labels.WIRE,
    "slash": labels.SLASH,
    "circle": labels.CIRCLE,
    "dot": labels.DOT,
}
SHARP = 0.1651  # half the angle of an arrow, which is a third as wide as it's long
ORDER = {
    raw.LINEAR: (labels.PARTS, labels.TEXT, labels.ARROW, labels.WAY, labels.SIDES, labels.UNITS),
    raw.ANGULAR: (labels.PARTS, labels.TEXT, labels.ARROW, labels.SIDES, labels.UNITS),
    **dict.fromkeys(
        (raw.RADIAL, raw.DIAMETER),
        (labels.PARTS, labels.TEXT, labels.SIDES, labels.ARROW, labels.SHOULDER, labels.WAY, labels.UNITS),
    ),
}
WAYS = {"in": (0, 3), "ft": (2, 1, 5, 4), "mm": (6,), "cm": (7,), "m": (8,)}  # to write a length in each unit
FRACTIONS = 2, 4, 8, 16, 32, 64
MOST_DECIMALS = 10
ROOM = 0.25  # round a text that's in the line, in heights
ABOVE = 0.4  # from the line to a text above it
SHOULDER = 1  # how long the line beside a text outside a circle is, in heights
# What the program starts with, where the settings below go in.
_TEXT = bytes.fromhex(
    "343333333333d33f000000000000144000000000000000000000000000000000384000000000000028400000000000000040000000000000"
    "f03f00030000000000000000010000000000000000000000f03f00000000000000009a9999999999c93f000000000000f83f010000000000"
    "00009001010000000000000000000000000000000000"
)


@dataclass
class Ours:
    """The settings of one, whose lengths are in heights of its letters."""

    head: int = labels.DELTA
    long: float = 0  # of an arrow, which is 0 if there isn't any
    sides: tuple = (False, False)  # whether there's a line from each thing that's measured
    gap: float = 0
    past: float = 0
    above: bool = False  # the text is over the line, and not in it
    level: bool = False
    typed: str = ""  # instead of the measurement
    units: bytes = field(default=b"", repr=False)
    colour: tuple | None = None  # the red, green and blue of its text, if that's not in the colour of its lines


def remade(original, same, millimetre):
    """A drawing with this program's dimensions."""
    usual = LETTERS * millimetre
    unit = original.unit if original.unit in tables.INCHES else "mm"
    return dimensions.remade(original, same, lambda item: _ours(item, usual, unit, original))


def _units(way=0, places=0, parts=1, marks=0, joined=0, leading=1):
    return struct.pack("<BxBxB3xBBHB7xBx", marks, leading, joined, places, parts, way, 9, 1)


def _written(text, measure, unit):
    """The settings for the program to write a text by itself, or None if it can't."""
    found = dimensions.reading(text, measure)
    places = min(dimensions.places_of(found.number), MOST_DECIMALS) if found and "/" not in found.number else 0
    if "angle" in dimensions.KINDS[measure.type]:
        for marks in (1, 0):
            units = Property(0, 0, _units(places=places, marks=marks))
            if tables.angle_text(measure.value, units) == text:
                return units.data
        return None
    inches = measure.value * tables.INCHES[unit]
    for way in WAYS[unit]:
        for marks, joined, leading in ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 0, 0)):
            for parts in FRACTIONS if way in (3, 4, 5) else (1,):
                units = Property(0, 0, _units(way, places, parts, marks, joined, leading))
                if tables.length_text(inches, units) == text:
                    return units.data
    return None


def _ours(item, usual, unit, original):
    look = dimensions.look_of(item, usual)
    if not look:
        return None
    shape, measure, text, size = item.shapes[0], look.measure, look.text.strip(), look.height
    points = {code: point[:2] for code, point in measure.points.items()}
    a, b = measure.tips
    (kind, long), *_ = look.heads[::-1]
    made = Ours(HEADS.get(kind, labels.DELTA), long / size, gap=look.gap / size, past=look.past / size)
    made.level = abs(math.sin(look.angle)) < 1e-6
    if look.colour != shape.pen.colour:
        made.colour = original.rgb(look.colour, item.layer)
    if look.straight:
        along, high = _beside(look.middle, a, b)
        if not 0 < along < math.dist(a, b) or abs(high) > 2 * size:
            return None  # as its text is always in the middle
        name, roles = "linear", ("first", "second", "line", "way")
        line = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        places = [points[13], points[14], line, (points[13][0] + b[0] - a[0], points[13][1] + b[1] - a[1])]
        if measure.type == ALIGNED:
            places[3] = points[14]
        made.sides = tuple(found is not None for found in look.extensions)
        made.above = abs(high) > 0.5 * size
        made.level = made.level and abs(a[1] - b[1]) > 1e-6 * math.dist(a, b) and not made.above
    elif measure.type in (RADIUS, DIAMETER):
        sign = "Ø" if measure.type == DIAMETER else "R"
        if not text.startswith(sign):
            return None  # as that's always there
        text = text.removeprefix(sign).strip()
        centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if sign == "Ø" else a
        name, roles = "diameter" if sign == "Ø" else "radius", ("centre", "edge", "towards")
        outside = math.dist(centre, look.middle) > math.dist(centre, b)
        places = [centre, b, _elbow(look, centre) if outside else ((centre[0] + b[0]) / 2, (centre[1] + b[1]) / 2)]
        made.level = outside or made.level
    else:
        name, roles = "angle", ("corner", "first", "second", "line")
        centre, start, end = measure.arc
        radius, between = math.dist(centre, measure.on), (start + end) / 2
        on = centre[0] + radius * math.cos(between), centre[1] + radius * math.sin(between)
        places = [centre, a, b, on]
        made.sides = (False, False)
        made.level = True
    made.units = _written(text, measure, unit)
    if not made.units:
        made.typed, made.units = text, _units()
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Dimension(name, places, size, look.text, pen, made, roles=roles, layer=shape.layer)
    return replace(item, shapes=[made], drawn=None)


def _beside(point, a, b):
    """How far along a line something is, and how far from it."""
    long = math.dist(a, b) or 1
    cos, sin = (b[0] - a[0]) / long, (b[1] - a[1]) / long
    x, y = point[0] - a[0], point[1] - a[1]
    return x * cos + y * sin, y * cos - x * sin


def _elbow(look, centre):
    """Where the line from a circle ends, before its text."""
    far = (dimensions.length_of(look.text) / 2 + SHOULDER + ROOM) * look.height
    return look.middle[0] + (far if look.middle[0] <= centre[0] else -far), look.middle[1]


def entity(shape, size, colour):
    """What goes in the file for one: its kind, its points and its properties. `size` is how many inches a unit is, and
    `colour` is the number of that of the lines."""
    style, height = shape.style, shape.radius * size
    kind = {"linear": raw.LINEAR, "angle": raw.ANGULAR, "radius": raw.RADIAL, "diameter": raw.DIAMETER}[shape.kind]
    points, way = shape.points, struct.pack("<3Bd", labels.ALONG, 0, 0, math.pi / 4)
    if kind == raw.LINEAR:
        *points, last = points
        turn = math.atan2(last[1] - points[0][1], last[0] - points[0][0])
        way = struct.pack("<3Bd", labels.ALONG if last[:2] == points[1][:2] else labels.TURNED, style.above, 0, turn)
    if kind != raw.ANGULAR:
        points = [*points, points[-1]]
    letters = colour
    if style.colour:
        letters = min(range(len(tables.PALETTE)), key=lambda number: distance(tables.PALETTE[number], style.colour))
        letters = letters if tables.PALETTE[letters] != tables.BLACK else tables.WHITE  # as the paper is black
    shown = True, bool(style.long), bool(style.long), *style.sides, True
    looks = b"".join(
        struct.pack("<4H", on, letters if part == labels.LETTERS else colour, 0, 0) for part, on in enumerate(shown)
    )  # fmt: skip
    text = bytearray(_TEXT)
    struct.pack_into("<3d2B", text, 0, height, ROOM * height, ABOVE * height, 0, style.level)
    struct.pack_into("<H", text, 64, bool(style.typed))
    words = [word.encode("cp1252", "replace") for word in ("Prefix", "Suffix", style.typed or shape.text)]
    strings = struct.pack("<H", len(words)) + b"".join(struct.pack("<H", len(word)) + word for word in words)
    half = math.pi / 4 if style.head == labels.SLASH else SHARP
    head = struct.pack("<B2d2dB", style.head, half, style.long * height, 2.5, 2.5, 0)
    sides = struct.pack("<2B3dB", 0, 1, style.gap * height, 0, style.past * height, 0)
    found = {
        labels.PARTS: looks,
        labels.TEXT: bytes(text),
        labels.ARROW: head,
        labels.WAY: way,
        labels.SIDES: sides,
        labels.UNITS: style.units,
    }
    rest = {labels.TEXT: strings}
    if kind in (raw.RADIAL, raw.DIAMETER):
        beside = struct.pack("<2d32s", SHOULDER * height, ROOM * height, tables.USUAL_FONT.lower().encode())
        found[labels.SHOULDER], rest[labels.SHOULDER] = beside.ljust(67, b"\0"), struct.pack("<2H", 1, 0)
    # The program only finds them in the order that it writes them in, and fails on a round one without that.
    return kind, points, [Property(tag, 3 if tag == labels.UNITS else 1, found[tag], rest.get(tag, bytes(2)))
                          for tag in ORDER[kind]]  # fmt: skip
