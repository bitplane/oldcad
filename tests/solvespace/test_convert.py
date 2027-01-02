"""What's in the SolveSpace files that we drew."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats.solvespace.convert import through
from oldcad.formats.solvespace.document import MAGIC, Document
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Line, Marker, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, dimensions, raster, triangles

OURS = Path(__file__).parents[1] / "data" / "solvespace-2"
FILES = sorted(OURS.rglob("*.slvs"))
near = pytest.approx


def read(name):
    return oldcad.read(OURS / f"{name}.slvs")


def shapes(name, kind):
    return [shape for item in read(name).objects for shape in item.shapes if isinstance(shape, kind)]


def size(mesh):
    """How much is inside a mesh."""
    total = 0
    for face in mesh.faces:
        corners = [mesh.points[place] for place in face]
        normal = triangles.normal(corners)
        if normal:
            total += triangles.dot(normal, corners[0]) / math.hypot(*normal) * area(corners, normal)
    return total / 3


def area(corners, normal):
    found = [0, 0, 0]
    for (ax, ay, az), (bx, by, bz) in zip(corners, [*corners[1:], corners[0]], strict=True):
        found[0] += ay * bz - az * by
        found[1] += az * bx - ax * bz
        found[2] += ax * by - ay * bx
    return triangles.dot(found, normal) / math.hypot(*normal) / 2


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_everything_can_be_read_and_drawn(path):
    new = oldcad.read(path)
    assert new.program == "SolveSpace" and not new.problem
    raster.draw(new, (120, 90))


@pytest.mark.parametrize(
    ("name", "volume"),
    [
        ("extrude10", 8000),
        ("fine/3d-extrude-rect", 64000),
        ("fine/3d-extrude-rect-mesh", 64000),
        ("fine/3d-two-extrudes-difference", 55184.066),
        ("fine/3d-extrude-with-hole", 55184.066),
        ("fine/asm-solid-once", 51860),
        ("fine/asm-solid-scaled-2", 414880),
    ],
)
def test_solids_are_as_big_as_the_ones_that_it_exports(name, volume):
    assert sum(map(size, shapes(name, Mesh))) == near(volume, rel=1e-6)


@pytest.mark.parametrize("name", ["cut", "lathe", "fine/3d-extrude-text", "axle-block/axleblock", "fine/3d-extrude-L"])
def test_solids_have_no_gaps(name):
    (mesh,) = shapes(name, Mesh)
    sides = [pair for face in mesh.faces for pair in zip(face, [*face[1:], face[0]], strict=True)]
    assert sorted(sides) == sorted((b, a) for a, b in sides)


def test_the_sides_inside_a_flat_part_do_not_show():
    (mesh,) = shapes("fine/3d-extrude-rect-mesh", Mesh)
    assert len(mesh.faces) == 12 and len(mesh.edges) == 12


def test_a_solid_shows_even_if_its_group_does_not():
    new = read("axle-block/axleblock")
    (item,) = [item for item in new.objects if item.word == "solid"]
    assert item.visible and new.layers[item.layer].visible
    assert len(item.recipe) == 2


def test_what_it_sketches():
    new = read("fine/everything-flat")
    words = [item.word for item in new.objects]
    assert words == [
        *("line", "circle", "arc", "cubic", "point", "line", "line", "line", "line", "text"),
        *("comment", "dimension", "dimension"),
    ]
    line, circle, arc, cubic, point = (item.shapes[0] for item in new.objects[:5])
    assert line.points == [(-35, 25), (-5, 30)]
    assert circle.centre[:2] == (15, 20) and circle.radius == 8
    assert arc.centre[:2] == (27.5, 0) and (arc.start, arc.end) == (0, near(math.pi))
    assert isinstance(cubic, Bezier) and cubic.points[0] == (-35, -5) and cubic.points[-1] == (-5, 2)
    assert isinstance(point, Marker) and point.points == [(5, -5)]
    text = new.objects[9].shapes[0]
    assert (text.text, text.font, text.height) == ("Abc", "arial", 13) and text.position[:2] == (-35, -25)


def test_a_curve_goes_through_its_points_like_the_ones_that_it_exports():
    (curve,) = shapes("fine/everything-flat", Bezier)
    exported = [(12.070, 34.742), (15.284, 36.045), (18.498, 37.349), (21.475, 47.926), (25.284, 49.045)]
    ours = [(x + 40.284, 41.045 - y) for x, y in curve.points]
    assert ours[2:7] == [near(point, abs=0.002) for point in exported]


def test_a_closed_curve():
    (curve,) = shapes("fine/bezier-4points-closed-click", Bezier)
    assert curve.points[0] == curve.points[-1] == (-20, 0) and len(curve.points) == 13
    assert max(math.hypot(*point) for point in curves.flatten(curve, 0.001)) == near(20, abs=0.1)


def test_a_curve_with_four_points_is_as_it_was():
    points = [(0, 0), (1, 2), (3, 2), (4, 0)]
    assert through(points, False) == points


@pytest.mark.parametrize(
    ("name", "kind", "says"),
    [
        ("fine/c-angle", "angle", "45°"),
        ("fine/c-angle-supplement", "angle", "135°"),
        ("fine/c-diameter-25", "diameter", "Ø25"),
        ("fine/c-point-line-distance", "aligned", "25"),
        ("fine/c-projected-distance", "along", "40"),
        ("fine/c-points-distance", "aligned", "40.1995"),
    ],
)
def test_what_a_dimension_measures(name, kind, says):
    (found,) = shapes(name, Dimension)
    assert found.kind == kind and dimensions.written(dimensions.measure_of(found)) == says


def test_a_style_can_fill():
    (found,) = shapes("fine/style-filled-blue", Area)
    assert found.fill.colour.rgb == (0, 0, 255) and len(found.boundaries[0]) == 4


def test_hidden_things():
    assert not read("fine/group-hidden").layers[2].visible
    assert not any(item.visible for item in read("fine/style-hidden").objects if item.word == "line")


def test_where_a_comment_goes():
    (text,) = shapes("fine/comment-right-top", Text)
    assert text.align == "right"
    assert shapes("fine/comment-angle-30", Text)[0].angle == near(math.radians(30))


def test_copies_that_were_turned_and_moved():
    # There are six of each, and the circle that they're from.
    assert [len(shapes(f"fine/3d-step-{name}-6", Arc)) for name in ("rotate", "translate")] == [7, 7]


def test_a_line_in_space():
    assert shapes("fine/3d-line-in-space", Line)[0].points[0] == near((-14.3007226, -12.410748, 26.7114707))


def test_damaged_files():
    data = (OURS / "fine/3d-extrude-circle.slvs").read_bytes()
    for end in range(len(MAGIC), len(data), len(data) // 60):
        try:
            oldcad.FORMATS["solvespace"].read(data[:end])
        except FormatError:
            oldcad.FORMATS["solvespace"].read(data[:end], tolerant=True)
    for bad in (b"Group.type=x", b"AddNothing", b"Param.val=nan\nAddParam", b"Surface 1 2 3 9 9"):
        with pytest.raises(FormatError):
            Document.parse(MAGIC + b"\n" + bad + b"\n")


@pytest.mark.parametrize(
    ("name", "kind", "words", "value"),
    [
        ("fine/c-equal-angle", "equal angle", ["line"] * 4, None),
        ("fine/c-symmetric-about-line", "symmetric", ["point", "point", "line"], None),
        ("fine/c-point-on-circle", "on a circle", ["point", "circle"], None),
        ("fine/c-diameter-25", "diameter", ["circle"], 25),
        ("fine/c-angle", "angle", ["line", "line"], math.pi / 4),
    ],
)
def test_what_has_to_stay_true(name, kind, words, value):
    drawing = read(name)
    (found,) = (one for one in drawing.constraints if one.kind == kind)
    known = {item.id: item.word for item in drawing.objects}
    assert [known[number] for number in found.objects] == words
    assert found.value == (value and near(value))
