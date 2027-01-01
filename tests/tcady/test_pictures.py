"""Our pictures against the program's screen, after it opened each file again."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "t-cad-y-atari"
SHEETS = [path for path in sorted((DATA / "fine").glob("*.TEX")) if (DATA / f"fine/pictures/{path.stem}.png").exists()]
WRITTEN = [path for path in sorted((DATA / "written").glob("*.TEX")) if path.with_suffix(".png").exists()]


def black(image):
    """What shows of the sheet, without the lines that are the screen's own."""
    return image.convert("L").crop((2, 0, 546, 346)).point(lambda level: 255 * (level < 128))


def apart(path, picture):
    """How many pixels aren't the same. The screen shows every row twice."""
    drawing = oldcad.read(path)
    ours = raster.render(drawing, (550, 350), (1, 2 / 2.236), 1)
    with Image.open(picture) as screen:
        theirs = screen.crop((1, 20, 551, 370))
    return sum(ImageChops.difference(black(ours), black(theirs)).histogram()[1:])


@pytest.mark.parametrize("path", SHEETS, ids=lambda path: path.stem)
def test_matches_the_screen(path):
    assert apart(path, DATA / "fine" / "pictures" / f"{path.stem}.png") == 0


def test_the_film_drawing():
    assert apart(DATA / "WALL.TEX", DATA / "reopened" / "wall.png") == 0


@pytest.mark.parametrize("path", WRITTEN, ids=lambda path: path.stem)
def test_what_it_made_of_ours(path):
    assert apart(path, path.with_suffix(".png")) == 0
