"""Our pictures against what Key CAD Complete plotted and showed for the same drawings."""

import re
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageDraw

import oldcad
from oldcad import raster
from oldcad.keycad import letters
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "keycad"
SHEET = 520, 354  # dots across and up the screen, where a dot is a little taller than it's wide
CORNER = 11, 456  # of the sheet, at the bottom left
WINDOW = 8, 18, 538, 458
STEPS = 1016  # of the plotter in an inch
# The crosshair and the crosses on the points that objects are held by are in every picture of the screen.
CROSSES = 6.5  # pixels wrong in a thousand
# The ones that have more wrong, because the screen has hatches closer together than the plotter does, or that many crosses.
SHOWN = {
    "BOXHATCH": 12.5,
    "LINETHIK": 10,
    "MODIFY": 11.5,
    "EVERY": 9.5,
    "HATCHTRI": 12.5,
    "MANY": 18,
    "MANYROW": 7.5,
    "SHEETB": 9.5,
    "BOXSEE": 9.5,
    "CIRCASP": 7.5,
    "PENTAGON": 7.5,
}
# These are of a part of the drawing, or with settings that aren't in the file.
ZOOMED = re.compile(
    "DIAL|DASH.+|DIM(DELTA|HALF|NOTCH|SLASH|WIRE)|HATCH(BRK|CRS|GRD)|HOLE|LINE(BASE|CRSS|DOT|DSDT|FAT|FENC|HIDN|NONE|PHAN|RED)|TEXT.+"
)


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ours(drawing, corner, sheet, size):
    """Our picture of a drawing, with its sheet this big in pixels and its corner at the given one."""
    frame = raster.frame(drawing)
    (across, _), (_, up) = drawing.source.frame.steps[:2]
    paper = drawing.source.scale / 1000
    scale = sheet[0] / (across / paper), sheet[1] / (up / paper)
    left, base = corner
    frame.box = -left / scale[0], -(size[1] - base) / scale[1], (size[0] - left) / scale[0], base / scale[1]
    return raster.render(drawing, size, scale, 1 / scale[0], frame)


def ink(image):
    """What isn't the grey that it's drawn on."""
    bands = ImageChops.difference(image, Image.new("RGB", image.size, (170, 170, 170))).split()
    most = ImageChops.lighter(ImageChops.lighter(*bands[:2]), bands[2])
    return most.point(lambda level: 255 * (level > 60))


def shown(path):
    picture = path.with_suffix(".png")
    if path.parent.name == "fine":
        picture = path.parent / "pictures" / picture.name
    with Image.open(picture) as screen:
        return screen.convert("RGB")


def against_screen(path):
    left, top, right, bottom = WINDOW
    size = right - left, bottom - top
    mine = ours(oldcad.read(path), (CORNER[0] - left, CORNER[1] - top), SHEET, size)
    return mine, shown(path).crop(WINDOW)


def plot(path, pixels, size):
    """The lines in a plotter's file, with this many pixels to the inch."""
    image = Image.new("L", size, 0)
    draw = ImageDraw.Draw(image)
    place, down = (0, 0), False
    for command, numbers in re.findall(r"(PU|PD|PA)([-\d,]*)", path.read_text("latin-1")):
        down = {"PU": False, "PD": True}.get(command, down)
        values = [int(number) / STEPS * pixels for number in numbers.split(",") if number]
        for x, y in zip(values[::2], values[1::2], strict=True):
            after = x, size[1] - 1 - y
            if down:
                draw.line([place, after], 255)
            place = after
    return image


@pytest.mark.parametrize("name", ["ALL", "DIAL"])
def test_matches_what_it_plots(name):
    size = 1001, 751
    drawing = oldcad.read(DATA / f"{name}.KCF")
    for item in drawing.objects:
        # These aren't on the plot, as the program only has a second font when somebody loads one.
        item.shapes = [shape for shape in item.shapes if getattr(shape, "font", "") != letters.SECOND]
    (across, _), (_, up) = drawing.source.frame.steps[:2]
    paper = drawing.source.scale / 3.28084 / 12  # as its feet are
    sheet = across / paper * 100, up / paper * 100
    mine = ours(drawing, (0, size[1] - 1), sheet, size)
    share = wrong_pixels(ink(mine), plot(DATA / f"{name}.PLT", 100, size))
    print(f"{name}: {share:.2f} wrong in a thousand")
    assert share <= 0.3


@pytest.mark.parametrize(
    "path", [path for path in sorted(DATA.rglob("*.KCF")) if path.parent.name != "written"], ids=lambda path: path.stem
)
def test_matches_what_it_shows(path):
    if ZOOMED.fullmatch(path.stem):
        pytest.skip("the picture is of a part of it")
    mine, theirs = against_screen(path)
    share = wrong_pixels(ink(mine), ink(theirs))
    most = SHOWN.get(path.stem, CROSSES + 0.5)
    print(f"{path.stem}: {share:.2f} wrong in a thousand, {most} allowed")
    assert share <= most


def test_see_through_patterns_are_white():
    mine, theirs = against_screen(DATA / "fine" / "BOXSEE.KCF")
    pictures = (image.crop((40, 200, 240, 420)) for image in (mine, theirs))  # without the edge of the window
    counts = [{colour: count for count, colour in image.getcolors()}[255, 255, 255] for image in pictures]
    assert counts[0] == pytest.approx(counts[1], rel=0.1)
