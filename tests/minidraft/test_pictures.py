"""Our pictures against the program's screen, where a dot is one unit."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.formats.minidraft import document as raw
from oldcad.formats.minidraft.convert import convert
from oldcad.formats.minidraft.document import Document, Header, Record
from oldcad.model import drawing as model
from oldcad.shared import raster

MINE = Path(__file__).parents[1] / "data" / "minidraft-atari"
FINE = MINE / "fine"
SIZE = 640, 400
WINDOW = 38, 21, 638, 398
CORNER = 999.5, 999.5  # what's at the bottom left of the screen

# The pictures of these are of another part of the drawing, or smaller.
ELSEWHERE = {
    *("arc-rotated90", "box-rotated90", "circle-r400", "circle-r1000", "circle-r2000", "ellarc-rotated90"),
    *("ellarc-vflip", "header-far-offsets", "header-view-paged", "line-rotated90", "line-vflip", "text-scaled2"),
    "vtext-scaled2",
}
# How many dots can have none like them beside them: ours first and then the program's. The others have none.
SHOWN = {
    "box-mode-xor": (20, 0),  # the program's own outline turned white again where the bricks were
    "header-origin": (0, 66),  # the mark is somewhere else
    "line-arrow-end": (1, 0),
    "line-style2-longdash": (20, 8),  # the program counts dashes along the longer side of a sloping line
    "line-style3-dot": (41, 18),
    "line-style4-dashdot": (18, 0),
    "line-style5-dash": (39, 29),
    "line-style6-dashdotdot": (17, 1),
    "line-two-xor-width11": (82, 0),
    "mixed-house": (2, 0),
    "polyline-style5-dash": (64, 44),
    "polyline-width5": (10, 0),
    "text-height6": (0, 1),
    "text-light": (8, 0),
    "vtext-size50": (20, 4),
}
NAMES = [path.stem for path in sorted(FINE.glob("*.dbd")) if path.stem not in ELSEWHERE]


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def screen(path):
    with Image.open(path) as picture:
        return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128))


def drawn(drawing):
    """The part of a drawing that the program shows first, with a dot for each unit."""
    origin = drawing.source.header.origin
    drawing.sheet, drawing.views = None, {1: model.View()}
    left, bottom = (corner - place for corner, place in zip(CORNER, origin, strict=True))
    frame = raster.Frame((left, bottom, left + SIZE[0], bottom + SIZE[1]))
    picture = ImageOps.invert(raster.render(drawing, SIZE, (1, 1), 1, frame).convert("L"))
    return picture.point(lambda level: 255 * (level > 128))


def alone(one, other):
    """How many dark dots have none within a dot of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).crop(WINDOW).histogram()[255]


def differences(drawing, theirs):
    empty = screen(FINE / "pictures" / "empty-after-undo.png")  # with the mark and the mouse
    ours, theirs = drawn(oldcad.read(drawing)), screen(theirs)
    return alone(ours, theirs), alone(ImageChops.subtract(theirs, empty), ours)


@pytest.mark.parametrize("name", NAMES)
def test_matches_the_screen(name):
    counts = differences(FINE / f"{name}.dbd", FINE / "pictures" / f"{name}.png")
    assert all(count <= most for count, most in zip(counts, SHOWN.get(name, (0, 0)), strict=True)), counts


@pytest.mark.parametrize(
    ("name", "most"),
    [
        ("letters", (0, 0)),  # all of both fonts
        ("words", (0, 0)),  # where some letters are narrower
        ("sizes", (13, 10)),  # which the Atari makes from three
        ("looks", (270, 20)),  # with some that are mixed with what's behind them
        ("corners", (0, 0)),
    ],
)
def test_our_own_files_on_its_screen(name, most):
    counts = differences(MINE / "written" / f"{name}.dbd", MINE / "written" / f"{name}.png")
    assert all(count <= limit for count, limit in zip(counts, most, strict=True)), counts


def test_wide_lines_get_wider():
    """Printed at twice the size, a line that's 5 dots wide is 10."""
    line = Record(raw.LINE, (1100, 1100, 1200, 1100), bytes((5, 1, 1, 0, 0, 1)))
    drawing = convert(Document(Header(), [line]))
    drawing.sheet, drawing.views = None, {1: model.View()}
    frame = raster.Frame((0, -25, 100, 25))
    picture = raster.render(drawing, (200, 100), (2, 2), 1, frame).convert("1")
    assert sum(picture.getpixel((100, y)) == 0 for y in range(100)) in (10, 11)


def test_guides_are_not_drawn():
    drawing = oldcad.read(FINE / "circle-guide.dbd")
    assert raster.draw(drawing)[0].convert("L").getextrema() == (255, 255)
