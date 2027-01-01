"""Our pictures against the program's screen, which has the whole page."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "sunsetcad"
# Where the left, the top and the bottom of the page are in the pictures of a folder.
PAGES = {"sunsetcad": (1, 18, 508), "fine": (4, 49, 539), "written": (0, 0, 314)}
TOOLS = 0, 0, 116, 282  # a window that's over the page
# How many pixels in a thousand can be wrong.
SHOWN = {
    "BASE": 0.1,
    "BEZIER": 0.5,
    "HIDDEN": 0.1,
    "METRIC": 0.1,
    "MOUSELN": 0.1,
    "PGENTRY": 0.1,
    "POLARARR": 0.1,
    "TEXT": 1,
    "fine/ARC270": 0.1,
    "fine/ARCREV": 0.1,
    "fine/COLOURS": 0.1,
    "fine/STYLES2": 0.1,
    "fine/TANG90": 0.1,
    "fine/TBOLD": 0.3,
    "fine/TCENTRE": 0.1,
    "fine/TITALIC": 0.5,
    "fine/TMIDDLE": 0.1,
    "fine/TMONO": 0.2,
    "fine/TRIGHT": 0.3,
    "fine/TSERIF": 0.5,
    "fine/TSTRIKE": 0.1,
    "fine/TTALL": 0.6,
    "fine/TTHREE": 1.2,
    "fine/TTWOL": 0.1,
    "fine/TUNDER": 0.3,
    "fine/TWIDE": 0.1,
    # These are smaller, and it rounds the widths of letters down to whole pixels.
    "written/ALL": 4,
    "written/EDITED": 4.5,
    "written/FEET": 0.7,
    "written/HOUSE": 0.7,
    "written/REVERSED": 3,
}


def ours_and_theirs(name):
    path = DATA / f"{name}.SSD"
    drawing = oldcad.read(path)
    left, top, bottom = PAGES[path.parent.name]
    wide, high = drawing.millimetres
    zoom = (bottom - top) / high
    with Image.open(path.parent / "reopened" / f"{path.stem}.png") as picture:
        size = round(wide * zoom), bottom - top
        theirs = picture.convert("L").crop((left, top, left + size[0], bottom))
    ours = raster.render(drawing, size, (zoom, zoom), 1 / zoom).convert("L")
    if path.parent.name == "fine":
        for picture in (ours, theirs):
            picture.paste(255, TOOLS)
    return ours, theirs


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    ours, theirs = ours_and_theirs(name)
    # The program draws the edge of the page too.
    inside = 3, 3, ours.width - 3, ours.height - 3
    assert wrong_pixels(ours.crop(inside), theirs.crop(inside)) < SHOWN[name]
