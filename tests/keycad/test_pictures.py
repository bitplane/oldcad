"""Our pictures against what Key CAD Complete plotted and showed for the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad import raster

DATA = Path(__file__).parents[1] / "data" / "keycad"
SHEET = 520, 354  # dots across and up the screen, where a dot is a little taller than it's wide
CORNER = 11, 456  # of the sheet, at the bottom left
WINDOW = 8, 18, 538, 458
STEPS = 1016  # of the plotter in an inch


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ours(path, corner, sheet, size):
    """Our picture of a drawing, with its sheet this big in pixels and its corner at the given one."""
    drawing = oldcad.read(path)
    frame = raster.frame(drawing)
    _, (across, up) = drawing.source.frame.steps[:2][0], drawing.source.frame.steps[1]
    across = drawing.source.frame.steps[0][0]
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
    mine = ours(path, (CORNER[0] - left, CORNER[1] - top), SHEET, size)
    return mine, shown(path).crop(WINDOW)
