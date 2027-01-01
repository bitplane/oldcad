"""Our pictures against the program's own prints."""

import io
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad import raster

MINE = Path(__file__).parents[1] / "data" / "xtrkcad"
PRINTS = sorted((MINE / "fine" / "prints").glob("*.png"))
CORNER = 36, 316  # pixels from the top left of a print to the corner of the room
DPI = 5
LETTERS = "text", "mixed"  # drawn with another font, a few pixels high


def dark(picture):
    return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 60))


def ours(drawing, size, dpi):
    frame = raster.frame(drawing)
    frame.box = 0, 0, size[0] / dpi, size[1] / dpi
    return dark(raster.render(drawing, size, (dpi / 25.4, dpi / 25.4), 25.4 / dpi, frame))


def alone(one, other):
    """How many pixels have none next to them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("path", PRINTS, ids=lambda path: path.stem)
def test_looks_like_the_print(path):
    drawing = oldcad.read(path.parents[1] / f"{path.stem}.xtc")
    wide, high = (round(length * DPI) for length in drawing.source.room)
    with Image.open(path) as picture:
        bottom = picture.height - (379 - CORNER[1])
        theirs = picture.convert("RGB").crop((CORNER[0], bottom - high, CORNER[0] + wide, bottom))
    # The edge of the room has marks on it.
    edge = 2, 2, wide - 2, high - 2
    one, other = ours(drawing, (wide, high), DPI).crop(edge), dark(theirs).crop(edge)
    most = 12 if path.stem.startswith(LETTERS) else 2
    assert alone(one, other) <= most
    assert alone(other, one) <= most


def test_creamery():
    """At 20 dots to an inch, where the letters can be read."""
    data = (MINE / "CREAMERY.BMP").read_bytes().replace(b"\r\n", b"\n")
    theirs = dark(Image.open(io.BytesIO(data)))
    one = ours(oldcad.read(MINE / "CREAMERY.XTC"), theirs.size, 20)
    assert theirs.histogram()[255] > 5000
    assert alone(one, theirs) < 200
    assert alone(theirs, one) < 200
