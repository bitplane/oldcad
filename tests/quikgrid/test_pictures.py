"""Our pictures against the program's own screen, after it opened the same grid."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

FINE = Path(__file__).parents[1] / "data" / "quikgrid" / "fine"
LEFT, RIGHT, BOTTOM = 85, 676, 524  # where the sides of a grid that's 40 across are on its screen


@pytest.mark.parametrize(
    "name", ["base", "z-one-changed", "z-negative", "z-all-negative", "z-tiny", "z-flat", "hole-one", "hole-column"]
)
def test_matches_the_screen(name):
    with Image.open(FINE / "pictures" / f"{name}.png") as picture:
        screen = picture.convert("RGB").crop((LEFT - 4, 76, RIGHT + 6, BOTTOM + 2))
    drawing = oldcad.read(FINE / f"{name}.qg")
    each = 40 / (RIGHT - LEFT)
    frame = raster.frame(drawing)
    frame.box = -4.5 * each, -1.5 * each, (screen.width - 4.5) * each, (screen.height - 1.5) * each
    ours = raster.render(drawing, screen.size, (1 / each, 1 / each), each, frame)
    # The blue lines and the black ones each have to be where they are there, apart from the numbers on some contours.
    for channel in (0, 2):
        assert wrong_pixels(ours.getchannel(channel), screen.getchannel(channel), reach=2) <= 4
