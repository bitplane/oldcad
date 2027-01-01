"""What isn't in the file: colours, line types and the size of letters."""

from oldcad.formats.gem.tables import PENS
from oldcad.model.shapes import Colour, Pen

PAPER, BLACK = 0, 1
COLOURS = PENS
# The program's own patterns for printing, which look the same on the screen: 16 dots, as dashes and gaps.
LINE_TYPES = {2: (12, 4), 3: (3, 5), 4: (7, 3, 3, 3), 5: (8, 8), 6: (4, 3, 2, 2, 2, 3)}
SIGN = 0.1  # from the middle of a point to its ends, in inches however big the drawing is

# In sizes of the letter, as they're all in a box that's 1 by 1.
STEP = 1
LETTER = 0.75  # how wide most of them are
LINE_SPACING = 1.25


def pen(colour, style):
    return Pen(dots=LINE_TYPES.get(style, ()), colour=Colour(colour, None if colour < len(COLOURS) else COLOURS[BLACK]))
