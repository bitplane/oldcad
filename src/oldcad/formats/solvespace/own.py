"""Makes dimensions from other programs into SolveSpace's, which hold on to points, lines and circles.

It works out the number itself, in the unit that somebody chose for it. So one that says anything else stays lines
and text.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.solvespace.convert import DOTS, LETTERS
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

NEAR = 1e-4  # how wrong the length of one can be, in lengths of it
LENGTH, DIAMETER, ANGLE = "length", "diameter", "angle"


@dataclass(frozen=True)
class Ours:
    """One that isn't in a file yet. Its last point is where its label goes, and the others are

    - for a length, the two that it's between;
    - for a diameter, the middle and a point on the circle;
    - for an angle, the corner and a point on each side.
    """

    kind: str
    lengths: tuple = ()  # that it can have, in the drawing's own unit and in millimetres

    def fits(self, points):
        """Whether it's still as long as it says, which it isn't in something that was made bigger or smaller."""
        if self.kind == ANGLE:
            return True
        length = math.dist(*points[:2]) * (2 if self.kind == DIAMETER else 1)
        return any(abs(length - known) <= NEAR * known for known in self.lengths)


def remade(original):
    """A drawing with this program's dimensions."""
    return dimensions.remade(original, (), lambda item: _ours(original, item))


def _ours(original, item):
    unit = original.unit
    if dimensions.has_another_size(original, item):
        return None
    flat = {name: point[:2] for name, point in item.shapes[0].points.items()}
    item = replace(item, shapes=[replace(item.shapes[0], points=flat)])
    usual = LETTERS / DOTS / UNITS.get(unit, 1)
    look, left = dimensions.look_of(item, usual), []
    if look and look.straight:
        item, left = dimensions.along_itself(item)
        look = dimensions.look_of(item, usual)
    if not look or not look.measure.value or dimensions.only_value(look, unit) is None:
        return None
    shape, measure = item.shapes[0], look.measure
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(measure, shape.text, look.height, pen)
    tips = measure.tips
    if look.straight:
        kind, points = LENGTH, [measure.points[code][:2] for code in (13, 14)]
        known = [tips, *zip(points, tips, strict=True)]
        # The line goes through the label.
        along, _ = dimensions.beside(look.middle, *tips)
        label = dimensions.towards(tips[0], dimensions.way_to(*tips), along)
    elif measure.type == dimensions.DIAMETER:
        kind, label, known = DIAMETER, look.middle, [tips]
        points = [tuple(sum(values) / 2 for values in zip(*tips, strict=True)), tips[1]]
    elif measure.type == dimensions.RADIUS:
        return None
    else:
        centre, start, end = measure.arc
        if not NEAR < end - start < math.pi - NEAR:
            return None  # as it's between two lines
        kind, points, label = ANGLE, [centre, *tips], look.middle
        known = [(centre, tip) for tip in tips]
    style = Ours(kind, (measure.value, measure.value * UNITS.get(unit, 1)))
    made = Dimension(kind, named(("",) * (len(points) + 1), [*points, label]), pen=pen, style=style)
    made.layer = shape.layer
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, known)]
    return replace(item, shapes=[made, *others, *left], drawn=None)
