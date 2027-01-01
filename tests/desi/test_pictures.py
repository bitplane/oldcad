"""Our pictures against what the program plotted and what it had on its screen."""

import re
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "desi-iii"
ZOOM = 3  # pixels to a millimetre
STEPS = 40  # of the plotter, to a millimetre


def picture(drawing, box, zoom):
    left, bottom, right, top = box
    size = round((right - left) * zoom), round((top - bottom) * zoom)
    return raster.render(drawing, size, (zoom, zoom), 1 / zoom, raster.Frame(box))


def plotted(name, box):
    """The lines that a plotter would draw."""
    left, bottom, right, top = box
    found = Image.new("L", (round((right - left) * ZOOM), round((top - bottom) * ZOOM)))
    draw, line = ImageDraw.Draw(found), []
    for order, numbers in re.findall(r"(PU|PD)([-\d.,]+);", (DATA / "plots" / f"{name}.PLT").read_text("latin-1")):
        values = [int(number) / STEPS for number in numbers.split(",")]
        points = [((x - left) * ZOOM, (top - y) * ZOOM) for x, y in zip(values[::2], values[1::2], strict=True)]
        if order == "PD":
            draw.line([*line, *points], fill=255)
        line = points[-1:]
    return found


def strays(one, other):
    """How many pixels of a picture have nothing near them in the other."""
    left = ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(5)))
    return left.histogram()[255]


@pytest.mark.parametrize(
    ("name", "box"),
    [
        ("CHAIN", (0, 0, 594, 420)),
        ("CURVES", (0, 0, 594, 420)),
        ("DIMS", (0, 0, 594, 420)),
        ("DIMS2", (0, 0, 594, 420)),
        ("HATCH", (0, 140, 594, 240)),  # as the slanted lines of the others begin somewhere else
        ("PATTERNS", (0, 0, 594, 130)),  # where the lines have dashes and no shapes on them
        ("PLACED", (0, 0, 594, 420)),
        ("SHAPES", (0, 0, 594, 420)),
        ("WHEEL2", (0, 0, 594, 420)),
    ],
)
def test_plots(name, box):
    ours = picture(oldcad.read(DATA / f"{name}.DIN"), box, ZOOM).convert("L").point(lambda value: 255 * (value > 40))
    theirs = plotted(name, box)
    assert theirs.histogram()[255] > 1000
    assert strays(ours, theirs) == strays(theirs, ours) == 0


@pytest.mark.parametrize("box", [(0, 140, 420, 297), (0, 0, 170, 70)], ids=["solid", "hatched"])
def test_plot_of_what_we_wrote(box):
    """Without the slanted hatching, whose lines begin somewhere else."""
    found = (
        picture(oldcad.read(DATA / "written/ALL.DIN"), box, ZOOM).convert("L").point(lambda value: 255 * (value > 40))
    )
    theirs = plotted("../written/ALL", box)
    assert strays(found, theirs) == strays(theirs, found) == 0


@pytest.mark.parametrize("name", ["PLACED", "TEXTS", "WINDOW"])
def test_screens(name):
    """Every colour is where it is on the screen, give or take two pixels."""
    left, top, step = (
        1.9,
        682.7,
        1.530,
    )  # where the corner of the sheet is, and how many pixels there are to a millimetre
    corners = 16, 60, 915, 735  # of the part without buttons
    with Image.open(DATA / "screen" / f"{name}.png") as image:
        screen = image.convert("RGB").crop(corners)
    box = (corners[0] - left) / step, (top - corners[3]) / step, (corners[2] - left) / step, (top - corners[1]) / step
    drawing = oldcad.read(DATA / f"{name}.DIN")
    ours = picture(drawing, box, step)
    assert ours.size == screen.size
    ink, theirs = (image.convert("L").point(lambda value: 255 * (value > 50)) for image in (ours, screen))
    assert strays(ink, theirs) == 0
    for colour in drawing.palette[1:-1]:  # as some lines that are white here are grey there
        there = _near(screen, colour, 10)
        assert strays(there, _near(ours, colour, 200)) <= 0.002 * there.histogram()[255]


@pytest.mark.parametrize("name", ["ANGLES", "WAYS"])
def test_angles_on_the_screen(name):
    """Which way round they go, which side their arrows are on, and where the number is."""
    left, top, step = 13.4, 740.7, 3.0615
    corners = 16, 60, 915, 735
    with Image.open(DATA / "screen" / f"{name}.png") as image:
        screen = image.convert("RGB").crop(corners)
    box = (corners[0] - left) / step, (top - corners[3]) / step, (corners[2] - left) / step, (top - corners[1]) / step
    found = picture(oldcad.read(DATA / "written" / f"{name}.DIN"), box, step)
    ours, theirs = (
        image.convert("HSV").getchannel("S").point(lambda value: 255 * (value > 50)) for image in (found, screen)
    )
    assert theirs.histogram()[255] > 1000  # without the grey cross of the pointer
    assert strays(ours, theirs) == strays(theirs, ours) == 0


def _near(image, colour, reach):
    parts = [
        part.point(lambda value, wanted=wanted: 255 * (abs(value - wanted) <= reach))
        for part, wanted in zip(image.split(), colour, strict=True)
    ]
    return ImageChops.darker(ImageChops.darker(*parts[:2]), parts[2])
