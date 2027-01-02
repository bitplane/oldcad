"""Our pictures against the screen of VersaCAD for DOS."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.model.drawing import UNITS
from oldcad.shared import raster
from tests.pictures import wrong_pixels

HERE = Path(__file__).parents[1] / "data" / "versacad"
# These were shown in another window, or with things switched off: widths, hatches and texts.
OTHERS = "SOLX", "SOLZ", "SWOFF"
SCREENS = [path for path in sorted(HERE.glob("*.2D")) if path.with_suffix(".png").exists() and path.stem not in OTHERS]
# Where the drawing is on the screen, and how many pixels in a thousand can be different.
WINDOW, WRONG = (81, 1, 799, 531), 0.3
# There are lines so close together in these that it matters where each dot is. The first has a line beside its edge.
CLOSE = {"REF1D": 5, "HATCHDSH": 3, "SHD2D": 2, "SOLB": 2, "SOLH": 2, "SOLW": 2.5}


def seen(picture):
    return picture.convert("L").point(lambda light: 255 * (light > 20))


def test_there_are_pictures():
    assert len(SCREENS) > 100


@pytest.mark.parametrize("path", SCREENS, ids=lambda path: path.stem)
def test_a_picture_is_like_the_screen(path):
    with Image.open(path.with_suffix(".png")) as picture:
        theirs = seen(picture.crop(WINDOW))
    drawing = oldcad.read(path)
    unit = UNITS.get(drawing.unit, 1)
    left, bottom, right, _ = (side * unit for side in drawing.last_view.box)
    dots = theirs.width / (right - left)
    frame = raster.Frame((left, bottom, right, bottom + theirs.height / dots))
    ours = raster.render(drawing, theirs.size, (dots, dots), 1 / dots, frame)
    assert wrong_pixels(seen(ours), theirs, 90) <= CLOSE.get(path.stem, WRONG)
