"""What's the same in every JustCad drawing, and isn't in the file: its colours, line styles and the size of letters."""

import unicodedata

from oldcad.formats.svg import WIDTHS

BLACK = (0, 0, 0)
# The program's pens, from 1. The first here is the background, so that the numbers are the same.
PENS = (
    BLACK,
    (0, 0, 255),
    (0, 255, 0),
    (0, 255, 255),
    (255, 0, 0),
    (255, 0, 255),
    (255, 128, 0),
    (255, 255, 0),
    (255, 255, 255),
)
AQUA = 3  # is what it starts with
# The dashes and gaps of each line style, in dots of the screen.
DASHES = (), (18, 6), (3, 3), (9, 6, 3, 6), (9, 3, 3, 3, 3, 3)

# The height that's in the file is a bit less than the size of the font, and all of it goes under the point.
FONT = 1 / 0.9  # the size of the font, in heights. It's also how far down the bottom of a capital is
CAPITAL = 0.72 * FONT  # how high one is
LETTER = 0.556 * FONT  # how wide a figure is


def width(text):
    """How long a line of text is, in heights, in a font like the program's usual one."""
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
