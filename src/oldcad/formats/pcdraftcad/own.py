"""Makes dimensions from other programs into PC-Draft-CAD's.

It only has level and upright ones, and works out the number in feet and inches itself. So the others stay lines and
text, and so does anything with other words.
"""

import math
import re
from dataclasses import dataclass, replace

from oldcad.formats.pcdraftcad.dimensions import FINEST, figure
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Line
from oldcad.shared import dimensions

LETTERS = 0.01  # of how long it is, for a dimension that has none
AWAY = 4  # heights of its letters that a text can be from the middle of the line
EXACT = 0.01  # sixteenths of an inch
ENDINGS = {"in": ('"', "in"), "ft": ("'", "ft")}


@dataclass
class Ours:
    """One that isn't in a file yet. Its points are the two that it measures, one on the line, and two that are as far
    from that as its letters are high and as its arrows are long."""

    said: str


def remade(original, same):
    """A drawing with this program's dimensions."""
    return dimensions.remade(original, same, lambda item: _ours(item, original.unit), placed=False)


def _ours(item, unit):
    measure = dimensions.measure_of(item.shapes[0])
    look = dimensions.look_of(item, measure.value * LETTERS) if measure and unit in ENDINGS else None
    if not look or not look.straight or not look.head:
        return None
    shape = item.shapes[0]
    (first, second), (a, b) = (measure.points[code][:2] for code in (13, 14)), measure.tips
    level, upright = (abs(a[axis] - b[axis]) < math.dist(a, b) * 1e-6 for axis in (1, 0))
    inches = measure.value * UNITS[unit] / UNITS["in"]
    if not level and not upright or not _says(look, inches, unit):
        return None
    if math.dist(look.middle, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)) > AWAY * look.height + look.length / 2:
        return None
    known = [(a, b), (first, a), (second, b)]
    drawn = item.drawn or ()
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    points = [first, second, a, (a[0], a[1] + look.height), (a[0], a[1] + look.head)]
    made = Dimension(
        "vertical" if upright else "horizontal",
        points,
        pen=pen,
        style=Ours(figure(inches, upright)),
        roles=("first", "second", "line", "", ""),
        layer=shape.layer,
    )
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, known)]
    return replace(item, shapes=[made, *others], drawn=None)


def _says(look, inches, unit):
    """Whether the program would say the same length."""
    parts = inches * FINEST
    if abs(parts - round(parts)) > EXACT:
        return False
    said, ours = (re.sub(r"[\s-]+", " ", text).strip().replace("' ", "'") for text in (look.text, figure(inches)))
    if said in (ours, ours.removeprefix("0'")):
        return True
    found = dimensions.reading(look.text, look.measure)
    if not found or found.before.strip() or found.after.strip().lower() not in ("", *ENDINGS[unit]):
        return False
    return "'" not in found.after or unit == "ft"
