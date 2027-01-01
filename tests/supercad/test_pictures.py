"""Our pictures against the program's screen, where every dot is 4 units."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "supercad"
DOTS = 80 / 25.4  # to a millimetre
MENU = 19  # rows above the sheet, which patterns are measured from
SIZE = 630, 350
# The ones that were scrolled when their pictures were taken.
SCROLLED = {"eckea3", "eckea4", "eckeq", "rand"}
# How many dots can be on their own, without any of the other's beside them. The others don't have any.
ODD = {
    "arten": 3,
    "bidtest": 8,
    "bogen300": 4,
    "ebenen": 99,  # its dashes start a little further on in lines that go down
    "ebenenv": 99,
    "ebog300": 2,
    "formen": 64,  # arrows on arcs
    "groesst": 2,
    "hive": 20,
    "hiveblk": 20,
    "kasten": 38,
    "linien": 84,
    "sekt300": 4,
    "strich": 31,
    "strich2": 19,
    "text": 3,
}
FILES = sorted(path for path in DATA.rglob("*.zng") if path.stem not in SCROLLED)


def picture(path, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    drawing = oldcad.read(path)
    view = raster.frame(drawing)
    high = drawing.sheet.size[1]
    view.box = 0, high - SIZE[1] / DOTS, SIZE[0] / DOTS, high + MENU / DOTS
    found = raster.render(drawing, (SIZE[0], SIZE[1] + MENU), (DOTS, DOTS), 1 / DOTS, view)
    return found.crop((0, MENU, SIZE[0], SIZE[1] + MENU)).convert("L").point(lambda value: 255 * (value > 127))


def alone(one, other):
    """How many black dots of one picture have none of the other's beside them."""
    wide = ImageChops.offset(other, 0, 0)
    for across in (-1, 0, 1):
        for down in (-1, 0, 1):
            wide = ImageChops.darker(wide, ImageChops.offset(other, across, down))
    return ImageChops.logical_and(ImageChops.invert(one).convert("1"), wide.convert("1")).histogram()[-1]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_picture_is_like_the_screen(path, monkeypatch):
    ours = picture(path, monkeypatch)
    name = "blatt1" if path.stem in ("blatt2", "blatt3") else path.stem
    with Image.open(path.parent / "screen" / f"{name}.png") as screen:
        theirs = screen.convert("L").crop((0, 0, *SIZE)).point(lambda value: 255 * (value > 127))
    assert max(alone(ours, theirs), alone(theirs, ours)) <= ODD.get(path.stem, 0)


def test_a_file_of_symbols_has_a_picture():
    drawing = oldcad.read(DATA / "winkel.smd")
    image, missing = raster.draw(drawing, dpi=80)
    assert missing == [] and image.convert("L").getextrema()[0] == 0
