"""Our pictures against what DraftChoice plotted and showed for the same drawings."""

import re
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.model.shapes import Line
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "draftchoice"
STEPS = 39.6  # of the plotter in a millimetre
# How many pixels in a thousand can be wrong next to the plot, at 3 pixels to the millimetre.
PLOTTED = {
    "arcs": 0,
    "arrays": 0,
    "curves": 0.3,  # the program's splines are short lines
    "edited": 0,
    "layers": 0,
    "leaders": 0.3,
    "lines": 0.01,
    "param": 0,
    "shapes": 0.01,
    "symbols": 0,
}
# The same next to the screen, which has crosses for the points that objects are held by, and the program's own letters.
SHOWN = {
    "arcs": (2090, 0.5),
    "boxes": (2090, 0.5),
    "curves": (2090, 0.5),
    "dims": (2090, 1),
    "fills": (2090, 0.5),
    "feet": (17.6 / 0.3048, 5),
    "hatches": (2090, 2.5),
    "layers": (2090, 0.5),
    "measures": (2090, 1),
    "shapes": (2090, 0.5),
    "shed": (104.4, 6),
    "styles": (2090, 4.5),
    "symbols": (2090, 0.5),
    "testsheet": (2090, 20),
    "tapes": (2090, 1),
    "text1": (2090, 16),
    "wagon": (17.6 / 0.3048, 18),
    "widths": (2090, 5),
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ours(name, scale, corner, size):
    """Our picture, with this many pixels to the metre, and 0,0 at the given pixel."""
    drawing = oldcad.read(DATA / f"{name}.dch")
    frame = raster.frame(drawing)
    # Everything is on paper in a picture, at the scale that the file says.
    scale *= (drawing.source.scale or 1) / 1000
    left, base = corner
    frame.box = -left / scale, -(size[1] - base) / scale, (size[0] - left) / scale, base / scale
    return raster.render(drawing, size, (scale, scale), 1 / scale, frame)


def plot(path, scale, size):
    """The lines in a plotter's file."""
    image = Image.new("L", size, 0)
    draw = ImageDraw.Draw(image)
    place, down = (0, 0), False
    for command, numbers in re.findall(r"(PU|PD|PA)([\d,]*)", path.read_text("latin-1")):
        down = {"PU": False, "PD": True}.get(command, down)
        values = [(int(number) - 36) / STEPS * scale for number in numbers.split(",") if number]
        for x, y in zip(values[::2], values[1::2], strict=True):
            after = x, size[1] - 1 - y
            if down:
                draw.line([place, after], 255)
            place = after
    return image


def ink(image):
    """What isn't the grey that it's drawn on."""
    grey = Image.new("RGB", image.size, (85, 85, 85))
    bands = raster.ImageChops.difference(image, grey).split()
    most = raster.ImageChops.lighter(raster.ImageChops.lighter(*bands[:2]), bands[2])
    return most.point(lambda level: 255 * (level > 40))


@pytest.mark.parametrize("name", PLOTTED)
def test_matches_what_it_plots(name):
    size = 815, 575
    theirs = plot(DATA / "printed" / f"{name}.plt", 3, size)
    share = wrong_pixels(ink(ours(name, 3000, (0, size[1] - 1), size)), theirs)
    print(f"{name}: {share:.2f} wrong in a thousand, {PLOTTED[name]} allowed")
    assert share <= PLOTTED[name]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_what_it_shows(name):
    scale, most = SHOWN[name]
    with Image.open(DATA / "screen" / f"{name}.png") as screen:
        theirs = screen.convert("RGB").crop((2, 2, 600, 396))
    # The edge of the sheet is left out, as it's grey when it's the current object.
    share = wrong_pixels(ink(ours(name, scale, (-1, 396), theirs.size)), ink(theirs))
    print(f"{name}: {share:.2f} wrong in a thousand, {most} allowed")
    assert share <= most


def test_a_box_without_a_line_gets_a_wide_one():
    """The program shows nothing of its fill, and nothing that it wrote has any other kind of record like that."""
    *_, item = oldcad.read(DATA / "none.dch").objects
    [shape] = item.shapes
    assert (item.source.data[2], item.source.data[4]) == (255, 16)
    assert isinstance(shape, Line)
    assert shape.pen.inside
    with Image.open(DATA / "screen" / "none.png") as screen:
        theirs = screen.convert("RGB").crop((2, 2, 600, 396))
    assert wrong_pixels(ink(ours("none", 2090, (-1, 396), theirs.size)), ink(theirs)) < 0.5


def test_the_colours_of_the_wagon():
    """How much of each colour there is in the picture."""
    scale, _ = SHOWN["wagon"]
    with Image.open(DATA / "screen" / "wagon.png") as screen:
        theirs = screen.convert("RGB")
    mine = ours("wagon", scale, (1, 398), theirs.size)
    for colour in ((255, 255, 255), (255, 85, 85), (255, 255, 85), (255, 85, 255)):
        counts = [{c: n for n, c in image.getcolors(100000)}.get(colour, 0) for image in (mine, theirs)]
        assert counts[0] == pytest.approx(counts[1], rel=0.25), colour
