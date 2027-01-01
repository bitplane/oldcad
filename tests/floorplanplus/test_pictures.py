"""Our pictures against FloorPlan Plus's window with the same drawings."""

import math
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.model.shapes import Text
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "floorplan-plus" / "fine"
WINDOW = 32, 102, 780, 552  # is what's drawn on
NEAR = 5  # pixels across that a line can be off in, as each has its own way to round
NAMES = [
    "arc-across-0",
    "area",
    "circle-r60",
    "dim-aligned",
    "dim-horizontal",
    "dim-vertical",
    "ellipse",
    "fill-styles",
    "filled-triangle",
    "floor",
    "freehand",
    "layers-all-on",
    "line-styles",
    "order-red-sent-back",
    "polygon-5",
    "rect-dashed",
    "rect-fill-hatch",
    "stairs-spiral",
    "stairs-straight",
    "symbol-own",
    "symbol-rotated",
    "symbol-stretched",
    "text",
    "text-90deg",
    "text-accents",
    "text-times",
    "text-two",
    "triangle-flip-vert",
    "wall",
    "wall-corner",
    "wall-dimensioned",
    "wall-door",
    "wall-door-window",
    "wall-room",
    "wire",
]
# How many pixels in a thousand have nothing like them near by, ours first, as our letters are another font.
USUAL, WORDS = (45, 30), (190, 150)


def ink(picture, pointed=True):
    """What's drawn, and what's hidden by the red mark where the pointer was. The dots of the grid aren't in it."""
    red, green, blue = picture.convert("RGB").split()
    marks = ImageChops.subtract(red, ImageChops.lighter(green, blue)).point(lambda level: 255 * (level > 60))
    spot = marks.getbbox()
    marks = marks.filter(ImageFilter.MaxFilter(19))
    dark = ImageChops.darker(ImageChops.darker(red, green), blue).point(lambda level: 255 * (level < 170))
    alone = dark.filter(ImageFilter.Kernel((3, 3), (1, 1, 1, 1, 0, 1, 1, 1, 1), 8)).point(
        lambda level: 255 * (level > 0)
    )
    found = ImageChops.subtract(ImageChops.darker(dark, alone), marks)
    edges = ImageOps.expand(ImageOps.crop(found, 1), 1)
    box = edges.getbbox()
    if spot and pointed:
        # The pointer was on one of the points, which can be a corner of it all.
        x, y = (spot[0] + spot[2]) // 2, (spot[1] + spot[3]) // 2
        box = min(box[0], x), min(box[1], y), max(box[2], x + 1), max(box[3], y + 1)
    return edges.crop(box), marks.crop(box)


def missing(one, other):
    """How many pixels in a thousand of one have nothing near them in the other."""
    far = ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]
    return far * 1000 / max(1, one.histogram()[255])


@pytest.mark.parametrize("name", NAMES)
def test_a_picture_is_like_the_program(name):
    with Image.open(FINE / "pictures" / f"{name}.png") as picture:
        theirs, marks = ink(picture.crop(WINDOW), not name.startswith(("arc", "text")))
    drawing = oldcad.read(FINE / f"{name}.fp2")
    view = raster.frame(drawing)
    size = max(theirs.size) / max(view.millimetres)
    for _ in range(4):
        # A pixel is a dot of the program at the zoom that it has the drawing at.
        pixels = tuple(math.ceil(length * size) for length in view.millimetres)
        ours, _ = ink(raster.render(drawing, pixels, (size, size), 1 / size, view))
        size *= max(theirs.size) / max(ours.size)
    words = any(isinstance(found.shape, Text) for found in drawing.walk())
    assert all(abs(a - b) <= 4 + 2 * words for a, b in zip(ours.size, theirs.size, strict=True))
    both = [picture.crop((0, 0, *map(max, ours.size, theirs.size))) for picture in (ours, theirs, marks)]
    ours = ImageChops.subtract(both[0], both[2])
    lost = missing(ours, both[1]), missing(both[1], both[0])
    assert all(count <= most for count, most in zip(lost, WORDS if words else USUAL, strict=True)), lost
