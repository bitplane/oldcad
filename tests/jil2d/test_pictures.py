"""Our pictures against the screens of JIL2D."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import oldcad
from oldcad.model.drawing import UNITS
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data/jil2d"
SIZE, WINDOW = (640, 400), (2, 21, 542, 347)
WORDS = 0, 0, 200, 57  # where the program says how big everything is
MIDDLE = 272, 183.5  # of the window
DOTS = 76.2  # in an inch on the screen, without any zoom
WRONG = 0.65  # pixels in a thousand that can be different. Lines that are chosen are dashed on a few of the screens
# The place in the middle of the window, and how much it was zoomed.
VIEWS = """
fine/ARC0M 2.003 2 0.7995
fine/ARC0P 1.997 2.008 0.7995
fine/ARC3UP 1.992 2.024 0.7995
fine/ARCQ90M 1.999 2.016 0.7995
fine/ARCQ90P 1.992 2.008 0.7995
fine/BIG 100001.99 200000.995 1.353
fine/CIRC2PT 1.992 2.008 0.7995
fine/CIRC3PT 1.992 2.008 0.7995
fine/CIRCNEG -2.5 -1.5 1.599
fine/DIMBASE 3 2.504 0.902
fine/DIMBELOW 3 1.496 0.902
fine/DIMDUAL 2.993 2.511 0.902
fine/DIMFRAC 2.993 2.504 0.902
fine/DIMFREE 3 2.504 0.902
fine/DIMFTIN 3 2.504 0.902
fine/DIMINCH 2.993 2.504 0.902
fine/DIMMM 3 2.504 0.902
fine/DIMOVR 3 2.504 0.902
fine/DIMPRZ1 2.993 2.504 0.902
fine/DIMPRZ3 2.993 2.504 0.902
fine/DIMSCL2 3 2.504 0.902
fine/ELLIPSE0 2 2 0.7995
fine/ELLPART 2.013 2.016 0.7995
fine/FIGANG45 1.986 2.002 0.7995
fine/FIGEXPL 1.99 2.016 0.7995
fine/FIGONE 1.991 2.008 0.7995
fine/FIGSC3 1.99 2.016 0.7995
fine/FIGSCALE 1.991 2.016 0.7995
fine/FIGTWO 2.008 2.008 0.7995
fine/FRAC 1.731 0.847 1.91915
fine/HATANG0 2.492 1.996 1.599
fine/HATHOLE 2.496 2.004 1.599
fine/HATHOLE2 2.492 1.996 1.599
fine/HATIRON 2.492 1.996 1.599
fine/HATSP05 2.492 1.996 1.599
fine/HATSTEEL 2.5 2.004 1.599
fine/LAYHIDE 2.985 2 1.353
fine/LAYTWO 2.985 2 1.353
fine/LINE 2.971 1.985 1.353
fine/LINE31K 2.971 1.985 1.353
fine/LINEL255 2.971 1.985 1.353
fine/LINELAY1 2.971 1.985 1.353
fine/LINESTY4 3.039 2.019 1.353
fine/LONG300 2.997 -0.007 0.902
fine/MIXED 3.489 1.764 0.581455
fine/MYFIG 1.983 1.996 0.7995
fine/MYFIGTWO 1.984 2.008 0.7995
fine/MYNEST 2.009 1.989 0.7995
fine/NEG -3.029 -2.015 1.353
fine/OPBASE 3.99 2.475 0.6396
fine/OPCOPY 3.992 2.479 0.6396
fine/OPDELLN 2.985 2 1.353
fine/OPDELPT 3.99 2.467 0.6396
fine/OPMIRROR 3.999 2.475 0.6396
fine/OPMOVE 4 2.49 0.6396
fine/OPREV 3.99 2.475 0.6396
fine/OPROT90 2.993 2.482 0.6396
fine/OPSCALE2 3.995 2.472 0.6396
fine/SLOT 2 1.506 1.066
fine/SQUARE 2.492 1.996 1.599
fine/TRICLOSE 2.492 2.008 1.599
fine/TRIOPEN 2.492 1.992 1.599
fine/TXT 2.501 1.507 1.066
fine/TXTA90 2.494 1.504 1.066
fine/TXTACC 2.501 1.507 1.066
fine/TXTAM45 2.494 1.499 1.066
fine/TXTEMPTY 2.499 1.5 1.066
fine/TXTH05 2.506 1.509 1.066
fine/TXTJ00 2.493 1.505 1.066
fine/TXTJ11 1.498 1.002 1.0824
fine/TXTLONG 13.987 1.023 0.193286
ANGULAR 2.49 3.495 1.37845
BALLOON 3.539 2.16 0.680451
DIAMIN 3.663 4.259 0.689223
ELLIPSE 4 3.005 1.35971
FILLET 2.5 3.49 1.37845
LABEL 3.495 2.01 1.3609
POLYGON 4.191 3.006 1.08704
RADIN 3.669 4.259 0.689223
RADPAIR 5.972 4.39 0.412394
ROTATED 3.039 3.004 0.850564
TOLDIM 3.031 2.631 0.850564
"""
FOUND = [(name, *map(float, numbers)) for name, *numbers in map(str.split, VIEWS.strip().split("\n"))]


def without_grid(picture):
    """A screen without single dots, which are the grid, and without the words in the corner."""
    picture = picture.convert("L").point(lambda light: 255 * (light > 127))
    ImageDraw.Draw(picture).rectangle(WORDS, 255)
    black = ImageChops.invert(picture)
    beside = black.filter(ImageFilter.Kernel((3, 3), [1, 1, 1, 1, 0, 1, 1, 1, 1], 8))
    alone = ImageChops.multiply(black, beside.point(lambda light: 255 * (light == 0)))
    return ImageChops.lighter(picture, alone).crop(WINDOW)


def libraries(name):
    """The library with the figures of some of the drawings, and the figures beside them."""
    path = DATA / "fine" / ("MY.LIB" if name == "*.lib" else name.upper())
    return path.read_bytes() if path.exists() else None


@pytest.mark.parametrize(("name", "x", "y", "zoom"), FOUND, ids=[name for name, *_ in FOUND])
def test_a_picture_is_like_the_screen(name, x, y, zoom):
    path = DATA / f"{name}.DWG"
    picture = path.parent / "pictures" / f"{path.stem}.png"
    with Image.open(picture if picture.exists() else picture.with_name(f"{path.name}.png")) as image:
        theirs = without_grid(image)
    drawing = oldcad.read(path.read_bytes(), beside=libraries)
    unit = UNITS[drawing.unit]
    dots = DOTS * zoom / unit
    left, top = x * unit - MIDDLE[0] / dots, y * unit + MIDDLE[1] / dots
    frame = raster.Frame((left, top - SIZE[1] / dots, left + SIZE[0] / dots, top))
    ours = without_grid(raster.render(drawing, SIZE, (dots,) * 2, 1 / dots, frame))
    assert wrong_pixels(ours, theirs) <= WRONG
