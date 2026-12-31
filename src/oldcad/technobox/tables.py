"""What isn't in a Technobox CAD4 file, like the size of letters and marks, and what a new one starts with."""

import unicodedata

from oldcad.shapes import Pen
from oldcad.svg import WIDTHS as LETTERS

# The size of the font that the program asks Windows for, in heights of a text.
FONT = 1.3736
CAPITAL = 0.716 * FONT  # how high one is
LETTER = 0.556 * FONT  # how wide a figure is
UPRIGHT, ITALIC = 90, 75  # degrees that the letters lean at
BOLD = " Bold"  # after the name of a font

# The lines in each kind of mark, from its middle, or its tip if it's an arrow. They're as long as its two sizes,
# and then turned.
CROSS = ((-1, 0), (1, 0)), ((0, -1), (0, 1))
SQUARE = ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))


def _smaller(lines, size):
    return tuple(tuple((x * size, y * size) for x, y in line) for line in lines)


MARKS = {
    1: (((0, 0), (1, 0.13), (1, -0.13), (0, 0)),),
    3: (((-1, -1), (1, 1)),),
    4: CROSS,
    5: (SQUARE, *_smaller(CROSS, 0.25)),
    6: (((0, 1), (-0.866, -0.5), (0.866, -0.5), (0, 1)), *_smaller(CROSS, 0.25)),
    7: (SQUARE, *_smaller(CROSS, 0.25)),
    8: _smaller(CROSS, 0.25),
    10: _smaller(CROSS, 0.75),
    11: (((0, 1), (-0.75, 0), (0, -1), (0.75, 0), (0, 1)),),
    # The firm's own sign: four blocks, which have thicker edges in the program.
    12: (
        ((-0.93, -0.08), (-0.58, 0.1), (-0.58, 0.55), (-0.19, 0.76), (0.96, 0.19), (0.96, -0.35), (0.56, -0.57)),
        ((0.56, -0.57), (0.17, -0.38), (-0.53, -0.78), (-0.93, -0.56), (-0.93, -0.08), (-0.54, -0.3), (0.17, 0.08)),
        ((0.17, 0.08), (0.56, -0.12), (0.96, 0.1)),
        ((0.17, 0.08), (0.17, -0.38)),
        ((0.56, -0.12), (0.56, -0.57)),
        ((-0.54, -0.3), (-0.53, -0.78)),
    ),
    13: (((0, 1), (-1, -1), (1, -1), (0, 1)), ((0, 0.82), (0, -0.12)), ((0, -0.38), (0, -0.76))),
}
# The circles in each, which are as wide as its first size and never squashed.
CIRCLES = {2: (1,), 4: (0.5,), 7: (1,), 8: (1,), 9: (1, 0.75), 10: (1, 0.75)}
# What each kind of dimension measures. The ones for a length have their text or arrows in other places.
LENGTHS, ANGLES, RADII, DIAMETERS, LEADER = (1, 2, 3, 4), (7, 8, 9, 10), (11, 12), (13, 14, 15), 16
CURVE, SPLINE = b"Curve", b"B-spline"  # the name of a group that's the lines of a curve, and what it says about it
GROUP = 9  # the pen and line type of a group, which mean nothing

# The pens and line types that the program has when it starts, in 1/100 mm. The first colour is the paper's.
WIDTHS = 18, 25, 35, 50, 70, 100, 140, 200
COLOURS = (
    (255, 255, 255),
    (255, 0, 0),
    (0, 0, 255),
    (0, 255, 0),
    (0, 0, 0),
    (255, 255, 0),
    (255, 0, 255),
    (0, 255, 255),
    (128, 128, 128),
)
PATTERNS = (), (600, 160), (80, 160), (600, 160, 80, 160), (300, 160), (800, 160, 80, 160, 80, 160)
THIN = Pen(width=0.25, on_paper=True)
# Its settings, such as the size of new texts and how far apart the lines of a hatch are.
HOW_MANY = 151  # there are of both
# fmt: off
NUMBERS = {
    0: 5, 1: 2, 2: 1, 3: 0.67, 4: 10, 5: 1, 6: 45, 7: 10, 8: 5, 10: 45, 11: 10, 12: 10, 13: 45, 15: 5,
    16: 8421504, 17: 10, 18: 1, 19: 1, 20: 2, 21: 10, 22: 7, 23: 3.5, 25: 1, 26: 1, 27: 1, 28: 60, 29: 8421376,
    31: 135, 32: 5, 33: 1, 34: 10, 35: 10, 36: 10, 37: 10, 38: 10, 39: 10, 40: 10, 41: 10, 43: 0.5, 44: 1, 45: 1,
    46: 1, 47: -2, 48: 1, 49: 2, 50: 1, 52: 1, 53: 1, 54: 1, 55: 10, 56: 10, 57: 30, 58: 150, 59: 10, 60: 30,
    61: 150, 62: 10, 63: 30, 64: 150, 65: 10, 66: 30, 67: 150, 70: 12632256, 71: 65280, 72: 3.5, 76: 297, 77: 210,
    80: 279.18, 81: 197.4, 82: 297, 83: 210, 84: 1, 95: 20, 96: 20, 101: 297, 102: 210, 103: 90, 110: 10,
}
SWITCHES = (
    9, 7, 8191, 1, 4, 0, 16, 90, 0, 1, 5, 0, 1, 3, 0, 1, 0, 6, 2, 33, 0, 2, 0, 0, 2, 2, 1, 1, 1, 1, 1, 6, 0, 2, 2,
    0, 0, 2, 2, 1, 1, 1, 2, 16, 0, 0, 8, 0, 1, 1, 75, 70, 764, 532, 0, 207, 372, 452, 225, 0, 698, 330, 315, 261,
    664, 468, 94, 1, 1, 2, 7, 0, 0, 0, 1, 0, 0, 4144, 0, 4144, 0, 4115, 0, 0, 0, 1, 0, 0, 4, 4, 1, 1, 1, 1, 1, 1,
    5, 1, 1, 2, 1, 0,
)
# fmt: on
# Fonts that come with Windows, and what kind each is.
SWISS, ROMAN, MODERN = 0x22, 0x12, 0x31
LETTER_SIZE = 112, 44  # the height and width that it always gives a font, which don't matter
FONTS = {"arial": SWISS, "times new roman": ROMAN, "courier new": MODERN}


def width(text):
    """How long a line of text is in Arial, in heights."""
    found = 0
    for letter in unicodedata.normalize("NFD", text):
        if not unicodedata.combining(letter):
            found += LETTERS[ord(letter) - 32] if " " <= letter <= "~" else LETTERS[ord("0") - 32]
    return found / 1000 * FONT


def rgb(colour):
    """The red, green and blue of a colour as it's stored."""
    return colour & 255, colour >> 8 & 255, colour >> 16 & 255


def stored(rgb):
    return rgb[0] | rgb[1] << 8 | rgb[2] << 16
