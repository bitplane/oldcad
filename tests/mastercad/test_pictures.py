"""Our pictures against the program's screen, at 1:100 as it opens a model, where a metre is 20 pixels."""

from dataclasses import replace

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.model.shapes import Place
from oldcad.shared import raster
from tests.mastercad.samples import DATA
from tests.pictures import wrong_pixels

PIXEL = 50  # millimetres
INSIDE = 0, 24, 640, 364  # without the messages and the status bar
SIDES = {
    "VBACK": Place(x=(-1, 0, 0), y=(0, 0, 1), z=(0, 1, 0)),
    "VLEFT": Place(x=(0, 0, 1), y=(-1, 0, 0), z=(0, 1, 0)),
    "VRIGHT": Place(x=(0, 0, -1), y=(1, 0, 0), z=(0, 1, 0)),
}
FRONT = Place(x=(1, 0, 0), y=(0, 0, -1), z=(0, 1, 0))
PICTURES = [
    path
    for path in sorted([*DATA.glob("*.png"), *DATA.glob("written/*.png"), *(DATA / "fine" / "pictures").glob("*.png")])
    # The program draws LINEBIG wrong, as two lines.
    if not path.stem.endswith("-shaded") and not path.stem.endswith(".PRF") and path.stem != "LINEBIG"
]


def screen(path, turn=None):
    drawing, middle = oldcad.read(path), 200
    if turn:
        drawing.views[1] = replace(drawing.views[1], turn=turn)
        middle = 340
    frame = raster.frame(drawing)
    frame.box = -320 * PIXEL, (middle - 400) * PIXEL, 320 * PIXEL, middle * PIXEL
    return raster.render(drawing, (640, 400), (1 / PIXEL,) * 2, PIXEL, frame).convert("L").crop(INSIDE)


def shown(path):
    with Image.open(path) as picture:
        return picture.convert("L").crop(INSIDE)


@pytest.mark.parametrize("path", PICTURES, ids=lambda path: path.stem)
def test_matches_the_screen(path):
    name, _, side = path.stem.partition("-")
    turn = SIDES.get(name, FRONT) if side or name == "FERRY" else None
    folder = DATA / "fine" if path.parent.name == "pictures" else path.parent
    ours = screen(folder / f"{name}.OBJ", turn)
    assert name in ("EMPTY", "FAR") or ours.getextrema()[0] < 100
    # The grid isn't in the file.
    grid = shown(DATA / "fine" / "pictures" / "EMPTY.png")
    assert wrong_pixels(ImageChops.darker(ours, grid), shown(path)) <= 0.25


def test_a_picture_is_of_the_plan():
    picture, missing = raster.draw(oldcad.read(DATA / "SQUARE.OBJ"), (400, 400))
    assert not missing and picture.width / picture.height == pytest.approx(6 / 5, abs=0.02)
