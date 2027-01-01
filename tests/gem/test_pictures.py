"""Our pictures against Easy-Draw's window, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "easy-draw-atari" / "fine"
WINDOW = 66, 43, 615, 365  # the part of the screen with the page
SCALE = 91 / 25.4  # pixels to a millimetre
PAGE = 65, 42  # where the top left corner of the page is
# How many dark pixels can be away from any in the other picture. Dashes start somewhere else, wide lines have
# other joints, and the letters aren't the program's own.
SHOWN = {
    "ARC": 30,
    "ARRWIDE": 10,
    "CIRCLE": 15,
    "EPIE": 20,
    "FREEWIDE": 70,
    "LARREND": 15,
    "NEST": 5,
    "PIE": 30,
    "POLYFILL": 5,
    "RFBRICK": 5,
    "RFGREY": 5,
    "RFHATCH": 5,
    "RFWEAVE": 5,
    "RLINE2": 35,
    "RLINE5": 35,
    "RRECT": 5,
    "RSHADOW": 5,
    "RWIDTH4": 20,
    "SHAPES": 350,
    "TBRICK": 5,
    "TEXT2": 40,
    "UPAT": 5,
    "UPAT2": 5,
}


def dark(image):
    return ImageOps.invert(image.convert("L")).point(lambda level: 255 * (level > 128))


@pytest.mark.parametrize("name", SHOWN)
def test_pictures_are_like_the_programs(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    drawing = oldcad.read(FINE / f"{name}.GEM")
    with Image.open(FINE / "pictures" / f"{name}.png") as screen:
        theirs = dark(screen)
    with Image.open(FINE / "pictures" / "RNOLINE.png") as screen:
        grid = dark(screen)
    frame = raster.frame(drawing)
    left, top = -PAGE[0] / SCALE, drawing.sheet.size[1] + PAGE[1] / SCALE
    frame.box = left, top - 400 / SCALE, left + 640 / SCALE, top
    ours = dark(raster.render(drawing, (640, 400), (SCALE, SCALE), 1 / SCALE, frame))

    def far(one, other):
        near = other.filter(ImageFilter.MaxFilter(3))
        return ImageChops.subtract(one, near).crop(WINDOW).histogram()[255]

    assert far(ours, ImageChops.lighter(theirs, grid)) <= SHOWN[name]
    assert far(ImageChops.subtract(theirs, grid), ours) <= SHOWN[name]
