"""Makes AllyCAD's own dimensions from another program's.

Each has its points, its text and where that goes. How big the letters and arrows are is the same for a whole drawing.
"""

import math
import struct
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.formats.allycad import document as raw
from oldcad.formats.allycad import labels, tables
from oldcad.model.shapes import Colour, Dimension, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
FONT = "Arial"
FAR = 1.25  # how many times taller than the others a text can be
RIGHT_ACROSS, ALONG_LINE = 0, 1
INSIDE = 0x100  # its text is in the circle
ROOM = 13  # bytes after a text
ABOVE = 0.86  # from a line to the middle of its text, in heights of a capital
BEFORE = 0.6  # from where a line turns to its text
CROSSED = 1.5  # how far from a line its text can be, in heights


@dataclass
class Settings:
    """What all the dimensions of a drawing have, in its unit. The height is that of a capital."""

    height: float
    gap: float = 0
    past: float = 0
    head: float = 0
    pen: int = 0
    font: str = FONT

    def times(self, size):
        lengths = {name: getattr(self, name) * size for name in ("height", "gap", "past", "head")}
        return replace(self, **lengths)

    def record(self, old, tenths):
        """The settings as the file has them, in tenths of a millimetre on paper."""
        style = replace(raw.Style.parse(old, 66), font=self.font, width=0, spacing=1)
        style.pen, style.height = self.pen or style.pen, tenths(self.height) / tables.capital(self.font)
        sizes = (tenths(size) for size in (self.gap, self.past, self.head, self.head / 3))
        new = style.to_bytes()
        old = old.changed("4d", 22, *sizes)
        return raw.Record(old.data[:66] + new + old.data[66 + len(new) :])


@dataclass
class Ours:
    """Marks a dimension that has the points that a record needs."""

    kind: int
    text: str


def settings_in(source, millimetre):
    """What a file has for its dimensions, if they're to go in there."""
    sizes = labels.Sizes.parse(source.one(raw.DIMENSION_STYLE))
    height = sizes.style.height / 10 * tables.capital(sizes.style.font) * millimetre
    return Settings(height)


def remade(original, same, millimetre, settings=None):
    """A drawing with this program's dimensions, and the settings for them."""
    usual = LETTERS * millimetre
    if not settings:
        looks = []

        def see(item):
            look = dimensions.look_of(item, usual)
            if look and look.head:
                look.colour = Colour(rgb=original.rgb(look.colour, item.layer) or (0, 0, 0))
                looks.append(look)

        dimensions.remade(original, same, see)
        settings = _usual(looks) if looks else Settings(usual)
    return dimensions.remade(original, same, lambda item: _ours(item, usual, settings)), settings


