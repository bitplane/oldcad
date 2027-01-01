"""What isn't in ARCADE's files: its sheets, patterns and types of line. The last two are the Atari's own."""

import functools

from oldcad.formats.gem import tables as gem
from oldcad.formats.gem.ink import INK, PAPER
from oldcad.formats.supercad.tables import DASHES, EMPTY, PATTERNS, SOLID, dots_of
from oldcad.model.shapes import Fill

UNIT = 1 / 50  # millimetres
DOT = 25  # units in a dot of the screen, in the normal view
INCH = 1270  # units
# The name and size of each, in units. The program calls them DIN, but they're whole inches.
SHEETS = {
    0: ("DIN A4", (8 * INCH, 11 * INCH)),
    1: ("DIN A4", (11 * INCH, 8 * INCH)),
    2: ("DIN A3", (11 * INCH, 16 * INCH)),
    3: ("DIN A3", (16 * INCH, 11 * INCH)),
    4: ("DIN A2", (16 * INCH, 22 * INCH)),
    5: ("DIN A2", (22 * INCH, 16 * INCH)),
}
OWN = 6, 7  # the user's own sheet, upright and sideways
USUAL = 3  # which a layer by itself is shown on
TURN = 40  # what a quarter turn adds to the number of a pattern
NORMAL, SEE_THROUGH, FLIPPED, REVERSED = range(1, 5)  # how something goes over what's behind it
STYLES = {style: dots for style, dots in DASHES.items() if style <= 6}
# What a type of line has where the usual ones have gaps, for when it's reversed.
GAPS = {style: tuple(round(n / gem.PIXEL) for n in gem.dashes(~mask & 0xFFFF)) for style, mask in gem.LINES.items()}


def turned(dots, quarters):
    """The rows of a pattern after some quarter turns, which go anticlockwise."""
    size = 8 if len(dots) == 8 else 16
    step = size // 8
    rows = [int.from_bytes(dots[place : place + step], "big") for place in range(0, len(dots), step)]
    for _ in range(quarters % 4):
        rows = [sum((rows[across] >> row & 1) << size - 1 - across for across in range(size)) for row in range(size)]
    return b"".join(row.to_bytes(step, "big") for row in rows)


@functools.lru_cache
def fill(number, mode=NORMAL):
    """What a pattern looks like, or None if it's nothing. One that's turned over what's behind it is only see-through."""
    number, quarters = number % TURN, number // TURN
    if mode == REVERSED and number in (EMPTY, SOLID):
        number = SOLID - number
    if number == SOLID:
        return Fill(INK)
    if number == EMPTY:
        return Fill(PAPER) if mode == NORMAL else None
    dots = turned(dots_of(number), quarters)
    if mode == REVERSED:
        dots = bytes(255 - row for row in dots)
    cover = sum(row.bit_count() for row in dots) / (8 * len(dots))
    return Fill(INK, cover=cover, back=PAPER if mode == NORMAL else None, dots=dots)


def is_pattern(number):
    return 0 <= number < 4 * TURN and number % TURN < PATTERNS
