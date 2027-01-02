"""Our pictures against the screens of DynaCADD on an Atari, which shows an A4 sheet with one dot for each line."""

from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

FINE = Path(__file__).parents[1] / "data" / "dynacadd-atari" / "fine"
DOTS = 1.567  # to a millimetre
LEFT, BOTTOM = -1, 329  # of the sheet
WRONG = 0.15  # pixels in a thousand
FULL = 0.45  # of a row or column with a dot, for the edge of the sheet or the cross at the mouse
# The others are of a part of the sheet, or have the axes of a model in them.
SHOWN = (
    "ARC0 ARC270 ARC90 ARRAY280 BEZIER BIG BOX BSPLINE CHAIN CIRCLE CIRCSCAL DECIMAL DIMALIGN DIMBASE DIMCHAIN DIMCIRC"
    " DIMCLINE DIMDIA DIMSLASH DIMV ELLARC ELLIPSE ELLROT EMPTY FIGONE FIGTWO FILLET GROUP2 HATCH1 HATCH2 LAYLOCK LAYNAME"
    " LAYOFF LINE LINECP LINEDEL LINEL5 LINEMIRR LINEMV LINEROT LINES2 LINEW3 NEG POINT POLY5 POLY6 SECTANG SECTBOX"
    " SECTHOLE SMALL SOLID3 SOLID4 TEXTBIG TRI UNITSIN UNITSMM"
)


def _full_lines(picture):
    wide, high = picture.size
    rows = [y for y in range(high) if picture.crop((0, y, wide, y + 1)).histogram()[0] > FULL * wide]
    return rows, [x for x in range(wide) if picture.crop((x, 0, x + 1, high)).histogram()[0] > FULL * high]


def _without(picture, lines):
    draw, (wide, high) = ImageDraw.Draw(picture), picture.size
    for y in lines[0]:
        draw.line([(0, y), (wide, y)], 255)
    for x in lines[1]:
        draw.line([(x, 0), (x, high)], 255)
    return picture


@pytest.mark.parametrize("name", SHOWN.split())
def test_a_picture_is_like_the_screen(name):
    with Image.open(FINE / "pictures" / f"{name}.png") as picture:
        theirs = picture.convert("L")
    lines = _full_lines(theirs)
    drawing = oldcad.read(FINE / name / "SHEET.DPT")
    found = []
    for x, y in ((0, 0), (0.5, 0), (0, 0.5), (0.5, 0.5)):
        low, west = (BOTTOM + y - theirs.height) / DOTS, -(LEFT + x) / DOTS
        frame = raster.frame(drawing)
        box = west, low, west + theirs.width / DOTS, low + theirs.height / DOTS
        frame = raster.Frame(box, frame.turn, frame.solid)
        ours = raster.render(drawing, theirs.size, (DOTS, DOTS), 1 / DOTS, frame).convert("L")
        found.append(wrong_pixels(_without(ours, lines), _without(theirs.copy(), lines)))
    assert min(found) <= WRONG
