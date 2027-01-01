"""Our pictures against MegaCAD's screen, which fits the box that's in the file."""

import struct
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.formats.megacad import document as raw
from oldcad.formats.megacad.convert import size
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "megacad"
SCREENS = [
    *((path, DATA / "screen" / f"{path.stem.lower()}.png") for path in sorted(DATA.glob("*.PRT"))),
    *((path, DATA / "fine" / "pictures" / f"{path.stem}.png") for path in sorted(DATA.glob("fine/*.PRT"))),
]
SHOWN = [pair for pair in SCREENS if pair[1].exists()]
# How many pixels in a thousand can be different. Dashes start somewhere else, and the grid is taken out of its screen.
WRONG = 0.6
MORE = {
    "BLOCKS": 1.4,  # letters of Windows
    "BUSH30": 1.7,
    "BUSH40": 1.7,
    "BUSHX2": 2.9,
    "FLANGE": 1.3,
    "PENS": 1.5,
    "SAMPLE": 2,
    "STYLES": 1.7,
    "hatch-angle45": 1.3,
    "hatch-base": 1.1,
    "hatch-patterns-4": 3,
    "hatch-patterns-5": 1.2,
    "hatch-patterns-7": 2.5,
    "hatch-scale3": 1.1,
    "many-objects": 4.3,
}
OFF = 1.5  # dots, from the middle of its screen to that of ours


def without_grid(picture):
    """Black and white, and without the dots that have nothing next to them."""
    picture = picture.convert("L").point(lambda value: 255 if value > 20 else 0)
    dots, (wide, high) = picture.load(), picture.size
    alone = [
        (x, y)
        for y in range(high)
        for x in range(wide)
        if dots[x, y]
        and not any(
            dots[i, j]
            for i in range(max(0, x - 1), min(wide, x + 2))
            for j in range(max(0, y - 1), min(high, y + 2))
            if (i, j) != (x, y)
        )
    ]
    for place in alone:
        dots[place] = 0
    return picture


def test_there_are_pictures():
    assert len(SHOWN) == 103


@pytest.mark.parametrize(("path", "screen"), SHOWN, ids=lambda path: path.stem)
def test_a_picture_is_like_the_screen(path, screen):
    with Image.open(screen) as picture:
        theirs = without_grid(picture)
    data = path.read_bytes()
    drawing = oldcad.read(data)
    left, bottom, right, top = struct.unpack_from("<4d", data, raw.BOX)
    wide, high = theirs.size
    dots = min(wide / 1.1 / max(right - left, 1e-9), high / 1.1 / max(top - bottom, 1e-9))
    x, y = (left + right) / 2 + OFF / dots, (bottom + top) / 2 + OFF / dots
    # The box is in millimetres, as a frame is, unless the drawing has a unit that isn't known.
    real = 1 if drawing.unit else size(drawing.source)
    box = tuple(
        value * real for value in (x - wide / 2 / dots, y - high / 2 / dots, x + wide / 2 / dots, y + high / 2 / dots)
    )
    frame = raster.frame(drawing)
    ours = raster.render(
        drawing, theirs.size, (dots / real,) * 2, real / dots, raster.Frame(box, frame.turn, frame.solid)
    )
    ours = ours.convert("L").point(lambda value: 255 if value > 20 else 0)
    assert wrong_pixels(ours, theirs) <= MORE.get(path.stem, WRONG)
