"""What's the same in every FloorPlan Plus drawing, and isn't in the file: its colours, line styles, fills and letters."""

import math

from oldcad.model.shapes import Colour, Fill
from oldcad.shared import ruling

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
# In the order of the program's list. They're what Windows calls them, though a screen with 256 colours is a little off.
_COLOURS = bytes.fromhex(
    "000000 000080 008000 008080 800000 800080 808000 808080 C0C0C0 0000FF 00FF00 00FFFF FF0000 FF00FF FFFF00 FFFFFF"
)
PALETTE = tuple(tuple(_COLOURS[place : place + 3]) for place in range(0, len(_COLOURS), 3))
OWN = 255  # a colour, style or fill that's the one of each part

# The dashes and gaps of each line style, in dots of the screen. The last is a solid line, but nothing round an area.
STYLES = (), (24, 8), (4, 4), (12, 8, 4, 8), (12, 4, 4, 4, 4, 4), ()
NO_OUTLINE = 5

DOT = 25.4 / 72  # millimetres on paper that a dot of the screen is taken to be
APART = 8 * DOT  # from one line of a hatch to the next, across or down
LEVEL, RISING, UPRIGHT, FALLING = (number * math.pi / 4 for number in range(4))
HATCHES = (LEVEL,), (UPRIGHT,), (FALLING,), (RISING,), (LEVEL, UPRIGHT), (FALLING, RISING)
HOLLOW, FIRST_DOTS, SOLID = 6, 7, 11
DOTS = tuple(map(bytes.fromhex, ("0800800008008000", "8822882288228822", "AA55AA55AA55AA55", "EEBBEEBBEEBBEEBB")))

EM = 1 / 1.149  # the size of the font, in heights of a line, which is what the program calls the height of a text
CAPITAL = 0.716 * EM
LETTER = 0.556 * EM
UNDER = 0.212 * EM  # from the bottom of a text to the line that its letters stand on
SLANT = 0.2126  # radians, of an italic letter
USUAL_FONT = "Arial"


def colour(number):
    return Colour(number & 15, PALETTE[number & 15])


def fill(number, ink):
    """One of the program's fills, all of which hide what's behind them, or None for a hollow shape."""
    white = Colour(PALETTE.index(WHITE), WHITE)
    if number < len(HATCHES):
        apart = [APART * (1 if angle in (LEVEL, UPRIGHT) else math.sqrt(0.5)) for angle in HATCHES[number]]
        return Fill(ink, back=white, rules=ruling.ruled(zip(HATCHES[number], apart, strict=True)))
    if FIRST_DOTS <= number < SOLID:
        dots = DOTS[number - FIRST_DOTS]
        return Fill(ink, cover=sum(row.bit_count() for row in dots) / 64, back=white, dots=dots)
    return Fill(ink) if number == SOLID else None


SPACE = 0.8  # heights, for the two spaces that the program puts on each side of a length
# How much room the program gives each letter of a length, and what it adds for each of slanted ones, in heights.
ROOM = {"1": 0.3, "7": 0.4, "'": 0.2, '"': 0.4, " ": 0.2, "/": 0.2}
DIGIT, SLANTED = 0.5, 0.4 / 3
NARROWER = {"Times New Roman": 0.95}  # than Arial, of the fonts that were measured
