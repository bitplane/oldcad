"""How Master CAD shows things. It was only ever run with a black and white screen."""

from oldcad.formats.mastercad import document as raw
from oldcad.model.shapes import Colour, Fill

INK, PAPER = (0, 0, 0), (255, 255, 255)
BLACK, WHITE = Colour(rgb=INK), Colour(rgb=PAPER)

# The dots on a face in its 3-D part, where a 1 is black. They're from pictures of the screen.
_LIGHT = 0, 68, 0, 17, 0, 68, 0, 17
DOTS = {
    raw.NO_SHADE: _LIGHT,
    raw.MASTER_SHADE: _LIGHT,
    -2: _LIGHT,
    -3: (0, 85, 0, 85, 0, 85, 0, 85),
    -4: (136, 85, 34, 85, 136, 85, 34, 85),
    -5: (170, 85, 170, 85, 170, 85, 170, 85),
    -6: (170, 221, 170, 119, 170, 221, 170, 119),
    -7: (170, 255, 170, 255, 170, 255, 170, 255),
}


def _fill(dots):
    return Fill(BLACK, cover=sum(row.bit_count() for row in dots) / 64, back=WHITE, dots=dots)


FILLS = {shade: _fill(dots) for shade, dots in DOTS.items()} | {raw.WHITE: Fill(WHITE), raw.BLACK: Fill(BLACK)}
