"""What's in FastCAD's files, against what was typed into it and what it wrote to other formats."""

import io
import itertools
import math
from pathlib import Path

import pytest

import oldcad
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Dimension,
    Ellipse,
    Line,
    Lines,
    Marker,
    Reference,
    Text,
)
from oldcad.shared import curves
from tests.hatching import hatches

DATA = Path(__file__).parents[1] / "data" / "fastcad-32"
FIVE = [(1, 1), (3, 2), (2.5, 4), (6, 3.5), (8, 5)]
CORNERS = [(1, 1), (7, 2), (6, 5), (2, 4)]


def read(name):
    return oldcad.read(DATA / f"{name}.fcw")


def shapes(name):
    return [found.shape for found in read(name).walk()]


def near(points, wanted, away=1e-5):
    return len(points) == len(wanted) and all(math.dist(a[:2], b) < away for a, b in zip(points, wanted, strict=True))


def test_lines():
    (line,) = shapes("line")
    assert near(line.points, [(1, 2), (7, 3)])
    (path,), (closed,) = shapes("path"), shapes("poly")
    assert near(path.points, FIVE) and not path.closed
    assert near(closed.points, FIVE) and closed.closed
    assert shapes("pathclosed")[0].closed
    (cut,) = shapes("trimpath")
    assert math.dist(cut.points[-1], (4.25, 3.75)) < 0.01


def test_round_things():
    (circle,) = shapes("circle")
    assert isinstance(circle, Arc) and (circle.centre, circle.radius) == ((4, 3), 1.5)
    (arc,) = shapes("arc3")
    ends = curves.flatten(arc, math.inf)
    assert near(sorted([ends[0], ends[-1]]), [(1, 2), (6, 1)])
    assert math.isclose(math.dist(arc.centre, (3, 4)), arc.radius, rel_tol=1e-6)
    (ellipse,) = shapes("ellipse")
    assert ellipse.radii == pytest.approx((3.1623, 1.1068), abs=1e-4)
    assert ellipse.angle == pytest.approx(math.atan2(1, 3))
    (part,) = shapes("ellarc2")
    assert isinstance(part, Ellipse)
    ends = curves.flatten(part, 1e-3)
    ways = [math.degrees(math.atan2(y - 3, x - 4)) % 360 for x, y in (ends[0], ends[-1])]
    assert ways == pytest.approx([math.degrees(math.atan2(1, 2)), 200], abs=0.01)


@pytest.mark.parametrize("name", ["bezier", "breakspoly", "pspline", "spoly", "trimspl"])
def test_curves_go_where_the_program_says(name):
    ours = [point for shape in shapes(name) for point in curves.flatten(shape, 1e-4)]
    theirs = [found.shape for found in oldcad.read(DATA / f"{name}.dxf").walk()]
    points = [point for shape in theirs for point in curves.flatten(shape, 1e-3)]
    assert len(points) > 5

    def away(point):
        return min(_to_line(point, a, b) for a, b in itertools.pairwise(ours))

    # Its own points are on the curve, and the lines between them cut the corners a little.
    assert max(map(away, points)) < 0.02


def _to_line(point, a, b):
    size = math.dist(a, b) ** 2
    share = sum((p - q) * (r - q) for p, q, r in zip(point, a, b, strict=False)) / size if size else 0
    share = min(1, max(0, share))
    return math.dist(point[:2], [q + (r - q) * share for q, r in zip(a, b, strict=True)])


def test_kinds_of_curve():
    assert isinstance(shapes("spline")[0], BSpline)
    assert isinstance(shapes("bezier")[0], Bezier)


def test_areas():
    (box,) = shapes("fillsolid")
    assert isinstance(box, Area) and box.fill.cover == 1 and not box.fill.dots
    (holed,) = shapes("fhole")
    assert [type(edge) for edge in holed.boundaries] == [list, Arc]
    (dots,) = shapes("fdots")
    assert len(dots.fill.dots) == 8


def test_hatches():
    (item,) = read("fhatch").objects
    (hatch,) = hatches(item.shapes[:1])
    assert hatch.spacing == 0.5
    assert math.degrees(hatch.angle) == pytest.approx(30)
    # They're moved from the lower left corner of the box around it.
    drawn = next(shape for shape in item.drawn if isinstance(shape, Lines))
    cos, sin = math.cos(hatch.angle), math.sin(hatch.angle)
    rows = {round(((y - 1.2) * cos - (x - 1.1) * sin) / 0.5, 4) for line in drawn.lines for x, y in line}
    assert all(math.isclose(row, round(row), abs_tol=1e-3) for row in rows)


def test_colours():
    drawing = read("pal")
    colours = [found.shape.fill.colour.rgb for found in drawing.walk()]
    assert len(colours) == 256
    assert colours[:5] == [(0, 0, 0), (0, 255, 0), (224, 0, 0), (0, 0, 255), (255, 255, 0)]
    assert read("bkgnd").paper == (255, 255, 0)


