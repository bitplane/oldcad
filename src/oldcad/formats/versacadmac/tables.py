"""What the numbers in VersaCAD's files stand for."""

import math

from oldcad.formats.minicad.tables import COLOURS
from oldcad.formats.versacadmac import letters

LAST_COLOUR = len(COLOURS) - 1
UNITS = {1: "in", 2: "in", 3: "in", 4: "ft", 5: "ft", 6: "ft", 7: "mi", 8: "mm", 9: "m", 10: "km", 11: "cm"}
CODES = {"in": 1, "ft": 6, "mi": 7, "mm": 8, "m": 9, "km": 10, "cm": 11}
# Parts of each pattern that are dashes and gaps, from the file that the program has them in.
STYLES = (
    (),
    (0.25, 0.25),
    (0.375, 0.125),
    (0.8125, 0.0625, 0.0625, 0.0625),
    (0.625, 0.125, 0.125, 0.125),
    (0.375, 0.125, 0.125, 0.125, 0.125, 0.125),
    (0.0625, 0.4375),
    (0.0625, 0.1875),
)
FONTS = (
    *("Stick", "Round", "Slant", "Block", "English", "Gothic", "SGreek", "DGreek"),
    *("Simplex", "Duplex", "Triplex", "IDuplex", "ITriplex", "Math", "Sign"),
)
LETTER_GAP = letters.STEP / letters.WIDTH - 1  # after each letter, in widths
ANGLE = 1e-9  # radians that can be left out
SCREEN_INCH = 17.7  # how many of its inches on paper are across the whole of the drawing on the screen


def style(number):
    """The lengths of the dashes and gaps, for a pattern that's 1 long."""
    return STYLES[number - 1] if 0 < number <= len(STYLES) else ()


def font(number):
    """The name of a font. The later ones belong to the printer, and the screen shows Stick for them."""
    name = FONTS[number - 1] if 0 < number <= len(FONTS) else "Stick" if number >= 100 else str(number)
    return f"VersaCAD {name}"


def upside_down(angle):
    """Whether the program turns a text with this angle to be read, if the drawing says to. It does for a quarter
    turn to the right, and not for one to the left."""
    return math.pi / 2 + ANGLE < angle % math.tau <= 3 * math.pi / 2 + ANGLE


def width(text):
    """How long a text is, in widths of a letter."""
    return max(0, len(text) * (1 + LETTER_GAP) - LETTER_GAP)
