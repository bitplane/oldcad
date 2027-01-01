"""Drawings from ProtoCAD 3D against the numbers that were typed when they were drawn, and its own exports."""

import itertools
import math
import random
import struct
import time
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import protocad
from oldcad.formats.protocad import document as raw
from oldcad.formats.protocad import views
from oldcad.formats.protocad.document import Document, Looking
from oldcad.model.shapes import Bezier, BSpline, Line, Text
from oldcad.model.solids import Mesh

DATA = Path(__file__).parents[1] / "data" / "protocad-3d"
ALL = sorted(DATA.rglob("*.pcf"))


def read(name):
    return oldcad.read(DATA / f"{name}.pcf")


def shapes(drawing, kind=object):
    return [shape for item in drawing.everything() for shape in item.shapes if isinstance(shape, kind)]


def made(*records):
    """A drawing with the settings of an empty one, and these records."""
    return (DATA / "empty.pcf").read_bytes() + b"".join(
        struct.pack("<HH", kind, len(data)) + data for kind, data in records
    )


def spots(points):
    return {tuple(round(value, 1) + 0.0 for value in (*point, 0)[:3]) for point in points}


@pytest.mark.parametrize("path", ALL, ids=lambda path: path.stem)
def test_every_drawing_reads(path):
    assert oldcad.identify(path) == [oldcad.FORMATS["protocad"]]
    drawing = oldcad.read(path)
    notes = [note.text for note in drawing.notes]
    assert notes == (["A patch only has its edges, as there aren't four that meet"] if path.stem == "patch3" else [])


def test_lines():
    lines = [line.points for line in shapes(read("lines"), Line)]
    assert lines == [
        [(10, 10), (110, 10)],
        [(10, 20), (10, 120)],
        [(30, 20, 0), (30, 20, -100)],
        [(50, 20), (110, 120)],
        [(-12.5, -30.25, 40), (62.5, -7.5, -12.4)],
    ]


def test_layers():
    drawing = read("layers")
    assert [item.layer for item in drawing.objects] == list(range(1, 11))
    assert [number for number, layer in drawing.layers.items() if not layer.visible] == [8]
    assert drawing.layers[10].name == "TWELVELETTER"
    colours = [read("chess").layers[number].colour.rgb for number in range(1, 5)]
    assert colours == [(175, 0, 0), (255, 255, 255), (110, 61, 30), (225, 190, 131)]


@pytest.mark.parametrize(("name", "unit"), [("base", "mm"), ("unm", "m"), ("uin", "in"), ("uft", "ft")])
def test_units(name, unit):
    drawing = read(f"fine/{name}")
    assert drawing.unit == unit
    assert shapes(drawing)[0].points == [(100, 100), (200, 100)]


def test_curves():
    (bezier,), (spline,) = (shapes(read("fine/" + name)) for name in ("bezier", "spline"))
    assert isinstance(bezier, Bezier) and bezier.points == [(100, 100), (200, 250), (300, 100)] and bezier.degree == 2
    assert isinstance(spline, BSpline) and spline.degree == 2
    assert spline.points == [(100, 100), (100, 100), (150, 200), (200, 100), (250, 200), (250, 200)]


def test_closed_curve_has_no_corner():
    (spline,) = shapes(read("fine/splclose"))
    assert spline.points == [(100, 100), (200, 100), (200, 200), (100, 200), (100, 100), (200, 100)]


def test_texts():
    texts = {text.text: text for text in shapes(read("text"), Text)}
    tall, small = texts["Tall 40"], texts["Small 10 by 8"]
    assert (tall.height, tall.width, small.height, small.width) == (30, 20, 7.5, 8)
    assert [round(math.degrees(texts[f"At {angle}"].angle)) for angle in (45, 90)] == [45, 90]
    assert abs(math.degrees(texts["At 180"].angle)) == pytest.approx(180)
    assert texts["Z is 50"].position[2] == -50


def test_faces_with_holes_and_groups():
    bound, group, joined, *lines = read("holes").objects
    assert (bound.word, len(bound.children)) == ("face with holes", 3)
    assert spots(bound.children[0].shapes[0].points) == {(20, 20, 0), (120, 20, 0), (120, 100, 0), (20, 100, 0)}
    assert [child.word for child in group.children] == ["group", "face"]
    assert joined.shapes[0].closed and len(lines) == 6


@pytest.mark.parametrize("name", ["triangle", "chess", "solids", "lines"])
def test_has_the_corners_of_its_dxf(name):
    """Its DXF has everything at a tenth of the size. It leaves out a few faces of the chess set."""
    theirs = set()
    for found in oldcad.read(DATA / f"{name}.dxf").walk():
        points = found.shape.points
        theirs |= spots([tuple(10 * value for value in (*point, 0)[:3]) for point in points])
    ours = set()
    for shape in shapes(read(name)):
        ours |= spots([(x, y, -z[0] if z else 0) for x, y, *z in shape.points])
    assert theirs and ours

    def near(points, others):
        """The places that aren't within its rounding of any of the others."""
        cells = {tuple(math.floor(value) for value in point) for point in others}
        steps = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)]
        return [
            p
            for p in points
            if not any(tuple(math.floor(v) + s for v, s in zip(p, step, strict=True)) in cells for step in steps)
        ]

    assert near(theirs, ours) == []
    assert near(ours, theirs) == []


