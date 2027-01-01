"""Our pictures against Home Plan Pro's window with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "home-plan-pro"
WINDOW = 90, 112, 1006, 690  # is what's drawn on
NEAR = 7  # pixels across that a line can be off in, as each has its own way to round
SCREENS = sorted((OURS / "screen").glob("*.png")) + sorted((OURS / "fine").glob("*.png"))


# A hint is over the first of these, and the others only have pictures and figures, which are in files that aren't here.
SCREENS = [path for path in SCREENS if path.stem not in ("layers", "picture", "figures", "pages")]
USUAL = 25, 15
# How many pixels in a thousand have nothing like them near by, ours first, as our letters are another font.
# Two of these have figures, which are crosses in ours.
MOST = {
    "cabin": (35, 20),
    "flat": (40, 75),
    "door45": (60, 15),
    "text": (335, 40),
}  # one of its texts is small on the screen


def ink(picture):
    dark = ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 40))
    return dark.crop(dark.getbbox())


def missing(one, other):
    """How many pixels in a thousand of one have nothing near them in the other."""
    far = ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]
    return far * 1000 / one.histogram()[255]


@pytest.mark.parametrize("path", SCREENS, ids=lambda path: path.stem)
def test_a_picture_is_like_the_program(path):
    with Image.open(path) as picture:
        theirs = ink(picture.convert("RGB").crop(WINDOW))
    folder = OURS / "fine" if path.parent.name == "fine" else OURS
    drawing = oldcad.read(folder / f"{path.stem}.pln")
    view = raster.frame(drawing)
    # A pixel is a dot of the program at the zoom that it opened the drawing at.
    size = raster.size_at(view.millimetres, (72, 72))
    ours = ink(raster.render(drawing, size, (72 / 25.4,) * 2, 25.4 / 72, view))
    assert all(abs(a - b) <= 4 for a, b in zip(ours.size, theirs.size, strict=True))
    both = [picture.crop((0, 0, *map(max, ours.size, theirs.size))) for picture in (ours, theirs)]
    lost = missing(*both), missing(*reversed(both))
    assert all(count <= most for count, most in zip(lost, MOST.get(path.stem, USUAL), strict=True)), lost
