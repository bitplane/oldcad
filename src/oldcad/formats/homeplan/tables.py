"""What's the same in every Home Plan Pro drawing, and isn't in the file: its colours, patterns and sizes."""

import math

from oldcad.model.shapes import Colour, Fill
from oldcad.shared import ruling

BLACK, WHITE, PANE = (0, 0, 0), (255, 255, 255), (0, 255, 255)
_FIRST = "000000 800000 008000 808000 000080 800080 008080 808080"


def _colours(text):
    return tuple(tuple(bytes.fromhex(colour)) for colour in text.split())


# Colours that are numbers in a list, which has other ones in it for a line than for a fill.
LINES = _colours(f"{_FIRST} C0C0C0 FF0000 00FF00 FFFF00 0000FF FF00FF 00FFFF FFFFFF")
FILLS = _colours(f"{_FIRST} FF0000 00FF00 FFFF00 0000FF 00FFFF FFFFFF 000000 000000")
PLAIN = FILLS[:13]  # the ones that a hatched area can have

# The dashes and gaps of each line style, in dots of the screen. Only a thin line has them.
DASHES = (), (18, 6), (3, 3), (9, 6, 3, 6), (9, 3, 3, 3, 3, 3)

DOT = 25.4 / 72  # millimetres on paper that a dot of the screen is taken to be
SCREEN = 928, 616  # dots, of the part of the window that shows the drawing
USUAL_ZOOM, MOST_ZOOM = 32, 64  # steps to a dot

CAPITAL = 0.716  # how high one is, in sizes of the font
LETTER = 0.556  # how wide a figure is
ABOVE = 0.905  # from the top of a text to the line that its letters stand on
SLANT = 0.2126  # radians, of an italic letter
USUAL_FONT, USUAL_SIZE = "Arial", 8

# The numbers of the fills.
SOLID, EMPTY, FIRST_PLAIN, FIRST_HATCH, FIRST_DOTS = 0, 1, 2, 15, 93
BRICKS, BLOCKS, SIDING, TILES, SHINGLES, FRAMING = range(13, 19)  # with sizes of their own
LEVEL, RISING, UPRIGHT, FALLING = (number * math.pi / 4 for number in range(4))
HATCHES = (FALLING,), (RISING,), (LEVEL, UPRIGHT), (FALLING, RISING), (LEVEL,), (UPRIGHT,)
APART = 8  # dots from one line of a hatch to the next, across or down
# The small patterns, as eight rows of dots.
_ROWS = """
0000ff0000ff0000 1008100804824120 0810081020418204 9090909090909090 0f00f0000f00f000 0000010000001000
0081810000000000 0081810000181800 00000000000c1830 80ff808080808080 c2ff81c2a49898a4 66c3c3667e18187e
80ff809e92929e80 81ffff81bda5a5bd 8888f88888888f88 90f0f09090909f90 ff20ff2020ff0404 ff080808ff808080
90f091919f909090 9494949494949494 ff00ff0000ff0000 1408808080804122 100f102040804020 4281010204081824
0000205088502606 000000003c24243c c8c0000508112214 c8c4804528112214 4a81007e00412234 4218184200818100
00f7f7f7007f7f7f 0000fcfcccccfcfc fe00fefececefefe fe00020202020202 7f7f007f7f7f7f7f fe00fefec2c2c2c2
383800003f3f3f38 f8f8030300e0e0f8 24243c00003c2424
"""
DOTS = tuple(bytes.fromhex(rows) for rows in _ROWS.split())


def hatch(row, colour):
    """Lines in one of six ways, which what's behind shows through."""
    apart = [APART * DOT * (1 if angle in (LEVEL, UPRIGHT) else math.sqrt(0.5)) for angle in HATCHES[row]]
    return Fill(colour, rules=ruling.ruled(zip(HATCHES[row], apart, strict=True)))


def dotted(number, colour, back):
    dots = DOTS[number]
    return Fill(colour, cover=sum(row.bit_count() for row in dots) / 64, back=back, dots=dots)


def fill(number, colour, line):
    """The fill with a number, given its own colour and the colour of the line round it."""
    if number == SOLID:
        return Fill(colour)
    if FIRST_PLAIN <= number < FIRST_HATCH:
        return Fill(Colour(rgb=PLAIN[number - FIRST_PLAIN]))
    if FIRST_HATCH <= number < FIRST_DOTS:
        row, place = divmod(number - FIRST_HATCH, len(PLAIN))
        return hatch(row, Colour(rgb=PLAIN[place]))
    if FIRST_DOTS <= number < FIRST_DOTS + len(DOTS):
        return dotted(number - FIRST_DOTS, line, colour)
    return Fill(Colour(rgb=WHITE))


def zoom_for(width, height):
    """How many steps there are to a dot when the program opens a drawing. It's the closest zoom that everything fits in.

    The sizes are from the start of the program's rulers, as it doesn't move the drawing there until later.
    """
    zoom = 1
    while zoom < MOST_ZOOM and (width > zoom * SCREEN[0] or height > zoom * SCREEN[1]):
        zoom *= 2
    return zoom
