"""Our pictures against what DesignCAD showed for the same drawings."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "designcad"
SCALE = 8  # pixels to the unit
LEFT, BASE = 15, 603  # where 0,0 is
MOVED = {"double-lines": (-19, 582)}
# How many pixels in a thousand can be wrong. Its letters are thinner than ours, and its hatches start elsewhere.
MOST = {
    "text": 8,
    "text-vector": 18.5,
    "text-arc-vector": 3,
    "dimensions": 3,
    "dimensions-2": 3,
    "dimension-styles": 5,
    "double-lines": 2.2,
    "colours": 1,
}
NAMES = (
    "arcs",
    "circles",
    "curves",
    "curves-as-lines",
    "elliptical",
    "groups",
    "hatch-ways",
    "layers",
    "lines",
    "marks",
    "mixed",
    "planes",
    "symbols",
    *MOST,
)


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


@pytest.mark.parametrize("name", NAMES)
def test_matches_what_it_shows(name):
    with Image.open(DATA / "screen" / f"{name}.png") as image:
        screen = image.convert("L")
    drawing = oldcad.read(DATA / f"{name}.dcd")
    left, base = MOVED.get(name, (LEFT, BASE))
    frame = raster.frame(drawing)
    (width, height), half = screen.size, 0.5
    right, bottom = width - left - half, height - base - half
    frame.box = (-left - half) / SCALE, -bottom / SCALE, right / SCALE, (base + half) / SCALE
    ours = raster.render(drawing, screen.size, (SCALE, SCALE), 1 / SCALE, frame).convert("L")
    share = wrong_pixels(*(image.point(lambda level: 255 * (level > 240)) for image in (ours, screen)))
    most = MOST.get(name, 0.5)
    print(f"{name}: {share:.2f} wrong in a thousand, {most} allowed")
    assert share <= most
