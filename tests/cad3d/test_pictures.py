"""Our pictures against the window of CAD-3D's camera, which shows every line of every triangle when a file's opened."""

from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.model.shapes import Colour, Lines, Pen
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "cad-3d"
WINDOW = 1, 62, 296, 185
MIDDLE = 149, 123  # of it, on the screen
SIZE = 3.11  # dots for something that's 1 long, as far from the camera as the middle is
WRONG = 1.5  # pixels in a thousand, as the program's places are whole dots
SHOWN = ["apart", "cuff16", "dragh", "flange", "flange0", "home", "joinadd", "joinsta", "lfront30", "lright90"]
SHOWN += ["lseg3", "names", "ring16", "shades", "spin12", "two"]


def wires(path):
    drawing = oldcad.read(path)
    for item in drawing.objects:
        edges = [edge for shape in item.shapes for edge in replace(shape, hidden=[], smooth=0).edges]
        item.shapes = [Lines(edges, Pen(colour=Colour(rgb=(0, 0, 0))))]
    drawing.paper = (255, 255, 255)
    return drawing


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_screen(name):
    with Image.open(DATA / "screen" / f"{name}.png") as picture:
        theirs = picture.convert("L").crop(WINDOW)
    drawing = wires(DATA / f"{name}.3d")
    left, top, right, bottom = WINDOW
    box = (left - MIDDLE[0] - 0.5, MIDDLE[1] - bottom + 0.5, right - MIDDLE[0] - 0.5, MIDDLE[1] - top + 0.5)
    frame = raster.frame(drawing)
    frame = raster.Frame(tuple(value / SIZE for value in box), frame.turn, frame.solid)
    ours = raster.render(drawing, theirs.size, (SIZE, SIZE), 1 / SIZE, frame).convert("L")
    assert wrong_pixels(ours, theirs) <= WRONG
