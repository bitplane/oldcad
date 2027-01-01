"""Our pictures against DeltaCad's window with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.model.shapes import Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "deltacad"
# What's drawn on in pictures of the whole program, by their size.
WINDOWS = {(1100, 800): (2, 89, 1083, 744), (1024, 768): (2, 89, 1007, 712)}
NEAR = 7  # pixels across that a line can be off in, as each has its own way to round

# How many pixels can have nothing like them near by: ours first and then the program's. Its pixels aren't square, which
# only matters for things that are a fixed size on paper, and its lines get wider close up.
SHOWN = {
    "DOWNLINE": (0, 0),
    "ELLARC": (0, 0),
    "ELLROFF": (0, 5),
    "LINEBOX": (0, 0),
    "PENTAGON": (0, 0),
    "RECTFILL": (0, 0),
    "SPLCLOSE": (0, 0),
    "SPLINE": (0, 0),
    "fine/ARC-CLOCKWISE": (0, 0),
    "fine/ARROW-FALLING": (40, 30),
    "fine/CIRCLE-FILLED": (0, 0),
    "fine/ELLIPSE-135": (0, 0),
    "fine/FILLET": (0, 0),
    "fine/GROUP-MIRRORED": (0, 20),
    "fine/GROUP-NESTED": (0, 0),
    "fine/LAYER-OFF": (0, 0),
    "fine/PARALLELOGRAM": (0, 0),
    "fine/POLYGON-FILLED": (0, 0),
    "fine/RECTANGLE-HOLE": (0, 0),
    "fine/STYLE-BREAK": (80, 40),
    "fine/STYLE-CENTER": (0, 0),
    "fine/STYLE-CUTTING": (0, 0),
    "fine/STYLE-DOUBLE-ARROW": (60, 50),
    "fine/STYLE-HIDDEN": (40, 60),
    "fine/STYLE-PHANTOM": (0, 0),
    "fine/STYLE-STITCH": (20, 40),
    "fine/ZORDER": (0, 0),
}


def ink(picture):
    """What isn't white in a picture, without the margins."""
    level = ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 100))
    return level.crop(level.getbbox())


def screen(name):
    path = DATA / "pictures" / f"{name}.DC.png"
    if name.startswith("fine/"):
        path = DATA / "fine" / "pictures" / f"{name[5:].lower()}.png"
    with Image.open(path) as picture:
        return ink(picture.crop(WINDOWS.get(picture.size)))


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_program(name):
    theirs = screen(name)
    ours, *_ = raster.draw(oldcad.read(DATA / f"{name}.DC"), (1100, 1100))
    ours = ink(ours).resize(theirs.size).point(lambda level: 255 * (level > 100))
    lost = missing(ours, theirs), missing(theirs, ours)
    assert all(count <= most for count, most in zip(lost, SHOWN[name], strict=True)), lost


def test_the_label_of_a_dimension_stays_level_in_a_turned_group():
    texts = [found.shape for found in oldcad.read(DATA / "GRPXFORM.DC").walk() if isinstance(found.shape, Text)]
    assert [text.text for text in texts] == ["4.00", "4.00"]
    assert [text.angle for text in texts] == [0, 0] and not any(text.mirrored for text in texts)
    assert texts[1].height == pytest.approx(0.8 * texts[0].height)
