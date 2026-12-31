"""Our pictures against the program's screen, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad import raster
from oldcad.shapes import Text

DATA = Path(__file__).parents[1] / "data" / "drafix-atari"
CORNER = 108.5, 354.5  # where the bottom left of the sheet is on the screen
ZOOM = 28.35 / 25.4  # pixels to a millimetre on paper
WINDOW = 77, 37, 632, 362
CROSS = 334, 182, 367, 215  # the mark in the middle, which turns what's under it white

# How many pixels can have nothing like them near by: ours first and then the program's.
SHOWN = {
    "ARCS": (0, 0),
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def screen(name):
    """The dark pixels of a picture of the screen."""
    with Image.open(DATA / f"{name}.png") as picture:
        return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128))


def ours_and_theirs(name):
    drawing = oldcad.read(DATA / f"{name}.DWG")
    for item in drawing.everything():
        # The letters are another font, so they're not compared.
        item.shapes = [shape for shape in item.shapes if not isinstance(shape, Text)]
    theirs = ImageChops.subtract(screen(name), screen("fine/EMPTY"))
    frame = raster.frame(drawing)
    left, bottom = -CORNER[0] / ZOOM, -(theirs.height - CORNER[1]) / ZOOM
    frame.box = left, bottom, left + theirs.width / ZOOM, bottom + theirs.height / ZOOM
    ours = raster.render(drawing, theirs.size, (ZOOM, ZOOM), 1 / ZOOM, frame)
    return ImageOps.invert(ours.convert("L")).point(lambda level: 255 * (level > 128)), theirs


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    left = ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3)))
    left.paste(0, CROSS)
    return left.crop(WINDOW).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    ours, theirs = ours_and_theirs(name)
    grid = ImageChops.lighter(theirs, screen("fine/EMPTY"))
    counts = alone(ours, grid), alone(theirs, ours)
    assert theirs.crop(WINDOW).getbbox()
    assert all(count <= most for count, most in zip(counts, SHOWN[name], strict=True)), counts
