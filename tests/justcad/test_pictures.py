"""Our pictures against JustCad's window with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "justcad" / "fine"
WINDOW = 12, 106, 618, 552  # is what's drawn on
NEAR = 7  # pixels across that a line can be off in, as each has its own way to round

# How many pixels can have nothing like them near by: ours first and then the program's. The letters of a dimension are
# in another font, and some of the program's pictures aren't here as its window cuts a bit off.
SHOWN = {
    "arc-3point.jcd": (0, 0),
    "arc90.jcd": (0, 0),
    "box.jcd": (0, 0),
    "circle-3point.jcd": (0, 0),
    "circles-320.jcd": (0, 0),
    "dim-angle-dms.jcd": (30, 20),
    "dim-angle.jcd": (30, 20),
    "dim-feet2.jcd": (30, 20),
    "dim-horizontal.jcd": (30, 20),
    "dim-open-arrow.jcd": (30, 20),
    "dim-radius.jcd": (0, 0),
    "dim-slash.jcd": (30, 20),
    "dim-vertical.jcd": (0, 0),
    "ell-fillet.jcd": (0, 0),
    "ell-mirrored.jcd": (0, 0),
    "ellipse.jcd": (0, 0),
    "hatched-arctile.jcd": (80, 0),
    "hatched-linetile.jcd": (0, 0),
    "hexagon.jcd": (0, 0),
    "layer-hidden.jcd": (0, 0),
    "mline-used.jcd": (0, 0),
    "pens8.jcd": (0, 0),
    "place-flag-0and30.jcd": (0, 0),
    "radial-copy.jcd": (0, 0),
    "styles5.jcd": (0, 0),
    "trim.jcd": (0, 0),
    "zigzag.jcd": (0, 0),
}


def ink(picture):
    """What isn't black in a picture, without the margins."""
    level = picture.convert("RGB").convert("HSV").getchannel("V").point(lambda level: 255 * (level > 100))
    return level.crop(level.getbbox())


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_program(name):
    with Image.open(FINE / "pictures" / f"{Path(name).stem}.png") as picture:
        theirs = ink(picture.crop(WINDOW))
    ours, *_ = raster.draw(oldcad.read(FINE / name), (600, 600))
    ours = ink(ours).resize(theirs.size).point(lambda level: 255 * (level > 100))
    lost = missing(ours, theirs), missing(theirs, ours)
    assert all(count <= most for count, most in zip(lost, SHOWN[name], strict=True)), lost
