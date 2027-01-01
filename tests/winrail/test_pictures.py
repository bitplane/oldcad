"""Our pictures against the program's screen."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.shared import raster

PICTURES = Path(__file__).parents[1] / "data" / "winrail" / "fine" / "pictures"
ZOOM = 96 / 25.4  # pixels to a millimetre on the screen, where the plans are ten times smaller

# How many dark pixels can have none next to them in the other picture: ours first and then the program's.
# Its letters are smoothed, and from another font.
SHOWN = {
    "dim": (20, 35),
    "dim-flipped": (20, 20),
    "flex-left": (10, 10),
    "flex-right": (15, 40),
    "flex-straight": (5, 0),
    "graphic-bmp": (2, 2),
    "group-tracks": (0, 0),
    "line-diagonal": (0, 0),
    "line-layer1-hidden": (0, 0),
    "line-pad10": (0, 0),
    "line-w5": (0, 0),
    "many-lines": (25, 0),
    "parallel": (0, 0),
    "poly-mirrored": (0, 0),
    "ramp": (0, 0),
    "text": (25, 55),
    "text-rot30": (30, 60),
    "track-article-label": (5, 20),
    "track-curve-attached": (0, 0),
    "track-curve-rot30": (0, 0),
    "track-curved-turnout": (0, 0),
    "track-slip": (5, 0),
    "track-threeway": (5, 5),
    "track-turnout": (5, 0),
    "view-filled": (40, 0),
    "view-line": (0, 0),
    "view-no-fill": (60, 40),
    "view-no-sleepers": (0, 0),
}


def dark(picture):
    return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 60))


def theirs(name):
    with Image.open(PICTURES / f"{name}.png") as picture:
        return dark(picture)


def ours(name, size):
    drawing = oldcad.read(PICTURES.parent / f"{name}.ral")
    frame = raster.frame(drawing)
    frame.box = 0, -size[1] / ZOOM, size[0] / ZOOM, 0
    return dark(raster.render(drawing, size, (ZOOM, ZOOM), 1 / ZOOM, frame))


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    screen = theirs(name)
    picture = ours(name, screen.size)
    grid = theirs("line-negative")  # where the only line is off the board
    counts = alone(picture, screen), alone(ImageChops.subtract(screen, grid), picture)
    assert all(count <= most for count, most in zip(counts, SHOWN[name], strict=True)), counts
    assert picture.getbbox() or name == "line-layer1-hidden"
