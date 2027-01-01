"""Our pictures against the program's own screens."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "3d-home-architect" / "fine"
SCREENS = sorted((FINE / "pictures").glob("*.png"))
VIEW = 5, 68, 775, 488  # the drawing in the program's window, in pixels
SCALE = 13 / 6  # pixels to the inch
ORIGIN = 390, 252.6  # where (0, 0) is
ELSEWHERE = "TOILREV.PL1", "WLONG.PL1"  # whose pictures are of another part of the plan
# How many dark pixels can have none near them in the other picture: ours first and then the program's. Its letters on
# the screen are narrower than Arial's, and its dashes start at other places.
APART = {
    "ALL.PL1": (45, 1),
    "CWALL.PL1": (4, 0),
    "DGARAGE.PL1": (57, 0),
    "ECONN.PL1": (14, 0),
    "FLOORS.PL0": (259, 0),
    "ROOMNAME.PL1": (2, 1),
    "STAIRS.PL1": (3, 0),
    "STAIRS2.PL1": (3, 0),
    "TEXT2L.PL1": (29, 1),
    "TEXTAB.PL1": (25, 4),
    "TEXTACC.PL1": (40, 20),
    "TEXTARR.PL1": (25, 4),
    "TEXTH8.PL1": (9, 0),
    "TEXTLONG.PL1": (307, 130),
    "WINVIS.PL1": (0, 5),
    "XDIM.PL1": (7, 0),
}


def dark(picture):
    return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 50))


def alone(one, other, reach=2):
    """How many pixels have none near them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(2 * reach + 1))).histogram()[255]


def ours_as_shown(drawing):
    left, top, right, bottom = VIEW
    dots = SCALE / 25.4  # pixels to the millimetre
    frame = raster.frame(drawing)
    frame.box = (
        (left - ORIGIN[0]) / dots, (ORIGIN[1] - bottom) / dots, (right - ORIGIN[0]) / dots, (ORIGIN[1] - top) / dots
    )  # fmt: skip
    return raster.render(drawing, (right - left, bottom - top), (dots, dots), 1 / dots, frame)


@pytest.mark.parametrize("path", [path for path in SCREENS if path.stem not in ELSEWHERE], ids=lambda path: path.stem)
def test_looks_like_the_screen(path):
    ours = dark(ours_as_shown(oldcad.read(FINE / path.stem)))
    with Image.open(path) as picture:
        theirs = dark(picture.convert("RGB").crop(VIEW))
    most = APART.get(path.stem, (0, 0))
    found = alone(ours, theirs), alone(theirs, ours)
    assert found[0] <= most[0] and found[1] <= most[1], found
