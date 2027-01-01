"""What the numbers in a Malz++Kassner CAD file stand for, and the sizes that the program uses but doesn't write."""

import math

from oldcad.formats.svg import WIDTHS as LETTERS

# The units of a coordinate system in millimetres, by number.
UNITS = {
    0: 0.001,
    1: 1,
    2: 10,
    3: 100,
    4: 1000,
    5: 1e6,
    6: 0.0254,
    7: 25.4,
    8: 304.8,
    9: 914.4,
    10: 1609344,
    11: 25.4 / 720,
    12: 25.4 / 72,
    13: 1000 / 2660,
    14: 12000 / 2660,
}
NAMES = {1: "mm", 2: "cm", 4: "m", 5: "km", 7: "in", 8: "ft", 9: "yd", 10: "mi"}  # of the ones that a drawing can have

# What's filled.
CONTOUR, FILLED, BOTH, ERASER, RUBBED = range(5)
FILLS, OUTLINES = (FILLED, BOTH, ERASER, RUBBED), (CONTOUR, BOTH, RUBBED, 5)
# What an object keeps for itself when its pen or its layer says something else.
OWN_MODE, OWN_FILL, OWN_COLOUR, OWN_WIDTH, OWN_PATTERN = 2, 4, 8, 16, 32
ALL = OWN_MODE | OWN_FILL | OWN_COLOUR | OWN_WIDTH | OWN_PATTERN
SHOWN = 1  # what a layer says if it can be seen
USUAL_LAYER = 3  # one that can be changed too
SOLID = 8704  # what the program writes for a plain fill
GUIDE = 0, 0, 255  # the colour for guide lines

# The number of each kind of object, which is also written in it.
NUMBERS = {
    "Line": 0,
    "Hatch": 1,
    "Circle": 5,
    "CircArc": 6,
    "CircSec": 7,
    "CircSegm": 8,
    "Zigzag": 10,
    "Spline": 11,
    "Curve": 12,
    "Surface": 13,
    "Ellipse": 15,
    "ElliArc": 16,
    "ElliSec": 17,
    "ElliSegm": 18,
    "LineStr": 20,
    "LineCurved": 21,
    "DimDist": 25,
    "DimRad": 26,
    "DimDia": 27,
    "DimAngle": 28,
    "DimArc": 29,
    "StdText": 35,
    "FrameText": 36,
    "Mark": 41,
    "GeoLine": 45,
    "GeoCircle": 46,
    "GeoElli": 47,
}
# The numbers of the rows with the points of an object, and what comes with them.
(START, END, CENTRE, RADIUS, SWEEP, HALF_AXIS, LEAVE, ARRIVE, ARC, PLACE) = range(1, 11)
WAY, BEND, TEXT, VALUE, ANOTHER_VALUE = 101, 102, 110, 300, 400
ARROWS, NUMBER_FONT, FONT, FRAME_FONT = 220, 225, 235, 236

ALIGNS = {1: "centre", 2: "right"}  # and 3 fills the lines
UNDERLINED, ITALIC = 2, 1
BOLD = 600  # how heavy that is, out of 1000
PLAIN, HEAVY = 400, 700  # what fonts usually are
FONTS = ("arial", "times new roman", "courier new", "symbol", "wingdings")  # that every Windows has
TEXT_SIZE = 5  # millimetres
SMALLER = 0.6  # the size of the tolerances, for each one of the text
UNEVEN = 0.02  # how different the height and the width of letters can be before the program sees that
LEAN = 0.2126  # radians, of an italic letter
# Parts of the size of a font.
CAPITAL = 0.716  # how high one is
LETTER = 0.556  # how wide a figure is
RISE = 0.905  # from the line that the letters stand on to the top of the row


def length_of(text):
    """How long a row of letters is, in sizes of the font."""
    return sum(LETTERS[ord(letter) - 32] if " " <= letter <= "~" else 556 for letter in text) / 1000


def even(across, up):
    """Whether letters have their usual shape. If they don't, the program draws them as areas and never underlines them."""
    (a, b), (c, d) = across, up
    return math.hypot(a - d, b + c) <= UNEVEN * math.hypot(a, b)


# The ends of a line. Their sizes are in widths of the line, or of one of 0.1 mm if it's thinner.
NOTHING, ARROW, HOLLOW, OPEN, SLASH, DOT, CIRCLE = range(7)
THINNEST = 0.1
HEAD = 10  # how long the sides of an arrowhead are
SHARP, WIDE = math.radians(10), math.radians(30)  # half the angle at its tip
STROKE = 6  # half of a slash
DOT_SIZE, CIRCLE_SIZE = 1.5, 2.5
TAIL = 3  # how much longer the line is than an arrowhead that's put on the outside, in sizes of that
AUTOMATIC, OUTSIDE = 2, 1
