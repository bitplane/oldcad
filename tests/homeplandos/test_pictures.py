"""Our pictures against the screen of Home Plan with the same plans."""

from itertools import pairwise
from pathlib import Path

import pytest
from PIL import Image, ImageFilter

import oldcad
from oldcad.formats.homeplandos.convert import PAPER
from oldcad.model.shapes import Line, Lines
from oldcad.shared import raster
from tests.pictures import wrong_pixels

OURS = Path(__file__).parents[1] / "data" / "home-plan-dos"
NAMES = {path.stem: path.with_suffix(".png") for path in OURS.glob("*.pln")}
NAMES |= {path.stem: path.parent / "pictures" / f"{path.stem}.png" for path in (OURS / "fine").glob("*.pln")}
NAMES |= {f"written-{path.stem}": path.with_suffix(".png") for path in (OURS / "written").glob("*.pln")}
NAMES["metrdim"] = None  # it's in feet there, as the program was set to those
SHOWN = 640, 465  # dots of the screen, without the line at the bottom
CROSS = 320, 240
DPI = 72 / 25.4
MOST = 0.11  # pixels in a thousand. Nearly all of them are the program's arrow


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ink(image):
    """What's blue or black, without the red lines that follow the arrow on some."""
    red, _, _ = image.convert("RGB").split()
    return red.point(lambda value: 255 * (value < 128))


def ours(path):
    """A picture with a pixel to each dot of the program's screen."""
    drawing = oldcad.read(path)
    frame = raster.frame(drawing)
    wide, high = SHOWN
    frame.box = -0.5 / DPI, (0.5 - high) / DPI, (wide - 0.5) / DPI, 0.5 / DPI
    return raster.render(drawing, SHOWN, (DPI, DPI), 1 / DPI, frame)


@pytest.mark.parametrize("name", sorted(name for name, picture in NAMES.items() if picture))
def test_matches_the_screen(name):
    path = next(OURS.glob(f"**/{name.replace('written-', 'written/')}.pln"))
    with Image.open(NAMES[name]) as screen:
        theirs = ink(screen.convert("RGB").crop((0, 0, *SHOWN)))
    mine = ink(ours(path))
    if name.startswith("written-"):
        # The red lines that follow the arrow are over whatever is there.
        for across in ((CROSS[0], 0, CROSS[0] + 1, SHOWN[1]), (0, CROSS[1], SHOWN[0], CROSS[1] + 1)):
            theirs.paste(mine.crop(across), across)
    share = wrong_pixels(mine, theirs)
    print(f"{name}: {share:.2f} wrong in a thousand")
    assert share <= MOST


def test_matches_the_print():
    """The printer's picture is of the same plan at 1/8 inch to the foot. Only the letters have another size there."""
    with Image.open(OURS / "fine" / "pictures" / "all-print.png") as picture:
        theirs = picture.convert("L").point(lambda value: 255 * (value < 128))
    scale = (688 - 124) / 360  # from the left of the room to its right
    near = theirs.filter(ImageFilter.MaxFilter(5))
    seen = total = 0
    for found in oldcad.read(OURS / "fine" / "all.pln").walk():
        if not isinstance(found.shape, (Line, Lines)) or found.shape.pen.colour.rgb == PAPER:
            continue
        at = found.place.point if found.place else tuple
        lines = found.shape.lines if isinstance(found.shape, Lines) else [found.shape.points]
        for (x, y), (right, top) in (ends for line in lines for ends in pairwise([at(point)[:2] for point in line])):
            for step in range(21):
                across, up = x + (right - x) * step / 20, y + (top - y) * step / 20
                place = round(124 + (across - 79) * scale), round(104 + (-up - 66) * scale)
                seen += near.getpixel(place) > 0
                total += 1
    print(seen, total)
    assert total > 400
    assert seen / total > 0.97
