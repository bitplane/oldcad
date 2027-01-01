"""What isn't in a MultiCAD file: colours, patterns, line styles and names. The patterns are the Atari's own, as in a metafile."""

import functools

from oldcad.formats.gem import tables as gem
from oldcad.formats.gem.tables import HOLLOW, LINES
from oldcad.model.shapes import Colour, Fill

PALETTE = WHITE, BLACK = (255, 255, 255), (0, 0, 0)
PAPER, INK = (Colour(number, rgb) for number, rgb in enumerate(PALETTE))
# The numbers of the units, as they are in the program's box from the left.
UNITS = {5: "mm", 6: "cm", 7: "m", 8: "km", 9: "in", 10: "ft", 11: "yd"}
# Of the layers, unless the other file has others.
NAMES = {number: f"Level {number}" for number in range(1, 17)} | {4: "Text", 16: "Guides"}


def _dots(mask):
    return tuple(round(length / gem.PIXEL) for length in gem.dashes(mask))


DASHES = {number: _dots(mask) for number, mask in LINES.items()}


def dashes(style, opposite=False):
    """The dots and gaps of a line style, or where it hasn't any if it's drawn the other way round. None is nothing at all."""
    mask = LINES.get(style, 0xFFFF)
    mask = ~mask & 0xFFFF if opposite else mask
    return _dots(mask) if mask else None


@functools.lru_cache
def fill(interior, style, colour=1, back=True, opposite=False):
    """What an area is filled with, or None if it's nothing. It has the paper's colour behind it, or nothing."""
    ink, paper = Colour(colour, PALETTE[min(colour, 1)]), PAPER if back else None
    # The one that's a program's own is never set, and the usual one there has diagonal lines.
    found = gem.fill(interior, style, ink, paper) if interior != HOLLOW else paper and Fill(paper)
    if not opposite:
        return found
    if interior == HOLLOW:
        return Fill(ink)
    dots = bytes(255 - row for row in found.dots) if found and found.dots else b""
    return Fill(ink, cover=1 - found.cover, dots=dots) if any(dots) else None
