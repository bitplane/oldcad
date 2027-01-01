"""Our pictures against the program's screen, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.formats.magnificad import tables
from oldcad.model.drawing import Drawing, Object
from oldcad.model.shapes import Area, Text
from oldcad.shared import raster
from tests.pictures import wrong_pixels

FINE = Path(__file__).parents[1] / "data" / "magnificad" / "fine"
CORNER = 67.5, 574  # where the bottom left of the work area is on the pictures
ZOOM = 1.335  # of their pixels to one on the Amiga's screen, which is a millimetre
WINDOW = 70, 110, 810, 555  # what's inside the work area, above the pointer
NAMES = [
    "arc",
    "arc90",
    "carc",
    "carc180",
    "circle",
    "colors",
    "copied",
    "ellipse",
    "ellipse-rotated",
    "grouped-nested",
    "layer-hidden",
    "layers-two",
    "lweights",
    "many",
    "order-back",
    "pcurve",
    "pform6",
    "pline",
    "plinec",
    "point",
    "rect",
    "rect3",
    "rotated",
    "scale-nan",
    "symbol-grouped",
    "symbol-moved",
    "symbol-once",
    "symbol-parts",
    "symbol-twice",
]

# The program's patterns, from its screen: 16 rows of 16 dots each, from the top left.
TILES = {
    1: "FFFF" * 16,
    2: "1111222244448888" * 4,
    3: "2222111188884444" * 4,
    4: "00000000FFFF0000" * 4,
    5: "8100020404888850502020505088890000000000024444282810102828444480",
    6: "202020202020202020202020FFFF2020" * 2,
    7: "0018001860006300033000306000600C018C0180180018060006006030603000",
    8: "5555AAAA" * 8,
    9: "01010202040408081010202040408080" * 2,
    10: "02020101808040402020101008080404" * 2,
    11: "8888" * 16,
    12: "0010" * 6 + "FFFF" + "0800" * 7 + "FFFF" + "0010",
    13: "EEEEDDDDBBBB7777" * 4,
    14: "01018282444428281010282844448282" * 2,
    15: "0101028204458828501020204040808001018282444428281010202040408080",
}


def ours(name):
    drawing = oldcad.read(FINE / f"{name}.cd2")
    for item in drawing.everything():
        # The letters are another font, so they're not compared.
        item.shapes = [shape for shape in item.shapes if not isinstance(shape, Text)]
    with Image.open(FINE / "pictures" / f"{name}.png") as picture:
        size = picture.size
    frame = raster.frame(drawing)
    left, bottom = -CORNER[0] / ZOOM, -(size[1] - CORNER[1]) / ZOOM
    frame.box = left, bottom, left + size[0] / ZOOM, bottom + size[1] / ZOOM
    return ink(raster.render(drawing, size, (ZOOM, ZOOM), 1, frame))


def ink(picture):
    """Black where there's any colour, as the recordings made some of them yellow."""
    red, green, blue = picture.convert("RGB").split()
    darkest = ImageChops.darker(ImageChops.darker(red, green), blue)
    return darkest.point(lambda level: 255 * (level > 230)).crop(WINDOW)


@pytest.mark.parametrize("name", NAMES)
def test_matches_the_screen(name):
    with Image.open(FINE / "pictures" / f"{name}.png") as picture:
        theirs = ink(picture)
    mine = ours(name)
    if name != "scale-nan":
        assert mine.histogram()[0] > 5
    # The palest of the colours has gaps in the recording.
    assert wrong_pixels(mine, theirs, reach=2) <= (0.2 if name == "colors" else 0)


@pytest.mark.parametrize("number", TILES)
def test_patterns_are_like_the_ones_on_the_screen(number, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    fill = tables.fill(oldcad.formats.magnificad.document.Element(2, colour=tables.BLACK, fill=number))
    size = 4 * tables.TILE
    area = Area([[(-size, -size), (2 * size, -size), (2 * size, 2 * size), (-size, 2 * size)]], fill)
    frame = raster.Frame((0, 0, size, size), paper=1 / tables.PIXEL)
    drawing = Drawing("", [Object(1, "", shapes=[area])], "mm")
    picture = (
        raster.render(drawing, (size, size), (1, 1), 1, frame).convert("L").point(lambda level: 255 * (level > 128))
    )
    rows = [int(TILES[number][at : at + 4], 16) for at in range(0, 64, 4)]
    tile = Image.new("L", (size, size), 255)
    for y in range(size):
        for x in range(size):
            if rows[y % 16] >> (15 - x % 16) & 1:
                tile.putpixel((x, y), 0)
    # They don't start from the same place, as the program's are fixed to the screen.
    places = [(x, y) for x in range(16) for y in range(16)]
    wrong = min(
        ImageChops.difference(ImageChops.offset(picture, *place), tile).histogram()[255] / size**2 for place in places
    )
    assert wrong < 0.17
