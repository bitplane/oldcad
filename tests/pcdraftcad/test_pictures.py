"""Our pictures against what the program printed and what it had on its screen."""

import math
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "pc-draft-cad"
MILLIMETRES = 25.4
FIRST = 14720, 13024, 17280, 14944  # what's on the screen at first: left, top, right, bottom
PRINTED = 1.3229  # plotter steps to a unit at scale 4
STEP = 2  # units to a pixel in the comparisons with prints


def picture(drawing, box, size):
    scale = drawing.source.header.scale * MILLIMETRES
    left, top, right, bottom = box
    zoom = size[0] / (right - left) / scale
    frame = raster.Frame((left * scale, -bottom * scale, right * scale, -top * scale))
    found = raster.render(drawing, size, (zoom, zoom), 1 / zoom, frame).convert("L")
    return found.point(lambda value: 0 if value < 140 else 255)


def screen(path):
    found = Image.open(path).convert("RGB")
    paper = max(found.getcolors())[1]
    data = found.tobytes()
    pixels = zip(data[::3], data[1::3], data[2::3], strict=True)
    return Image.frombytes("L", found.size, bytes(255 if pixel == paper else 0 for pixel in pixels))


def print_of(path):
    """What a plotter would draw, with STEP units to a pixel."""
    size = (FIRST[2] - FIRST[0]) // STEP, (FIRST[3] - FIRST[1]) // STEP
    found = Image.new("L", size, 255)
    draw = ImageDraw.Draw(found)
    zoom = PRINTED * STEP

    def at(x, y):
        return x / zoom, (10364.6 - y) / zoom

    down, here = False, (0, 0)
    for order in path.read_text().split(";"):
        name, numbers = order[:2], [float(part) for part in order[2:].split(",") if part]
        if name in ("PU", "PD"):
            down = name == "PD"
        if name in ("PA", "PD") and numbers:
            if down:
                draw.line([at(*here), at(*numbers)], fill=0)
            here = numbers
        elif name == "CI":
            (x, y), radius = at(*here), numbers[0] / zoom
            draw.ellipse((x - radius, y - radius, x + radius, y + radius), outline=0)
        elif name == "AA":
            (x, y), sweep = numbers[:2], math.radians(numbers[2])
            radius, first = math.dist((x, y), here), math.atan2(here[1] - y, here[0] - x)
            turns = [first + sweep * part / 100 for part in range(101)]
            draw.line([at(x + radius * math.cos(turn), y + radius * math.sin(turn)) for turn in turns], fill=0)
    return found


# The plotter was sent sharp bends in few steps, and a curve through two points that isn't the line on the screen.
@pytest.mark.parametrize("name, most", [("shapes", 0.02), ("curves", 0.25), ("dblends", 0.02), ("slants", 0.02)])
def test_prints(name, most):
    theirs = print_of(DATA / "printed" / f"{name}.plt")
    ours = picture(oldcad.read(DATA / f"{name}.dwg"), FIRST, theirs.size)
    assert wrong_pixels(ours, theirs) < most
    assert wrong_pixels(Image.new("L", ours.size, 255), theirs) > 1  # so there was something to see


# The figures aren't quite where they are in a print, curves have no dashes, and the points of some have marks.
ROUGH = {"dimlen": 4, "mirbase": 2, "mirlr": 2, "mirtb": 2, "style1": 2, "style3": 3, "dims": 3, "styles": 2, "shed": 2}
# These had other windows, or the mouse left something on them.
OTHER = {"smithy", "smithy-film", "layers", "far", "text"}
SCREENS = [path for path in sorted(DATA.rglob("screen/*.png")) if path.stem not in OTHER]


@pytest.mark.parametrize("path", SCREENS, ids=lambda path: path.stem)
def test_screens(path):
    drawing = oldcad.read(path.parents[1] / f"{path.stem.split('-')[0]}.dwg")
    theirs = screen(path)
    assert wrong_pixels(picture(drawing, FIRST, theirs.size), theirs) < ROUGH.get(path.stem, 1)


def test_the_whole_workshop():
    drawing = oldcad.read(DATA / "smithy.dwg")
    theirs = screen(DATA / "screen" / "smithy.png")
    assert wrong_pixels(picture(drawing, (14568, 13056, 17128, 14976), theirs.size), theirs) < 3


def test_zoomed_in():
    drawing = oldcad.read(DATA / "layers.dwg")
    theirs = screen(DATA / "screen" / "layers.png")
    assert wrong_pixels(picture(drawing, (15360, 13020, 16640, 13980), theirs.size), theirs) < 0.2