def test_fragment_leaves_the_same_shapes():
    def found(name):
        return sorted(str((item.layer, item.shapes)) for item in read(name).everything() if item.shapes)

    assert found("wheel") == found("wheelf")


def test_meshes_face_outwards():
    (sphere,) = shapes(read("fine/sphere"), Mesh)
    size = 0
    for face in sphere.faces:
        a, *rest = (sphere.points[place] for place in face)
        for b, c in itertools.pairwise(rest):
            size += (
                a[0] * (b[1] * c[2] - b[2] * c[1])
                - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0])
            ) / 6
    assert 0.9 < size / (4 / 3 * math.pi * 50**3) < 1


def test_a_patch_is_a_surface():
    (item,) = read("patch").objects
    (mesh,) = item.shapes
    assert (item.layer, len(mesh.faces), len(mesh.points)) == (6, 36, 49)
    assert {(370, 200, 0), (470, 200, 0), (470, 300, 0), (370, 300, 0)} <= spots(mesh.points)
    edges = read("fine/patch3").objects[0]
    assert not edges.shapes and len(edges.children) == 3


CUBE = [(x, y, z) for x in (100, 500) for y in (100, 500) for z in (-200, 200)]


@pytest.mark.parametrize(("lens", "ratio"), [(10, 1.1367), (20, 1.2356), (30, 1.3112), (60, 1.4643), (90, 1.5674)])
def test_perspective(lens, ratio):
    """How much bigger the front of a cube was than its back, in plots of it with five lenses."""
    place = views.turn(Looking(views.PERSPECTIVE, (0, 0), 1, 0, 0, 0, math.radians(lens), 2), CUBE)

    def width(z):
        left, right = (place.point((x, 100, z)) for x in (100, 500))
        return right[0] - left[0]

    assert width(200) / width(-200) == pytest.approx(ratio, abs=1e-3)


def test_isometric():
    """Lines along x, y and z, as they came out in a plot."""
    place = views.turn(Looking(views.ISO, (0, 0), 1, 0, 0, 0, 1, 2), [])
    turn, down = math.radians(15), math.sin(math.radians(20))
    assert place.point((1, 0, 0))[:2] == pytest.approx((math.cos(turn), -math.sin(turn) * down))
    assert place.point((0, 1, 0))[:2] == pytest.approx((0, 1))
    assert place.point((0, 0, -1))[:2] == pytest.approx((math.sin(turn), math.cos(turn) * down))


def test_an_unknown_kind_is_kept_and_noted():
    data = made((99, b"abc"))
    drawing = protocad.read(data)
    assert any("type 99" in note.text for note in drawing.notes)
    drawing.objects.append(read("fine/base").objects[0])
    drawing.objects[-1].id = 2
    assert struct.pack("<HH", 99, 3) + b"abc" in protocad.write(drawing)[0]


def test_what_it_accepts():
    data = (DATA / "fine/base.pcf").read_bytes()
    assert protocad.accepts(data)
    assert not protocad.accepts(b"") and not protocad.accepts(data[1:]) and not protocad.accepts(b"\r" + bytes(50))


@pytest.mark.parametrize("size", [14, 20, 700, 1230, 1240, 20000, 81461])
def test_cut_short(size):
    data = (DATA / "chess.pcf").read_bytes()[:size]
    with pytest.raises(FormatError):
        protocad.read(data)
    try:
        drawing = protocad.read(data, tolerant=True)
    except FormatError:
        assert size < 1300
        return
    assert drawing.problem
    assert protocad.write(drawing)[0] == data


@pytest.mark.parametrize("seed", range(80))
def test_damage(seed):
    chance = random.Random(seed)
    data = bytearray((DATA / chance.choice(["holes.pcf", "text.pcf", "patch.pcf", "solids.pcf"])).read_bytes())
    for _ in range(chance.choice([1, 5, 50])):
        data[chance.randrange(chance.choice([1300, len(data)]))] = chance.randrange(256)
    for tolerant in (False, True):
        try:
            drawing = protocad.read(bytes(data), tolerant)
        except FormatError:
            continue
        assert protocad.write(drawing)[0] == bytes(data)
        list(drawing.walk())
        drawing.objects.reverse()
        protocad.write(drawing)


def test_groups_that_hold_each_other():
    for count in (1, 2, 65535):
        data = made(*[(raw.GROUP, struct.pack("<H", count))] * 50000)
        start = time.monotonic()
        for tolerant in (False, True):
            try:
                drawing = protocad.read(data, tolerant)
            except FormatError:
                continue
            list(drawing.walk())
        assert time.monotonic() - start < 20


def test_a_mesh_that_says_it_is_huge():
    data = made((raw.MESH, struct.pack("<BHH", 1, 65535, 65535) + bytes(36)))
    with pytest.raises(FormatError):
        Document.parse(data)
    assert not shapes(protocad.read(data, tolerant=True))
