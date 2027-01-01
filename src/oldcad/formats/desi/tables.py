"""What the numbers in DESI-III's files stand for. Lengths are in millimetres on the paper."""

import re

from oldcad.model.shapes import Colour

PAPER = (0, 0, 0)
# The width of a line is also its colour, from 1.
WIDTHS = 0.18, 0.25, 0.35, 0.5, 0.7, 1, 1.4, 2, 2.5, 3
COLOURS = (
    (174, 109, 0),
    (255, 0, 0),
    (255, 190, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 255, 203),
    (0, 203, 255),
    (255, 97, 255),
    (255, 130, 130),
    (255, 255, 255),
)
PALETTE = (PAPER, *COLOURS)
PENS = {number: Colour(number, rgb) for number, rgb in enumerate(COLOURS, 1)}

DOT = 0.1
# The dashes of each line pattern, from 1. Those from 7 are the ten that a drawing has itself.
DASHES = (), (DOT, 1), (3, 1), (7, 1), (7, 1, DOT, 1), (7, 1, DOT, 1, DOT, 1)
SPECIAL = len(DASHES) + 1

SIZES = 1.8, 2.5, 3.5, 5, 7, 10, 14, 20, 25, 30  # of texts, from 1
OLD_GAP = 1  # beside some texts in old files
SIZE = re.compile(r":(\d+)\\")  # in front of a text that has another one
UNDERLINE = "_"  # anywhere in a text

# Which lines of every few are there in each mode of hatching. The odd modes are crossed.
RUNS = ((0,), 1), ((1, 2), 3), ((1, 2), 4)
SHEETS = {"A4": (297, 210), "A3": (420, 297), "A2": (594, 420), "A1": (841, 594), "A0": (1189, 841)}


def pen(number):
    """The colour of a width, which is the last if there's no such width."""
    return PENS.get(number, PENS[len(PENS)])


def width(number):
    return WIDTHS[min(max(number, 1), len(WIDTHS)) - 1]


def size(number):
    return SIZES[min(max(number, 1), len(SIZES)) - 1]


def sheet_name(wide, high):
    for name, size in SHEETS.items():
        if sorted(size) == [round(length) for length in sorted((wide, high))]:
            return name
    return ""
