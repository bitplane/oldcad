"""Drawings from CYCAS for the Amiga that we drew, beside what the program exported from them."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cycasamiga
from oldcad.formats.cycasamiga.document import Document
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from tests.cycas.exports import same_plan
from tests.hatching import hatches

OURS = Path(__file__).parents[1] / "data" / "cycas-amiga"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix.lower() in (".cyc", ".sym", ".part"))
near = pytest.approx


def read(name):
    return oldcad.read(OURS / name)


def shapes(new, kind=object):
    return [shape for item in new.objects for shape in item.shapes if isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_same_drawing_has_the_same_bytes(path):
    new = oldcad.read(path)
    raster.draw(new, (120, 90))
    data, notes = cycasamiga.write(new)
    assert data == path.read_bytes() == Document.parse(data).to_bytes() and not notes


@pytest.mark.parametrize("name", ["02-circle", "checks/signs", "checks/fonts", "checks/dimensions"])
def test_the_plan_is_the_one_that_the_program_exports(name):
    assert same_plan(OURS / f"{name}.eps", read(f"{name}.cyc"))


def ends(name):
    """The ends of the lines in a DXF, in metres."""
    text = (OURS / "fine" / f"{name}.DXF").read_text("latin-1").split("ENTITIES")[1]
    pairs = re.findall(r"^ *(\d+)\r?\n(.*?)\r?$", text, re.MULTILINE)
    found, now = [], {}
    for code, value in pairs:
        if code == "0":
            now = {}
            found.append(now)
        now[code] = value.strip()
    lines = [one for one in found if one.get("0") == "LINE"]
    return [[(float(one[x]) / 100, float(one[y]) / 100) for x, y in (("10", "20"), ("11", "21"))] for one in lines]


@pytest.mark.parametrize("name", ["DOOR1", "WIN1", "OPEN2"])
def test_openings_are_where_a_dxf_has_them(name):
    new = read(f"fine/{name}.CYC")
    ours = [
        tuple(point[:2]) for shape in new.find(Line, *([type(one) for one in new.find()])) for point in _ends(shape)
    ]
    theirs = {point for line in ends(name) for point in line}
    shifts = {(round(a[0] - b[0], 4), round(a[1] - b[1], 4)) for a in ours for b in [min(theirs)]}
    assert theirs and any(
        all(min(math.dist((x + dx, y + dy), place) for place in ours) < 0.002 for x, y in theirs) for dx, dy in shifts
    )


def _ends(shape):
    lines = shape.lines if hasattr(shape, "lines") else [shape.points] if isinstance(shape, Line) else []
    return [point for line in lines for point in (line[0], line[-1])]


def test_every_kind_of_record():
    assert shapes(read("fine/LINE.CYC"), Line)
    (circle,) = shapes(read("fine/CIRC4.CYC"), Arc)
    assert circle.end - circle.start == near(math.tau)
    assert shapes(read("fine/ELL3.CYC"), Ellipse) and hatches(shapes(read("fine/HATCH30.CYC"), Area))
    points = shapes(read("fine/SPLINE1.CYC"), Bezier)[0].points
    assert [value for point in points for value in point] == near([0, 0, 12, 0, 2, 4, 12, 0])
    (line,) = shapes(read("fine/3DLINE1.CYC"), Line)
    assert [point[2] for point in line.points] == near([1, 4])
    (tube,) = shapes(read("fine/TUBE1.CYC"), Mesh)
    assert len(tube.faces) > 4
    (text,) = shapes(read("06-text.cyc"), Text)
    assert (text.text, text.height, text.font) == ("WINDOW", 5, "SimpelProp") and text.on_paper
    new = read("08-room.cyc")
    (wall, _, size, room) = new.objects
    assert wall.trade.thickness == near(1.1667, abs=1e-3) and [hole.kind for hole in wall.trade.openings] == ["window"]
    assert room.trade.name == "" and room.attributes["area"].value == "48.17 m2"
    lengths = [math.dist(one.places[2], one.places[3]) for one in shapes(new, Dimension)[-3:]]
    assert lengths == near([15.6667, 1.01, 26.1567], abs=1e-3) and size.word == "dimension"


def test_pens_and_dashes():
    def pen(name):
        return shapes(read(f"fine/{name}.CYC"), Line)[0].pen

    assert [pen(name).width for name in ("LINE", "PEN2", "PEN3", "PEN4")] == near(
        [0.1235, 0.2469, 0.3528, 0.5292], abs=1e-3
    )
    assert [len(pen(name).dashes) for name in ("LINE", "LTYPE2", "LTYPE3", "LTYPE4")] == [0, 2, 2, 4]


def test_scale_and_layers():
    assert read("fine/SCALE50.CYC").layers[0].scale == 50
    new = read("05-layered.cyc")
    assert [layer.name for layer in new.layers.values()] == ["Layer 0", "LayerIsometry1"]
    assert {item.layer for item in new.objects} == {0, 1}


def test_a_damaged_file():
    data = (OURS / "10-cuboid.cyc").read_bytes()
    for size in (11, 40, 300, len(data) - 1):
        with pytest.raises(FormatError):
            cycasamiga.read(data[:size])
    new = cycasamiga.read(data[:-9000], tolerant=True)
    assert new.objects and new.problem
