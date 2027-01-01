"""Models from VersaCAD's 3D program, compared with the drawings and the numbers that they were made from."""

import math
from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.formats import versacadmac
from oldcad.model.shapes import Line
from oldcad.shared import raster

HERE = Path(__file__).parents[1] / "data" / "versacad-mac" / "3d"
near = pytest.approx


def only(name):
    made = oldcad.read(HERE / f"{name}.3D")
    (item,) = made.objects
    return made, item.shapes[0]


@pytest.mark.parametrize("name, high", [("ext-z20", 20), ("ext-z40", 40), ("box3d", 20)])
def test_a_box(name, high):
    _, mesh = only(name)
    assert sorted(mesh.points) == [(x, y, z) for x in (55, 161) for y in (80, 144) for z in (0, high)]
    assert len(mesh.faces) == 6 and len(mesh.edges) == 12


@pytest.mark.parametrize("name, turn", [("rev-180", 180), ("turn-360", 360)])
def test_turned_about_x(name, turn):
    """The same rectangle, with 32 steps round the x axis."""
    _, mesh = only(name)
    assert {round(x, 3) for x, _, _ in mesh.points} == {55, 161}
    away = [math.hypot(y, z) for _, y, z in mesh.points]
    assert (min(away), max(away)) == near((80, 144), abs=20)
    behind = min(z for _, _, z in mesh.points) < -1 and max(z for _, _, z in mesh.points) > 1
    assert behind == (turn == 360)


@pytest.mark.parametrize("name", ["ext-z20", "ext-z40", "rev-180", "shapes", "turn-360"])
def test_seen_as_the_program_does(name):
    """Its picture has the same shape as the screen, which may cut off some of it."""
    made, _ = only(name)
    screen = Image.open(HERE / f"{name}.3D.png").convert("L").crop((34, 46, 604, 453))
    whole = ImageChops.invert(screen.point(lambda value: 255 * (value > 100)))
    ours = ImageChops.invert(raster.draw(made, (1200, 1200))[0].convert("L").point(lambda value: 255 * (value > 200)))
    (left, top, right, bottom), box = whole.getbbox(), ours.getbbox()
    if top:
        assert (right - left) / (bottom - top) == near((box[2] - box[0]) / (box[3] - box[1]), rel=0.03)
    else:
        assert (right - left) / (bottom - top) >= (box[2] - box[0]) / (box[3] - box[1])


def test_damaged_and_other_files():
    data = (HERE / "shapes.3D").read_bytes()
    assert versacadmac.accepts(data[:16])
    assert not versacadmac.accepts(b';; HMF V1.0 TEXT\r(Segment "part" ())' + b" " * 20000)
    for cut in range(400, len(data), 997):
        with pytest.raises(oldcad.FormatError):
            versacadmac.read(data[:cut])
        assert versacadmac.read(data[:cut], tolerant=True).problem
    for old, new in ((b"0.0", b"1e999"), (b"(Polygon ((", b"(Polygon ("), (b"(", b"((" * 300)):
        assert versacadmac.read(data.replace(old, new, 60), tolerant=True).problem


def test_it_can_be_saved_flat():
    data, notes = versacadmac.write(only("ext-z20")[0])
    assert "solid" in " ".join(map(str, notes))
    assert all(isinstance(item.shapes[0], Line) for item in versacadmac.read(data).objects)
