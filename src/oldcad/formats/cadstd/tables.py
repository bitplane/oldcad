"""What CadStd has fixed: its colours, sheets, sizes of text and types of line. It works most of these out again when it
opens a drawing, whatever the file says.

Lengths are in ten thousandths of an inch, on paper.
"""

from oldcad.model.drawing import UNITS as LONG
from oldcad.model.shapes import Colour

INCH = 10000  # units
UNIT = 0.00254  # millimetres
# The colours of the layers on the screen, where the first is black on white paper.
COLOURS = (
    (255, 255, 255), (255, 255, 0), (0, 255, 255), (0, 255, 0), (128, 128, 128), (0, 0, 255), (255, 0, 255),
    (255, 0, 0), (255, 215, 0), (255, 165, 0), (0, 128, 128), (0, 128, 0), (192, 192, 192), (0, 0, 128), (128, 0, 128),
    (160, 82, 45),
)  # fmt: skip
PENS = [Colour(number, rgb) for number, rgb in enumerate(COLOURS)]
BLACK = (0, 0, 0)

# The units that a drawing can be in, by their numbers. The first is feet and inches, and there are two more that only
# write their numbers in another way.
UNITS = "in", "in", "mm", "cm", "m", "km", "in", "ft"
FEET_AND_INCHES, INCHES, MILLIMETRES, FRACTIONS, FEET = 0, 1, 2, 6, 7
NUMBERS = {"in": 1, "mm": 2, "cm": 3, "m": 4, "km": 5, "ft": 7}
# How many decimals of a length are right, as places are rounded to a ten thousandth of an inch.
FINE = {"mm": 2, "cm": 3, "m": 5, "km": 8, "in": 3, "ft": 4}
IN_INCHES = {FEET_AND_INCHES, INCHES, FRACTIONS}
IMPERIAL = {FEET_AND_INCHES, INCHES, FRACTIONS, FEET}


def per(unit):
    """How many units of the file there are in one of the drawing's."""
    return LONG[unit] / UNIT


def shortest(value, size):
    """A whole number of steps of some size, with no more decimals than it takes to get the same number back."""
    exact = value * size
    for places in range(10):
        found = round(exact, places)
        if abs(found - exact) < 0.499 * size:
            return found
    return exact


def figures(value):
    """A number without what's only there because of how it was worked out."""
    return float(f"{value:.12g}")


METRIC = {2, 3, 4, 5}

# The sheets, by their numbers: the long side and the short one.
SHEETS = {
    1: (110000, 85000), 2: (170000, 110000), 3: (220000, 170000), 4: (340000, 220000), 5: (440000, 340000),
    6: (116929, 82677), 7: (165354, 116929), 8: (233858, 165354), 9: (331102, 233858), 10: (468110, 331102),
}  # fmt: skip
OWN_SHEET, UPRIGHT = 11, 90
SMALL = {1, 2, 3, 6, 7, 8}  # the sheets with smaller texts
# The heights of the five sizes of text, by whether it's a big sheet and whether the unit is an imperial one.
SIZES = {
    (False, False): (689, 1378, 1969, 2756, 2756),
    (True, False): (984, 1969, 2756, 2756, 2756),
    (False, True): (625, 1250, 1875, 2500, 2500),
    (True, True): (780, 1562, 1875, 2500, 3123),
}


PLACES = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4}  # which of the heights a text has, by the number that it has in the file


def sizes(kind, unit):
    """How tall the texts on a sheet are."""
    return SIZES[kind not in SMALL, unit in IMPERIAL]


# The types of line from 1: how long the pattern is, how wide the line, and where the dashes end and start.
THICK, THIN, HIDDEN, OWN_WIDTH = 1, 2, 3, 11
STYLES = (
    (0, 240, ()), (0, 90, ()), (1562, 90, (0, 1250)), (10000, 90, (0, 7500, 8125, 9375)), (3125, 240, (0, 2500)),
    (11875, 240, (0, 7500, 8125, 9375, 10000, 11250)), (11875, 90, (0, 7500, 8125, 9375, 10000, 11250)),
    (1250, 90, (0, 625)), (625, 90, (0, 1)), (5625, 240, (0, 3750, 4375, 5000)), (0, 0, ()),
)  # fmt: skip
DOT = 0.1  # millimetres, for a dash that's only a dot, as some programs don't show one that's shorter


def dashes(style):
    """The dashes and gaps of a type of line, in millimetres on paper."""
    long, _, places = STYLES[style - 1]
    if not places:
        return ()
    return tuple(round(max((b - a) * UNIT, DOT), 3) for a, b in zip(places, (*places[1:], long), strict=True))


def width(style):
    """How wide a type of line is, in millimetres on paper."""
    return STYLES[style - 1][1] * UNIT


NOWHERE = 40  # how long a line is that goes nowhere, as the program doesn't draw it then
WIDEST = 32767  # for a line with a width of its own, which is a real one and not on paper

# How dimensions and arrows are drawn.
HEAD, HALF = 1250, 250  # the length of an arrow, and half of how wide it is
GAP, BEYOND = 625, 1250  # from what's measured to the line that goes up from it, and how far that goes past the other
AROUND = 625  # from a number to what's beside it
FROM_CENTRE = 1875  # where the line of a radius starts
TAIL = 2500  # the line behind an arrow that points in from outside
SLASH = 1000  # how far a slash goes each way, along the line and away from it
MEASURED = 1  # the place of the size that the numbers of dimensions have
ACROSS, ALONG, ABOVE = 0, 1, 2  # how those can be written
CLOSED, FILLED, OPEN, SLASHES = range(4)  # the ends of a dimension. An arrow has one of the first three

AROUND_SHEET = 1.08333  # how wide the window is for a sheet
# What else the program puts in the head of a new drawing: the place, the kind of number and the number, or several.
NEW = (
    (0, "7s", b"CADSTD\x1a"), (7, "B", 5), (0x0C, "d", 1e-4), (0x1C, "B", 1), (0x1D, "B", 2), (0x20, "2i", (5000, 5000)), (0x5FA, "B", 3), (0x634, "32s", b"\xff" * 32), (0x65C, "3B", (2, 1, 1)),
    (0x612, "2d", (984.25, 984.25)), (0x7B2, "10s", b"\tEndOfHead"),
)  # fmt: skip
