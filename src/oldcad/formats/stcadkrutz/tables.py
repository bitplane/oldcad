"""What ST-CAD has that isn't in its files: its colours, lines and units, and how its texts are placed."""

import struct

from oldcad.model.shapes import Colour
from oldcad.shared import arial, typefaces
from oldcad.shared.atari import decode, encode

PALE = 153  # how much of the other colours there is in the paler ones
COLOURS = (
    (255, 255, 255), (0, 0, 0), (255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 255, 0), (255, 0, 255),
    (170, 170, 170), (102, 102, 102), (255, PALE, PALE), (PALE, 255, PALE), (PALE, PALE, 255), (PALE, 255, 255),
    (255, 255, PALE), (255, PALE, 255),
)  # fmt: skip
WHITE, BLACK = 0, 1
PENS = tuple(Colour(number, rgb) for number, rgb in enumerate(COLOURS))
# The lengths of the dashes and gaps of each type of line, in millimetres of the drawing, whatever its scale is.
STYLES = {1: (), 2: (10, 1.25, 1.25, 1.25), 3: (3, 4), 4: (5, 1.25), 5: (10, 1.25, 1.25, 1.25, 1.25, 1.25), 6: (1, 2)}
SOLID = 1
# Each unit by its number, what we call it, how many millimetres it has, and what a dimension calls it.
UNITS = {0: "mm", 1: "cm", 2: "cm", 3: "m", 4: "km", 5: "in"}  # we don't have one for a tenth of a metre
LONG = {0: 1, 1: 10, 2: 100, 3: 1000, 4: 1000000, 5: 25.4}
SIGNS = {0: " mm", 1: " cm", 2: " dm", 3: " m", 4: " km", 5: "in."}
NUMBERS = {"mm": 0, "cm": 1, "m": 3, "km": 4, "in": 5}
MILLIMETRES = {name: LONG[number] for name, number in NUMBERS.items()}
POINTS = 3.966  # for each millimetre that a capital is high
POINT = 25.4 / 72
LETTER = 0.8  # how wide a letter is for its height, in a drawing
SYSTEM, SWISS, SANS, SERIF = 1, 5003, 5693, 23645  # fonts by their numbers
FONTS = {SYSTEM: "Atari 8x16", SWISS: "Swiss 721", SANS: "Liberation Sans", SERIF: "Liberation Serif"}
# How far up a text the line is that it was put on, in heights of a capital.
UP = {0: 0, 1: 0.5, 2: 1, 3: -0.32, 4: -0.32, 5: 1.32}
UNDER = 3  # the one that dimensions have
CENTRE, RIGHT = 8, 16
# The sheets by their numbers, with the long side first.
SHEETS = {0: (1189, 841), 1: (841, 594), 2: (594, 420), 3: (420, 297), 4: (297, 210), 5: (210, 148)}
OWN_SHEET = 6
LEVEL, UPRIGHT, FREE = 1, 0, 2

__all__ = ["decode", "encode"]


def near(value, size=1):
    """A number from a file in another unit, with no more figures than it takes to get the same one back."""
    for figures in range(6, 10):
        found = float(f"{value / size:.{figures}g}")
        if single(found * size) == value:
            return found
    return value / size


def single(value):
    """The nearest number that a file can have."""
    try:
        return struct.unpack(">f", struct.pack(">f", value))[0]
    except OverflowError:
        return float("inf")


def length(text, high, wide, font):
    """How long a text is in millimetres on paper, from its height and width in points."""
    if font == SYSTEM:
        return len(text) * wide * POINT / 2
    if typefaces.is_serif(FONTS.get(font, "")) or font == SERIF:
        return typefaces.length_of(text, "Times New Roman") * wide * POINT
    return arial.width(text) * wide * POINT


def letters(text):
    """How long a text is in the usual font, in widths of a letter."""
    return arial.width(text) * POINTS * POINT / LETTER
