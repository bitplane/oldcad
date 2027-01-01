"""Our pictures against the program's screen."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "st-cad-kidron"
# How many dots of the program's have none of ours near by. Some have a bit of the mouse's pointer.
SHOWN = {
    "before": 0,
    "kinds": 1,
    "leftward": 0,
    "plain": 0,
    "fine/arc1": 1,
    "fine/circ80": 1,
    "fine/corners": 0,
    "fine/framerev": 1,
    "fine/kchain": 1,
    "fine/kframe": 1,
    "fine/line2": 1,
    "fine/oval1": 1,
    "fine/scrhi": 1,
    "fine/zero": 1,
}
HIDDEN = {"kinds": 19}  # dots of ours that the pointer hid, and the point, which is a dot off
TEXTS = "text0", "textl", "text10", "textsp", "textum"
SCREEN = 640, 400


def dark(picture):
    found = ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128))
    found.paste(0, (0, 0, 640, 16))  # the line for commands
    return found


def ours_and_theirs(path, screen):
    drawing = oldcad.read(path)
    frame = raster.frame(drawing)
    frame.box = -0.5, 0.5 - SCREEN[1], SCREEN[0] - 0.5, 0.5  # a dot is in the middle of its pixel
    with Image.open(screen) as picture:
        return dark(raster.render(drawing, SCREEN, (1, 1), 1, frame)), dark(picture)


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    path = DATA / f"{name}.cad"
    ours, theirs = ours_and_theirs(path, path.parent / "screen" / f"{path.stem}.png")
    assert ours.getbbox()
    assert alone(ours, theirs) <= HIDDEN.get(name, 0) and alone(theirs, ours) <= SHOWN[name]


@pytest.mark.parametrize("name", TEXTS)
def test_every_dot_of_the_letters(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 4)
    path = DATA / "fine" / f"{name}.cad"
    ours, theirs = (
        picture.crop((290, 170, 400, 220)) for picture in ours_and_theirs(path, path.parent / "screen" / f"{name}.png")
    )
    assert ours.getbbox() and not ImageChops.difference(ours, theirs).getbbox()


@pytest.mark.parametrize("name", ["GARTEN", "FORMEN", "TEXTS", "TESTSH", "FULL", "KINDS2"])
def test_what_oldcad_wrote(name, monkeypatch):
    """The program opened these files of ours, and shows what we do."""
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1 if name in ("FORMEN", "GARTEN") else 4)
    ours, theirs = ours_and_theirs(DATA / "written" / f"{name}.CAD", DATA / "written" / f"{name}.png")
    assert ours.getbbox() and alone(ours, theirs) <= 1 and alone(theirs, ours) <= 30
