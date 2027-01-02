"""Our pictures against the plots that the programs made of the same drawings."""

import itertools
import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.model.shapes import Area, Text
from oldcad.shared import curves, lettering

DATA = Path(__file__).parents[1] / "data"
PLOTS = sorted(
    plot
    for name in ("aegis-draw-plus", "aegis-draw-2000")
    for plot in (*(DATA / name).glob("*.hpgl"), *(DATA / name / "fine").glob("*.hpgl"))
    if plot.with_suffix("").exists()
)
# In feet, or without a hidden layer. The files don't say so.
OTHERS = "dim-feet-80", "dim-feet-80ft6in", "dim-units-feet", "layers-b0-hidden", "layers-two-b0-hidden"
ROUNDED = (
    "aegis-draw-2000",
    "dim-diagonal",
)  # its points have fewer digits since it was saved, and so the number has more
WIDE, HIGH = 15000, 10000  # steps of the plotter that a sheet can be
OFF = 0.35  # in a sheet that's 168 wide. The program draws a circle as 72 lines, and a heavy line as a few thin ones


def strokes(plot):
    found = []
    for pen, x, y in re.findall(r"(PU|PD);PA\s*(-?\d+),\s*(-?\d+)", plot.read_text("latin-1")):
        if pen == "PU":
            found.append([])
        found[-1].append((int(x), int(y)))
    return [stroke for stroke in found if len(stroke) > 1]


def lines(drawing):
    for seen in drawing.walk():
        shape = curves.moved(seen.shape, seen.place, 0.005) if seen.place else seen.shape
        if isinstance(shape, Text):
            yield from lettering.lines(shape).lines
        elif isinstance(shape, Area):
            for edge in shape.boundaries:
                yield from [[*edge, edge[0]]] if isinstance(edge, list) else curves.strokes(edge, 0.005)
        else:
            yield from curves.strokes(shape, 0.005)


def dots(found, step):
    """Points along some lines, by the square that they're in."""
    squares = {}
    for line in found:
        for a, b in itertools.pairwise(line):
            count = max(1, int(math.dist(a[:2], b[:2]) / step * 4))
            for place in range(count + 1):
                x, y = (p + (q - p) * place / count for p, q in zip(a[:2], b[:2], strict=True))
                squares.setdefault((int(x // step), int(y // step)), []).append((x, y))
    return squares


def furthest(ours, theirs, step):
    """How far any of our points is from the nearest of theirs, up to a step or two."""
    most = 0
    for (across, up), points in ours.items():
        near = [p for a in (-1, 0, 1) for b in (-1, 0, 1) for p in theirs.get((across + a, up + b), ())]
        for point in points:
            most = max(most, min((math.dist(point, other) for other in near), default=2 * step))
    return most


@pytest.mark.parametrize("plot", PLOTS, ids=lambda path: f"{path.relative_to(DATA).parts[0]}-{path.stem}")
def test_lines_are_where_the_program_plots_them(plot):
    if plot.stem in OTHERS or (plot.parents[1].name, plot.stem) == ROUNDED:
        return
    drawing = oldcad.read(plot.with_suffix(""))
    left, bottom, wide, _ = drawing.source.sheet
    zoom = wide / WIDE
    right, top, step = left + wide, bottom + HIGH * zoom, wide / 168 * OFF
    theirs = [[(left + x * zoom, bottom + y * zoom) for x, y in stroke] for stroke in strokes(plot)]
    ours = list(lines(drawing))
    # What's outside the sheet is cut off at its edge.
    inside = [line for line in ours if all(left <= x <= right and bottom <= y <= top for x, y, *_ in line)]
    assert furthest(dots(inside, step), dots(theirs, step), step) < step
    source = drawing.source
    if not any(one.looks & 1 for one in (*source.elements, *(one for part in source.parts for one in part.elements))):
        assert furthest(dots(theirs, step), dots(ours, step), step) < step
