"""What the numbers in a Key CAD Complete file stand for. The dots and hatches are from pictures of its screen."""

import math

from oldcad.formats.draftchoice import tables
from oldcad.model.shapes import Fill
from oldcad.shared import ruling

COLOURS = tables.COLOURS
PAPER = (170, 170, 170)  # the grey that the program draws on, which isn't in a drawing
LIGHT, WHITE = 8, 15  # the first of the light colours, and the last
WEIGHTS = (1, 3, 5)  # dots across a line that's slim, thick or fat

# The sizes of dashes and hatches are counted in these, of a metre, so small ones come to nothing.
SIXTEENTH = 1 / 16
# Lengths of dashes and gaps, before they're multiplied by the size. A dash of 0 is a dot.
DASHED, HIDDEN, DOTTED = (0.5, 0.25), (0.25, 0.125), (0, 0.25)
PHANTOM, DASH_DOT, FENCE_2 = (1.25, 0.25, 0.25, 0.25, 0.25, 0.25), (0.5, 0.25, 0, 0.25), (1, 0.25, 0.5, 0.25)
STYLES = ((), DASHED, HIDDEN, PHANTOM, DOTTED, DASH_DOT, (), (), (), (), FENCE_2)
STYLE_NAMES = {6: "cross", 7: "double slash", 8: "slash", 9: "fence", 10: "fence 2"}  # with marks along them
_SIDE = math.sqrt(0.5)
_CROSS, _LONG, _SHORT = 0.125 * _SIDE, 0.25 * _SIDE, 0.15625 * _SIDE
# Where the marks on those are and how far it is to the next ones, and the lines in each, along the line and up.
TICKS = {
    6: ((0,), 0.5, [((-_CROSS, _CROSS), (_CROSS, -_CROSS)), ((-_CROSS, -_CROSS), (_CROSS, _CROSS))]),
    7: ((0.5, 0), 0.625, [((-_SHORT, _SHORT), (_SHORT, -_SHORT))]),
    8: ((0,), 1, [((-_LONG, _LONG), (_LONG, -_LONG))]),
    9: ((0,), 1, [((0, -_LONG), (0, _LONG))]),
    10: ((1.5,), 2, [((0, -2 * _LONG), (0, 2 * _LONG))]),
}

BLANK, SOLID, HATCH_SOLID, SEE_THROUGH = 1, 2, 66, 128
# The rows of the patterns from the third on, from the top, with the leftmost dot in the highest bit.
_DOTS = """
fe8282828282fe00 02ff404040ff0202 0020000000020000 2000020080000800 2002800820028008 4411441144114411
cc55cc55cc55cc55 bbeebbeebbeebbee dffd7ff7dffd7ff7 f0f0f0f00f0f0f0f f0f00f0ff0f00f0f 8244281028448201
8142241818244281 f00000000f000000 081c3e7f3e1c0800 00ff201008ff0000 0070700000070700 101010ff10101010
888888ff888888ff 2255888888552222 ff888888ff222222 ff000000ff000000 ffff000000000000 ffffffff00000000
0010107c10100000 1122448811224488 0102040810204080 8040201008040201 00007c7c7c7c7c00 0010204088040201
4444444444444444 030303033f3f0000 8888414122221414 8041221408000000 81423c001824c300 06f6f606606f6f60
404404f50444405e 1010284483442810
"""
DOTS = {number: tuple(bytes.fromhex(rows)) for number, rows in enumerate(_DOTS.split(), 3)}


def _hatches():
    """The lines of each hatch for a size of 1, and any short ones, going by DraftChoice's."""
    found = {}
    for number, other in enumerate((77, 69, 79, 67, 72, 74, 76, 70, 71, 68), 67):
        _, lines, marks = tables.HATCHES[other]
        fill = Fill(rules=(*ruling.ruled(lines), *ruling.marked(marks)))
        # The ones that fall and the parquet are twice as close as the others, which the program doesn't say.
        found[number] = ruling.spaced(fill, ruling.spacing(fill) / tables.SPACING / (4 if other in (70, 72) else 2))
    return found


HATCHES = _hatches()
CLOSEST = 0.75  # millimetres on paper between the lines of a hatch whose size comes to nothing

INCH, FOOT = 1 / 39.3696, 1 / 3.28084  # which aren't quite the right sizes
UNITS = {
    1: ("mm", "MM", 0.001),
    2: ("m", "M", 1),
    3: ("km", "KM", 1000),
    4: ("in", "IN", INCH),
    5: ("ft", "", FOOT),  # with inches
    6: ("ft", "FT", FOOT),
    7: ("yd", "YD", 3 * FOOT),
    8: ("mi", "MI", 5280 * FOOT),
    9: ("m", "", 1),
}
NO_UNIT = "", "", 0  # shows <> and no number
