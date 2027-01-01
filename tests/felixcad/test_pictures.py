"""Our pictures against what FelixCAD showed for the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "felixcad-31b" / "fine"
PICTURES = DATA / "pictures"
ZOOMED = {"hide-result", "line-large", "line-small", "view-iso"}  # which show another part of the drawing
NAMES = sorted(path.stem for path in PICTURES.glob("*.png") if path.stem not in ZOOMED)
SCALE, ON_LAYOUT = 68.67, 66  # pixels to the unit
LEFT, BASE = 87.7, 714.4  # where 0,0 is
BOX = 92, 100, 1018, 710  # the inside of the window
# How many pixels in a thousand can be wrong. The program's own letters are thin, and ours aren't.
MOST = {
    "text-aligned": 13,
    "text-codes": 7,
    "text-fit": 7,
    "text-two-lines": 7.5,
    "text-wide2": 7.5,
    "circle-ucs": 2.5,  # a line of it is under the crosshairs
    "ring-disc": 1.5,
    "face2d": 1.2,  # so is the middle of these
    "face2d-thick": 1.2,
    "xref": 0.5,  # we don't have the other file
    "all": 0.5,
    "dim-hor-scale2": 0.5,
    "dim-style": 0.4,
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ours(name):
    drawing = oldcad.read(DATA / f"{name}.flx")
    frame = raster.frame(drawing)
    size = 1022, 738
    unit = 25.4 if drawing.sheet or drawing.unit == "in" else 1
    scale = (ON_LAYOUT if drawing.sheet else SCALE) / unit
    frame.box = -LEFT / scale, -(size[1] - BASE) / scale, (size[0] - LEFT) / scale, BASE / scale
    return raster.render(drawing, size, (scale, scale), 1 / scale, frame).convert("L").crop(BOX)


def theirs(name):
    """The screen, and where the crosshairs are on it."""
    with Image.open(PICTURES / f"{name}.png") as screen:
        image = screen.convert("RGB")
    pixels = image.load()
    left, top, right, bottom = BOX
    up = [x for x in range(left, right) if all(pixels[x, y][1] > pixels[x, y][0] + 60 for y in (103, 300, 500, 705))]
    along = [y for y in range(top, bottom) if all(pixels[x, y][0] > pixels[x, y][1] + 60 for x in (95, 400, 600, 1010))]
    return image.convert("L").crop(BOX), [x - left for x in up], [y - top for y in along]


@pytest.mark.parametrize("name", NAMES)
def test_matches_what_it_shows(name):
    screen, up, along = theirs(name)
    images = [ours(name), screen]
    for place, image in enumerate(images):
        draw = ImageDraw.Draw(image)
        for x in up:
            draw.rectangle((x - 1, 0, x + 1, image.height), 0)
        for y in along:
            draw.rectangle((0, y - 1, image.width, y + 1), 0)
        draw.rectangle((0, 540, 60, image.height), 0)  # the little axes in the corner
        images[place] = image.point(lambda level: 255 * (level > 20))
    share = wrong_pixels(*images)
    most = MOST.get(name, 4 if name.startswith("text") else 0.6 if name.startswith(("att", "dim")) else 0.2)
    print(f"{name}: {share:.2f} wrong in a thousand, {most} allowed")
    assert share <= most
