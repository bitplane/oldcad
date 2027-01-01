"""Our pictures against the program's window, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "macdraft-1" / "fine"
SCALE = 72 / 25.4  # pixels to a millimetre
PAGE = 36, 18  # where the sheet starts in the window
SHEET = 38, 20, 608, 436  # what can be seen of it
# How many of our dark pixels can be away from any of theirs. Where a pattern starts isn't in the file.
SHOWN = {
    "arc-across-zero": 0,
    "arc-black": 0,
    "circle-d-slant": 0,
    "dim-slant": 20,
    "dim-upright": 3,
    "everything": 1050,  # its bold title has wider letters here
    "group-rotated": 0,
    "ink-none": 0,
    "line-w4": 10,
    "line-arrow-both": 0,
    "mirrored-turn": 0,
    "polygon-crossed-black": 0,
    "rect-w6-inside": 16,
    "rect-w6-outside": 0,
    "rrect-c": 0,
    "scale-1to1-shapes": 1,
    "smooth-crossed": 20,
    "text-lines-center": 9,
    "turn-oval": 20,
    "turn-rrect": 0,
}


@pytest.mark.parametrize("name", SHOWN)
def test_pictures_are_like_the_programs(name):
    drawing = oldcad.read(FINE / f"{name}.mdft")
    with Image.open(FINE / "pictures" / f"{name}.png") as screen:
        theirs = screen.convert("L").crop(SHEET)
    with Image.open(FINE / "pictures" / "empty.png") as screen:
        grid = screen.convert("L").crop(SHEET).point(lambda level: 255 * (level < 128))
    size = tuple(round(length * SCALE) for length in drawing.millimetres)
    ours = Image.new("L", (theirs.width + PAGE[0] + 2, theirs.height + PAGE[1] + 2), 255)
    ours.paste(raster.render(drawing, size, (SCALE, SCALE), 1 / SCALE).convert("L"), PAGE)
    ours = ours.crop((*SHEET[:2], SHEET[0] + theirs.width, SHEET[1] + theirs.height))

    def far(one, other):
        """The dark pixels in one that have nothing dark next to them in the other."""
        near = other.point(lambda level: 255 * (level < 200)).filter(ImageFilter.MaxFilter(3))
        return ImageChops.subtract(one.point(lambda level: 255 * (level < 100)), near)

    assert far(ours, theirs).histogram()[255] <= SHOWN[name]
    # There are handles on what's selected, and the corners of a smoothed line are also shown.
    missing = ImageChops.subtract(far(theirs, ours), grid).histogram()[255]
    assert missing <= (300 if name == "smooth-crossed" else 130) + SHOWN[name]
