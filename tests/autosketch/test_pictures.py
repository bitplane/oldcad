"""Our pictures against the program's screen, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "autosketch" / "fine"
INCH = 45.2  # pixels
PAGE = 44, 8, 427, 503  # where it is on the screen
ORIGIN = 0, 488, 16, 495  # the arrows at 0, 0
# Letters are another font here. A long text goes over itself on the screen, and what's on a background layer is grey.
OTHERS = {"text-long": None, "text-accents": 60, "text-45deg": 20, "text-height05": 20, "layer-background": None}
# The screen only had the middle of a centre mark, which is longer in its exports.
OTHERS |= {"dim-center": 30, "dim-diameter": 15}


def names():
    for path in sorted(FINE.glob("*.skf")):
        with Image.open(FINE / "pictures" / f"{path.stem}.png") as picture:
            # The others were zoomed.
            if picture.size == (470, 520) and OTHERS.get(path.stem, 0) is not None:
                yield path.stem


def marks(picture, light):
    """The pixels that are dark or coloured."""
    picture = picture.convert("RGB")
    dark = picture.convert("L").point(lambda level: 255 * (level < light))
    return ImageChops.lighter(dark, picture.convert("HSV").split()[1].point(lambda level: 255 * (level > 100)))


def alone(one, other):
    """How many pixels have none within 2 of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(5))).histogram()[255]


@pytest.mark.parametrize("name", list(names()))
def test_matches_the_screen(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    with Image.open(FINE / "pictures" / f"{name}.png") as picture:
        theirs = marks(picture, 110).crop(PAGE)
    picture = marks(raster.draw(oldcad.read(FINE / f"{name}.skf"), dpi=INCH)[0], 200)
    ours = Image.new("L", theirs.size)
    ours.paste(picture, (-1, theirs.height + 1 - picture.height))
    for one in (ours, theirs):
        one.paste(0, ORIGIN)
    most = OTHERS.get(name, 10)
    assert max(alone(ours, theirs), alone(theirs, ours)) <= most
    assert name in ("line-deleted", "masked") or theirs.getbbox()
