"""What isn't in a MegaCAD file: its colours, its styles of line and its patterns."""

import math

from oldcad.model.shapes import Colour

BLACK = (0, 0, 0)
COLOURS = (
    BLACK, (0, 0, 128), (0, 128, 0), (0, 128, 128), (128, 0, 0), (128, 0, 128), (128, 128, 0), (192, 192, 192),
    (128, 128, 128), (0, 0, 255), (0, 255, 0), (0, 255, 255), (255, 0, 0), (255, 0, 255), (255, 255, 0),
    (255, 255, 255),
)  # fmt: skip
WHITE = 15
INKS = [Colour(number, rgb) for number, rgb in enumerate(COLOURS)]
# The dashes and gaps of the styles from 1 to 14, in dots on the screen. A plot has a quarter of a millimetre for each.
STYLES = (
    (),
    (4, 4),
    (8, 8),
    (9, 3, 1, 3),
    (1, 7),
    (8, 2, 1, 2, 1, 2),
    (7, 3, 3, 3),
    (1, 1),
    (3, 1, 2, 1, 4, 1, 2, 2),
    (3, 1),
    (1, 3),
    (2, 6),
    (3, 5),
    (6, 2),
)
DOT = 0.25  # millimetres on paper
WIDEST = 8  # of the widths
PENS = 16


def weight(width):
    """How many dots on the screen a line of a width has."""
    return 2 * width - 1


def dots(style):
    return STYLES[style - 1] if 0 < style <= len(STYLES) else ()


# The patterns of hatching that are only lines: their angles, and how far apart they are in millimetres.
RULED = {
    "TYP1": ((45,), 3),
    "TYP12": ((45, 135), 3),
    "linie": ((0,), 1.25),
    "ansi31": ((45,), 1.25),
    "ansi37": ((45, 135), 1.25),
}
ONE, CROSSED = "TYP1", "TYP12"


def rules(pattern, scale, angle):
    """The angles of the lines in a pattern and how far apart they are, or None if there's more to it."""
    if pattern not in RULED or not scale > 0:
        return None
    angles, apart = RULED[pattern]
    return [(math.radians(turn + angle) % math.pi, apart * scale) for turn in angles]


# What the units of a drawing are called. The last is the user's own, and the file only says how big that is.
UNITS = ("in", "mm", "ft", "cm", "yd", "m", "")
OWN = 6
