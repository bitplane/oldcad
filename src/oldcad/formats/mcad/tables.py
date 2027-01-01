"""What's the same in every mCAD drawing, and isn't in the file: its colours, line styles and letters.

They come from pictures of its screen.
"""

from oldcad.formats.mcad.letters import LETTERS
from oldcad.shared.lettering import KNOWN, Lettering, strokes

PAPER = (221, 204, 170)
GRID = (204, 187, 153)
BLACK = (0, 0, 0)
# The pens in the order of the menu, before anybody changes them. The first can't be seen.
PENS = (
    PAPER,
    BLACK,
    GRID,
    (255, 0, 0),
    BLACK,
    (0, 0, 255),
    (0, 255, 255),
    (0, 187, 0),
    (187, 0, 255),
    (0, 119, 0),
    (136, 68, 0),
    (255, 102, 255),
    (255, 153, 0),
    (255, 255, 0),
    (0, 221, 85),
    (255, 255, 255),
)
# The dashes and gaps of each line style, in dots of the screen. They all repeat after 16 or less.
STYLES = (), (2, 6), (4, 4), (6, 2), (10, 2, 2, 2), (9, 2, 3, 2), (7, 1, 3, 1, 3, 1)

FONT = "mCAD"
HEIGHT, WIDTH, STEP = 8, 4, 6.25  # of a capital, and from one letter to the next
UNDER = 2  # that a line under a text is below it


def _letters():
    rows = (row.split(" ", 1) for row in LETTERS.split("\n") if row)
    return {letter: strokes(code) for letter, code in rows}


KNOWN[FONT] = Lettering(_letters(), HEIGHT, WIDTH, STEP, UNDER, 0)
