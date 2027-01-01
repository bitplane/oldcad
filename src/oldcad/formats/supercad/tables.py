"""What isn't in SuperCAD's files: its sheets, colours, patterns and types of line. Most of them are the Atari's own."""

import functools

from oldcad.formats.supercad.document import A3, A4, A4_SIDEWAYS
from oldcad.model.shapes import Fill
from oldcad.shared import atari
from oldcad.shared.black_and_white import INK, PAPER

UNIT = 25.4 / 320  # millimetres
DOT = 4  # units in a dot of the screen, in the normal view
# How wide and high the part of each sheet is that can be drawn on, in units.
SHEETS = {A3: ("DIN A3", (3616, 5120)), A4_SIDEWAYS: ("DIN A4", (3616, 2560)), A4: ("DIN A4", (2560, 3624))}


@functools.lru_cache
def fill(number, back=True):
    """What a pattern looks like, on white or with nothing behind it."""
    if number == atari.NO_DOTS:
        return Fill(PAPER)
    if number == atari.ALL_DOTS:
        return Fill(INK)
    dots = atari.dots_of(number)
    cover = sum(row.bit_count() for row in dots) / (8 * len(dots))
    return Fill(INK, cover=cover, back=PAPER if back else None, dots=dots)