def test_layers():
    drawing = read("layers")
    names = {layer.name: layer for layer in drawing.layers.values()}
    assert {"STANDARD", "WALLS", "PIPES", "Side notes"} <= set(names)
    assert not names["PIPES"].visible and names["Side notes"].visible
    assert not any(isinstance(found.shape, Arc) for found in drawing.walk())


def test_symbols():
    drawing = read("symall")
    (copy,) = drawing.objects
    (reference,) = copy.shapes
    assert isinstance(reference, Reference) and copy.name == "FLAG"
    assert reference.place.point((0, 0, 0))[:2] == pytest.approx((3, 2))
    # It was made wider and lower, and then turned.
    corner = 3 + 1.5 * 2 * math.cos(math.pi / 6) - 0.5 * 2.5 * math.sin(math.pi / 6)
    assert reference.place.point((2, 2.5, 0))[0] == pytest.approx(corner)
    copies = read("symcol").objects
    assert [item.shapes[0].colour.number for item in copies] == [2, 5]


def test_attributes():
    drawing = read("attsym")
    (copy,) = drawing.objects
    assert copy.attributes["SIZE"].value == "M12"
    assert [found.shape.text for found in drawing.walk() if isinstance(found.shape, Text)] == ["M12"]


def test_text():
    (text,) = shapes("textlines")
    assert text.text.count("\n") == 2
    x, y = text.position
    # The point is on the last of three lines, which are one and a half heights apart.
    assert (x, y) == pytest.approx((2, 4 + 2 * 1.5 * 0.4))
    assert shapes("textfont")[0].font == "Courier New"
    assert shapes("textital")[0].slant and not shapes("textital")[1].slant
    assert [shape.underlined for shape in shapes("textstyle") if isinstance(shape, Text)].count(True) == 1


@pytest.mark.parametrize(
    ("name", "words"),
    [
        ("dimh", "6.000"),
        ("dimv", "1.000"),
        ("dimp", "6.083"),
        ("dimdec", "6.1"),
        ("dimset", "about~6.1 +0.2 -0.1~off"),
        ("dimpre", "about 6.083"),
        ("dimsuf", "6.083 off"),
        ("dimtol", "6.083 ±0.000"),
        ("dimfix", "12.500"),
        ("dimstretch", "7.616"),
        ("dimfixstr", "12.500"),
        ("dima", "38.660°"),
        ("dimr", "R1.500"),
        ("dimd", "Ø3.000"),
    ],
)
def test_dimensions(name, words):
    item = next(item for item in read(name).objects if item.word == "dimension")
    assert isinstance(item.shapes[0], Dimension)
    assert [shape.text for shape in item.drawn if isinstance(shape, Text)] == [words]


def test_ordinates():
    item = next(item for item in read("dimo").objects if item.word == "dimension")
    assert sorted(shape.text for shape in item.drawn if isinstance(shape, Text)) == ["0.000", "1.750", "2.750"]


def test_arrows():
    counts = [sum(isinstance(shape, Area) for shape in item.shapes) for item in read("arrows").objects]
    assert counts == [1, 1, 2]


def test_depth():
    drawing = read("line3")
    assert drawing.objects[0].shapes[0].points == [(1, 1, 0), (4, 2, 3)]
    assert any("3D" in note.text for note in drawing.notes)


def test_what_is_not_drawn():
    action = next(item for item in read("action").objects if item.word == "action")
    assert isinstance(action.shapes[0], Marker) and action.attributes["command"].value == "ZEXT;"
    note = next(item for item in read("note").objects if item.word == "note")
    assert note.name == "Bolts" and "\n" in note.attributes["note"].value
    assert not read("fpictile").notes  # its picture is beside it
    alone = oldcad.read(io.BytesIO((DATA / "fpictile.fcw").read_bytes()))
    assert ["picture-lost"] == [note.code for note in alone.notes]


def test_units():
    assert [read(name).unit for name in ("line", "unitmm", "school-orchard")] == ["in", "mm", "ft"]
    (line, circle) = shapes("farmm")
    assert circle.radius == pytest.approx(7.3)
    assert line.points[0] == pytest.approx((412345.67, 98765.4), abs=0.03)


def test_orchard():
    drawing = read("school-orchard")
    trees = [item for item in drawing.objects if item.name == "APPLE"]
    kinds = [tree.attributes["KIND"].value for tree in trees]
    assert {kind: kinds.count(kind) for kind in kinds} == {"Golden": 6, "Red": 5, "Winesap": 4}
    places = {tree.shapes[0].place.origin[:2] for tree, kind in zip(trees, kinds, strict=True) if kind == "Winesap"}
    assert places == {(66, 12), (30, 36), (66, 60), (102, 36)}
    sizes = [shape.text for item in drawing.objects for shape in item.picture if isinstance(shape, Text)]
    assert "114 ft" in sizes
    assert isinstance(drawing.objects[0].shapes[0], (Area, Line))
