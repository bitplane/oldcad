"""Our pictures against TurboDraw's screen with the same drawings, and the pictures that it writes."""

from functools import reduce
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "turbodraw"
UNIT = 25.4 / 400
SCREEN = 356 / 64 * UNIT, 457 / 64 * UNIT  # millimetres to a dot
TIFF = (170 / 64 * UNIT,) * 2
PART = 0, 1, 560, 349  # of the screen, without the line around it
MENU = 64  # dots, which most of the pictures don't have
USUAL = (
    16,
    75,
)  # how many pixels can have nothing like them near by: ours first, and then the program's with its pointer
# The program makes its arcs from a few lines, and they're up to three dots outside the circle.
ARCS = "ARC_A120", "ARC_A180", "ARC_A270", "ARC_FAR", "CV_DN", "CV_FLAT", "CV_UP", "HC_DIAG", "MGC_CIRC", "QC_BIG"
# These have only part of the screen in them, or a menu over the drawing.
WITHOUT = "TRYONE", "SYM1", "SYM2", "COLR", "ST_CURVE"
OTHER = {"ED_STYLE": (40, 80), "LTYPE4": (30, 60)}  # the program starts its dots again somewhere else


def pictures():
    for path in sorted(DATA.rglob("*.DRW")):
        if path.stem not in WITHOUT:
            yield pytest.param(path, id=path.stem)


def ours(drawing, size, dot):
    """A picture with the same dots as the program's, whose first is in the corner of what can be printed."""
    (across, down), (width, height) = dot, size
    left, low = (length * 25.4 for length in drawing.views[1].corner)
    top = drawing.millimetres[1] - low
    box = left - across / 2, top - (height - 0.5) * down, left + (width - 0.5) * across, top + down / 2
    return raster.render(drawing, size, (1 / across, 1 / down), (across + down) / 2, raster.Frame(box))


def ink(picture):
    """What isn't black."""
    return reduce(ImageChops.lighter, picture.convert("RGB").split()).point(lambda level: 255 * (level > 60))


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("path", list(pictures()))
def test_a_picture_is_like_the_screen(path):
    with Image.open(path.parent / "opened" / f"{path.stem}.png") as screen:
        left = MENU if screen.width == 640 else 0
        theirs = ink(screen.crop((left, 1, left + PART[2], 350))).crop((0, 0, PART[2], PART[3] - 1))
    mine = ink(ours(oldcad.read(path), (576, 350), SCREEN))
    # The first line of the screen is the edge of the drawing.
    mine = ImageChops.offset(mine, 0, 1).crop(PART)
    lost = missing(mine, theirs), missing(theirs, mine)
    most = (500, 300) if path.stem in ARCS else OTHER.get(path.stem, USUAL)
    assert all(count <= limit for count, limit in zip(lost, most, strict=True)), lost


@pytest.mark.parametrize(
    ("name", "dot", "most"),
    [("SHAPES.PCX", SCREEN, 0), ("SLED.PCX", SCREEN, 20), ("TRYONE.PCX", SCREEN, 0), ("TRYONE.TIF", TIFF, 0)],
)
def test_a_picture_is_like_the_one_that_the_program_writes(name, dot, most):
    with Image.open(DATA / name) as picture:
        theirs = ImageChops.invert(picture.convert("L"))
    mine = ink(ours(oldcad.read(DATA / f"{name[:-4]}.DRW"), theirs.size, dot))
    assert theirs.getbbox() == mine.getbbox()
    assert max(missing(mine, theirs), missing(theirs, mine)) <= most
