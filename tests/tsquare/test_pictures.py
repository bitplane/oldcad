"""Our lines against the ones that T-Square sent to its plotter, and our pictures against its screen."""

import itertools
import math
import re
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.model.shapes import Area, Marker, Reference, Text
from oldcad.shared import curves, lettering, raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "t-square"
# How far apart the two can be, in millimetres, for the letters and for everything else.
LETTERS, LINES = 0.6, 0.05
PLOTTED = [
    "arrows",
    "copies",
    "curves",
    "dims",
    "exploded",
    "fillets",
    "labels",
    "moredims",
    "nodes",
    "scale50",
    "symbols",
    "text",
    "fine/arc-lower",
    "fine/balloon",
    "fine/dim-slant",
    "fine/symbol-mirrored",
    "fine/symbol-scale2x1",
    "fine/text-slant15",
]
# Pixels to a millimetre on an A3 sheet, where its corner is, and what isn't a menu or a message.
DOTS, ZERO, INSIDE = (1.44, 1.437), (0.4, 463.5), (0, 20, 640, 455)
SHOWN = [
    "arrows",
    "belt",
    "circles",
    "copies",
    "curves",
    "dims",
    "edited",
    "exploded",
    "fillets",
    "hatch",
    "labels",
    "levels",
    "lines",
    "moredims",
    "nested",
    "origin",
    "pens",
    "ring",
    "saw-drive",
    "scale50",
    "symbols",
    "tangents",
    "text",
]
# How many pixels in a thousand can be different. The mouse pointer is 0.29, and ours aren't solid if lines are close.
WRONG, CLOSE = 0.6, {"hatch": 4.4}
STEPS = 40  # to a millimetre, in a plot


def plotted(path):
    """The lines in a plot, in millimetres."""
    text = path.read_bytes().decode("latin-1")
    zero = [int(value) for value in re.search(r"IP\s*(-?\d+),\s*(-?\d+)", text).groups()]

    def place(x, y):
        return (x - zero[0]) / STEPS, (y - zero[1]) / STEPS

    lines, at, down = [], None, False
    for word in re.sub(r"[\r\n]", "", text).split(";"):
        code, numbers = word.strip()[:2], re.findall(r"-?[\d.]+", word[2:])
        if code in ("PU", "PD"):
            down = code == "PD"
        elif code == "PA":
            new = place(*map(float, numbers))
            lines += [(at, new)] if down and at else []
            at = new
        elif code == "AA":
            (x, y), turn = place(*map(float, numbers[:2])), math.radians(float(numbers[2]))
            radius, start = math.dist((x, y), at), math.atan2(at[1] - y, at[0] - x)
            angles = [start + turn * step / 90 for step in range(91)]
            points = [(x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in angles]
            lines += itertools.pairwise(points)
            at = points[-1]
    return lines


def ours(drawing):
    """The ends of all our lines on the sheet, and whether they're of letters."""
    view = drawing.views[1]
    for found in drawing.walk():
        shape = found.shape
        if isinstance(shape, (Marker, Reference)) or isinstance(shape, Area) and (shape.fill.rules):
            continue
        shape = curves.moved(shape, found.place, 0.001) if found.place else shape
        if isinstance(shape, Text):
            lines = lettering.lines(shape).lines
        elif isinstance(shape, Area):
            lines = [[*edge, edge[0]] for edge in shape.boundaries]
        else:
            lines = curves.strokes(shape, 0.02 * view.scale)
        for line in lines:
            for point in line:
                place = tuple((value + start) / view.scale for value, start in zip(point, view.origin, strict=True))
                yield isinstance(shape, Text), place


def away(point, line):
    """How far a point is from a line."""
    (x, y), (a, b) = line
    across, up = a - x, b - y
    size = across * across + up * up
    part = max(0, min(1, ((point[0] - x) * across + (point[1] - y) * up) / size)) if size else 0
    return math.hypot(point[0] - x - part * across, point[1] - y - part * up)


@pytest.mark.parametrize("name", PLOTTED)
def test_lines_are_where_they_are_in_its_plots(name):
    path = DATA / f"{name}.drw"
    lines = plotted(next(one for one in path.parent.iterdir() if one.name.lower() == f"{path.stem}.plt"))
    points = list(ours(oldcad.read(path)))
    assert points
    for letter, point in points:
        reach = LETTERS if letter else LINES
        assert any(away(point, line) <= reach for line in lines), (letter, point)


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_screen(name):
    with Image.open(DATA / "screen" / f"{name}.png") as picture:
        theirs = picture.convert("L")
    drawing, dot = oldcad.read(DATA / f"{name}.drw"), 1 / DOTS[0]
    frame = raster.frame(drawing)
    box = [start / dots for start, dots in zip((-ZERO[0], ZERO[1] - theirs.height), DOTS, strict=True)]
    box += [(theirs.width - ZERO[0]) / DOTS[0], ZERO[1] / DOTS[1]]
    frame = raster.Frame(tuple(box), frame.turn, frame.solid)
    ours = raster.render(drawing, theirs.size, DOTS, dot, frame).convert("L")
    assert wrong_pixels(ours.crop(INSIDE), theirs.crop(INSIDE)) <= CLOSE.get(name, WRONG)
