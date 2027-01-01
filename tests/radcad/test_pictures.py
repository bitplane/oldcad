"""Our pictures against the program's screen, which has the same dots."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "rad-cad"
FILES = sorted(DATA.rglob("*.cad"))
WHITE = (255, 255, 255)


def light(picture):
    return picture.convert("L").point(lambda level: 255 * (level > 90))


def ours(drawing):
    """The whole screen."""
    down = drawing.source.down
    frame = raster.frame(drawing)
    frame.box = 0, -1, 640, down
    return raster.render(drawing, (640, down + 1), (1, 1), 1, frame)


def theirs(path):
    with Image.open(path) as picture:
        return picture.convert("RGB")


def alone(one, other):
    """How many light dots have none next to them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


def compare(mine, screen):
    assert mine.size == screen.size
    # Without the menus, the frame, and the corner where the mouse is.
    inside = 2, 18, 620, mine.height - 45
    one, other = (light(picture.crop(inside)) for picture in (mine, screen))
    assert (alone(one, other) + alone(other, one)) <= 5
    lit, wanted = (picture.histogram()[255] for picture in (one, other))
    assert wanted and abs(lit - wanted) <= max(4, wanted * 0.03)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_matches_the_screen(path, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    compare(ours(oldcad.read(path)), theirs(path.parent / "screen" / f"{path.stem}.png"))


def test_the_other_position(monkeypatch):
    """The hand pump with its handle down, which the program shows after Undo on each part that moves."""
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    drawing = oldcad.read(DATA / "handpump.cad")
    for now, other in zip(drawing.objects, drawing.objects[1:], strict=False):
        if not other.visible:
            now.visible, other.visible = False, True
    compare(ours(drawing), theirs(DATA / "screen" / "handpump-down.png"))


def test_colours():
    picture = raster.draw(oldcad.read(DATA / "boxes.cad"))[0]
    assert picture.getpixel((0, 0)) == (0, 0, 0)
    assert WHITE in {colour for _, colour in picture.getcolors(1 << 16)}
