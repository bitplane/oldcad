"""What's in DesignCAD's drawings, against the numbers that were typed in and its own exports."""

import math
from operator import mul
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import designcad
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Reference, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from tests.hatching import hatches

DATA = Path(__file__).parents[1] / "data" / "designcad"
FINE = DATA / "fine"
OURS = (".dcd", ".dc", ".dc2", ".dc3")
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in OURS)
FORMS = (".dcd", "-97.dc", ".dc3", ".dc2")


def read(name, folder=DATA):
    return oldcad.read(folder / name)


def shapes(drawing, kind):
    return [shape for item in drawing.objects for shape in item.shapes if type(shape) is kind]


def close(points, others, most=1e-3):
    assert len(points) == len(others)
    for point, other in zip(points, others, strict=True):
        assert point[:2] == pytest.approx(other[:2], abs=most)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file_reads(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["designcad"]]
    drawing = designcad.read(data)
    assert not drawing.problem
    assert drawing.objects or path.stem.startswith("empty")


@pytest.mark.parametrize("form", FORMS)
def test_lines(form):
    lines = shapes(read("lines" + form), Line)
    close(lines[0].points, [(5, 5), (25, 5)])
    close(lines[1].points, [(30, 5), (40, 12), (50, 5), (60, 12)])
    assert lines[2].closed or lines[2].points[0] == lines[2].points[-1]
    for number, line in enumerate(lines[3:16]):
        close(line.points, [(5, 18 + 4 * number), (45, 18 + 4 * number)])
        assert bool(line.pen.dashes) == bool(number)
    assert [round(line.pen.width, 4) for line in lines[16:20]] == [0.1, 0.5, 1, 2]
    small, large = lines[20:22]
    assert sum(large.pen.dashes) == pytest.approx(4 * sum(small.pen.dashes))


@pytest.mark.parametrize("form", FORMS)
def test_circles_and_ellipses(form):
    drawing = read("circles" + form)
    circles = [(*shape.centre[:2], shape.radius) for shape in shapes(drawing, Arc)]
    close([round_[:2] for round_ in circles], [(15, 15), (45, 15), (70, 15), (90, 15), (15, 45)], 1e-2)
    assert [size for *_, size in circles] == pytest.approx([10, 8, 10, 10, 7.5], abs=1e-2)
    level, turned = shapes(drawing, Ellipse)
    assert (*level.centre[:2], *level.radii) == pytest.approx((40, 45, 15, 8))
    ends = [turned.centre[place] + turned.radii[0] * (math.cos, math.sin)[place](turned.angle) for place in (0, 1)]
    assert math.dist(ends, (85, 55)) == pytest.approx(0, abs=1e-3)


@pytest.mark.parametrize("form", FORMS)
def test_arcs_go_the_right_way(form):
    first, second = shapes(read("arcs" + form), Arc)[:2]
    assert (*first.centre[:2], first.radius) == pytest.approx((15, 10, 10))
    assert abs(first.end - first.start) == pytest.approx(math.pi / 2)
    assert abs(second.end - second.start) == pytest.approx(math.radians(200))
    middle = (second.start + second.end) / 2
    assert math.degrees(middle) % 360 == pytest.approx(190)


@pytest.mark.parametrize("form", FORMS)
def test_text(form):
    texts = {shape.text: shape for shape in shapes(read("text" + form), Text)}
    assert texts["Plain"].position[:2] == pytest.approx((5, 5))
    assert (texts["Plain"].height, texts["Italic"].height) == pytest.approx((2, 3))
    assert (texts["Centre"].align, texts["Right"].align) == ("centre", "right")
    assert [texts[text].position[0] for text in ("Left", "Centre", "Right")] == pytest.approx([60, 60, 60])
    assert math.degrees(texts["Angle 30"].angle) == pytest.approx(30)
    assert math.degrees(texts["Angle 90"].angle) == pytest.approx(90)
    assert texts["Italic"].slant and not texts["Plain"].slant
    assert texts["Bold red"].pen.colour.rgb == (255, 0, 0)
    assert texts["Bold italic Times"].font == "Times New Roman"
    assert {name for name, text in texts.items() if text.bold} == {"Bold red", "Bold italic Times"}


@pytest.mark.parametrize("form", FORMS[:3])
def test_bezier_curves(form):
    """A control point is for both sides of its point."""
    curves = [shape for shape in shapes(read("curves" + form), Bezier) if shape.pen.colour.rgb == (0, 0, 255)]
    close(curves[0].points, [(5, 40), (15, 60), (25, 80), (35, 60)])


def test_a_curve_goes_where_the_program_draws_it():
    drawing = read("curves-as-lines.dcd")
    exact = shapes(drawing, Bezier)
    drawn = [shape for shape in shapes(drawing, Line) if len(shape.points) > 9]
    assert (len(exact), len(drawn)) == (4, 3)
    for line in drawn:
        gap = min(max(_away(point, _along(curve)) for point in line.points) for curve in exact)
        assert gap < 0.05


