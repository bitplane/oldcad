"""What the numbers in VersaCAD's files stand for."""

import base64
import math
import zlib
from dataclasses import dataclass

from oldcad.formats.minicad.tables import COLOURS
from oldcad.formats.versacadmac import letters
from oldcad.shared.macfile import MacFile

CODEC = "mac_roman"
INK = len(COLOURS) - 1  # the number of black
PAPER = 255, 255, 255
DOTS = 0  # how long a pattern of dashes is on the screen, if it always has the same size there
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
ROOM = math.inf, math.inf, math.inf
MAC_DRAWING, MAC_CREATOR = b"2D  ", b"VCAD"

_HEADER = """
c-muNWH4i3XBarZ1Y<Z99YB$A$g~LSWS-4UtUQ^3*+B)uu>Yy}JH$m-f`Jt#0tc-
2AE0VpLe#+dACOdWFfgL<fuJ;np#3bB>Hi4;xT%Z`KkSb{Z9aJ4ZBfRpiEx)pfYMK(G&Hd6H=xlMp!5-#-+-
q62Vw+dKvM~$Z=lk7sioA2e>Rx;aC@O)40K5fCj*8oI{(4JAPe2%RCIBo0XwpvaRCPjC@rAEm!s{{M7`t>0O=}ObN
"""


@dataclass(frozen=True)
class Sizes:
    """How big the marks on the lines are, in the unit of the drawing."""

    arrow: float
    lean: float  # half the angle at the tip of that
    cross: float  # from the middle of a marker
    slash: float  # how far the ends of one are across and up from its middle
    past: float  # that a line goes past the last two kinds of slash
    outside: float  # how long a line from outside is
    off: float  # between what's measured and the lines from it, and how far those go past the other line


def sizes(head, real):
    """The sizes of the marks, which go with the window that a drawing started with. A library has none."""
    inch = real
    if head:
        left, right = head.reals(0xA2, 2)
        inch = (right - left) / SCREEN_INCH if right > left else real
    return Sizes(0.15625 * inch, math.radians(8), inch / 16, 0.14 * inch, 3 / 16 * inch, inch / 4, inch / 16)


def width_unit(real):
    """What the steps of width are measured in, where `real` is an inch in the unit of the drawing."""
    return real


def colour(number):
    return COLOURS[min(number, INK)]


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


def header():
    """The settings of an empty drawing in millimetres, from the program."""
    return zlib.decompress(base64.b85decode("".join(_HEADER.split())))


def new_file():
    return MacFile.new("Drawing", MAC_DRAWING, MAC_CREATOR, b"")
