"""Our pictures against NorthCAD-3D's screen with the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "northcad-3d"
# The part of the screen with the drawing, its middle, how big it is, and how much taller the program makes things.
FULL = (0, 0, 640, 480), (319.5, 239.5), (640, 480), 1.146
MENU = (2, 21, 548, 479), (274.5, 249.5), (550, 459), 1.157  # beside the menu
FULL_SCREEN = sorted(path.stem for path in (DATA / "screen").glob("*.png") if not path.stem.endswith("-views"))
WITH_MENU = sorted(path.stem for path in (DATA / "fine" / "screen").glob("*.png"))
WRITTEN = "edit", "solids"  # by oldcad, and then by the program
WHITE = 255, 255, 255
MOST = 15  # dots of a picture that can have nothing like them near by
MORE = "settings", "grid", "bg4"  # The first two have axes, and the last a cursor that isn't white


def ours(drawing, middle, size, taller):
    """A picture with the same dots as the program's screen."""
    left, bottom, right, top = drawing.source.settings.window
    across, up = size[0] / (right - left), size[1] / (top - bottom) * taller
    x, y = (left + right) / 2, (bottom + top) / 2 / taller
    wide, high = middle[0] + 0.5, middle[1] + 0.5
    box = x - wide / across, y - (480 - high) / up, x + (640 - wide) / across, y + high / up
    frame = raster.Frame(box, None, True)
    return raster.render(drawing, (640, 480), (across, up), 1 / across, frame)


def ink(picture, paper, least=12):
    plain = Image.new("RGB", picture.size, paper)
    return ImageChops.difference(picture, plain).convert("L").point(lambda level: 255 * (level > least))


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize(
    ("path", "screen", "part"),
    [
        *((DATA / f"{name}.n3d", DATA / "screen" / f"{name}.png", FULL) for name in FULL_SCREEN),
        *((DATA / "written" / f"{name}.n3d", DATA / "written" / "screen" / f"{name}.png", FULL) for name in WRITTEN),
        *((DATA / "fine" / f"{name}.n3d", DATA / "fine" / "screen" / f"{name}.png", MENU) for name in WITH_MENU),
    ],
    ids=lambda value: value.stem if isinstance(value, Path) and value.suffix == ".n3d" else "",
)
def test_a_picture_is_like_the_screen(path, screen, part):
    crop, *look = part
    with Image.open(screen) as picture:
        theirs = picture.convert("RGB").crop(crop)
    if part is MENU:
        # Nothing in these is white but the lines of the cursor.
        theirs.paste((0, 0, 0), mask=ImageChops.invert(ink(theirs, WHITE, 0)))
    drawing = oldcad.read(path)
    mine = ours(drawing, *look).crop(crop)
    there, here = ink(theirs, drawing.paper), ink(mine, drawing.paper)
    lost = missing(here, there), missing(there, here)
    assert lost[0] <= MOST
    assert lost[1] <= MOST or path.stem in MORE


@pytest.mark.parametrize("name", FULL_SCREEN)
def test_colours_are_the_ones_on_the_screen(name):
    drawing = oldcad.read(DATA / f"{name}.n3d")
    with Image.open(DATA / "screen" / f"{name}.png") as picture:
        theirs = {rgb for _, rgb in picture.convert("RGB").getcolors()}
    lines = [item.shapes[0] for item in drawing.objects]
    known = {drawing.paper, *(line.pen.colour.rgb for line in lines)}
    axes = {drawing.palette[14]} if drawing.source.settings.axes == 2 else set()
    assert theirs - axes <= known
