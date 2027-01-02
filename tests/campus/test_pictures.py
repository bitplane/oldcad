"""Our pictures against the screens of Campus CAD, Campus Draft and Technobox's Drafter, with the whole sheet showing.

All their lines are one dot wide there. Texts that are too small for the screen are only a mark on it, so those aren't here.
"""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
# For each program: its files, where the drawing is in a picture, how many dots there are for the sheet, and where the
# bottom left of that is.
SCREENS = {
    "CAD": ("campus-cad-12es", (0, 0, 505, 357), (507.5, 358.5), (-2.5, 356.7)),
    "DRA": ("campus-draft-atari", (130, 38, 636, 396), (509.25, 359), (128.5, 396.9)),
    "TDR": ("technobox-drafter-atari", (0, 0, 446, 314), (446.25, 315.6), (-0.25, 315.25)),
}
WRONG = 0.3  # pixels in a thousand
SHOWN = {
    "CAD": "ALL ARC3P ARCCW BOX CIRCLE CIRCSTY DIMANG DIMARROW DIMCIN DIMCOUT DIMDIA DIMDOT DIMLINE2 DIMNONE DIMPT2 DIMRIN"
    " DIMSC10 DIMTICK TANGENT TEXTITAL LAYHID A4 A0",
    "DRA": "ARC270 DIMANG DIMCIRC DIMDIAM DIMRAD DIMSLANT EVERYTH FRACTION HATISLE LAYERS2 ORIGIN SHEETA3 STY2 STY3 STY4"
    " STY5 STY6 SYMTWICE TEXTA45 TEXTACC TEXTITAL TEXTPUNC TEXTUND",
    "TDR": "ARCCW0 ASSORTED DANG1 DDIA1 DDIA2 DRAD4 DSLASH DTOL HCROSS HHOLE SCALE10 SYM2 TITALIC TPUNCT UINCH",
}


@pytest.mark.parametrize(("ending", "name"), [(end, name) for end, names in SHOWN.items() for name in names.split()])
def test_a_picture_is_like_the_screen(ending, name):
    folder, box, (wide, high), (left, bottom) = SCREENS[ending]
    with Image.open(DATA / folder / "fine" / "pictures" / f"{name}.png") as picture:
        theirs = picture.convert("L")
    drawing = oldcad.read(DATA / folder / "fine" / f"{name}.{ending}")
    across, up = drawing.front.size
    dots = min(wide / across, high / up)
    found = []
    for x, y in (
        (0, 0),
        (0.7, 0),
        (0, 0.7),
        (-0.7, 0),
        (0, -0.7),
    ):  # as another size of sheet isn't quite where this is
        low = (bottom + y + 0.5 - theirs.height) / dots
        west = -(left + x + 0.5) / dots
        edges = west, low, west + theirs.width / dots, low + theirs.height / dots
        frame = raster.frame(drawing)
        frame = raster.Frame(edges, frame.turn, frame.solid)
        ours = raster.render(drawing, theirs.size, (dots, dots), 1 / dots, frame).convert("L")
        found.append(wrong_pixels(ours.crop(box), theirs.crop(box)))
    assert min(found) <= WRONG
