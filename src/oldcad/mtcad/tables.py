"""What MTcad's numbers stand for: its colours, line types, sheets and fonts."""

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
CYAN = 0, 255, 255
OWN = 8  # the first of the colours that are set in the program, and aren't in the file. They start as cyan
COLOURS = 16
# The first isn't a colour that a line can have, but the paper's.
PENS = (BLACK, (0, 0, 255), (0, 255, 0), CYAN, (255, 0, 0), (255, 0, 255), (255, 255, 0), WHITE)
PALETTE = PENS + (CYAN,) * (COLOURS - OWN)

# Lengths of dashes and gaps, in dots of the screen: solid, dotted, dashed, chain, and chain with two dots.
STYLES = ((), (3, 3), (18, 6), (9, 6, 3, 6), (9, 3, 3, 3, 3, 3))

UNITS = {0: ("mm", 1), 1: ("cm", 1), 3: ("m", 1)}  # by powers of ten of a millimetre
DECIMETRE = "mm", 100  # which would be number 2, but the program doesn't have it
FINEST = 4  # the most decimals that a number can have

# The name and the size in millimetres, lying down.
SHEETS = (
    ("A0", (1189, 841)),
    ("A1", (841, 594)),
    ("A2", (594, 420)),
    ("A3", (420, 297)),
    ("A4", (297, 210)),
    ("B4", (364, 257)),
    ("B5", (257, 182)),
)
UPRIGHT = 0x80

# A letter has a place as wide as the text says. Japanese ones fill it, and Latin ones are half as wide.
FONTS = ("Mincho", "Gothic")  # the usual ones, though the program can be told to use others
CAPITAL = 0.7  # how much of a letter's height a capital fills
UNDER = 0.14  # how far above the bottom of a letter's place it stands
DOT = 0.4  # the radius of a printed point, in millimetres


def unit_of(number):
    """The unit that a number stands for, and how many of it there are."""
    return UNITS.get(number, DECIMETRE)
