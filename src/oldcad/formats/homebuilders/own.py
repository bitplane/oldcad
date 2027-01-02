"""Makes dimensions from other programs into Home Builders CAD's.

Its own is a line in any direction with a length in feet and whole inches in the middle, without arrows. So the lines up
to what's measured are loose ones beside it, and the others stay lines and text.
"""

import math
from dataclasses import replace

from oldcad.formats.homebuilders.convert import PROGRAM
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

AWAY = 3  # heights of its letters that a text can be from the middle of the line


def remade(original, same, makes, style):
    """A drawing at its real size, with this program's dimensions, which are the ones that `makes` says yes to."""
    if original.unit not in ("in", "ft"):
        return original  # as the numbers would be other ones

    def make(item):
        shape = item.shapes[0]
        look = dimensions.look_of(item, 12)
        if not look or not look.straight or not makes(shape) or dimensions.has_another_size(original, item):
            return None
        if original.program != PROGRAM and dimensions.only_value(look, original.unit) is None:
            return None
        points = [tuple(tip[:2]) for tip in look.measure.tips]
        if math.dist(look.middle, [(a + b) / 2 for a, b in zip(*points, strict=True)]) > AWAY * look.height:
            return None
        pen = replace(shape.pen, dashes=(), dots=(), width=0)
        drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, pen)
        made = Dimension("aligned", named(("first", "second"), points), pen=pen, style=style, layer=shape.layer)
        others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [points])]
        return replace(item, shapes=[made, *others], drawn=None)

    return dimensions.remade(original, same, make)
