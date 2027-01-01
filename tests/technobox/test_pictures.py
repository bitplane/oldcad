"""Our pictures against the screen of Technobox CAD4 with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "technobox-cad4-win"
# How many pixels to a millimetre there are when an A4 sheet fits, where 0,0 is, and what isn't a toolbar.
DOTS, ZERO, INSIDE = 2.283, (73.4, 565.6), (140, 92, 745, 555)
# How many pixels in a thousand can be different. Letters are drawn in another way here.
SHOWN = {
    "ARC": 0.4,
    "ARCCW": 0.5,
    "CHAIN": 0.4,
    "CURVE": 0.4,
    "DIMCIRC": 0.4,
    "DIMS": 1,
    "DIMS2": 0.4,
    "ELLARC": 0.5,
    "ELLIPSE": 0.6,
    "HATCH": 0.4,
    "LINETYPE": 0.5,
    "SYMBOL": 0.1,
    "TEXT2": 0.8,
    "fine/ALL": 0.3,
    "fine/BREAK": 0.1,
    "fine/DEC": 0.1,
    "fine/DIM0": 0.1,
    "fine/DIMHOR": 0.8,
    "fine/DIMTOL": 0.1,
    "fine/HHOLE": 0.1,
    "fine/HKREUZ": 0.1,
    "fine/LAYHID": 0.1,
    "fine/LT2": 0.3,
    "fine/LT3": 0.4,
    "fine/LT6": 0.2,
    "fine/MANY": 0.8,
    "fine/PEN8": 0.1,
    "fine/PENTAB": 0.2,
    "fine/SC12": 0.1,
    "fine/SYM2": 0.1,
    "fine/TX2Z": 0.1,
    "fine/TXFETT": 0.1,
    "fine/TXKUR": 0.1,
    "fine/TXMID": 0.1,
    "fine/TXRE": 0.1,
    "fine/TXUNT": 0.1,
    "fine/TXW30": 0.1,
}


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_program(name):
    path = DATA / f"{name}.TCD"
    folder = path.parent / ("pictures" if path.parent.name == "fine" else "screens")
    with Image.open(folder / f"{path.stem}.png") as picture:
        theirs = picture.convert("L")
    drawing, dot = oldcad.read(path), 1 / DOTS
    frame = raster.frame(drawing)
    box = -ZERO[0], ZERO[1] - theirs.height, theirs.width - ZERO[0], ZERO[1]
    frame = raster.Frame(tuple(value * dot for value in box), frame.turn, frame.solid)
    ours = raster.render(drawing, theirs.size, (DOTS, DOTS), dot, frame).convert("L")
    assert wrong_pixels(ours.crop(INSIDE), theirs.crop(INSIDE)) <= SHOWN[name]