def _usual(looks):
    """The settings that most of them have."""
    size = Counter(float(f"{look.height:.2g}") for look in looks).most_common(1)[0][0]
    found = [look for look in looks if float(f"{look.height:.2g}") == size]
    straight = [look for look in found if look.straight and look.whole] or found
    gap, past, head = (
        sorted(getattr(look, name) for look in some)[len(some) // 2]
        for name, some in (("gap", straight), ("past", straight), ("head", found))
    )
    colours = Counter(_pen(look.colour.rgb) for look in found)
    return Settings(found[0].height, gap, past, head, colours.most_common(1)[0][0])


def _pen(rgb):
    """The number of the pen that's nearest to a colour."""
    return min(range(1, len(tables.PENS)), key=lambda number: math.dist(tables.PENS[number], rgb))


def _ours(item, usual, settings):
    look = dimensions.look_of(item, usual)
    if not look or not look.head or not look.whole or "\n" in look.text.strip():
        return None
    if not 1 / FAR < look.height / settings.height < FAR:
        return None
    shape, measure, kind = item.shapes[0], look.measure, RIGHT_ACROSS
    (ax, ay), (bx, by) = tips = measure.tips
    middle, angle, near = look.middle, look.angle, CROSSED * look.height + usual
    if look.straight:
        name, roles = "linear", ("first", "second", "line", "line end", "", "")
        # The program puts the text beside the line, whatever its place is in the file.
        line, angle = _beside(middle, *tips), _readable(math.atan2(by - ay, bx - ax))
        way = math.cos(angle), math.sin(angle)
        if math.dist(middle, line) > near:
            return None
        places = [*(measure.points[code][:2] for code in (13, 14)), line, (line[0] + way[0], line[1] + way[1])]
        middle = line[0] - way[1] * ABOVE * look.height, line[1] + way[0] * ABOVE * look.height
    elif measure.type in (RADIUS, DIAMETER):
        whole = measure.type == DIAMETER
        name, roles = "diameter" if whole else "radius", ("centre", "edge", "", "", "")
        centre = ((ax + bx) / 2, (ay + by) / 2) if whole else tips[0]
        kind, places = int(not whole), [centre, tips[1], tips[1]]
        if math.dist(centre, middle) > math.dist(centre, tips[1]):
            places[2], angle = _elbow(look, tips[1]), 0
    else:
        name, roles = "angle", ("corner", "start", "end", "line", "", "")
        centre, *_ = measure.arc
        if abs(math.dist(centre, middle) - math.dist(centre, measure.on)) > near:
            return None
        places = [centre, *tips, tips[1]]
    half = dimensions.length_of(look.text) * look.height / 2
    along = half * math.cos(angle), half * math.sin(angle)
    # The text goes along a line that isn't quite in the middle of its letters.
    up = (labels.MIDDLE / tables.capital(FONT) - 0.5) * look.height
    middle = middle[0] - up * math.sin(angle), middle[1] + up * math.cos(angle)
    places += [(middle[0] + side * along[0], middle[1] + side * along[1]) for side in (-1, 1)]
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Dimension(name, named(roles, places), 0, look.text, pen, Ours(kind, look.text.strip()), layer=shape.layer)
    return replace(item, shapes=[made], drawn=None)


def _readable(angle):
    """The way that a text goes along a line, which is never upside down."""
    angle = math.remainder(angle, math.pi)
    return math.pi / 2 if math.isclose(angle, -math.pi / 2, abs_tol=1e-6) else angle


def _beside(point, a, b):
    """The nearest place on a line."""
    long = math.dist(a, b) or 1
    way = (b[0] - a[0]) / long, (b[1] - a[1]) / long
    along = (point[0] - a[0]) * way[0] + (point[1] - a[1]) * way[1]
    return a[0] + along * way[0], a[1] + along * way[1]


def _elbow(look, edge):
    """Where the line from a circle turns to go under its text."""
    far = dimensions.length_of(look.text) * look.height / 2 + BEFORE * look.height
    side = 1 if look.middle[0] > edge[0] else -1
    return look.middle[0] - side * far, look.middle[1] - ABOVE * look.height


def record(shape, pen, point):
    """The record of one. `point` gives a place as it is in the file."""
    *places, left, right = [point(place) for place in shape.places]
    first = struct.pack("<10d", *places[0], *places[1], *places[2], *left, *right)
    if shape.kind == "linear":
        angle = math.atan2(places[3][1] - places[2][1], places[3][0] - places[2][0])
        last = struct.pack("<3Hh3H", 0, pen, 0, round(math.degrees(angle) * 10), 0, shape.style.kind, 0)
        kind = raw.DIMENSION
    elif shape.kind == "angle":
        last = struct.pack("<3H2d3H", 0, pen, 0, *places[3], 0, 0, 0)
        kind = raw.ANGLE
    else:
        last = struct.pack("<6H", INSIDE * (places[1] == places[2]), pen, 0, 0, 0, shape.style.kind)
        kind = raw.RADIUS
    text = shape.style.text.encode("cp1252", "replace")
    return raw.record(kind, bytes(6) + first + last + text + bytes(ROOM + (len(text) + ROOM) % 2))
