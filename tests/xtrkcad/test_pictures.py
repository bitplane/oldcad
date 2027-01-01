"""Our pictures against the program's own prints."""

import io
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.shared import raster

MINE = Path(__file__).parents[1] / "data" / "xtrkcad"
PRINTS = sorted((MINE / "fine" / "prints").glob("*.png"))
CORNER = 36, 316  # pixels from the top left of a print to the corner of the room
DPI = 5
# How many dark pixels can have none next to them in the other picture: ours first and then the program's. It cuts off
# the fractions of a pixel, letters this small are only specks, and it has nothing for a line without a length.
APART = {
    "crossing-8deg": (4, 0),
    "line-zero-length": (4, 0),
    "many-objects": (0, 120),  # of 4790
    "mixed": (15, 10),
    "structure-tree": (12, 3),
    "structure-tree-turned": (8, 1),
    "structure-two-trees": (20, 4),
    "text-accents": (6, 11),
    "text-long": (34, 0),
    "text-quotes": (3, 1),
    "track-join-broad": (61, 2),
    "track-join-noease": (95, 10),
    "track-join-sharp": (62, 1),
    "track-scurve-easement": (3, 0),
}


def dark(picture):
    return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 60))


def ours(drawing, size, dpi, down=0):
    frame = raster.frame(drawing)
    frame.box = 0, -down / dpi, size[0] / dpi, (size[1] - down) / dpi
    return dark(raster.render(drawing, size, (dpi / 25.4, dpi / 25.4), 25.4 / dpi, frame))


def alone(one, other, reach=1):
    """How many pixels have none next to them in the other picture, or a bit further away."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(2 * reach + 1))).histogram()[255]


@pytest.mark.parametrize("path", PRINTS, ids=lambda path: path.stem)
def test_looks_like_the_print(path):
    drawing = oldcad.read(path.parents[1] / f"{path.stem}.xtc")
    for item in drawing.objects:
        item.drawn = None  # as a track is only one line when it's this small
    wide, high = (round(length * DPI) for length in drawing.source.room)
    with Image.open(path) as picture:
        bottom = picture.height - (379 - CORNER[1])
        theirs = picture.convert("RGB").crop((CORNER[0], bottom - high, CORNER[0] + wide, bottom))
    # The edge of the room has marks on it.
    edge = 2, 2, wide - 2, high - 2
    one, other = ours(drawing, (wide, high), DPI).crop(edge), dark(theirs).crop(edge)
    most = APART.get(path.stem, (2, 2))
    assert alone(one, other) <= most[0] + 2
    assert alone(other, one) <= most[1] + 2


def test_creamery():
    """At 20 dots to an inch, where the letters can be read."""
    data = (MINE / "CREAMERY.BMP").read_bytes().replace(b"\r\n", b"\n")
    theirs = dark(Image.open(io.BytesIO(data)))
    one = ours(oldcad.read(MINE / "CREAMERY.XTC"), theirs.size, 20, 2.5)
    texts = [item.source for item in oldcad.read(MINE / "CREAMERY.XTC").objects if item.kind == "text"]
    for picture in (one, theirs):
        # The letters are from another font, and its long words end somewhere else.
        for text in texts:
            x, y = (round(text[name] * 20) for name in ("x", "y"))
            picture.paste(0, (x - 2, theirs.height - y - 50, x + 570, theirs.height - y + 5))
    assert theirs.histogram()[255] > 5000
    # Each rail is on a whole pixel, so they can be 8 apart and not 7.
    assert alone(one, theirs, 2) < 20
    assert alone(theirs, one, 2) < 60  # as it has two lines across an end that's free
