"""Our pictures against the program's screen, showing the same drawings."""

import struct
from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.model.drawing import UNITS
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "power-cadd" / "fine"
INCH = 51.2  # pixels, before it's zoomed
MIDDLE = 260.5, 232.5
# How many times bigger each one is shown, where nothing but a few pixels in a circle can be wrong.
SHOWN = {
    "A270": 2,
    "A90": 4,
    "AX0": 2,
    "BIG": 2**-14,
    "CHAIN": 1,
    "CIRC": 2,
    "COL15": 1,
    "EARC": 1,
    "EL30": 0.5,
    "ERARC": 1,
    "FILLET": 1,
    "FLAGMIR": 4,
    "FLAGROT": 4,
    "H45": 1,
    "HHOLE": 1,
    "HSOLID": 4,
    "LAYERS": 1,
    "LMAX": 1,
    "MANY": 0.5,
    "MBASE": 1,
    "SPL0": 1,
    "SPL7": 0.5,
    "SPLSL": 0.5,
    "STR2": 1,
    "SYMROT": 4,
}
# The same with texts, whose letters are only as long and as tall as the program's.
WRITTEN = {"T0": 2, "T2LINE": 2, "TFONT1": 2, "TITAL": 2, "TROT30": 2, "TSIZE1": 1, "TUNDL": 2}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def both(name, zoom):
    """The lines in our picture and on the screen, where the middle of the drawing is in the same place."""
    with Image.open(DATA / "pictures" / f"{name}.png") as screen:
        theirs = screen.convert("RGB").crop((2, 18, 523, 484))
    drawing = oldcad.read(DATA / f"{name}.DWG")
    boxes = [struct.unpack("<4f", entity.head[6:]) for entity in drawing.source.entities]
    low, high = ([pick(values) for values in zip(*boxes, strict=True)] for pick in (min, max))
    unit = UNITS[drawing.unit]
    x, y = (low[0] + high[2]) / 2 * unit, (low[1] + high[3]) / 2 * unit
    scale = INCH * zoom / 25.4
    frame = raster.frame(drawing)
    left, bottom = x - MIDDLE[0] / scale, y - (theirs.height - MIDDLE[1]) / scale
    frame.box = left, bottom, left + theirs.width / scale, bottom + theirs.height / scale
    ours = raster.render(drawing, theirs.size, (scale, scale), 1 / scale, frame)
    return ours, theirs


def ink(image):
    red, green, blue = image.split()
    return ImageChops.lighter(ImageChops.lighter(red, green), blue).point(lambda level: 255 * (level > 60))


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    ours, theirs = both(name, SHOWN[name])
    assert wrong_pixels(ink(ours), ink(theirs)) <= 0.06
    colours = [{colour for _, colour in image.getcolors()} for image in (ours, theirs)]
    assert colours[0] == colours[1]


@pytest.mark.parametrize("name", WRITTEN)
def test_texts_are_where_they_are_on_the_screen(name):
    ours, theirs = (ink(image).getbbox() for image in both(name, WRITTEN[name]))
    assert ours == pytest.approx(theirs, abs=14)  # the gap after a letter
