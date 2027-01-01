"""Our pictures against the program's screen."""

import re
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps

import oldcad
from oldcad import raster
from oldcad.zpcad import document as raw

DATA = Path(__file__).parents[1] / "data" / "zpcad-atari"


@pytest.fixture(autouse=True)
def whole_dots(monkeypatch):
    """A dot is black or white on its screen."""
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


WIDE, TOP, LOW = 574, 17, 383  # the part of the screen that has the drawing
SCREEN = WIDE, 400
POINTER = 545, 353, WIDE, LOW


def dark(picture):
    found = ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128)).crop((0, 0, *SCREEN))
    found.paste(0, (0, 0, WIDE, TOP))
    found.paste(0, (0, LOW - 1, *SCREEN))
    found.paste(0, POINTER)
    return found


def ours_and_theirs(path, screen):
    drawing = oldcad.read(path)
    left, bottom, height = (number * drawing.source.scale for number in drawing.source.setting(raw.AREA, 3))
    dot = height * 1.568306 / WIDE
    frame = raster.frame(drawing)
    frame.box = left, bottom + height - (SCREEN[1] - TOP) * dot, left + WIDE * dot, bottom + height + TOP * dot
    with Image.open(screen) as picture:
        return dark(raster.render(drawing, SCREEN, (1 / dot,) * 2, dot, frame)), dark(picture)


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


def differences(path, screen):
    ours, theirs = ours_and_theirs(path, screen)
    assert ours.getbbox()
    return alone(ours, theirs), alone(theirs, ours)


# A detail is a crossed box on its screen, and we draw what's in it. It shows small texts as a sign for some letters,
# and its points are bigger.
OTHERWISE = {"DETAIL", "DETCOPY", "DETEMPTY", "DETLINE", "DETMIR", "DETNEST", "DETROT", "UGDET", "GRDET", "ALL", "MANY"}
OTHERWISE |= {"POINT", "YOKE", "EMPTY"}
TURNED = {"TEXTW": 50, "MIRTXT": 30, "TEXTSL": 10, "TRIM": 3}  # its letters are up to 2 dots away
SCREENS = [
    (path, screen)
    for path in sorted(DATA.rglob("*.ZNG"))
    for screen in (path.with_suffix(".png"), path.parent / "pictures" / f"{path.stem}.png")
    if screen.exists() and path.stem not in OTHERWISE
]


# What oldcad wrote, without the texts that the screen shows as signs
OTHERWISE |= {"KINDS", "SHEET", "BUSH", "CHANGED"}


@pytest.mark.parametrize(("path", "screen"), SCREENS, ids=lambda path: path.stem)
def test_screen(path, screen):
    assert max(differences(path, screen)) <= TURNED.get(path.stem, 2)


def test_there_are_enough_screens():
    assert len(SCREENS) > 75


def plotted(path):
    """The lines of an HPGL file, in millimetres from the middle of the paper. The program has 40.2 steps in each."""
    strokes = []
    for command, x, y in re.findall(r"P([UD])(-?\d+),(-?\d+);", path.read_text("latin1").replace("\n", "")):
        point = (int(x) - 8079) / 40.2, (int(y) - 5520) / 40.2
        if command == "U":
            strokes.append([point])
        else:
            strokes[-1].append(point)
    return strokes


@pytest.mark.parametrize(
    ("name", "plot", "window"),
    [("DIM", "DIMH", (-700, -450, 700, 250)), ("YOKE", "YOKEHP", (-625, -358, 625, 405))],
)
def test_plot(name, plot, window):
    """The middle of the part that was plotted is in the middle of the paper."""
    drawing = oldcad.read(DATA / f"{name}.ZNG")
    left, bottom, right, top = window
    size = right - left, top - bottom
    frame = raster.frame(drawing)
    frame.box = window
    ours = ImageOps.invert(raster.render(drawing, size, (1, 1), 1, frame).convert("L")).point(lambda v: 255 * (v > 128))
    theirs = Image.new("L", size)
    for stroke in plotted(DATA / f"{plot}.ZPL"):
        ImageDraw.Draw(theirs).line([(x + size[0] / 2, size[1] / 2 - y) for x, y in stroke], 255)
    assert ours.getbbox() and max(alone(ours, theirs), alone(theirs, ours)) <= 2
