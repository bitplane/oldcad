"""Our pictures against the program's screen, at the view that's in each file."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "cad-vantage"
# How many pixels in a thousand can be wrong. Letters are in another font.
SHOWN = {
    "02-lines": 0.5,
    "03-colors": 0.5,
    "04-circles-arcs": 1,
    "05-points": 0.5,
    "06-text-justify": 10,
    "07-text-angle": 9,
    "14-view-zoomed": 0.5,
    "15-edit-before": 1,
    "18-edit-scaled": 2,
    "21-snaps": 0.5,
    "compass": 2,
    "practice-boat": 0.5,
    "fine/arc": 0.5,
    "fine/lwide": 0.5,
    "fine/xf0": 4,
    "fine/xfrot90": 3,
    "fine/vr00": 1,
    "fine/vra30": 1,
    "fine/vra30o30": 1,
    "written/ALL": 6,
    "written/COMPASS2": 3,
    "written/LINES": 2,
    "written/TURNED1": 10,
    "written/TURNED2": 11.5,
}


def ours_and_theirs(name):
    path = DATA / f"{name}.dwg"
    drawing = oldcad.read(path)
    with Image.open(path.parent / "screen" / f"{path.stem}.png") as picture:
        theirs = picture.convert("L")
    left, bottom, _, top = drawing.source.header.view
    (layer,) = drawing.layers.values()
    left, bottom, top = (value / layer.scale for value in (left, bottom, top))
    zoom = theirs.height / (top - bottom)
    frame = raster.frame(drawing)
    frame.box = left, bottom, left + theirs.width / zoom, top
    return raster.render(drawing, theirs.size, (zoom, zoom), 1 / zoom, frame).convert("L"), theirs


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    ours, theirs = ours_and_theirs(name)
    # The edge of the window is in some of the pictures.
    inside = 2, 2, ours.width - 2, ours.height - 2
    ours, theirs = ours.crop(inside), theirs.crop(inside)
    assert ours.getextrema()[0] < 100
    assert wrong_pixels(ours, theirs) <= SHOWN[name]
