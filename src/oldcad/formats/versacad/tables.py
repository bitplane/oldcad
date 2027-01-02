"""What the numbers in the files of VersaCAD for DOS stand for, where they aren't the same as on a Macintosh."""

import base64
import math
import zlib
from dataclasses import dataclass

from oldcad.formats.versacad.swap import swapped
from oldcad.formats.versacadmac import tables as mac
from oldcad.formats.versacadmac.tables import Sizes

CODEC = "cp437"
LETTER_GAP, STYLES, UNITS = mac.LETTER_GAP, mac.STYLES, mac.UNITS
upside_down, width = mac.upside_down, mac.width
# The colours that it comes with. After the last, they start again from the second.
COLOURS = (
    (0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 0, 255), (255, 255, 0),
    (85, 85, 0), (170, 85, 0), (0, 170, 85), (85, 0, 255), (170, 170, 170), (85, 0, 85), (170, 0, 0), (85, 0, 0),
)  # fmt: skip
INK = 1  # the number of white
PAPER = 0, 0, 0
DOTS = 16  # how long a pattern of dashes is on the screen, however big the drawing is there
CODES = {unit: code for unit, code in mac.CODES.items() if unit != "cm"}
FONTS = "Stick", "Block", "Slant"
ROOM = 4000, 100, 1495  # the most objects, symbols and objects in those that it opens, as it comes
ARROW, MARKS = 0x1B0, 0x1D8  # where the sizes of the marks are
_HEADER = """
c-muNWH4bENWcVRIM|^|IGCwFSoJ(_H?i_$0%l?q*<XOtKNWw6xadmQe}M8oASq&GU_{{qL1_v>qge{m{}TXkQyCe4*dKw~eDJ>8qKsP;;Vzi~rJq3Q1
5kPc8V&Oa)Eov@kh@VJx}Rb64OBWWwVc5yzJk*DXM>p!xA!F^jDapmVPU|KMdv>_7-XSaoQf`v545B(^fT~4IqcwYMUQW^cythf(!5;_kMG<0Q!n`g0R
BN+c>
"""


@dataclass
class DosFile:
    """A file, with its records as they are on a Macintosh."""

    data: bytes

    def to_bytes(self):
        return swapped(self.data, False)


def sizes(head, real):
    """The sizes of the marks, which are in the settings. They're in the unit of the drawing, whatever that is."""
    arrow, lean = head.reals(ARROW, 2) if head else (0.15625, math.radians(8))
    cross, slash, off, outside = head.reals(MARKS, 4) if head else (0.125, 0.0625, 0.0625, 0.25)
    return Sizes(arrow, lean, cross, slash / math.sqrt(2), off, outside, off)


def width_unit(real):
    """The steps of width are in the unit of the drawing too."""
    return 1


def colour(number):
    return COLOURS[(number - 1) % (len(COLOURS) - 1) + 1 if number else 0]


def style(number):
    return STYLES[(number - 1) % len(STYLES)]


def font(number):
    return f"VersaCAD {FONTS[number - 1]}" if 0 < number <= len(FONTS) else f"VersaCAD {number}"


def header():
    """The settings of an empty drawing, from the program."""
    return zlib.decompress(base64.b85decode("".join(_HEADER.split())))


def new_file():
    return DosFile(b"")
