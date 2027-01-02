"""Our pictures against the screen of BeckerCAD."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

HERE = Path(__file__).parents[1] / "data" / "beckercad-st"
OTHERS = ("DIMS",)  # its picture has things switched off


def picture_of(path):
    """The screen with a drawing, which can be in the folder beside it."""
    places = path.parent / "pictures" / f"{path.stem}.png", path.with_suffix(".png")
    return next((place for place in places if place.exists()), None)


SCREENS = [path for path in sorted(HERE.glob("*/*.CAD")) if picture_of(path) and path.stem not in OTHERS]
# Where the sheet is on the screen, without its edge, and how many dots each millimetre of it has there.
WINDOW, CORNER, DOTS = (109, 43, 530, 336), (108.5, 42.5), 1.4239
WRONG = 0.45  # pixels in a thousand that can be different


def seen(picture):
    return picture.convert("L").point(lambda light: 255 * (light > 150))


def test_there_are_pictures():
    assert len(SCREENS) > 70


@pytest.mark.parametrize("path", SCREENS, ids=lambda path: path.stem)
def test_a_picture_is_like_the_screen(path):
    with Image.open(picture_of(path)) as picture:
        theirs = seen(picture.crop(WINDOW))
    drawing = oldcad.read(path)
    left, top = ((place - corner) / DOTS for place, corner in zip(WINDOW, CORNER, strict=False))
    top = drawing.front.size[1] - top
    frame = raster.Frame((left, top - theirs.height / DOTS, left + theirs.width / DOTS, top))
    ours = raster.render(drawing, theirs.size, (DOTS, DOTS), 1 / DOTS, frame)
    assert wrong_pixels(seen(ours), theirs, 90) <= WRONG
