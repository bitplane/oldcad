"""Our pictures against the program's screen, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.model import shapes as kinds
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "jw-cad"
SHEET = 121, 97, 639, 463  # where it is on the screen
EDGE = 3  # pixels at the left, where there's a line that isn't in the drawing

# How many pixels can have nothing like them near by: ours first and then the program's.
SHOWN = {
    "arcs": (75, 60),  # the dashes start at another place in the pattern
    "curves": (5, 35),
    "dims": (15, 85),  # it has frames for small letters
    "empty": (0, 0),
    "figure": (10, 100),
    "fills": (5, 35),
    "hatch": (10, 45),
    "layers": (0, 35),  # all of them have the pointer
    "levels": (50, 90),
    "scales": (0, 35),
    "solid": (15, 60),
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def without_dots(picture):
    """The light pixels that have others next to them, which the ones of the grid don't."""
    light = picture.point(lambda level: 255 * (level > 128))
    near = light.filter(ImageFilter.Kernel((3, 3), (1, 1, 1, 1, 0, 1, 1, 1, 1), 1))
    return ImageChops.darker(light, near.point(lambda level: 255 * (level > 0)))


def compared(name):
    drawing = oldcad.read(DATA / f"{name}.jwc")
    for item in drawing.everything():
        # The letters are another font.
        item.shapes = [shape for shape in item.shapes if not isinstance(shape, kinds.Text)]
    with Image.open(DATA / "screen" / f"{name}.png") as picture:
        theirs = picture.convert("RGB").crop(SHEET)
    ours = raster.draw(drawing, theirs.size)[0].convert("RGB")
    worst = [0, 0]
    for one, other in zip(ours.split(), theirs.split(), strict=True):
        pair = [without_dots(channel.crop((EDGE, 0, *channel.size))) for channel in (one, other)]
        for place, (a, b) in enumerate((pair, pair[::-1])):
            alone = ImageChops.subtract(a, b.filter(ImageFilter.MaxFilter(3)))
            worst[place] = max(worst[place], alone.histogram()[255])
    return tuple(worst)


@pytest.mark.parametrize("name", SHOWN)
def test_it_looks_like_the_screen(name):
    assert all(count <= most for count, most in zip(compared(name), SHOWN[name], strict=True)), compared(name)


def coverage(name="text"):
    """The parts of a picture with Japanese letters in it that have something in them."""
    raster._wide_font.cache_clear()
    picture, _ = raster.draw(oldcad.read(DATA / f"{name}.jwc"), (900, 640))
    return picture.convert("L").point(lambda level: 255 * (level > 60))


def test_japanese_letters(monkeypatch):
    """They're drawn with a font of the machine's, if it has one."""
    raster._wide_font.cache_clear()
    if not raster._wide_font():
        pytest.skip("There's no font with Japanese letters here")
    ours = coverage()
    monkeypatch.setattr(raster, "WIDE_FONTS", ())
    boxes = coverage()
    raster._wide_font.cache_clear()
    assert ImageChops.difference(ours, boxes).getbbox()


def test_no_font_for_them(monkeypatch):
    monkeypatch.setattr(raster, "WIDE_FONTS", ("no-such-font.ttf",))
    assert coverage().getbbox()
    raster._wide_font.cache_clear()
