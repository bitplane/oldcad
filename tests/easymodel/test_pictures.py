"""Our pictures against the program's own of its front view, and its screen."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "easymodel"


def ours(name, corner, size):
    """A picture with a pixel to each of the model's units, where this is its top left corner."""
    drawing = oldcad.read(DATA / f"{name}.emd")
    x, y = corner
    frame = raster.frame(drawing)
    frame.box = x, -(y + size[1]), x + size[0], -y
    return raster.render(drawing, size, (1, 1), 1, frame)


def apart(one, other):
    """How different the red, green and blue of two pictures are, for most of their pixels when they're a bit smaller."""
    pairs = zip(one.reduce(4).tobytes(), other.reduce(4).tobytes(), strict=True)
    wrong = sorted(abs(a - b) for a, b in pairs)
    return wrong[len(wrong) * 97 // 100]


@pytest.mark.parametrize("name", ["box", "stacker"])
def test_matches_its_own_picture(name):
    with Image.open(DATA / f"{name}.bmp") as picture:
        theirs = picture.convert("RGB")
    picture = ours(name, (220, 220), theirs.size)
    shapes = [one.convert("RGB").point(lambda level: 255 * (level != 212)).convert("L") for one in (picture, theirs)]
    assert wrong_pixels(*(shape.point(lambda level: 255 * (level > 0)) for shape in shapes)) <= 0.5
    if name == "box":
        assert apart(picture, theirs) <= 15
    else:
        # Its light is a lamp in front of the middle, and ours comes from everywhere that you look from. The base and
        # the top have a picture on them that isn't in the file.
        rings = 0, 110, theirs.width, 300
        assert apart(picture.crop(rings), theirs.crop(rings)) <= 55


@pytest.mark.parametrize(
    "name", ["BLUEBOX", "BOX", "MIRRBOX", "OBJ3", "OBJDEL", "REFMIN", "REFNORM", "TRI", "TURN1", "TURN2"]
)
def test_matches_the_screen(name):
    with Image.open(DATA / "fine" / f"{name}.png") as picture:
        theirs = picture.convert("RGB").crop((2, 65, 490, 380)).convert("L")
    # The cross where the pointer is and the line around what's selected aren't in ours.
    assert wrong_pixels(ours(f"fine/{name}", (222, 245), theirs.size).convert("L"), theirs, 25) <= 9