def _along(curve):
    found = []
    for place in range(0, len(curve.points) - 3, 3):
        a, b, c, d = (point[:2] for point in curve.points[place : place + 4])
        for step in range(401):
            t = step / 400
            weights = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3
            found.append(tuple(sum(map(mul, weights, values)) for values in zip(a, b, c, d, strict=True)))
    return found


def _away(point, others):
    return min(math.dist(point[:2], other) for other in others)


@pytest.mark.parametrize("form", (".dcd", ".dc3"))
def test_dimensions_say_what_the_program_shows(form):
    drawing = read("dimensions" + form)
    assert len(shapes(drawing, Dimension)) == 10
    text = " ".join(shape.text for item in drawing.objects for shape in item.picture if isinstance(shape, Text))
    for value in ("25.000", "10.000", "26.926", "20.00", "8.00", "18.850", "5.00", "15.00"):
        assert value in text


@pytest.mark.parametrize("form", (".dcd", ".dc3", ".dc2"))
def test_hatches(form):
    hatch, *_ = hatches(shapes(read("hatch-ways" + form), Area))
    assert math.degrees(hatch.angle) % 180 == pytest.approx(45)
    assert hatch.pen.colour.rgb == (255, 0, 0)
    drawing = read("hatches" + form)
    assert len(drawing.objects) == 48
    assert sum(bool(item.picture) for item in drawing.objects) >= 10


def test_layers_and_groups():
    drawing = read("layers.dcd")
    assert [drawing.layers[number].name for number in (1, 2, 3, 4)] == [
        "Outline",
        "Hidden from view",
        "Locked",
        "Red dashes",
    ]
    assert not drawing.layers[2].visible
    assert [item.layer for item in drawing.objects] == [1, 2, 3, 4, 5, 6, 999]
    assert [len(group.members) for group in read("groups.dcd").groups] == [2]


def test_a_symbol_is_put_where_its_points_say():
    drawing = read("symbol-scale-xyz.dcd", FINE)
    assert shapes(drawing, Reference)
    lines = [shape for shape in shapes(read("symbol-scale-xyz.dc3", FINE), Line)]
    xs = [point[0] for line in lines for point in line.points]
    left, _, right, _ = raster.frame(drawing).box
    assert left <= min(xs) and max(xs) <= right
    assert max(xs) - min(xs) == pytest.approx(right - left, rel=0.1)


def test_a_working_plane_is_turned_back():
    for name in ("workplane-default", "workplane-named"):
        for form in (".dcd", ".dc3"):
            (line,) = shapes(read(name + form, FINE), Line)
            close(line.points, [(5, 5), (34, 5), (34, 23)])


@pytest.mark.parametrize("form", (".dcd", "-97.dc", ".dc3"))
def test_solids(form):
    drawing = read("solids" + form)
    meshes = shapes(drawing, Mesh)
    assert len(meshes) == 10
    box = meshes[0].points
    assert [min(values) for values in zip(*box, strict=True)] == pytest.approx([5, 5, 0], abs=1e-3)
    assert [max(values) for values in zip(*box, strict=True)] == pytest.approx([15, 15, 10], abs=1e-3)


@pytest.mark.parametrize("name", ("lines", "arcs", "elliptical", "planes", "groups", "surfaces", "mixed"))
def test_forms_agree(name):
    """The same drawing in two forms that share nothing but the numbers."""
    old, new = (read(name + form) for form in (".dcd", ".dc3"))
    assert len(old.objects) == len(new.objects)
    for one, other in zip(old.objects, new.objects, strict=True):
        assert [type(shape) for shape in one.shapes] == [type(shape) for shape in other.shapes]
        for a, b in zip(one.shapes, other.shapes, strict=True):
            if hasattr(a, "points"):
                close(a.points, b.points, 2e-3)


@pytest.mark.parametrize("name", ("lines", "groups", "planes"))
def test_the_program_exports_the_same_lines(name):
    ends = {_rounded(line) for line in shapes(read(name + ".dcd"), Line)}
    exported = {_rounded(line) for line in shapes(read(name + ".dxf"), Line)}
    assert len(ends - exported) <= 1


def _rounded(line):
    points = [*line.points, line.points[0]] if line.closed and line.points[0] != line.points[-1] else line.points
    points = [tuple(round(value, 2) + 0 for value in point[:2]) for point in points]
    return tuple(min(points, points[::-1]))


@pytest.mark.parametrize("name", ("mixed.dcd", "mixed.dc3", "mixed.dc2", "mixed-97.dc", "solids.dcd"))
def test_damage(name):
    data = (DATA / name).read_bytes()
    for part in range(1, 24):
        for broken in (data[: len(data) * part // 24], _spoilt(data, len(data) * part // 24)):
            try:
                designcad.read(broken, tolerant=True)
            except FormatError:
                continue


def _spoilt(data, place):
    return data[:place] + bytes(255 - value for value in data[place : place + 16]) + data[place + 16 :]


@pytest.mark.parametrize(
    "data", (b"", b"1 2 3 4 5\r\n", b"0 0 10 10 0\r\n99999999 999999999 1 0 1\r\n", b"0 0 1 1 0 0 0\r\n" * 50)
)
def test_other_text_is_refused(data):
    assert not designcad.accepts(data)
    with pytest.raises(FormatError):
        designcad.read(data)
