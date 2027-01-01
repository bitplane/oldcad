"""Our pictures against TurboCAD's screen with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "turbocad-4"
# How many pixels to an inch there are in its pictures, where 0,0 is, and what isn't the edge of the window.
SMALL = 53.7, (11, 462), (14, 8, 600, 459)
LARGE = 7.46 * 12, (18, 770), (20, 40, 1045, 750)

# How many pixels in a thousand can be different. Letters are drawn in another way here, and a line
# can be a pixel further off, as the program has another way to round.
SHOWN = {
    "arcs": 0.1,
    "bezierclosed": 0.1,
    "blockshear": 0.1,
    "constr": 2,
    "dim-chain": 3,
    "double": 2,
    "ellipses": 0.1,
    "fills": 3,
    "hatch-ent20": 1,
    "hatchhole": 0.1,
    "layers": 0.1,
    "nested": 0.1,
    "orderfront": 0.1,
    "points": 1,
    "splineclosed": 0.1,
    "textmodes3": 3,
    "tree-bench-copies": 8,
    "view1": 2,
    "wallsmeet": 1,
    "fine/ellshear": 0.1,
    "fine/layoff": 0.1,
    "fine/txttwo": 3,
}


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_program(name):
    path = DATA / f"{name}.tcw"
    dots, zero, inside = LARGE if name.startswith("tree-") else SMALL
    with Image.open(path.parent / "screen" / f"{path.stem}.png") as picture:
        theirs = picture.convert("L")
    drawing, dot = oldcad.read(path), 25.4 / dots
    frame = raster.frame(drawing)
    box = -zero[0], zero[1] - theirs.height, theirs.width - zero[0], zero[1]
    frame = raster.Frame(tuple(value * dot for value in box), frame.turn, frame.solid)
    ours = raster.render(drawing, theirs.size, (1 / dot, 1 / dot), dot, frame).convert("L")
    assert wrong_pixels(ours.crop(inside), theirs.crop(inside)) <= SHOWN[name]
