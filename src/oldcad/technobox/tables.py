"""What's the same in every Technobox CAD4 drawing, and isn't in the file: the size of its letters and arrows."""

import unicodedata

from oldcad.svg import WIDTHS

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
CURVE = b"Curve"  # the name of a group that's the lines of a curve


def width(text):
    """How long a line of text is in Arial, in heights."""
    found = 0
    for letter in unicodedata.normalize("NFD", text):
        if not unicodedata.combining(letter):
            found += WIDTHS[ord(letter) - 32] if " " <= letter <= "~" else WIDTHS[ord("0") - 32]
    return found / 1000 * FONT


def rgb(colour):
    """The red, green and blue of a colour as it's stored."""
    return colour & 255, colour >> 8 & 255, colour >> 16 & 255


def stored(rgb):
    return rgb[0] | rgb[1] << 8 | rgb[2] << 16
