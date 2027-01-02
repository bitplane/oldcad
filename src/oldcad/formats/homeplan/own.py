"""Makes dimensions from other programs into Home Plan Pro's.

Its own is a line with a level label in the middle, which says how long it is in whole millimetres, or in feet and
inches down to 1/32. So the lines up to what's measured are loose ones beside it, and the others stay lines and text.
"""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.formats.homeplan import labels
from oldcad.formats.homeplan.convert import LABEL, Look
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions
from oldcad.shared.arial import width

AWAY = 3  # heights of its letters that a text can be from the middle of the line
BIGGER = 4  # times that the letters can get bigger by
EXACT = 0.02  # steps


@dataclass
class Ours(Look):
    """One that isn't in a file yet, and how many steps it has to be long."""

    length: int = 0
    sizes: tuple = ()  # how many steps there can be in a unit: the drawing's own, or the file's

    def fits(self, points):
        """Whether it's still that long, which it isn't in something that was made bigger or smaller."""
        return any(abs(math.dist(*points) * size - self.length) < EXACT for size in self.sizes)


def remade(original, same, metric, dot):
    """A drawing at its real size, with this program's dimensions. `dot` is how many steps there are to one on the
    screen, where its letters always have the same size."""
    size = UNITS.get(original.unit, 1) / (1 if metric else UNITS["in"] / labels.STEPS)  # steps in a unit

    def make(item):
        return None if dimensions.has_another_size(original, item) else _ours(item, original.unit, metric, size, dot)

    return dimensions.remade(original, same, make)


def _ours(item, unit, metric, size, dot):
    shape = item.shapes[0]
    look = dimensions.look_of(item, LABEL * dot / size)
    if isinstance(shape.style, Look) or not look or not look.straight or dimensions.only_value(look, unit) is None:
        return None
    long = look.measure.value * size
    if round(long) < 1 or abs(long - round(long)) > EXACT:
        return None
    (ax, ay), (bx, by) = look.measure.tips
    label = labels.length_text(round(long), metric)
    if LABEL * dot > BIGGER * look.height * size or width(label) * LABEL * dot > long:
        return None
    if math.dist(look.middle, ((ax + bx) / 2, (ay + by) / 2)) > AWAY * look.height:
        return None
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, pen)
    slanted = any(kind == "slash" for kind, _ in look.heads)
    points = [(ax, ay), (bx, by)]
    style = Ours(slanted, metric, round(long), (size, 1 if metric else labels.STEPS))
    made = Dimension("aligned", named(("first", "second"), points), pen=pen, style=style, layer=shape.layer)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [points])]
    return replace(item, shapes=[made, *others], drawn=None)


def nearest(ends, length):
    """Two places in whole steps, moved by at most one so that the program gives the right length. One that leans could
    be a step too long or too short after its ends were rounded."""
    a, b = ends
    moves = sorted(itertools.product((0, -1, 1), repeat=4), key=lambda move: sum(map(abs, move)))
    for left, down, right, up in moves:
        found = (a[0] + left, a[1] + down), (b[0] + right, b[1] + up)
        if math.floor(math.dist(*found) + 0.5) == length:
            return found
    return ends
