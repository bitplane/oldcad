"""Our pictures against the program's screen in its normal view."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.formats.cadprofessional.convert import DOT
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "cad-professional-atari"
SCREEN = 640, 400
SHOWN = 25, 20, 590, 360  # the part of the screen with the drawing
CURSOR = 308, 188, 333, 213

NAMES = [
    "BLINE",
    "PEN2",
    "PEN8",
    "DOTS5",
    "LSTYLE4",
    "ARROW1",
    "ARROW2",
    "ARROWS",
    "BRECT",
    "RRECT",
    "ROT45",
    "OVWHITE",
    "OVNOFILL",
    "OVTRANSP",
    "OVNOLINE",
    "FRONT",
    "BACK",
    "CIRC",
    "ARC",
    "ARCRAYS",
    "ARCX0",
    "NGON3",
    "NGON12",
    "POLYCL",
    "TANGENT",
    "DIVIDE",
    "MOVED",
    "RESIZED",
    "SCALED",
    "NEST",
    "TBASE",
    "TSIZE6",
    "TSIZE8",
    "TSIZE12",
    "TFETT",
    "TKURS",
    "TOUT",
    "TUNDER",
    "TDRAFT",
    "TROT90",
    "TLONG",
    "TLINES",
    "TSYM",
]


def dark(picture):
    return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128))


def ours_and_theirs(path, picture):
    with Image.open(picture) as screen:
        theirs = dark(screen)
    drawing = oldcad.read(path)
    # The upper left of the sheet is in the middle of the first dot.
    frame, top = raster.frame(drawing), drawing.front.size[1]
    frame.box = -DOT / 2, top - (SCREEN[1] - 0.5) * DOT, (SCREEN[0] - 0.5) * DOT, top + DOT / 2
    ours = dark(raster.render(drawing, SCREEN, (1 / DOT, 1 / DOT), DOT, frame))
    for both in (ours, theirs):
        both.paste(0, CURSOR)
    return ours.crop(SHOWN), theirs.crop(SHOWN)


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("name", NAMES)
def test_matches_the_screen(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 4 if name[0] == "T" and name != "TANGENT" else 1)
    ours, theirs = ours_and_theirs(DATA / "fine" / f"{name}.CAD", DATA / "fine" / "pictures" / f"{name}.png")
    counts = alone(ours, theirs), alone(theirs, ours)
    assert ours.getbbox() and theirs.getbbox()
    assert counts[0] <= 20 and counts[1] <= 20, counts


@pytest.mark.parametrize("name", ["MADE", "WHITE", "GARTEN", "FERRY2"])
def test_the_program_shows_what_oldcad_wrote(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 4)
    ours, theirs = ours_and_theirs(DATA / "written" / f"{name}.CAD", DATA / "written" / "screen" / f"{name}.png")
    counts = alone(ours, theirs), alone(theirs, ours)
    assert max(counts) <= 150, counts
