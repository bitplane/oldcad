"""Our pictures against the program's plots of the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

FINE = Path(__file__).parents[1] / "data" / "autosketch-acorn" / "fine"
INCH = 60  # pixels
UNIT = 1021  # what an inch is in the plots
SIZE = 620, 520
EDGE = 0, 20, 600, 520  # what's on the paper in both
# These go over the edge of the paper.
OUTSIDE = (
    "a_box_30",
    "a_ring_90",
    "a_ring_cw",
    "circ_neg",
    "d_v_neg",
    "l_large",
    "l_negative",
    "many300",
    "mix",
    "pt_neg",
)
OUTSIDE += "s_limits", "e_scal_box", "e_rot_box"
PLOTS = [path for path in sorted((FINE / "plot").glob("*,deb")) if path.name[:-4] not in OUTSIDE]


def plotted(path):
    """The lines in one of the program's plots."""
    picture = Image.new("L", SIZE, 255)
    draw, at, down = ImageDraw.Draw(picture), None, False
    for command in path.read_text("latin-1").split(";"):
        if command in ("PU", "PD"):
            down = command == "PD"
        elif command.startswith("PA"):
            x, y = (int(value) * INCH / UNIT for value in command[2:].split(","))
            point = x, SIZE[1] - y
            if down:
                draw.line([at, point], 0)
            at = point
    return picture


@pytest.mark.parametrize("path", PLOTS, ids=lambda path: path.stem)
def test_the_same_as_its_plot(path, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    drawing = oldcad.read(FINE / "skd" / f"{path.name[:-4]},de9")
    drawing.unit = "in"
    paper = raster.Frame((0, 0, *(length * 25.4 / INCH for length in SIZE)))
    ours = raster.render(drawing, SIZE, (INCH / 25.4,) * 2, 25.4 / INCH, paper)
    ours = ours.convert("L").point(lambda value: 0 if value < 250 else 255)
    assert wrong_pixels(ours.crop(EDGE), plotted(path).crop(EDGE)) < 0.4


def test_the_picture_of_a_whole_drawing():
    drawing = oldcad.read(next(FINE.parent.rglob("compass_rose,de9")))
    picture, missing = raster.draw(drawing, size=(480, 360))
    assert not missing
    colours = {colour for _, colour in picture.convert("RGB").getcolors(100000)}
    assert {(255, 0, 0), (0, 0, 255), (255, 255, 255)} <= colours
