"""Our pictures of parts against the screen of CADKEY."""

from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.model.drawing import UNITS
from oldcad.shared import raster
from oldcad.shared.looking import at
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "cadkey"
LEFT, TOP, RIGHT, BOTTOM = 119, 26, 1023, 742  # where the drawing is on the screen
WIDE, HIGH = 900.25, 713.3  # how many dots the window is, and where its corner is
CORNER = 119.95, 740.4
# These pictures don't show what the part was saved with.
OTHERS = {"arrowdot", "stand3d", "stand3d-four", "fourview"}
PARTS = {path.stem.lower(): path for path in DATA.glob("*.PRT")}
SHOWN = [(PARTS[path.stem], path) for path in sorted(DATA.glob("screen/*.png")) if path.stem not in OTHERS]
SHOWN += [(path, path.parent / "screen" / f"{path.stem}.png") for path in sorted(DATA.glob("written/*.prt"))]
WRONG = 0.5  # pixels in a thousand
# Wide dashes start elsewhere in these, or there's a text that the program only shows from another side.
MORE = {"STAND": 1.7, "PLANAR": 0.7, "planar": 0.7, "changed": 1.8, "everything": 2.7, "TEXTS": 0.6}


@pytest.mark.parametrize("part, screen", SHOWN, ids=lambda path: f"{path.parent.name}-{path.stem}")
def test_a_picture_is_like_the_screen(part, screen):
    with Image.open(screen) as picture:
        theirs = picture.convert("RGB").crop((LEFT, TOP, RIGHT, BOTTOM))
    drawing, aim = at(oldcad.read(part), "last")
    left, bottom, right, top = (value * UNITS.get(drawing.unit, 1) for value in aim.box)
    dots = WIDE / (right - left), HIGH / (top - bottom)
    left -= (CORNER[0] - LEFT) / dots[0]
    bottom -= (BOTTOM - 0.5 - CORNER[1]) / dots[1]
    box = left, bottom, left + theirs.width / dots[0], bottom + theirs.height / dots[1]
    ours = raster.render(drawing, theirs.size, dots, 1 / dots[0], raster.Frame(box, aim.turn, False))
    pictures = []
    for picture in (ours.convert("RGB"), theirs):
        pen = ImageDraw.Draw(picture)
        pen.rectangle([(7, 640), (95, 715)], fill=0)  # the arrows that show which way the view is
        pen.rectangle([(0, 0), (theirs.width - 1, theirs.height - 1)], outline=0, width=3)
        # A dark line counts as much as a light one.
        pictures.append(picture.convert("L").point(lambda value: min(255, value * 3)))
    assert wrong_pixels(*pictures) <= MORE.get(part.stem, WRONG)
