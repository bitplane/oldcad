"""Our pictures against the program's screen with the same projects, in the view that it opens them with."""

import math
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "home-builders-cad" / "fine"
FOOT = 304.8
ACROSS, DOWN = 16 / FOOT, 14 / FOOT  # pixels in a millimetre, in the pictures of the screen
CORNER = 50, 105.3  # where the plan starts in them
PART = 180, 135, 705, 410  # of them, without the rulers and how many records there are
NEAR = 7  # pixels across that something can be off in, as a dot is 2 of them
SIZE = 860, 520
ELSEWHERE = {"panned", "survey"}  # as the program was looking at another place, or another height
SHOWN = [
    path
    for path in sorted(FINE.glob("*.COORDINATES"))
    if path.stat().st_size and path.with_suffix(".png").exists() and path.stem not in ELSEWHERE
]
# The program's own symbols are only about the same size here. Each of these has nothing else in it.
PARTS = ["bidet", "toilet", "toiletrot", "stove", "ksink", "shower", "stairs", "skylight", "heater", "light", "tubs2"]


def pictures(path):
    """The ink in the program's picture and in ours."""
    with Image.open(path.with_suffix(".png")) as picture:
        assert picture.size == SIZE
        theirs = picture.convert("RGB").crop(PART)
    drawing = oldcad.read(path)
    left, top, right, bottom = (
        (value - CORNER[place % 2]) / (ACROSS, DOWN)[place % 2] for place, value in enumerate(PART)
    )
    frame = raster.Frame((left, -bottom, right, -top), paper=1)
    ours = raster.render(drawing, theirs.size, (ACROSS, DOWN), 1 / ACROSS, frame)
    return drawing, *(picture.convert("L").point(lambda level: 255 * (level < 200)) for picture in (theirs, ours))


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]


@pytest.mark.parametrize("path", SHOWN, ids=lambda path: path.stem)
def test_a_picture_is_like_the_program(path):
    drawing, theirs, ours = pictures(path)
    lost = missing(theirs, ours), missing(ours, theirs)
    print(path.stem, lost)
    if not drawing.symbols:
        # A label that was saved and opened again has a box after it, from the end of its line in the file.
        labels = sum(item.kind == "text" for item in drawing.objects)
        assert lost[0] <= 15 + 116 * labels and lost[1] <= 20, lost


@pytest.mark.parametrize("name", PARTS)
def test_parts_are_as_big_as_the_program_has_them(name):
    _, *both = pictures(FINE / f"{name}.COORDINATES")
    theirs, ours = (picture.getbbox() for picture in both)
    assert ours == pytest.approx(theirs, abs=14)


def test_the_colours_are_the_ones_on_its_screen():
    places = {"floorrect": (300, 300), "w35": (300, 247), "wiring": (300, 246)}
    for name, place in places.items():
        with Image.open(FINE / f"{name}.png") as picture:
            x, y = place
            seen = {picture.convert("RGB").getpixel((x, y + off)) for off in range(-3, 4)}
        (item, *_) = oldcad.read(FINE / f"{name}.COORDINATES").objects
        (shape,) = item.shapes
        # They're a little lighter in the picture, which was resized.
        rgb = (getattr(shape, "fill", None) or shape.pen).colour.rgb
        assert min(math.dist(rgb, colour) for colour in seen) < 25, name
