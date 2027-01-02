"""Makes DraftChoice's own dimensions from another program's.

Its files only have what's measured, as it works out the number itself. So only those whose number is one that it'd
write can be its own. A dimension is only the line with the arrows: the lines up to that are loose ones.
"""

import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.formats.draftchoice import labels, tables
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
WIDTH = 0.75  # of the text, in heights
FAR = 1.25  # how many times taller than the others the text of an angle can be
FEET = 5  # the unit that has inches too
MOST_DECIMALS = 15
ALONG, LEVEL = 0, 0x20  # which way the text goes
OUTSIDE, WHOLE = 0x10, 0x40  # the text is outside the circle, and the line goes across all of it
FILLED, WIRE = 0x40, 0x80  # the arrows


@dataclass
class Ours:
    """What else a record needs."""

    details: int = 0
    unit: int = 0
    decimals: int = 0


def remade(original, same, millimetre, angles=None, units=tables.UNITS, rounds=True):
    """A drawing with this program's dimensions, and the decimals and height of the text of its angles.

    All the angles of a drawing have the same. `angles` has those if they're in the file already.
    Key CAD Complete has other `units`, and no `rounds`, which are the ones for a radius and a diameter.
    """
    usual = LETTERS * millimetre
    unit = original.unit if original.unit in UNITS else "mm"
    if not angles:
        looks = []

        def see(item):
            look = dimensions.look_of(item, usual)
            if look and "angle" in dimensions.KINDS[look.measure.type] and (number := _number(look, unit, units)):
                looks.append((float(f"{look.height:.4g}"), number.decimals))

        dimensions.remade(original, same, see)
        height, decimals = Counter(looks).most_common(1)[0][0] if looks else (0, 0)
        angles = decimals, height

    def make(item):
        return None if dimensions.has_another_size(original, item) else _ours(item, usual, unit, angles, units, rounds)

    return dimensions.remade(original, same, make), angles


def _number(look, unit, units):
    """The unit and the decimals that the program needs to write the same number, or None if it can't."""
    measure, text = look.measure, look.text.strip()
    if "angle" in dimensions.KINDS[measure.type]:
        found = dimensions.reading(text, measure)
        plain = found and "/" not in found.number and not found.before.strip() and found.after.strip() in ("", "°")
        return Ours(decimals=dimensions.places_of(found.number)) if plain else None
    metres = measure.value * UNITS[unit] / 1000
    sign = "R" if measure.type == RADIUS else "Ø" if measure.type == DIAMETER else ""
    plain = text.removeprefix(sign).strip()
    if plain.replace(" ", "-") == labels.measure(metres, FEET, 0):
        return Ours(unit=FEET)
    known = {name: number for number, (name, mark, _) in units.items() if mark}
    for other in (unit, *(name for name in known if name != unit and text.lower().endswith(name))):
        size = UNITS[unit] / UNITS[other]
        points = {code: tuple(value * size for value in point) for code, point in measure.points.items()}
        found = dimensions.reading(text, replace(measure, points=points) if size != 1 else measure)
        if not found or "/" in found.number or found.before.strip() not in ("", sign):
            continue
        after = found.after.strip().lower()
        if other in known and after in ("", other, *['"'] * (other == "in")):
            return Ours(unit=known[other], decimals=dimensions.places_of(found.number))
    return None


def _ours(item, usual, unit, angles, units, rounds):
    look = dimensions.look_of(item, usual)
    number = look and look.head and _number(look, unit, units)
    if look and look.measure.type in (RADIUS, DIAMETER) and not rounds:
        return None
    if not number or not 0 <= number.decimals <= MOST_DECIMALS:
        return None
    shape, measure, left = item.shapes[0], look.measure, []
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    a, b = measure.tips
    way = math.atan2(b[1] - a[1], b[0] - a[0])
    if (look.straight or measure.type == DIAMETER) and not -math.pi / 2 + 1e-9 < way <= math.pi / 2 + 1e-9:
        a, b, way = b, a, math.atan2(a[1] - b[1], a[0] - b[0])  # or the text would be upside down
    upside_down = math.cos(way) < -1e-9
    details = number.decimals | (WIRE if look.heads[1][0] == "open" else FILLED)
    if look.straight:
        name, roles, places = "linear", ("first", "second"), [a, b]
        along = (look.middle[0] - a[0]) * math.cos(way) + (look.middle[1] - a[1]) * math.sin(way)
        if not 0 < along < math.dist(a, b):
            return None  # as its text is always in the middle
        details |= LEVEL if abs(math.sin(look.angle - way)) > 0.01 else ALONG
        left = _lines_up(look, pen)
    elif measure.type in (RADIUS, DIAMETER):
        whole = measure.type == DIAMETER
        centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
        outside = math.dist(centre, look.middle) > math.dist(centre, b)
        if upside_down and not outside:
            return None
        name, roles = ("diameter", ("far", "edge")) if whole else ("radius", ("centre", "edge"))
        places, details = [a, b], number.decimals | WHOLE * whole | OUTSIDE * outside
    else:
        decimals, height = angles
        if number.decimals != decimals or not height / FAR < look.height < height * FAR:
            return None
        name, roles, places, details = "angle", ("corner", "start", "end"), [measure.arc[0], a, b], 0
    made = Dimension(name, named(roles, places), look.height, look.text, pen, replace(number, details=details),
                     layer=shape.layer)  # fmt: skip
    return replace(item, shapes=[made, *left], drawn=None)


def _lines_up(look, pen):
    """The lines from what's measured to the dimension, which aren't part of one here."""
    found = []
    for code, tip, ends in zip((13, 14), look.measure.tips, look.extensions, strict=True):
        point = look.measure.points[code][:2]
        long = math.dist(point, tip)
        if ends and long:
            way = (tip[0] - point[0]) / long, (tip[1] - point[1]) / long
            places = ends[0], long + ends[1]
            found.append(Line([(point[0] + way[0] * far, point[1] + way[1] * far) for far in places], pen))
    return found
