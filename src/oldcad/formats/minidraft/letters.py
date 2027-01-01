"""The program's own letters. MultiCAD came after it from the same author, with the same letters in two of its fonts."""

import math
from dataclasses import replace

from oldcad.formats.multicad import letters as later
from oldcad.model.shapes import Area
from oldcad.shared.lettering import KNOWN, lines

FILLED, LINE = "MiniDraft Filled", "MiniDraft Line"
UNDER = 3  # steps of the grid, from the place of a text up to there
INSIDE = "MiniDraft Filled, inside"  # where the edges of what's filled in are
_LATER = {FILLED: later.FILLED, LINE: later.LINE, INSIDE: later.SOLID[later.FILLED]}


def _font(other, **changed):
    # The l isn't as narrow here.
    steps = {**other.steps, "l": other.steps["m"]}
    return replace(other, steps=steps, letters={**other.letters, **changed})


for _name, _other in _LATER.items():
    KNOWN[_name] = _font(KNOWN[_other])
# The program has these the wrong way round.
_LETTERS = KNOWN[LINE].letters
KNOWN[LINE] = _font(KNOWN[LINE], **{"(": _LETTERS[")"], ")": _LETTERS["("]})


def placed(point, said, name, grid, angle, leftwards, over, pen):
    """A text whose place is a bit below the line that it stands on. It can go to the left of it, or be upside down."""
    up = UNDER * grid * (-1 if over else 1)
    position = point[0] - up * math.sin(angle), point[1] + up * math.cos(angle)
    # The other way round is upside down and then half a turn.
    turned = angle + math.pi if leftwards else angle
    return later.text(position, said, name, grid, turned, pen, mirrored=leftwards != over)


def filled(shape, fill, pen):
    """What a text whose letters are areas looks like."""
    grid = shape.height / KNOWN[FILLED].height
    solid = replace(shape, font=INSIDE, length=later.length(shape.text, INSIDE) * grid)
    return [*([Area(lines(solid).lines, fill)] if fill else []), lines(shape)]
