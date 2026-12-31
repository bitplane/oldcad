"""Our pictures against the screen of Technobox CAD4 with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "technobox-cad4-win"
# How many pixels to a millimetre there are when an A4 sheet fits, where 0,0 is, and what isn't a toolbar.
DOTS, ZERO, INSIDE = 2.283, (73.4, 565.6), (140, 92, 745, 555)
# How many pixels in a thousand can be different. Letters are drawn in another way here.
SHOWN = {}


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_program(name):
    path = DATA / f"{name}.TCD"
    folder = path.parent / ("pictures" if path.parent.name == "fine" else "screens")
    with Image.open(folder / f"{path.stem}.png") as picture:
        theirs = picture.convert("L")
    drawing, dot = oldcad.read(path), 1 / DOTS
    frame = raster.frame(drawing)
    box = -ZERO[0], ZERO[1] - theirs.height, theirs.width - ZERO[0], ZERO[1]
    frame = raster.Frame(tuple(value * dot for value in box), frame.turn, frame.solid)
    ours = raster.render(drawing, theirs.size, (DOTS, DOTS), dot, frame).convert("L")
    assert wrong_pixels(ours.crop(INSIDE), theirs.crop(INSIDE)) <= SHOWN[name]
