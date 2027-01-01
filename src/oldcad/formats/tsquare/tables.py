"""What isn't in a T-Square file: its pens, its types of line and its arrows, and what a new drawing starts with."""

from oldcad.model.shapes import Colour

BLACK, WHITE, YELLOW = (0, 0, 0), (255, 255, 255), (255, 255, 85)
# The pens from 1 to 8, as they are on the screen. The last two look the same.
PENS = WHITE, (85, 85, 255), (85, 255, 85), (255, 85, 85), (85, 255, 255), (255, 85, 255), YELLOW, YELLOW
COLOURS = [Colour(number, rgb) for number, rgb in enumerate(PENS)]


def colour(pen):
    """The colour of a pen. The program draws with the first one if there's no such pen."""
    return COLOURS[pen - 1] if 0 < pen <= len(PENS) else COLOURS[0]


# The dashes and gaps of the types of line from 1 to 8, in millimetres on paper, as they're plotted. A dot is a short
# dash, as some programs don't show one that's only a point.
DOT = 0.2
WHOLE = 20.6  # how long most of the patterns are, which is 4% of the way across the plot of an A3 sheet


def _dashes(parts, whole=WHOLE):
    return tuple(round(max(part * whole / 100, DOT), 2) for part in parts)


DASHES = (
    (),
    (DOT, 0.83),
    (DOT, 1.86),
    _dashes((50, 50), 2.58),
    _dashes((50, 50), 5.16),
    _dashes((80, 10, 0, 10)),
    _dashes((70, 10, 10, 10)),
    _dashes((50, 10, 10, 10, 10, 10)),
)
TYPES = {dashes: number for number, dashes in enumerate(DASHES, 1)}


def dashes(line_type):
    return DASHES[line_type - 1] if 0 < line_type <= len(DASHES) else ()


# The lines in each of the program's own arrows, in millimetres on paper from the tip. They're as they'd be on the right
# end of a dimension, and the left one is turned round.
_THIN = ((0, 0), (-3, -0.5), (-3, 0.5))
_WIDE = ((0, 0), (-1, -1), (-1, -0.5), (-2, -0.5), (-2, 0.5), (-1, 0.5), (-1, 1))
_OPEN = ((-2, -1), (0, 0), (-2, 1))
_BROAD = ((-2, 2), (0, 0), (-2, -2))


def _back(points):
    return tuple((-x, y) for x, y in points)


CLOSED, OPENED, FILLED = "closed", "open", "filled"
ARROWS = {
    1: (CLOSED, _THIN),
    2: (CLOSED, _back(_THIN)),
    3: (CLOSED, _WIDE),
    4: (CLOSED, _back(_WIDE)),
    5: (OPENED, _OPEN),
    6: (OPENED, _back(_OPEN)),
    7: (FILLED, _THIN),
    8: (FILLED, _back(_THIN)),
    9: (OPENED, _BROAD),
}
GAP = 5  # millimetres on paper from what's measured to the line that goes up from it
BEYOND = 5  # and how much further than the dimension that goes, unless it's set to something else

# The head of a new drawing, by the places of its numbers. The others are 0, or depend on the drawing.
HEAD = {
    12: 8, 13: 4, 14: 1, 15: 5, 16: 1, 17: 3, 18: 45, 19: 4, 20: 1, 21: 1, 24: 3, 27: 2, 28: 6, 29: 5, 30: 3, 31: 1,
    33: 1.25, 34: 1.25, 37: 1,
}  # fmt: skip
