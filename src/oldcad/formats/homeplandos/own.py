"""Makes dimensions from other programs into Home Plan's.

Its own is a level or upright line with a label in the middle, which says how long it is in whole inches, or how many
times 25 mm. Both of its ends are at dots of the plan, so only a length that comes out right like that can be one. The
lines up to what's measured are loose ones beside it, and the others stay lines and text.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.homeplandos import labels, letters
from oldcad.formats.homeplandos.convert import AROUND, BASELINE, BESIDE, Look
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

LETTERS = 2 * BASELINE  # dots high
AWAY = 3  # heights of its letters that a text can be from the middle of the line
BIGGER = 4  # times that the letters can get bigger by
EXACT = 0.02  # dots


@dataclass(frozen=True)
class Ours(Look):
    """One that isn't in a file yet, and how many dots it has to be long."""

    length: int = 0
    sizes: tuple = ()  # how many dots there can be in a unit: the drawing's own, or the file's

    def fits(self, points):
        """Whether it's still that long, which it isn't in something that was made bigger or smaller."""
        return any(abs(math.dist(*points) * size - self.length) < EXACT for size in self.sizes)


def remade(original, same, step, metric):
    """A drawing at its real size, with this program's dimensions. `step` is how many inches there are to a dot."""
    unit = UNITS["in"] if not metric else labels.MILLIMETRES
    size = UNITS.get(original.unit, unit) / (step * unit)  # dots in a unit
    sizes = size, 1 / (step * (labels.MILLIMETRES if metric else 1))

    def make(item):
        if dimensions.has_another_size(original, item):
            return None
        return _ours(item, original.unit, Ours(step, metric, 0, sizes))

    return dimensions.remade(original, same, make)


def _ours(item, unit, style):
    shape, size = item.shapes[0], style.sizes[0]
    look = dimensions.look_of(item, LETTERS / size)
    if isinstance(shape.style, Look) or not look or not look.straight or dimensions.only_value(look, unit) is None:
        return None
    (ax, ay), (bx, by) = look.measure.tips
    long = round(look.measure.value * size)
    if min(abs(bx - ax), abs(by - ay)) * size > EXACT or abs(look.measure.value * size - long) > EXACT:
        return None
    if LETTERS > BIGGER * look.height * size or long <= _room(long, style, abs(bx - ax) > abs(by - ay)):
        return None
    if math.dist(look.middle, ((ax + bx) / 2, (ay + by) / 2)) > AWAY * look.height:
        return None
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, pen)
    points = [(ax, ay), (bx, by)]
    made = Dimension(
        "aligned", named(("first", "second"), points), pen=pen, style=replace(style, length=long), layer=shape.layer
    )
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [points])]
    return replace(item, shapes=[made, *others], drawn=None)


def _room(long, style, level):
    """How many dots of the line its label takes."""
    wide = letters.width(labels.length_text(long, style.step, style.metric))
    return wide + 2 * BESIDE if level or style.metric else 2 * AROUND
