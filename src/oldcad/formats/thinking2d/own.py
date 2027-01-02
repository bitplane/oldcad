"""Makes dimensions from other programs into Thinking2D's.

Its own is a line with two arrows and a level label in the middle, which has any words but only one size. So the lines
up to what's measured are loose ones beside it.
"""

import math
from dataclasses import replace

from oldcad.formats.thinking2d import labels, tables
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

AWAY = 3  # heights of its letters that a text can be from the middle of the line
BIGGER = 2.5  # times that the letters can get bigger by
SEEN = 2  # arrows that there's room for on either side of the label


def remade(original, same, size):
    """A drawing with this program's dimensions. `size` is that of the drawing on the sheet, in millimetres."""
    return dimensions.remade(original, same, lambda item: _ours(item, size))


def _ours(item, size):
    if isinstance(item.shapes[0].style, labels.Style):
        return None  # as it's one already
    look = dimensions.look_of(item, tables.LABEL_HEIGHT / size)
    if not look or not look.head or look.height * size * BIGGER < tables.LABEL_HEIGHT:
        return None
    shape, measure, words = item.shapes[0], look.measure, " ".join(look.text.split())
    if not look.straight and measure.type != dimensions.DIAMETER or not words:
        return None
    a, b = ends = measure.tips
    middle = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if math.dist(middle, look.middle) > AWAY * look.height or not _has_room(ends, words, size):
        return None
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(measure, shape.text, look.height, pen)
    made = Dimension(
        "linear", named(("first", "second"), [a, b]), text=words, pen=pen, style=labels.Style(), layer=shape.layer
    )
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [(a, b)])]
    return replace(item, shapes=[made, *others], drawn=None)


def _has_room(ends, words, size):
    """Whether the label leaves enough of the line to see."""
    (ax, ay), (bx, by) = ends
    x, y = abs(bx - ax) * size, abs(by - ay) * size
    across, up = tables.width(words), tables.LABEL_SPACE
    hidden = min(across / x if x else math.inf, up / y if y else math.inf)
    return math.hypot(x, y) * (1 - hidden) > 2 * SEEN * tables.ARROW
