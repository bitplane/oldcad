"""Our pictures against the screen of Malz++Kassner CAD with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "malz-kassner-cad-45"
# How many pixels to a millimetre there are, where 0,0 is, and what's inside the frame that shows the sheet.
PLACES = {
    330: (225 / 210, (65, 323.2), (68, 8, 280, 262)),
    1024: (450 / 210, (310, 726.4), (313, 93, 745, 700)),
    737: (734 / 297, (1, 520), (4, 4, 732, 516)),
}
GREY = 200  # as the smallest ones were made from larger ones
# How many pixels in a thousand can be different. Letters are drawn in another way here.
CROSS = 4  # which the program's cursor takes in three of them
SHOWN = {
    "01-line": 0,
    "02-line-width07": 0,
    "03-line-outputred": 0,
    "04-line-screenred": 0,
    "05-rect": 0,
    "06-circle": 0,
    "07-arc": 0,
    "08-ellipse": 0,
    "09-spline": 0,
    "10-hexagon": 0,
    "11-text": 0.1,
    "12-text-height10": 0.1,
    "15-dimension": 0.3,
    "16-hatch": 0.1,
    "17-hatch-cross": CROSS,
    "18-hatch-area": CROSS,
    "19-area": CROSS,
    "20-two-layers": 0,
    "21-block": 0.2,
    "rocking7": 1.2,
}


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_program(name):
    with Image.open(DATA / "shots" / f"{name}.png") as picture:
        theirs = picture.convert("L").point(lambda value: 255 if value > GREY else 0)
    dots, (left, bottom), inside = PLACES[theirs.width]
    drawing, dot = oldcad.read(DATA / f"{name}.t4g"), 1 / dots
    frame = raster.frame(drawing)
    box = -left, bottom - theirs.height, theirs.width - left, bottom
    frame = raster.Frame(tuple(value * dot for value in box), frame.turn, frame.solid)
    ours = raster.render(drawing, theirs.size, (dots, dots), dot, frame).convert("L")
    assert wrong_pixels(ours.crop(inside), theirs.crop(inside)) <= SHOWN[name]
