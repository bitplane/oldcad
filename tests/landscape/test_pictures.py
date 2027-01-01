"""Our pictures against 3D Landscape's Top View of the same gardens."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "landscape-3d-btw"
ZOOM = 5.37  # dots to a foot, on a plot of 100 by 80 feet
CORNER = 214, 500  # of that plot in its window
WINDOW = 190, 45, 775, 555  # of the plan
FOOT = 304.8
NEAR = 5  # dots across that an edge can be off in
NAMES = [
    "arrow1",
    "bubble1",
    "deck1",
    "edging1",
    "fence-h6",
    "fence-ty",
    "gate1",
    "gazebo1",
    "gcover1",
    "grid10",
    "lawn1",
    "over1",
    "pat-spl",
    "pat-str",
    "patio-br",
    "patio1",
    "pond1",
    "pool1",
    "raised1",
    "retwall1",
    "road1",
    "spr-half",
    "sprink1",
    "stairs1",
    "walkway1",
    "wall1",
    "many133",
    "boulder1",
]


def pictures(name):
    with Image.open(OURS / "fine" / "pictures" / f"{name}.png") as picture:
        theirs = picture.convert("RGB")
    drawing = oldcad.read(OURS / "fine" / f"{name}.lnd")
    view = raster.frame(drawing)
    (wide, high), (x, y) = theirs.size, CORNER
    view.box = tuple(dots / ZOOM * FOOT for dots in (-x, y - high, wide - x, y))
    ours = raster.render(drawing, theirs.size, (ZOOM / FOOT,) * 2, FOOT / ZOOM, view).convert("RGB")
    return ours.crop(WINDOW), theirs.crop(WINDOW)


def ink(picture):
    plain = Image.new("RGB", picture.size, "white")
    return ImageChops.difference(picture, plain).convert("L").point(lambda level: 255 * (level > 25))


def missing(one, other):
    """How many dots in a thousand of one have nothing near them in the other."""
    far = ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]
    return far * 1000 / one.histogram()[255]


@pytest.mark.parametrize("name", NAMES)
def test_a_picture_is_like_the_program(name):
    ours, theirs = pictures(name)
    assert max(missing(ink(ours), ink(theirs)), missing(ink(theirs), ink(ours))) < 5


@pytest.mark.parametrize(
    "name", ["lawn1", "patio1", "road1", "raised1", "pool1", "patio-br", "stairs1", "deck1", "gcover1", "pond1"]
)
def test_colours(name):
    """What the colours are from further off, as the dots of a pattern aren't at the same places."""
    (one, other) = (
        picture.crop((105 + 24, 200, 240, 350) if name in ("lawn1", "gcover1") else None).resize((1, 1), Image.BOX)
        for picture in pictures(name)
    )
    assert one.getpixel((0, 0)) == pytest.approx(other.getpixel((0, 0)), abs=12)
