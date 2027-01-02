"""What isn't in the file: colours, line types and units."""

import math
import struct

from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Colour, Pen

# The 16 colours of an EGA card, as that and a VGA show them.
COLOURS = (
    (0, 0, 0), (0, 0, 170), (0, 170, 0), (0, 170, 170), (170, 0, 0), (170, 0, 170), (170, 85, 0), (170, 170, 170),
    (85, 85, 85), (85, 85, 255), (85, 255, 85), (85, 255, 255), (255, 85, 85), (255, 85, 255), (255, 255, 85),
    (255, 255, 255),
)  # fmt: skip
PAPER, WHITE = 0, 15
# The dashes and gaps of each line type, as parts of the whole pattern. A dash without a length is a dot.
PATTERNS = {
    1: (0.855, 0.145),
    2: (0.651, 0.349),
    3: (0.502, 0.498),
    4: (0.353, 0.647),
    5: (0.604, 0.198, 0, 0.198),
    6: (0.604, 0.145, 0.106, 0.145),
    7: (0.604, 0.131, 0, 0.134, 0, 0.131),
    8: (0.604, 0.077, 0.084, 0.074, 0.084, 0.077),
    9: (0, 0.1),
}
ON_SCREEN = 36.5  # dots that the pattern of types 1 to 9 is long, however big the drawing is
SIZES = 10  # the other types are a pattern, and this many times how long it is
LONGEST = 25
WIDTHS = 32  # where those start again from 0

INCH, FEET, MILLIMETRES, CENTIMETRES, METRES, BOTH = range(1, 7)
# What each unit is called here, how many of it there are in an inch, and its sign.
NAMES = {INCH: "in", FEET: "ft", MILLIMETRES: "mm", CENTIMETRES: "cm", METRES: "m", BOTH: "in"}
SIGNS = {INCH: '"', FEET: "'", MILLIMETRES: "mm", CENTIMETRES: "cm", METRES: "m", BOTH: '"'}


def per_inch(unit):
    return UNITS["in"] / UNITS[NAMES[unit]]


def dashes(style, line_scale):
    """The dashes of a line type, in dots and in the file's own unit. Only one of them has any."""
    times, pattern = divmod(style, SIZES)
    found = PATTERNS.get(pattern, ())
    if not times:
        return tuple(round(part * ON_SCREEN, 1) for part in found), ()
    return (), tuple(part * times * line_scale for part in found)


def pen(colour, style, width, line_scale):
    """How a line looks, with its dashes in the file's own unit."""
    dots, real = dashes(style, line_scale)
    return Pen(max(1, width % WIDTHS), dots, dashes=real, colour=Colour(colour % len(COLOURS)))


HEADER = 1258  # bytes
SETTINGS = 0x61  # where the settings start
# The settings that a new drawing starts with: the sizes of texts, arrows and grids, and what's switched on.
SIZES_AT = {
    1: (0xB2, 0xB6, 0xBE, 0xC2, 0xCA, 0xDA, 0xDE, 0xFC, 0x138, 0x140, 0x14A, 0x16D, 0x176, 0x17E, 0x1E2, 0x1E6),
    0.5: (0xEA, 0xEE, 0xF4, 0x172, 0x182, 0x186, 0x19A),
    0.25: (0x11A, 0x196, 0x226),
    0.2: (0x1B8, 0x20C),
    math.pi / 6: (0x17A, 0x192),
    1.5: (0x210,),
    50: (0x21E,),
    36: (0x122,),  # the sheet of paper
    24: (0x126,),
}
SWITCHES_AT = {
    1: (
        0x62, 0x6D, 0x6E, 0x6F, 0x77, 0xAA, 0xAE, 0xAF, 0x152, 0x156, 0x171, 0x1A6, 0x1A7, 0x1A8, 0x1A9, 0x1AA, 0x1AB,
        0x1AC, 0x1C4, 0x1DC, 0x1DE, 0x201, 0x204, 0x208, 0x20A, 0x215, 0x2EE,
    ),
    2: (0x1AD,),
    3: (0xA8, 0x1B1, 0x1B2, 0x206),
    5: (0x22E,),
    10: (0x76,),
    11: (0xD2, 0x115, 0x116, 0x134, 0x136, 0x1B3, 0x1E1),  # the colour of new things
    14: (0x137,),
    15: (0x135,),
    16: (0xA6, 0x3A8),
    32: (0x74,),
    ord("P"): (0x6A, 0x1B7),  # the letters are as wide as they need to be
}  # fmt: skip
# The fonts that it loads by itself, and the version.
WORDS_AT = {0x05: b"GENERIC CADD Ver 6.0.1", 0x5D: b"DWG", 0x158: b"ENGINEER", 0x1C6: b"ENGINEER", 0x1EC: b"MAIN"}
WIDTHS_AT = 0x3DD  # where it has how wide the pens are


def header():
    """The header of a new drawing in inches, without how big it is."""
    head = bytearray(HEADER)
    head[0] = 3
    struct.pack_into("<I", head, 1, HEADER)
    struct.pack_into("<2H", head, 0x57, HEADER - SETTINGS, SETTINGS)  # it doesn't look at them without these
    for value, where in SIZES_AT.items():
        for place in where:
            struct.pack_into("<f", head, place, value)
    for value, where in SWITCHES_AT.items():
        for place in where:
            head[place] = value
    for place, word in WORDS_AT.items():
        head[place : place + 1 + len(word)] = bytes([len(word)]) + word
    for number in range(16):
        head[WIDTHS_AT + number] = number + 1
        struct.pack_into("<f", head, WIDTHS_AT + 16 + 4 * number, number + 1)
    return bytes(head)
