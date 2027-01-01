"""Our pictures against the program's screen, which shows the whole of an A4 sheet."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.formats.multicad.convert import convert
from oldcad.formats.multicad.document import LINE, RECTANGLE, Document, Header, Item
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "multicad-atari"
CORNER = 210.5, 398.5  # where the bottom left of the sheet is on the screen
ZOOM = 1.214  # pixels to a millimetre on paper
WINDOW = 40, 42, 637, 395

# Everything but these and the ones that are zoomed in has nothing out of place.
EXACT = [
    "ARC090",
    "ARCREV",
    "ARCW",
    "BOXH",
    "BOXNEG",
    "CIRBASE",
    "CIRFILL",
    "DIMBIG",
    "DIMDOT",
    "DIMHM",
    "DIMI",
    "DIMNOARR",
    "DIMNOLDR",
    "DIMOBL",
    "DIMSFX",
    "DIMSOLID",
    "DIMV",
    "DIMWITH",
    "EARC090",
    "EARC180",
    "EARC9027",
    "ELLFULL",
    "FILL2",
    "FILLBLK",
    "FILLBRIK",
    "FILLNOUT",
    "FILLR2",
    "FILLR3",
    "FILLWH",
    "LBASE",
    "LCM",
    "LGRID",
    "LMM",
    "LPOLAR",
    "LSCALE2",
    "LTHICK",
    "LTWOLEV",
    "LWID3",
    "PLCLOSE",
    "TXA45",
    "TXBASE",
    "TXCADJA",
    "TXFILL",
    "TXORI2",
    "TXORI3",
    "TXPUNCT",
    "TXSER",
    "TXSIZE1",
    "TXSTEN",
]
# How many pixels can have nothing like them near by: ours first and then the program's.
SHOWN = {f"fine/{name}": (0, 0) for name in EXACT} | {
    "GRID208": (0, 120),  # the mouse is over it
    "fine/CIRBASE": (5, 5),
    "fine/CIRFILL": (5, 5),
    "fine/BOXXOR": (40, 0),  # the program's own outline turned white again where the bricks were
    "fine/LEARROW": (0, 20),  # an arrow is as many dots long however small the sheet is shown
    "fine/LSARROW": (0, 25),
    "fine/LSTY2": (10, 5),  # the dashes start at another place in the pattern
    "fine/LSTY3": (20, 10),
    "fine/LSTY4": (10, 0),
    "fine/LSTY5": (12, 8),
    "fine/LSTY6": (8, 0),
    "fine/TXLONG": (2, 0),
}
NOTHING = "LBIG", "LNEG", "LNOBK", "LREV", "TXEMPTY"  # to see


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def screen(name):
    """The dark pixels of a picture of the screen."""
    folder, _, stem = name.rpartition("/")
    path = DATA / folder / ("pictures" if folder else "") / f"{stem}.png"
    with Image.open(path) as picture:
        return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128))


def ours_and_theirs(name):
    drawing = oldcad.read(DATA / f"{name}.MDF")
    theirs = ImageChops.subtract(screen(name), screen("fine/EMPTY"))
    frame = raster.frame(drawing)
    left, bottom = -CORNER[0] / ZOOM, -(theirs.height - CORNER[1]) / ZOOM
    frame.box = left, bottom, left + theirs.width / ZOOM, bottom + theirs.height / ZOOM
    ours = raster.render(drawing, theirs.size, (ZOOM, ZOOM), 1 / ZOOM, frame)
    return ImageOps.invert(ours.convert("L")).point(lambda level: 255 * (level > 128)), theirs


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).crop(WINDOW).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    ours, theirs = ours_and_theirs(name)
    grid = ImageChops.lighter(theirs, screen("fine/EMPTY"))
    counts = alone(ours, grid), alone(theirs, ours)
    assert theirs.crop(WINDOW).getbbox()
    assert all(count <= most for count, most in zip(counts, SHOWN[name], strict=True)), counts


@pytest.mark.parametrize("name", NOTHING)
def test_nothing_to_see(name):
    ours, theirs = ours_and_theirs(f"fine/{name}")
    assert not ours.crop(WINDOW).getbbox() and not theirs.crop(WINDOW).getbbox()


def dots(drawing, width):
    """A drawing in black and white, from an inch of its corner."""
    drawing.sheet.size = (25.4, 25.4)
    return raster.draw(drawing, (width, width))[0].convert("1")


def solid(kind, look, numbers, layer=1):
    return Item(kind, layer, numbers, bytes(look))


def picture(*items):
    header = Header(b"MULTICAD.INF", 9, (210, 297), (1, 1), 1.0, 0)
    return dots(convert(Document(header, list(items))), 100)


@pytest.mark.parametrize(
    ("mode", "colour", "seen"),
    [
        (1, 1, False),  # what's hollow still covers what's behind it
        (2, 1, True),
        (4, 0, False),
    ],
)
def test_hollow_areas(mode, colour, seen):
    """Printed by the program: a thick line with a hollow box on top of it."""
    line = solid(LINE, (9, 1, 1, 0, 0, 1), (0, 0.5, 1, 0.5))
    box = solid(RECTANGLE, (0, colour, 1, 1, mode, 0), (0.25, 0.25, 0.5, 0.5))
    image = picture(line, box)
    assert (image.getpixel((50, 50)) == 0) == seen
    assert image.getpixel((10, 50)) == 0


def test_the_ends_of_wide_lines():
    """Round ones stick out by half the width, and a wide line has no dashes."""
    line = solid(LINE, (21, 1, 2, 2, 0, 1), (0.5, 0.5, 0.8, 0.5))
    image = picture(line)
    assert image.getpixel((48, 50)) == 0 and image.getpixel((82, 50)) != 0
    assert all(image.getpixel((x, 50)) == 0 for x in range(50, 80))
