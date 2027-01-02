"""Our pictures against the screen of MaxonCAD, which shows all of a drawing."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

MINE = Path(__file__).parents[1] / "data" / "maxoncad-full"
# What of each picture is the window with the drawing.
WINDOWS = {MINE: (92, 120, 604, 527), MINE / "fine": (18, 90, 530, 470)}
OTHERS = (
    "bunkhouse",  # only part of it is in the window
    "hatch",  # the mouse is in the middle
    "line",  # and on the line
    "layer-hidden",
    "marks",  # its points have the size that they have on paper
)
SCREENS = [
    path
    for folder in WINDOWS
    for path in sorted(folder.glob("*.mcdraw"))
    if (folder / "pictures" / f"{path.name}.png").exists() and path.stem not in OTHERS and oldcad.read(path).extent()
]
WRONG = 2  # pixels in a thousand that can be more than two away
PAPER = 170, 170, 170
DOTS = {0.25: 1, 0.35: 1, 0.5: 2, 0.7: 2, 1: 3, 1.4: 3}  # how wide its lines are on the screen
DASHES = {(): (), (2, 1): (1, 1), (3, 1): (2, 1), (4, 1): (4, 2), (5, 1, 1, 1): (7, 2, 1, 2)}
DASHES |= {(5, 1, 1, 1, 1, 1): (7, 2, 1, 2, 1, 2)}


def ink(picture):
    """What isn't paper, as light as it's different from that."""
    parts = ImageChops.difference(picture, Image.new("RGB", picture.size, PAPER)).split()
    light = ImageChops.lighter(ImageChops.lighter(*parts[:2]), parts[2])
    return light.point(lambda value: 255 * (value > 40))


def without_mouse(picture):
    """The pointer is a red cross."""
    red, green, _ = picture.split()
    red, green = red.point(lambda value: 255 * (value > 200)), green.point(lambda value: 255 * (value < 120))
    box = ImageChops.multiply(red, green).getbbox()
    if box and max(box[2] - box[0], box[3] - box[1]) < 40:
        picture.paste(PAPER, (box[0] - 2, box[1] - 2, box[2] + 2, box[3] + 2))
    return picture


def as_on_screen(drawing):
    """Lines and dashes have the same number of dots there, whatever the size of the rest is."""
    for item in drawing.everything():
        for shape in (*item.shapes, *(item.drawn or ())):
            pen = getattr(shape, "pen", None)
            if pen:
                pen.weight, pen.dots = DOTS.get(pen.width, 1), DASHES[pen.dashes]
                pen.width, pen.dashes = 0, ()
    for layer in drawing.layers.values():
        layer.scale = None
    return drawing


def rendered(drawing, size, zoom, left, top):
    frame = raster.Frame((left, top - size[1] / zoom, left + size[0] / zoom, top))
    return raster.render(drawing, size, (zoom, zoom), 1 / zoom, frame)


def corners(drawing):
    """Where the lowest and the highest ink is, in the drawing."""
    (left, bottom), (right, top) = drawing.extent()
    wide = max(right - left, top - bottom, 0.001) * 1.5
    left, top = (left + right - wide) / 2, (bottom + top + wide) / 2
    a, b, c, d = ink(rendered(drawing, (1000, 1000), 1000 / wide, left, top)).getbbox()
    return left + a * wide / 1000, top - b * wide / 1000, left + c * wide / 1000, top - d * wide / 1000


@pytest.mark.parametrize("path", SCREENS, ids=lambda path: path.stem)
def test_a_picture_is_like_the_screen(path):
    drawing = as_on_screen(oldcad.read(path))
    drawing.objects = [item for item in drawing.objects if drawing.layers[item.layer or min(drawing.layers)].visible]
    with Image.open(path.parent / "pictures" / f"{path.name}.png") as picture:
        theirs = ink(without_mouse(picture.convert("RGB").crop(WINDOWS[path.parent])))
    # The dot in the middle of an arc is only on the screen, and it can be outside the rest.
    alone = theirs.filter(ImageFilter.BoxBlur(2)).point(lambda value: 255 * (value > 25))
    left, top, right, bottom = ImageChops.multiply(theirs, alone).getbbox()
    a, b, c, d = corners(drawing)
    zoom = (right - left - 1) / (c - a) if c - a > b - d else (bottom - top - 1) / (b - d)
    worst = []
    for more in (0, 1.5, -1.5):
        size = zoom * (1 + more / max(right - left, bottom - top))
        for across in (-1, 0, 1):
            x = (a + c) / 2 - ((left + right) / 2 + across / 2) / size
            y = (b + d) / 2 + (top + bottom) / 2 / size
            worst.append(wrong_pixels(ink(rendered(drawing, theirs.size, size, x, y)), theirs, 128, reach=2))
    assert min(worst) < WRONG
