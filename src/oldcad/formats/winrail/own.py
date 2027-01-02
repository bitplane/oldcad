"""Makes dimensions from other programs into WinRail's.

Its own only says how long it is, in millimetres with one decimal and in letters that are always as big on the screen.
So the lines up to what's measured are loose ones beside it, and anything with other words stays lines and text.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.winrail import tables
from oldcad.formats.winrail.convert import Style
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

AWAY = 3  # heights of its letters that a text can be from the middle of the line
BIGGER = 2.5  # times that the letters can get bigger by, or they'd hide what's near
LONGER = 2  # times as long as the line that the number can be
EXACT = 1e-3  # millimetres
PLACES = 1  # that the program has


@dataclass(frozen=True)
class Ours(Style):
    """One that isn't in a file yet, and how long it has to be for the program to say the right thing."""

    length: float = 0

    def fits(self, points):
        return abs(math.dist(*points) - self.length) < EXACT


def remade(original, same):
    """A drawing in millimetres with this program's dimensions."""
    return dimensions.remade(original, same, _ours) if original.unit in ("", "mm") else original


def _ours(item):
    shape = item.shapes[0]
    if isinstance(shape.style, Style):
        return None  # as it's one already
    height = tables.LABEL * tables.CAPITAL * tables.ZOOM
    look = dimensions.look_of(item, height)
    if not look or not look.straight or not look.head or not _says(look):
        return None
    ends = look.measure.tips
    middle = tuple(sum(values) / 2 for values in zip(*ends, strict=True))
    if math.dist(middle, look.middle) > AWAY * look.height or height > BIGGER * look.height:
        return None
    if look.measure.value < tables.width(f"{look.measure.value:.{PLACES}f} mm") * tables.LABEL * tables.ZOOM / LONGER:
        return None
    # The number goes along the line, and on its left.
    way = math.remainder(dimensions.way_to(*ends), math.tau)
    a, b = ends if -math.pi / 2 + 1e-6 < way < math.pi / 2 + 1e-6 else ends[::-1]
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    style = Ours(length=look.measure.value)
    made = Dimension("aligned", named(("first", "second"), [a, b]), pen=pen, style=style, layer=shape.layer)
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, pen)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [(a, b)])]
    return replace(item, shapes=[made, *others], drawn=None)


def _says(look):
    """Whether the program would say the same length."""
    found = dimensions.reading(look.text, look.measure)
    if not found or found.before.strip() or found.after.strip().lower() not in ("", "mm"):
        return False
    value = look.measure.value
    return dimensions.places_of(found.number) <= PLACES or abs(value - round(value, PLACES)) < EXACT
