"""Our pictures against the program's screen, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.model.shapes import Arc, Dimension, Line
from oldcad.shared import curves, raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "tigercad" / "fine"
MIDDLE = 510, 337.5
FIT = 645.5, 429  # pixels that everything but the texts is made to fit
SPACING = 2.4  # pixels in a millimetre, for hatching

# The most pixels in a thousand that can be wrong. The dashes don't start and stop in the same places.
SHOWN = {
    "arc-3point-major": 0.1,
    "arc-bullets-both": 0.1,
    "arc-chain-thick": 0.6,
    "circle-construction": 0.1,
    "circles-concentric": 0.1,
    "curve-5-points": 0.1,
    "dim-angle-120": 0.4,
    "dim-angle-90": 0.1,
    "dim-angle-45-other-side": 0.4,
    "dim-label-below": 0.1,
    "dim-label-outside": 0.1,
    "dim-large-diameter": 0.2,
    "dim-large-sloped": 0.2,
    "dim-large-vertical": 0.2,
    "dim-radius-inside": 0.1,
    "dim-short": 0.1,
    "dim-two": 0.1,
    "hatch-circle-right": 0.1,
    "hatch-copied-scaled-2": 0.1,
    "hatch-on-line-right": 0.1,
    "hatch-six-corners": 0.1,
    "line-arrow-length-20": 0.3,
    "line-bullet-diameter-10": 0.1,
    "line-huge": 0.1,
    "line-thick-dashed": 0.6,
    "line-thin-chain": 0.2,
    "line-tiny": 0.1,
    "many-400-lines": 0.1,
    "region-none": 0.1,
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def corners(drawing):
    for item in drawing.objects:
        for shape in item.shapes:
            if isinstance(shape, Line):
                yield from shape.points
            elif isinstance(shape, Arc):
                yield from curves.flatten(shape, shape.radius / 1e6)
            elif isinstance(shape, Dimension):
                yield shape.points[2 if shape.kind == "linear" else 1]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    with Image.open(DATA / "pictures" / f"{name}.png") as screen:
        theirs = screen.convert("RGB")
    drawing = oldcad.read(DATA / f"{name}.tgc")
    xs, ys = zip(*corners(drawing), strict=True)
    zoom = min(
        pixels / (max(values) - min(values))
        for pixels, values in zip(FIT, (xs, ys), strict=True)
        if max(values) > min(values)
    )
    left = (min(xs) + max(xs)) / 2 - MIDDLE[0] / zoom
    bottom = (min(ys) + max(ys)) / 2 - (theirs.height - 1 - MIDDLE[1]) / zoom
    frame = raster.frame(drawing)
    frame.box = left, bottom, left + theirs.width / zoom, bottom + theirs.height / zoom
    frame.paper = SPACING / zoom
    ours = raster.render(drawing, theirs.size, (zoom, zoom), 1 / zoom, frame)
    assert wrong_pixels(ours.convert("L"), theirs.convert("L"), tolerance=40) <= SHOWN[name]
