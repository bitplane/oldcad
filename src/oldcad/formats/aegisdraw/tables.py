"""The colours and patterns of Aegis Draw, as they are on its screen."""

from oldcad.model.shapes import Colour

WHITE, GREY = (255, 255, 255), (68, 68, 68)
# The usual palette. The program keeps another one in a file of its own, if somebody made one.
PALETTE = (
    (0, 0, 0), WHITE, (0, 0, 85), (153, 153, 153), (51, 255, 17), (0, 0, 255), (34, 204, 221), (170, 0, 136),
    (170, 0, 255), (102, 51, 0), (255, 204, 170), (255, 238, 0), (255, 255, 255), (119, 136, 136), (0, 0, 0),
    (136, 136, 136),
)  # fmt: skip
PAPER = 1  # the number of the colour behind a drawing. It's the only other one that Draw 2000 has
PALETTE_2000 = PALETTE[:PAPER] + (GREY,) + PALETTE[PAPER + 1 :]

# The dashes and gaps of each kind of line, in dots.
LINES = (
    (),
    (14, 2),
    (6, 2),
    (4, 4),
    (10, 2, 2, 2),
    (4, 2, 2, 2, 4, 2),
    (1, 3),
    (6, 2, 2, 2, 2, 2),
    (7, 1, 3, 1, 3, 1),
)
# What each kind of fill has in its squares of 8 by 8 dots, in rows from the top. The first one is solid.
FILLS = (
    (),
    (0xFF, 0) * 4,
    (0x88,) * 8,
    (0xFF, 0x88) * 4,
    (0x80, 0x40, 0x20, 0x10, 0x08, 0x04, 0x02, 0x01),
    (0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80),
    (0x81, 0x42, 0x24, 0x18, 0x18, 0x24, 0x42, 0x81),
    (0xFF, 0x80, 0x80, 0x80) * 2,
)
WEIGHTS = 1, 2, 3, 4  # how many dots wide a line is


def palette(is_2000):
    return PALETTE_2000 if is_2000 else PALETTE


def colour(number, is_2000):
    """One of the 16 colours, going round again for a number that there shouldn't be."""
    return Colour(number, palette(is_2000)[number % 16])
