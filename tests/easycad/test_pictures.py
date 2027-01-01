"""Our pictures against what EasyCAD showed for the same drawings."""

import struct
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.formats.easycad import document as raw
from oldcad.model.drawing import UNITS
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "easycad" / "fine"
SIZE = 593, 412
SCREENFUL = 59.4  # dots that a pattern which is scaled to the view is long
# How many pixels in a thousand can be wrong. Our letters aren't the program's.
MOST = {
    "LSTW": 18,  # the round ends of its wide dashes make them longer
    "LSTV": 6,  # a pattern that ends with a dash starts a bit later
    "TEXT1": 34,  # there's no bold here
    "TJUST": 16,
    "DROT": 7,
    "DLN5": 5.5,
    "FSTY": 4,
}


@pytest.mark.parametrize("name", sorted(path.stem for path in (DATA / "screen").glob("*.png")))
def test_picture(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    drawing = oldcad.read(DATA / f"{name}.ECW")
    wide, high, x, y = struct.unpack_from("<4f", drawing.source.table(raw.VIEWS), 8 + 36)
    unit = UNITS[drawing.unit]
    scale = min(SIZE[0] / wide, SIZE[1] / high) / unit
    x, y, across, up = x * unit, y * unit, SIZE[0] / scale / 2, SIZE[1] / scale / 2
    frame = raster.frame(drawing)
    frame.turn, frame.box, frame.paper = None, (x - across, y - up, x + across, y + up), SCREENFUL / 25.4 / scale
    ours = raster.render(drawing, SIZE, (scale, scale), 1 / scale, frame).convert("L")
    with Image.open(DATA / "screen" / f"{name}.png") as screen:
        theirs = screen.convert("L").crop((0, 0, *SIZE))
    assert wrong_pixels(ours, theirs, 40) <= MOST.get(name, 3)
