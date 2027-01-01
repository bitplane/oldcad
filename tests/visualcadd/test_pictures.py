"""Our pictures against the program's screen, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.model.shapes import Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "visual-cadd" / "fine"
WINDOW = 1230, 784  # of the picture, without the scroll bars
INCH = 98.4  # pixels
LEFT, BOTTOM = -26 / INCH, 4 - (784 - 394) / INCH  # where the corner of the window is in the drawing

# How many pixels can have nothing like them near by: ours first and then the program's.
SHOWN = {
    "BASE": (3, 3),
    "COLOR1": (3, 3),
    "COLOR255": (3, 3),
    "LINEMM": (3, 3),
    "CIRC2P": (3, 3),
    "ARC0": (3, 3),
    "ARC2P": (3, 3),
    "ELLARC2": (20, 20),
    "ELLROT": (20, 20),
    "RECT3P": (3, 3),
    "POLY": (3, 3),
    "BEZCONT": (20, 20),
    "FILL": (3, 3),
    "FILLISL": (3, 3),
    "HATCH": (3, 3),
    "HATCH45": (3, 3),
    "HATCHS6": (3, 3),
    "HATCHSQ": (3, 3),
    "LAYHID2": (3, 3),
    "LAYSHO2": (3, 3),
    "LTYPE1": (40, 40),  # the dashes start a little further along
    "SYMNEST": (3, 3),
    "SYMROT90": (3, 3),
    "SYMSCALE": (3, 3),
    "SYMMIRR": (3, 3),
    "SYMTWICE": (3, 3),
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def bright(picture):
    red, green, blue = picture.split()
    return ImageChops.lighter(ImageChops.lighter(red, green), blue).point(lambda level: 255 * (level > 60))


def ours_and_theirs(name):
    drawing = oldcad.read(DATA / f"{name}.VCD")
    zoom = INCH / 25.4
    frame = raster.frame(drawing)
    left, bottom = LEFT * 25.4, BOTTOM * 25.4
    frame.box = left, bottom, left + WINDOW[0] / zoom, bottom + WINDOW[1] / zoom
    frame.paper = 1
    ours = raster.render(drawing, WINDOW, (zoom, zoom), 1 / zoom, frame)
    with Image.open(DATA / "pictures" / f"{name}.png") as picture:
        return ours.convert("RGB"), picture.convert("RGB").crop((0, 0, *WINDOW))


def alone(one, other):
    """How many bright pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    pictures = ours_and_theirs(name)
    ours, theirs = map(bright, pictures)
    counts = alone(ours, theirs), alone(theirs, ours)
    assert theirs.getbbox()
    assert all(count <= most for count, most in zip(counts, SHOWN[name], strict=True)), counts


@pytest.mark.parametrize("name", ["BASE", "COLOR1", "COLOR3", "COLOR255", "FILL", "HATCH", "SYMBOL"])
def test_the_same_colours(name):
    ours, theirs = (
        {colour for _, colour in picture.getcolors(WINDOW[0] * WINDOW[1])} for picture in ours_and_theirs(name)
    )
    assert ours == theirs


@pytest.mark.parametrize(
    "name", ["TEXTABC", "TEXTH2", "TEXTR90", "TEXTASP", "TEXTCSPC", "TEXTCENT", "TEXTRGHT", "TEXTSPC"]
)
def test_where_letters_are(name):
    """The program's letters are outlines of another shape, but they're in the same place and as big."""
    assert any(isinstance(seen.shape, Text) for seen in oldcad.read(DATA / f"{name}.VCD").walk())
    boxes = [bright(picture).getbbox() for picture in ours_and_theirs(name)]
    assert all(abs(a - b) <= 16 for a, b in zip(*boxes, strict=True)), boxes
