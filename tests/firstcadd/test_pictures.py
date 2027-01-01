"""Our pictures against First CADD's screen with the same drawings."""

import math
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Marker, Reference
from oldcad.shared import curves, raster

DATA = Path(__file__).parents[1] / "data" / "first-cadd-atari"
PART = 0, 20, 534, 347  # of the screen, without the menu and what's written above and below the drawing
SIZE = PART[2] - PART[0], PART[3] - PART[1]
USUAL = 100, 10  # how many pixels can have nothing like them near by: ours first, and then the program's
# These have the pointer in them, or the top line hides too much, or their dashed lines are solid until they're redrawn.
WITHOUT = "LCHANGE", "LTYPE5", "TEXTROT", "TXLONG", "WCHANGE", "WSTRETCH", "MEMSRC"
# The screen has the line type of a copy, and we have that of what's in it, as the program's printer does.
PRINTED = {"CPLG": (10, 0), "MEMATTR": (0, 20)}


def pictures():
    for path in sorted(DATA.rglob("*.DWG")):
        for picture in (path.with_suffix(".png"), path.parent / "pictures" / f"{path.stem}.png"):
            if picture.exists() and path.stem not in WITHOUT:
                yield pytest.param(path, picture, id=path.stem)


def extent(drawing):
    points = []
    for seen in drawing.walk():
        assert not isinstance(seen.shape, (Marker, Reference))
        found = [point for line in curves.strokes(seen.shape, 0.001) for point in line]
        points += [seen.place.point(point) for point in found] if seen.place else found
    xs, ys = zip(*points, strict=True)
    return tuple(value * UNITS[drawing.unit] for value in (min(xs), min(ys), max(xs), max(ys)))


def ours(drawing, box):
    """A picture where the drawing goes from the same left edge to the same right one, or is as tall."""
    left, low, right, high = extent(drawing)
    wide, tall = box[2] - 1 - box[0], box[3] - 1 - box[1]
    # Its top can be behind the line at the top of the screen.
    across = right > left and (box[1] == 0 or wide >= tall)
    size = wide / (right - left) if across else tall / (high - low)
    left, high = left - (box[0] + 0.5) / size, low + (box[3] - 0.5) / size
    frame = raster.frame(drawing)
    frame = raster.Frame((left, high - SIZE[1] / size, left + SIZE[0] / size, high), frame.turn, frame.solid, 0, 1)
    return raster.render(drawing, SIZE, (size, size), 1 / size, frame)


def ink(picture, lightest=128):
    return picture.convert("L").point(lambda level: 255 * (level < lightest))


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize(("path", "picture"), list(pictures()))
def test_a_picture_is_like_the_screen(path, picture):
    with Image.open(picture) as screen:
        theirs = ink(screen).crop(PART)
    drawing = oldcad.read(path)
    box = theirs.getbbox()
    if not box:
        assert not drawing.objects
        return
    mine = ink(ours(drawing, box), 250)
    lost = missing(mine, theirs), missing(theirs, mine)
    most = PRINTED.get(path.stem, USUAL)
    assert lost[0] <= most[0] and lost[1] <= most[1], lost


def test_colours():
    """The numbers of the colours that a colour monitor shows, as seen with a line of each."""
    for name, rgb in (("LINECOL", (255, 0, 0)), ("fine/COL3", (0, 255, 0)), ("fine/COL15", (170, 0, 170))):
        drawing = oldcad.read(DATA / f"{name}.DWG")
        (seen,) = drawing.walk()
        assert drawing.rgb(seen.shape.pen.colour) == rgb


def test_dashes():
    """Line type 2 has dashes of 12 dots and gaps of 4."""
    drawing = oldcad.read(DATA / "LINETYPE.DWG")
    (seen,) = drawing.walk()
    assert seen.shape.pen.dots == (12, 4)
    with Image.open(DATA / "LINETYPE.png") as screen:
        row = ink(screen).crop((146, 262, 292, 263)).tobytes()
    dashes = [len(dash) for dash in row.split(b"\0") if dash]
    gaps = [len(gap) for gap in row.split(b"\xff") if gap]
    assert set(dashes[1:-1]) == {12} and set(gaps[1:-1]) == {4}, (dashes, gaps)
    assert math.isclose(len(row), 146)
