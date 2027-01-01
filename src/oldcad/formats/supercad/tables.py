"""What isn't in SuperCAD's files: its sheets, colours, patterns and types of line. Most of them are the Atari's own."""

import functools

from oldcad.formats.gem import tables as gem
from oldcad.formats.gem.ink import INK, PAPER
from oldcad.formats.gem.tables import LINES
from oldcad.formats.supercad.document import A3, A4, A4_SIDEWAYS
from oldcad.model.shapes import Fill

UNIT = 25.4 / 320  # millimetres
DOT = 4  # units in a dot of the screen, in the normal view
# How wide and high the part of each sheet is that can be drawn on, in units.
SHEETS = {A3: ("DIN A3", (3616, 5120)), A4_SIDEWAYS: ("DIN A4", (3616, 2560)), A4: ("DIN A4", (2560, 3624))}
PATTERNS = 36
EMPTY, SOLID = 0, 8  # patterns


def _dots(mask):
    return tuple(round(length / gem.PIXEL) for length in gem.dashes(mask))


DASHES = {number: _dots(mask) for number, mask in LINES.items()}


def dots_of(number):
    """The rows of dots of a pattern, or None for one that's all white or all black."""
    if number in (EMPTY, SOLID):
        return None
    return gem.DOTS[(gem.PATTERN, number) if number <= 24 else (gem.HATCH, number - 24)]


@functools.lru_cache
def fill(number, back=True):
    """What a pattern looks like, on white or with nothing behind it."""
    if number == EMPTY:
        return Fill(PAPER)
    if number == SOLID:
        return Fill(INK)
    dots = dots_of(number)
    cover = sum(row.bit_count() for row in dots) / (8 * len(dots))
    return Fill(INK, cover=cover, back=PAPER if back else None, dots=dots)
