"""Our pictures against the program's screen."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

from oldcad.formats.studentcad.convert import DOT, UNITS, convert
from oldcad.formats.studentcad.document import Document, Record
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "student-cad2"
SCREEN = 640, 400
CORNER = 1, 61  # where the drawing starts on the screen, which the dots of patterns don't start at
FACTORS = {name: 3 for name in ("hallrund", "hall", "onerow", "chair", "table", "row")} | {"rand": 4, "MADE": 1.4}

LETTERS = {"garten", "text", "TEXT01", "TEXT02", "TEXT05", "TEXT09", "TEXT40", "UMLAUT", "BIGT", "SMAL"}

# How many pixels can have nothing like them near by: ours first and then the program's. The program's own have
# small crosses in the middle of round things, which are a setting of its screen.
SHOWN = {
    "aufgel": (0, 20),
    "chair": (0, 0),
    "edit": (0, 0),
    "einhcm": (0, 0),
    "formen": (5, 65),
    "garten": (100, 160),  # the dashes start at another place in the pattern
    "hall": (0, 40),
    "linien": (120, 380),  # wide lines that slope are wider
    "macload": (0, 20),
    "muster": (0, 40),
    "onerow": (0, 40),
    "rand": (0, 0),
    "row": (0, 40),
    "table": (0, 0),
    "text": (0, 1),
    "fine/BOXF01": (0, 0),
    "fine/BOXF02": (0, 0),
    "fine/BIGX00": (0, 0),
    "fine/MACR02": (0, 0),
    "fine/MACRHD": (0, 0),
    "fine/RNDF22": (0, 0),
    "fine/TEXT01": (0, 0),
    "fine/TEXT02": (0, 0),
    "fine/TEXT05": (0, 0),
    "fine/TEXT09": (0, 0),
    "fine/TEXT40": (0, 0),
    "fine/UMLAUT": (0, 1),
    "written/BIGT": (0, 2),
    "written/ORDR": (0, 0),
    "written/SMAL": (0, 0),
}


def dark(picture):
    return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128))


def ours_and_theirs(name):
    folder, _, stem = name.rpartition("/")
    whole = folder == "written"
    path = DATA / folder / f"{stem}.{'ZEI' if folder else 'zei'}"
    with Image.open(DATA / folder / ("" if whole else "screen") / f"{stem}.png") as picture:
        theirs = dark(picture)
    factor = FACTORS.get(stem, 1)
    data = path.read_bytes()
    drawing = convert(Document([Record.parse(data[at : at + 110]) for at in range(0, len(data), 110)]), factor)
    zoom = UNITS / DOT / factor  # pixels to a millimetre
    frame = raster.frame(drawing)
    left, top = -CORNER[0] / zoom, CORNER[1] / zoom
    frame.box = left, top - SCREEN[1] / zoom, left + SCREEN[0] / zoom, top
    ours = dark(raster.render(drawing, SCREEN, (zoom, zoom), 1 / zoom, frame))
    if theirs.size != SCREEN and not folder:
        return ours.crop((1, 61, 613, 369)), theirs.crop((0, 0, 612, 308))
    return ours.crop((1, 61, 601, 361)), theirs.crop((1, 61, 601, 361))


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 4 if name.rpartition("/")[2] in LETTERS else 1)
    ours, theirs = ours_and_theirs(name)
    counts = alone(ours, theirs), alone(theirs, ours)
    assert ours.getbbox() or name == "fine/MACRHD"
    assert all(count <= most for count, most in zip(counts, SHOWN[name], strict=True)), counts


def test_paper_behind_letters(monkeypatch):
    """White paper is behind texts, which only shows when they're on something black."""
    monkeypatch.setattr(raster, "SUPERSAMPLE", 4)
    ours, theirs = (picture.crop((25, 25, 575, 200)) for picture in ours_and_theirs("written/BACK"))
    assert ImageChops.difference(ours, theirs).histogram()[255] <= 3
