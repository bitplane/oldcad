"""Our pictures against the screen of CAD/DRAW with the same drawings."""

from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "cad-draw"
DOTS = 2.73, 2.725  # pixels to a millimetre when the program shows a whole sheet
# Where the top left corner of the sheet is, and what's inside its rulers.
WHOLE, FINE = ((27.4, 26.25), (30, 30, 592, 818)), ((18.4, 24.25), (20, 30, 572, 821))
CORNER = -105, 148.5  # of an A4 sheet
# How many pixels in a thousand can be different, if it's more than that.
USUAL = 0.1
SHOWN = {
    "cdist": 0.3,
    "crotate": 0.5,  # curves have short straight lines there
    "dimscale": None,  # the program forgets the scale, and has another number
    "divide": None,  # marks are only for the screen
    "ellarcs": 0.4,
    "faucet": None,  # these were taken in another way, see below
    "faucet-open": None,
    "fills": 0.4,
    "kite": None,
    "marks": None,
    "mixrefl": 1.2,
    "modes": 2.2,  # its pattern starts from another place
    "styles": None,  # the thin lines there have dashes of the screen, and not those that they're printed with
    "symins": 0.2,
    "valve": 0.8,
    "widths": None,
    "fine/dimred": 0.2,
}
NAMES = [str(path.relative_to(DATA).with_suffix("")) for path in sorted(DATA.rglob("*.mpg"))]


def ours(drawing, size, zero, dots, corner=CORNER):
    """The part of the paper that a picture of the program shows."""
    left, top = corner[0] - zero[0] / dots[0], corner[1] + zero[1] / dots[1]
    sides = left, top - size[1] / dots[1], left + size[0] / dots[0], top
    x, y = drawing.source.origin
    frame = raster.Frame((sides[0] - x, sides[1] - y, sides[2] - x, sides[3] - y))
    return raster.render(drawing, size, dots, 1 / dots[0], frame).convert("L")


@pytest.mark.parametrize("name", [name for name in NAMES if SHOWN.get(name, USUAL)])
def test_a_picture_is_like_the_program(name):
    path = DATA / f"{name}.mpg"
    zero, inside = FINE if path.parent.name == "fine" else WHOLE
    with Image.open(path.parent / "screen" / f"{path.stem}.png") as picture:
        # Dark blue is black here, as the screen doesn't mix colours for thin lines.
        theirs = picture.convert("L")
    drawing = oldcad.read(path.read_bytes())
    # It shows all lines equally thin.
    for item in drawing.objects:
        for shape in item.picture:
            if getattr(shape, "pen", None):
                shape.pen = replace(shape.pen, width=0)
    mine = ours(drawing, theirs.size, zero, DOTS)
    assert wrong_pixels(mine.crop(inside), theirs.crop(inside)) <= SHOWN.get(name, USUAL)


def test_real_widths():
    path = DATA / "widths.mpg"
    with Image.open(path.parent / "screen" / "widths.png") as picture:
        theirs = picture.convert("L")
    zero, inside = WHOLE
    mine = ours(oldcad.read(path), theirs.size, zero, DOTS)
    assert wrong_pixels(mine.crop(inside), theirs.crop(inside)) <= 1.4  # as the ends are round there


@pytest.mark.parametrize("name", ["faucet", "faucet-open"])
def test_a_whole_drawing(name):
    """On an A3 sheet, whose own top left corner shows, at twice its size."""
    path = DATA / f"{name}.mpg"
    with Image.open(path.parent / "screen" / f"{name}.png") as picture:
        theirs = picture.convert("L")
    dots = 5.467 / 2, 5.467 / 2
    mine = ours(oldcad.read(path), theirs.size, (26.2, 22.6), dots, (-210, 148.5))
    inside = 40, 40, 1150, 800
    assert wrong_pixels(mine.crop(inside), theirs.crop(inside)) <= USUAL
