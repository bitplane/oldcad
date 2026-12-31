"""What's the same in every DeltaCad drawing, and isn't in the file: its colours, line styles and the widths of letters."""

import math
import unicodedata

WHITE = (255, 255, 255)
COLOURS = (
    (0, 0, 0),
    (255, 0, 0),
    (0, 255, 0),
    (255, 255, 0),
    (0, 0, 255),
    (255, 0, 255),
    (128, 0, 0),
    (128, 128, 128),
    (192, 192, 192),
    (0, 255, 255),
    (0, 128, 0),
    (128, 128, 0),
    (0, 0, 128),
    (128, 0, 128),
    (0, 128, 128),
    WHITE,
)
# The numbers of its line patterns. Filled is one of them.
SOLID, HIDDEN, CENTRE, PHANTOM, CUTTING, BREAK, STITCH, ARROW, TWO_ARROWS, FILLED = range(10)
STYLES = PHANTOM, CENTRE, HIDDEN, CUTTING, STITCH  # as they are in the settings
BROKEN = "break"  # the name of the one that isn't dashes
THIN, NORMAL, THICK = range(3)
DOT = 0.01  # inches, which is how wide a normal line is unless the drawing says something else

POINT = 72  # to an inch
CAPITAL = 0.716  # how high one is, in sizes of the font
FACE = 19 / 16  # of the size, which is what the numbers of a font are taken from
LETTER = 0.556  # how wide a figure is
SLANT = 0.2126  # radians, of an italic letter
PLAIN, BOLD = 400, 700
# What the program writes for Arial, which it has when it starts.
ARIAL = 2048, 1334, -386, 275
# How wide each letter of Arial is, from the space to the tilde, for a size of 2048.
_PLAIN = """
2392392d747347371d5561872aa2aa31d4ac2392aa2392394734734734734734734734734734732392394ac4ac4ac473
81f5565565c75c75564e36395c72394005564736aa5c76395566395c75564e35c755678d5565564e32392392393c1473
2aa4734734004734732394734731c71c74001c76aa4734734734732aa4002394734005c74004004002ac2142ac4ac
"""
_BOLD = """
2392aa3cb47347371d5c71e72aa2aa31d4ac2392aa2392394734734734734734734734734734732aa2aa4ac4ac4ac4e3
7cd5c75c75c75c75564e36395c72394735c74e36aa5c76395566395c75564e35c755678d5565564e32aa2392aa4ac473
2aa4734e34734e34732aa4e34e323923947323971d4e34e34e34e331d4732aa4e347363947347340031d23d31d4ac
"""


def _table(rows):
    text = "".join(rows.split())
    return [int(text[place : place + 3], 16) for place in range(0, len(text), 3)]


_WIDTHS = {False: _table(_PLAIN), True: _table(_BOLD)}


def width(text, bold=False):
    """How long a line of text is in Arial, in sizes of the font."""
    widths, found = _WIDTHS[bold], 0
    for letter in unicodedata.normalize("NFD", text):
        if not unicodedata.combining(letter):
            found += widths[ord(letter) - 32] if " " <= letter <= "~" else widths[ord("0") - 32]
    return found / 2048


def dashes(pattern, settings, length):
    """The dashes and gaps of a line pattern, all in inches, given the settings and how long the whole line is.

    A centre or phantom line is long dashes with one or two short ones between them. It starts and
    ends with a long one, so how long those are depends on the line.
    """
    if pattern not in STYLES:
        return ()
    dash, gap = style = settings.styles[STYLES.index(pattern)]
    if pattern not in (CENTRE, PHANTOM):
        return style if min(style) > 0 else ()
    short = style * (1 if pattern == CENTRE else 2)
    between = sum(short) + gap
    least, most = settings.long
    if min(dash, gap, least, most) <= 0 or not length < 1e6 * most or length < between + least:
        return ()
    count = max(2, math.ceil((length + between) / (most + between) - 1e-9))
    return ((length + between) / count - between, gap, *short)
