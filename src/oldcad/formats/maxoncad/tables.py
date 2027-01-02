"""What MaxonCAD has that isn't in its files: its colours, pens and the shapes of its arrows."""

from oldcad.model.shapes import Colour

MICROMETRES = 1000  # in a millimetre, and a millimetre is what our drawings have
PAPER = (170, 170, 170)
# The first isn't a colour of its own, and is drawn in black.
COLOURS = (
    (0, 0, 0), (0, 0, 0), (0, 136, 0), (0, 187, 102), (255, 255, 0), (136, 255, 0), (255, 255, 255), (102, 119, 153)
)  # fmt: skip
PENS = tuple(Colour(number, rgb) for number, rgb in enumerate(COLOURS))
NONE, BLACK = 0, 1
# The widths of its lines, and the lengths of their dashes and gaps, both in millimetres on the paper.
WIDTHS = 0.25, 0.35, 0.5, 0.7, 1, 1.4
DASHES = (), (2, 1), (3, 1), (4, 1), (5, 1, 1, 1), (5, 1, 1, 1, 1, 1)
POINTS = {1: "point", 2: "cross", 4: "circle"}
POINT_SIZE = 1  # from the middle of one to its edge, in millimetres on the paper
# What's at the end of a dimension line. The first end is in the low four bits of a number, and the second in the next.
NOTHING, DOT, ARROW, SLASH = 1, 2, 4, 8
OUTSIDE = 0x100  # its arrows point in from there
HALF = 0.25  # the width of half an arrow, for its length
DOT_SIZE = 0.8  # the radius of a dot, in millimetres on the paper
# What a dimension measures in, as a power of ten of a thousandth of a millimetre, or 1000 for an angle.
MILLIMETRES, METRES, DEGREES = 3, 6, 1000
PLAIN_ENDS, FIXED, RAISED_MILLIMETRES = 2, 4, 8  # how a number is written
# How much of a drawing a window shows, in millimetres, when nothing in it is bigger or smaller than it should be.
WINDOW = 203.2, 161.9
