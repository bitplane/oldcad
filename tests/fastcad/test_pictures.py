"""Our pictures against what FastCAD showed for the same drawings."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.model.drawing import UNITS
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "fastcad-32"
SIZE = 1060, 735
INSIDE = 5, 3, 1055, 730  # the rest is the edge of the window
# Pixels to the unit, and where 0,0 is.
USUAL, FEET = (98.3, 38.7, 735.6), (7.68, 93, 614)
CLOSER = 245.75, 40, 735.6
OTHERS = {"viewset2": CLOSER, "farmm": None} | dict.fromkeys(
    ("school-orchard", "school-orchard-before", "school-orchard-after"), FEET
)
# How many pixels in a thousand can be wrong. Our letters aren't the program's.
MOST = {
    "school-orchard": 6,
    "school-orchard-before": 5,
    "school-orchard-after": 5,
    "dimset": 4.5,
    "textstr": 4,
    "textstyle": 4,
    "textlines": 3.5,
    "lswide": 1.5,  # the program has dashes here too
    "dashsympaper": 1,
    "export": 3,
    "paper1": 3,
    "paper2": 3,
}
TEXTS = 2  # for any other that has some
PICTURES = sorted(
    (path, folder)
    for folder in (DATA, DATA / "fine")
    for path in (folder / "screen").glob("*.png")
    if (folder / f"{path.stem}.fcw").exists()
)


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


@pytest.mark.parametrize(
    ("picture", "folder"), PICTURES, ids=[f"{folder.name}-{path.stem}" for path, folder in PICTURES]
)
def test_picture(picture, folder):
    name = picture.stem
    where = OTHERS.get(name, USUAL)
    if not where:
        pytest.skip("It shows a part that nobody wrote down")
    drawing = oldcad.read(folder / f"{name}.fcw")
    if any("picture that fills" in note.text for note in drawing.notes):
        pytest.skip("The picture in it is in another file")
    scale, left, base = where
    scale /= UNITS[drawing.unit]
    frame = raster.frame(drawing)
    frame.turn = None
    frame.box = -left / scale, -(SIZE[1] - base) / scale, (SIZE[0] - left) / scale, base / scale
    frame.paper = 117 / 25.4 / scale  # as a line style of an inch on paper is this long
    ours = raster.render(drawing, SIZE, (scale, scale), 1 / scale, frame).convert("L").crop(INSIDE)
    with Image.open(picture) as screen:
        theirs = screen.convert("L").crop(INSIDE)
    most = MOST.get(name, TEXTS)
    assert wrong_pixels(ours, theirs, 40) <= most
