"""Our pictures against Generic CADD's screen, and against the DXF files that Autodesk's Landscape made of its own."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.formats.genericcadd import document as raw
from oldcad.formats.genericcadd.convert import unit_of
from oldcad.model.drawing import UNITS
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
SCREENS = [
    (path.parents[1] / f"{path.stem}.GCD", path)
    for path in sorted(DATA.glob("generic-cadd/objects/pictures/*.png"))
    if (path.parents[1] / f"{path.stem}.GCD").exists()
]
LANDSCAPES = sorted(path for path in DATA.glob("autodesk-landscape/**/*.GCD") if path.with_suffix(".DXF").exists())
# Where the drawing is on the screen, and how much of that it takes up. Its dots are a bit wider than they're high.
WINDOW, FITS, ROOM, TALL = (1, 17, 535, 429), 0.95, (536.8, 415.8), 0.97
# How many pixels in a thousand can be different: where the crosshair is, and a bit more.
WRONG = 1.4
# A single line is a dot higher, and dashes start with half a one. A fill and a hatch are a dot wider.
OTHERS = {
    "BROKEN": 2.4, "EXTENDED": 2.4, "TRIMMED": 1.8, "FILL": 5.2, "HATCH": 5, "LINE": 2.9, "LINECOL": 2.9, "LINELAY": 2.9,
    "LAYNAME": 2.9, "LINETYPE": 2.2, "LINEWID": 5.2,
}  # fmt: skip
# The DXF has other letters, and no filled areas.
ONLY_LINES = [
    path
    for path in LANDSCAPES
    if not {one.kind for one in raw.Document.parse(path.read_bytes()).records}
    & {raw.TEXT, raw.PLACED_LETTER, raw.FILL, raw.LINEAR}
]


def test_there_are_pictures():
    assert len(SCREENS) == 50 and len(ONLY_LINES) > 50


@pytest.mark.parametrize(("path", "screen"), SCREENS, ids=lambda value: value.stem)
def test_a_picture_is_like_the_screen(path, screen):
    with Image.open(screen) as picture:
        theirs = picture.convert("L").crop(WINDOW)
    drawing = oldcad.read(path)
    size, millimetre = unit_of(drawing.source)[1], UNITS[drawing.unit]
    left, right, bottom, top = (drawing.source.setting(raw.BOX + 4 * number) * size for number in range(4))
    scale = min(FITS * ROOM[0] / (right - left or 1e-9), FITS * ROOM[1] / TALL / (top - bottom or 1e-9)) / millimetre
    dots = scale, scale * TALL
    middle = (left + right) / 2 * millimetre, (bottom + top) / 2 * millimetre
    wide, high = (pixels / dot / 2 for pixels, dot in zip(theirs.size, dots, strict=True))
    box = middle[0] - wide, middle[1] - high, middle[0] + wide, middle[1] + high
    ours = raster.render(drawing, theirs.size, dots, 1 / scale, raster.Frame(box))
    assert wrong_pixels(ours.convert("L"), theirs, 90) <= OTHERS.get(path.stem, WRONG)


@pytest.mark.parametrize("path", ONLY_LINES, ids=lambda path: path.stem)
def test_a_picture_is_like_the_dxf(path):
    """Hatching, components and their dashes are single lines there."""
    drawing, other = oldcad.read(path), oldcad.read(path.with_suffix(".DXF"))
    frame = raster.frame(other)
    scale = 400 / max(frame.millimetres)
    size = tuple(max(1, int(length * scale)) for length in frame.millimetres)
    pictures = [
        raster.render(one, size, (scale / unit,) * 2, unit / scale, raster.Frame(tuple(v * unit for v in frame.box)))
        for one, unit in ((drawing, UNITS["in"]), (other, 1))
    ]
    ours, theirs = (picture.convert("L").point(lambda light: 255 * (light > 6)) for picture in pictures)
    assert wrong_pixels(ours, theirs, 90) <= 4
