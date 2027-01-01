"""What the numbers in a CAD/DRAW file stand for, and the sizes that the program uses but doesn't write."""

import math

from oldcad.model.shapes import Pen

PAPER = (255, 255, 255)
# The names of the units that a drawing can have, by their numbers in the settings. There are 1/1000 mm and four of
# printers as well, whose drawings are read in millimetres.
UNITS = {2: "mm", 3: "cm", 4: "m", 5: "km", 6: "in", 7: "ft", 8: "yd", 9: "mi"}

OUTLINE, FILLED = 0, 1  # and anything more is both
SOLID = 0
# How the lines of each pattern go. The program has them 8 dots apart on the screen, whatever the scale is, and this is
# how far that is when it shows a whole sheet.
APART = 8 / 2.73
SLANTED = APART / math.sqrt(2)
PATTERNS = {
    1: ((0, APART),),
    2: ((math.pi / 2, APART),),
    3: ((math.pi / 4, SLANTED),),
    4: ((3 * math.pi / 4, SLANTED),),
    5: ((0, APART), (math.pi / 2, APART)),
    6: ((math.pi / 4, SLANTED), (3 * math.pi / 4, SLANTED)),
}

HAIRLINE, FULL = 0, 2
# The dashes and gaps of each style of line, in widths of the line.
STYLES = {
    3: (10, 2.5),
    4: (20, 5),
    5: (20, 2.5, 2.5, 2.5),
    6: (40, 5, 5, 5),
    7: (20, 2.5, 2.5, 2.5, 2.5, 2.5),
    8: (40, 5, 5, 5, 5, 5),
    9: (1, 10),
    10: (1, 21),
}
USUAL = Pen(width=0.25, on_paper=True)

# A zigzag line has teeth that are always this long and high, in millimetres on paper.
TOOTH, HIGH, CLOSEST = 2.5, 2.5, 5
TEETH = (0, 0), (0.25, 1), (0.75, -1), (1, 0)  # the points of one, in parts of that

# What's on the ends of a line.
(NOTHING, ARROW, ARROW_OUTSIDE, HOLLOW, HOLLOW_OUTSIDE, OPEN, OPEN_OUTSIDE, SLASH, SLASH_LONGER, DOT, DOT_LONGER,
 CIRCLE, CIRCLE_LONGER) = range(13)  # fmt: skip
OUTSIDE = ARROW_OUTSIDE, HOLLOW_OUTSIDE, OPEN_OUTSIDE
LONGER = SLASH_LONGER, DOT_LONGER, CIRCLE_LONGER
# How big they are, in widths of the line.
HEAD, SHARP, WIDE = 10, math.radians(10), math.radians(30)  # the sides of an arrowhead, and half the angle at its tip
STROKE = 6  # half of a slash
DOT_SIZE, CIRCLE_SIZE = 1.5, 2.5
TAIL, BIT = 30, 5  # how much longer the line gets if an arrowhead is outside, or something else juts out

# The parts of a dimension.
BEYOND = 2  # millimetres that the lines from what's measured go past the dimension line
GAP = 0.25  # from the line to the text, and from the text to its tolerances, in heights
UPPER = 1.5  # from one tolerance up to the next, in heights
BAR = 1.25  # from the bottom of the text to the line over the length of an arc, in heights
TEXT_HEIGHT, TOLERANCE_HEIGHT = 3.5, 2.5
