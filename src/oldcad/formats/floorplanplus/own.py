"""Makes dimensions from other programs into FloorPlan Plus's.

Its own is a line in any direction with its length in the middle, in feet and inches down to 1/16, with letters of any
size. So the lines up to what's measured are loose ones beside it, and the others stay lines and text.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.floorplanplus import labels, tables
from oldcad.formats.floorplanplus.convert import Look
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

INCHES = {"in": 1, "ft": 12}  # in the units that it says lengths in
AWAY = 3  # heights of its letters that a text can be from the middle of the line
EXACT = 1e-3  # inches
OPEN, SHUT = 5, 3  # arrows


@dataclass
class Ours(Look):
    """One that isn't in a file yet, and how many inches long it has to be."""

    length: float = 0
    sizes: tuple = ()  # how many inches there can be in a unit: the drawing's own, or the file's

    def fits(self, points):
        """Whether it's still that long, which it isn't in something that was made bigger or smaller."""
        return any(abs(math.dist(*points) * size - self.length) < EXACT for size in self.sizes)


def remade(original, same):
    """A drawing at its real size, with this program's dimensions."""
    if original.unit not in INCHES:
        return original  # as the numbers would be other ones

    def make(item):
        return None if dimensions.has_another_size(original, item) else _ours(item, original.unit)

    return dimensions.remade(original, same, make)


def _ours(item, unit):
    shape, size = item.shapes[0], INCHES[unit]
    look = dimensions.look_of(item, 12 / size)
    if isinstance(shape.style, Look) or not look or not look.straight or dimensions.only_value(look, unit) is None:
        return None
    long = look.measure.value * size
    if abs(long * labels.PARTS - round(long * labels.PARTS)) > EXACT * labels.PARTS:
        return None
    (ax, ay), (bx, by) = look.measure.tips
    if math.dist(look.middle, ((ax + bx) / 2, (ay + by) / 2)) > AWAY * look.height:
        return None
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, pen)
    arrow = OPEN if any(kind == "open" for kind, _ in look.heads) else SHUT
    style = Ours(look.height * size / tables.CAPITAL, tables.SOLID, arrow, length=long, sizes=(size, 1))
    points = [(ax, ay), (bx, by)]
    made = Dimension("aligned", named(("first", "second"), points), pen=pen, style=style, layer=shape.layer)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [points])]
    return replace(item, shapes=[made, *others], drawn=None)
