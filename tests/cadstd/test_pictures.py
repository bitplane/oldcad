"""Our pictures against the screen of CadStd Lite, and our lines against the ones that it sent to a plotter."""

import itertools
import math
import re
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Area, Text
from oldcad.shared import curves, lettering, raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "cadstd-lite"
# Where the edge of the sheet is on the screen, if it's not in the usual place. It has dashes, which aren't ours.
EDGE = (31, 43, 777, 570)
EDGES = {
    "15-version-5": (29, 28, 780, 559),
    "18-upright-paper": (205, 24, 603, 588),
    "bicycle": (53, 22, 756, 565),
    "bicycle-6": (39, 24, 769, 589),
    "wheel": (53, 22, 756, 565),
}
WRONG = 0.1  # pixels in a thousand
WHEELS = {"bicycle": 1.5, "bicycle-6": 1, "wheel": 0.5}  # it draws wide circles with straight lines
AXIS = 38  # how long the arrows at 0,0 are
# The colours of what's selected are others, and a small sheet has a wide edge.
SHOWN = sorted({path.stem for path in DATA.glob("screen/*.png")} - {"14-simplified-selected", "20-custom-paper"})
STEPS = 40  # to a millimetre, in a plot


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_screen(name):
    with Image.open(DATA / "screen" / f"{name}.png") as picture:
        theirs = picture.convert("L")
    drawing = oldcad.read(DATA / f"{name}.cad")
    left, top, right, bottom = edge = EDGES.get(name, EDGE)
    wide, tall = drawing.front.size
    dots = (right - left) / wide, (bottom - top) / tall
    low = (bottom + 0.5 - theirs.height) / dots[1]
    box = (-(left + 0.5) / dots[0], low, (theirs.width - left - 0.5) / dots[0], low + theirs.height / dots[1])
    frame = raster.frame(drawing)
    ours = raster.render(drawing, theirs.size, dots, 1 / dots[0], raster.Frame(box, frame.turn, frame.solid))
    view = drawing.views[1]
    x, y = (place / view.scale * scale for place, scale in zip(view.origin, dots, strict=True))
    x, y = left + x, bottom - y
    pictures = []
    for picture in (ours.convert("L"), theirs):
        pen = ImageDraw.Draw(picture)
        pen.rectangle([(left - 1, top - 1), (right + 1, bottom + 1)], outline=0, width=3)
        pen.rectangle([(x - AXIS, y - 4), (x + AXIS, y + 4)], fill=0)
        pen.rectangle([(x - 4, y - AXIS), (x + 4, y + AXIS)], fill=0)
        pen.rectangle([(0, 0), (theirs.width - 1, theirs.height - 1)], outline=0)
        # A dark line counts as much as a light one.
        pictures.append(picture.point(lambda value: min(255, value * 3)))
    assert edge and wrong_pixels(*pictures) <= WHEELS.get(name, WRONG)


def plotted(name):
    """The lines in a plot, in millimetres."""
    lines, at = [], (0, 0)
    text = re.sub(r"[\r\n]", "", (DATA / "printed" / f"{name}.hpg").read_text())
    for down, x, y in re.findall(r"P([UD])(\d+),(\d+)", text):
        new = int(x) / STEPS, int(y) / STEPS
        lines += [(at, new)] if down == "D" else []
        at = new
    return lines


def away(point, line):
    """How far a point is from a line."""
    (x, y), (a, b) = line
    across, up = a - x, b - y
    size = across * across + up * up
    part = max(0, min(1, ((point[0] - x) * across + (point[1] - y) * up) / size)) if size else 0
    return math.hypot(point[0] - x - part * across, point[1] - y - part * up)


@pytest.mark.parametrize("name", ["12-one-of-each", "bicycle-6"])
def test_lines_are_where_they_are_in_its_plots(name):
    drawing = oldcad.read(DATA / f"{name}.cad")
    view, lines = drawing.views[1], plotted(name)
    size = UNITS[drawing.unit] / view.scale
    points = []
    for found in drawing.walk():
        shape = found.shape
        if isinstance(shape, Text):
            strokes = lettering.lines(shape).lines
        elif isinstance(shape, Area):
            strokes = shape.boundaries
        else:
            strokes = curves.strokes(shape, 0.02 / size)
        # Those of a line with dashes can be in a gap.
        reach = 0.15 + max(getattr(shape, "pen", None) and shape.pen.dashes[1::2] or (0,)) / 2
        points += [(point, reach) for point in itertools.chain(*strokes)]
    assert len(points) > 300
    for point, reach in points:
        x, y = ((value + start) * size for value, start in zip(point, view.origin, strict=True))
        assert any(away((x, y), line) <= reach for line in lines), (x, y)
