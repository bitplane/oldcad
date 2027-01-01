"""What's the same in every DeltaCad drawing, and isn't in the file: its colours, line styles and the widths of letters."""

import math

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
FACE = 19 / 16  # of the size, which is what the numbers of a font are taken from
PLAIN, BOLD = 400, 700
# What the program writes for Arial, which it has when it starts.
ARIAL = 2048, 1334, -386, 275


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


# How many inches of paper a window on a usual screen shows at the scale 1. The file only has where its middle is.
WINDOW = 10, 6.5
