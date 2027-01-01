"""What oldcad reads from drawings, against the DXF files that Visual CADD made from the same ones."""

import itertools
import math
from pathlib import Path

import pytest

import oldcad
from oldcad.model.shapes import Area, Lines, Text
from oldcad.shared import curves

DATA = Path(__file__).parents[1] / "data" / "visual-cadd"
PAIRS = {path.stem: path for path in sorted((DATA / "fine").glob("*.dxf"))}
PAIRS["MILLDIAL"] = DATA / "mill-dial" / "MILLDIAL.DXF"
near = pytest.approx


def sides(drawing):
    """Every straight piece of what's drawn, with its colour. Curves are cut up."""
    found = []
    for seen in drawing.walk():
        shape = seen.shape
        if isinstance(shape, Text) or not (hasattr(shape, "pen") or isinstance(shape, Area)):
            continue
        if isinstance(shape, Lines):
            paths = shape.lines
        elif isinstance(shape, Area):
            paths = [curves.flatten(edge, 1e-2) if not isinstance(edge, list) else edge for edge in shape.boundaries]
            paths = [[*path, path[0]] for path in paths]
        else:
            paths = [curves.flatten(shape, 1e-2)]
            if getattr(shape, "closed", False):
                paths = [[*paths[0], paths[0][0]]]
        colour = shape.fill.colour if isinstance(shape, Area) else shape.pen.colour
        colour = seen.colour if colour.by == "symbol" else colour
        for path in paths:
            path = [(seen.place.point(point) if seen.place else point)[:2] for point in path]
            found += [(a, b, colour.number) for a, b in itertools.pairwise(path)]
    return found


def distance(point, side):
    (ax, ay), (bx, by), _ = side
    x, y = bx - ax, by - ay
    square = x * x + y * y
    along = max(0, min(1, ((point[0] - ax) * x + (point[1] - ay) * y) / square)) if square else 0
    return math.dist(point, (ax + along * x, ay + along * y))


def furthest(some, others):
    """How far anything is from the nearest thing of the same colour in the other drawing."""
    most = 0
    for a, b, colour in some:
        same = [side for side in others if side[2] == colour]
        for part in (0, 0.3, 0.7, 1):
            point = a[0] + (b[0] - a[0]) * part, a[1] + (b[1] - a[1]) * part
            most = max(most, min((distance(point, side) for side in same), default=math.inf))
    return most


# These have something that the export doesn't: it draws a curve as straight lines between the points that were
# typed, and leaves out a dimension's line if the arrows are longer.
CURVED = ("CURVE", "MIX")
SHORTER = ("DIMHOR",)


@pytest.mark.parametrize("name", [name for name in PAIRS if name not in CURVED])
def test_same_lines(name):
    ours, theirs = (sides(drawing) for drawing in both(name))
    # It cuts an ellipse into rather long pieces, and writes six decimals.
    rough = 0.03 if name.startswith("ELLIPSE") else 0.02
    assert bool(ours) == bool(theirs)
    assert furthest(theirs, ours) < rough
    assert name in SHORTER or furthest(ours, theirs) < rough


@pytest.mark.parametrize("name", ["TEXTABC", "TEXTH2", "DIMHOR", "DIMHORS", "MIX", "MILLDIAL"])
def test_same_text(name):
    ours, theirs = ([seen.shape for seen in drawing.walk() if isinstance(seen.shape, Text)] for drawing in both(name))
    assert ours
    for our, their in zip(ours, theirs, strict=True):
        assert (our.text, our.height) == (their.text, near(their.height, abs=1e-5))
        assert our.angle == near(their.angle, abs=1e-5)
        # It takes other widths for some of the letters when it puts one in the middle.
        assert our.position[:2] == near(their.position[:2], abs=0.02 * our.height)


def both(name):
    source = next(path for path in PAIRS[name].parent.iterdir() if path.name == f"{name}.VCD")
    return oldcad.read(source), oldcad.read(PAIRS[name])
