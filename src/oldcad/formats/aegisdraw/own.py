"""Makes Aegis Draw's own dimensions from those of any drawing.

One of those only has two places and the size of its letters. The program works out the number, and draws it in the middle
of a line that's half as far from the two places as the letters are high. So whatever else there is becomes plain lines.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.aegisdraw import letters
from oldcad.formats.aegisdraw.convert import figure, upright
from oldcad.model.shapes import Dimension, Line, Pen, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import towards, way_to

ROOM = 6  # letters that its arrows and gaps take up in the line, beside the number
SMALLEST = 0.6  # times what the letters were, before they're plain lines


@dataclass(frozen=True)
class Made:
    """One that isn't in a file yet. The ways to its last two points are how high and how wide its letters are."""


def made(item, usual, note):
    """An object with a dimension of the program for another one, or None if it doesn't have such a thing."""
    look = dimensions.look_of(item, usual)
    if not look or not look.straight:
        return None
    first, second = upright(*look.measure.tips)
    length, way = math.dist(first, second), way_to(first, second)
    if length < 1e-9 or look.text != figure(length):
        return None
    if {kind for kind, _ in look.heads} - {"arrow", "open"}:
        note("dimension-changed: All the ends of dimensions are arrows, as the program has nothing else")
    high = look.height * letters.CELL / letters.HEIGHT
    wide = look.length / len(look.text)
    less = min(1, length / (wide * (len(look.text) + ROOM)))
    if less < SMALLEST:
        return None
    if less < 1:
        note("dimension-changed: The letters of some dimensions are smaller, so that they fit in the line")
    high, wide = high * less, wide * less
    down = way - math.pi / 2
    ends = [towards(point, down, high / 2) for point in (first, second)]
    points = [*ends, towards(ends[0], way, high), towards(ends[0], way, wide)]
    drawn = item.drawn or []
    colour = next((part.pen.colour for part in drawn if isinstance(part, Line)), look.colour)
    middle = towards(look.middle, way, 0)
    if math.dist(middle, towards(first, way, length / 2)) > look.height / 2:
        note("dimension-changed: The numbers of dimensions are in the middle of their lines")
    pen = Pen(colour=colour)
    others = [
        Line(list(pair), pen)
        for pair in dimensions.other_lines(
            look, drawn, [(first, second), *((end, towards(end, down, -high)) for end in ends)]
        )
    ]
    shape = Dimension("", named(("",) * 4, points), 0, look.text, pen, Made())
    return replace(item, shapes=[shape, *others], drawn=None, worked_out=False)
