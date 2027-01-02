"""Makes dimensions from other programs into LandDesigner's tape measures.

One of those is a line in any direction with its length in the middle, in feet and whole inches. So the lines up to
what's measured are loose ones beside it, and the others stay lines and text.
"""

import math
from dataclasses import dataclass, replace

from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

INCHES = {"in": 1, "ft": 12}  # in the units that it says lengths in
AWAY = 3  # heights of its letters that a text can be from the middle of the line
EXACT = 0.01  # inches


@dataclass(frozen=True)
class Tape:
    height: float  # feet, of its letters
    length: int  # inches
    sizes: tuple  # how many inches there can be in a unit: the drawing's own, or the file's

    def fits(self, points):
        """Whether it's still that long, which it isn't in something that was made bigger or smaller."""
        return any(abs(math.dist(*points) * size - self.length) < EXACT for size in self.sizes)


def remade(original, same):
    """A drawing at its real size, with this program's tape measures."""
    if original.unit not in INCHES:
        return original  # as the numbers would be other ones

    def make(item):
        return None if dimensions.has_another_size(original, item) else _ours(item, original.unit)

    return dimensions.remade(original, same, make)


def _ours(item, unit):
    shape, size = item.shapes[0], INCHES[unit]
    look = dimensions.look_of(item, 12 / size)
    if not look or not look.straight or dimensions.only_value(look, unit) is None:
        return None
    long = look.measure.value * size
    if round(long) < 1 or abs(long - round(long)) > EXACT:
        return None
    (ax, ay), (bx, by) = look.measure.tips
    if math.dist(look.middle, ((ax + bx) / 2, (ay + by) / 2)) > AWAY * look.height:
        return None
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, pen)
    style = Tape(look.height * size / INCHES["ft"], round(long), (size, INCHES["ft"]))
    points = [(ax, ay), (bx, by)]
    made = Dimension("aligned", named(("first", "second"), points), pen=pen, style=style, layer=shape.layer)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [points])]
    return replace(item, shapes=[made, *others], drawn=None)
