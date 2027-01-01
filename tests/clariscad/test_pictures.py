"""Our pictures against what Claris CAD showed for the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageFilter

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "claris-cad" / "fine"
SCALE = 72 / 25.4
SIZE = 600, 470
CORNER = 67, 36  # of the paper on the screen, which has 72 dots to an inch of paper
LOWER = 67, 51  # when there are two rows of patterns above it
PATTERNS = {"col-fillred", "col-ln1", "col-none", "col-redblue", "ln-penpat", "rect-fill1", "rect-fill2"}
NEIGHBOURS = ImageFilter.Kernel((3, 3), (1, 1, 1, 1, 0, 1, 1, 1, 1))
INSIDE = 70, 53, 590, 460  # of the window
# How many pixels in a thousand can be wrong. The pointer is always there, and the program has its own letters.
WORSE = {"text-long": 2.2, "text-para": 1.1, "txt-24pt": 0.5}
NAMES = sorted(path.stem for path in (DATA / "pictures").glob("*.png") if "-pict" not in path.stem)
NAMES = [name for name in NAMES if name != "mix-macdraw"]


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ours(name):
    (path,) = DATA.glob(f"{name}.c[as][dt].bin")
    drawing = oldcad.read(path)
    frame = raster.frame(drawing)
    left, top = LOWER if name in PATTERNS else CORNER
    height = drawing.millimetres[1]
    frame.box = -left / SCALE, height - (SIZE[1] - top) / SCALE, (SIZE[0] - left) / SCALE, height + top / SCALE
    return raster.render(drawing, SIZE, (SCALE, SCALE), 1 / SCALE, frame).convert("L").crop(INSIDE)


def screen(name):
    """What it showed, without the dots of the grid, which are alone."""
    with Image.open(DATA / "pictures" / f"{name}.png") as image:
        image = image.convert("L").crop(INSIDE)
    beside = image.point(lambda level: 255 * (level > 200)).filter(NEIGHBOURS)
    return Image.composite(Image.new("L", image.size, 255), image, beside.point(lambda level: 255 * (level == 255)))


@pytest.mark.parametrize("name", NAMES)
def test_like_the_program(name):
    assert wrong_pixels(ours(name), screen(name)) <= WORSE.get(name, 0.4)
