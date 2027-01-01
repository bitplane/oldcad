"""What isn't in a MegaCAD file: its colours, its styles of line and its patterns."""

import math
import struct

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

# What a new file starts with. New objects get a colour for each kind of record, and then come a grid, a scale of 1 and
# the sizes of new texts and dimensions.
_COLOURS = bytes.fromhex("141314161212131313131313131616131717171717171717171717171717171717")
_LETTERS = struct.pack("<6f", math.pi / 2, 0, 2.45, 3.5, 0.7, 1.6)
HEAD = [(12 + 4 * kind, bytes((0, 0, 1, colour))) for kind, colour in enumerate(_COLOURS)] + [
    (210, struct.pack("<4d", 0, math.pi / 2, 20, 20)),
    (242, struct.pack("<4d", 0, math.pi / 2, 5, 5)),
    (275, bytes((4, 2))),
    (278, struct.pack("<d", 1)),
    (288, _LETTERS),
    (312, bytes((9, 17))),
    (316, struct.pack("<5d", 1, 0.4, 1.2, 0.6, 5)),
    (356, _LETTERS),
]
