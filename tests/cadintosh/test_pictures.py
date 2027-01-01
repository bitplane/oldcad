"""Our pictures against CADintosh's window with the same drawings, a dot for a dot."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import oldcad
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "cadintosh-classic" / "fine"
ORIGIN = 391.5, 283.5  # where 0,0 is in all of the pictures
DOTS = 72 / 25.4  # for a millimetre
WINDOW = 8, 42, 705, 520
CURSORS = (376, 268, 407, 299), (570, 313, 586, 330)  # a cross that's on the origin, and the mouse
NEAR = 5  # pixels across that a line can be off in, as each has its own way to round

# How many pixels can have nothing like them near by: ours first and then the program's.
# The letters are in another font, and dashes and
# patterns start a dot or two from where the program has them.
SHOWN = {
    "arc-20-130": (0, 0),
    "arc-300-60": (0, 0),
    "arc-60-300": (0, 0),
    "bezier": (0, 0),
    "circle": (0, 0),
    "circle-offset": (0, 0),
    "dim-angle": (15, 15),
    "dim-chain": (15, 15),
    "dim-diameter": (15, 15),
    "dim-horizontal": (15, 15),
    "dim-multiple-parallel": (15, 15),
    "dim-parallel": (15, 15),
    "dim-radius": (15, 15),
    "dim-reference": (15, 15),
    "dim-vertical": (15, 15),
    "ellipse": (0, 0),
    "ellipse-arc": (0, 0),
    "everything": (30, 15),
    "hatch-30-d2": (0, 0),
    "hatch-45": (0, 0),
    "hatch-gray20": (0, 0),
    "hatch-gray50": (0, 0),
    "hatch-hole": (0, 0),
    "hatch-material": (10, 10),
    "hatch-pattern": (10, 10),
    "hexagon": (0, 0),
    "item-number": (15, 15),
    "line-copied": (0, 0),
    "line-dashed": (10, 10),
    "line-end-arrow": (0, 0),
    "line-end-circle": (0, 0),
    "line-pen2": (0, 0),
    "line-red": (0, 0),
    "line-width-1": (0, 0),
    "lines-201": (0, 0),
    "note": (15, 15),
    "polyline-closed": (0, 0),
    "roundrect": (0, 0),
    "scale-1-10": (0, 0),
    "slice-line": (15, 15),
    "spline": (5, 0),
    "sym-mirrored": (0, 0),
    "sym-rot90": (0, 0),
    "sym-scaled": (0, 0),
    "text": (15, 15),
    "text-45": (15, 15),
    "text-frame": (15, 15),
    "text-h10": (60, 60),
}


def ink(picture):
    """What's drawn, without the cursor or the purple dots that the program puts on corners."""
    _, green, blue = picture.convert("RGB").split()
    purple = ImageChops.multiply(blue.point(lambda level: 255 * (level > 150)), green.point(lambda v: 255 * (v < 128)))
    found = ImageChops.subtract(picture.convert("L").point(lambda level: 255 * (level < 150)), purple)
    for box in CURSORS:
        ImageDraw.Draw(found).rectangle(box, 0)
    return found.crop(WINDOW)


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_program(name):
    with Image.open(FINE / "pictures" / f"{name}.png") as picture:
        theirs, (width, height) = ink(picture), picture.size
    x, y = ORIGIN
    view = raster.Frame((-x / DOTS, (y - height) / DOTS, (width - x) / DOTS, y / DOTS))
    ours = ink(raster.render(oldcad.read(FINE / f"{name}.cad"), (width, height), (DOTS, DOTS), 1 / DOTS, view))
    assert ours.getbbox()
    lost = missing(ours, theirs), missing(theirs, ours)
    assert all(count <= most for count, most in zip(lost, SHOWN[name], strict=True)), lost
