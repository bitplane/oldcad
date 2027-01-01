"""Compares models with the sizes that were typed in, and with the program's own DXF files."""

import itertools
import math
from collections import defaultdict
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import designworkshop
from oldcad.formats.designworkshop.document import Document, text_of
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Line
from oldcad.model.solids import Mesh

DATA = Path(__file__).parents[1] / "data" / "designworkshop"
MODELS = sorted(DATA.rglob("*.dw"))
EXPORTED = [path for path in MODELS if path.with_name(f"{path.stem}-3d.dxf").exists()]


def read(name):
    return oldcad.read(DATA / f"{name}.dw")


def parts(drawing):
    return [item for item in drawing.everything() if item.shapes]


def box(item):
    """The least and the most of x, y and z."""
    points = [point for shape in item.shapes for point in shape.points]
    return tuple(tuple(map(way, zip(*points, strict=True))) for way in (min, max))


def near(*points):
    return tuple(pytest.approx(point, abs=1e-3) for point in points)


def block(east, south, up, *size):
    """The box of a block, from its place and size as the program says them, where y grows to the south."""
    return near((east, -south - size[1], up), (east + size[0], -south, up + size[2]))


def area(points):
    """The size of a face, whose holes go round the other way."""
    sums = [0, 0, 0]
    for a, b in zip(points, [*points[1:], points[0]], strict=True):
        for axis in range(3):
            one, two = (axis + 1) % 3, (axis + 2) % 3
            sums[axis] += a[one] * b[two] - a[two] * b[one]
    return math.hypot(*sums) / 2


def faces(drawing):
    """The corners of every face in inches, and the lengths of the lines, by the names of the layers."""
    size = UNITS[drawing.unit or "in"] / UNITS["in"]
    corners, areas, lengths = defaultdict(set), defaultdict(float), defaultdict(float)
    for found in drawing.walk():
        shape, name = found.shape, drawing.layers[found.layer].name.upper()
        for mark in " -":
            name = name.replace(mark, "_")
        points = [tuple(value * size for value in (*point, 0)[:3]) for point in shape.points]
        whole = isinstance(shape, Mesh)
        for face in shape.faces if whole else [range(len(points))]:
            ring = [points[place] for place in face]
            corners[name].update(tuple(round(value) + 0 for value in point) for point in ring)
            areas[name] += area(ring) if whole or shape.closed else 0
            if not whole and not shape.closed:
                lengths[name] += sum(math.dist(a, b) for a, b in itertools.pairwise(ring))
    return corners, areas, lengths


def is_close(ours, theirs):
    """Whether corners are the same ones, apart from how they're rounded."""
    return all(any(math.dist(a, b) < 1.8 for b in theirs) for a in ours)


@pytest.mark.parametrize("path", EXPORTED, ids=lambda path: path.stem)
def test_the_same_as_its_dxf(path):
    ours = faces(oldcad.read(path))
    theirs = faces(oldcad.read(path.with_name(f"{path.stem}-3d.dxf")))
    assert ours[0].keys() == theirs[0].keys()
    for name in ours[0]:
        assert is_close(ours[0][name], theirs[0][name])
        assert is_close(theirs[0][name], ours[0][name])
        if b"Opening:" not in path.read_bytes():  # as its holes don't all go round the other way
            assert ours[1][name] == pytest.approx(theirs[1][name], rel=1e-4)
        assert ours[2][name] == pytest.approx(theirs[2][name], rel=1e-4)


def test_there_are_enough_to_compare():
    assert (len(MODELS), len(EXPORTED)) == (40, 26)


@pytest.mark.parametrize("path", MODELS, ids=lambda path: path.stem)
def test_what_is_read_is_all_there_is(path):
    """The text of each object can be made again from what was read of it."""
    data = path.read_bytes()
    document = Document.parse(data)
    assert document.to_bytes() == data
    for item in document.items:
        lines = [[line.rstrip() for line in lines if line.strip()] for lines in (item.lines, text_of(item))]
        assert lines[0] == lines[1]


def test_lines():
    items = parts(read("02-lines"))
    shapes = [item.shapes[0] for item in items]
    assert all(isinstance(shape, Line) for shape in shapes)
    assert [shape.closed for shape in shapes] == [False, False, True, True, True, True]
    assert shapes[0].points == [(-2, 0, 0), (8, 0, 0)]
    assert shapes[1].points == [(-20, 20, 0), (-10, 20, 0), (-10, 12, 0), (-15, 12, 6)]
    assert box(items[3]) == near((-20, -9, 0), (-12, -5, 0))
    assert len(shapes[4].points) == 16
    assert box(items[4]) == near((-5, -11, 0), (1, -5, 0))
    assert shapes[5].points[-1] == near((5, -10, 0))[0]


def test_blocks():
    blocks = parts(read("03-blocks"))
    assert box(blocks[0]) == block(0, 0, 0, 10, 6, 8)
    assert box(blocks[2]) == block(10, -20, 5, 6, 6, 2)
    assert box(blocks[4]) == block(4, 12, 0, 10, 1, 3)
    ridge = {point for point in blocks[1].shapes[0].points if point[2] == 6}
    assert {point[0] for point in ridge} == {-15}
    assert (-11, -14, 4) in blocks[3].shapes[0].points


def test_the_openings_are_holes():
    wall, slab = parts(read("05-openings"))
    # Both sides of the wall lose a square and a pointed opening, which have sides of their own.
    sizes = [area([wall.shapes[0].points[place] for place in face]) for face in wall.shapes[0].faces]
    left = 20 * 10 - 3 * 3 - 20
    assert sorted(sizes)[-2:] == [pytest.approx(left)] * 2
    assert len(sizes) == 6 + 4 + 5
    sizes = [area([slab.shapes[0].points[place] for place in face]) for face in slab.shapes[0].faces]
    assert sorted(sizes)[-2:] == [pytest.approx(8 * 8 - 3 * 3)] * 2
    # The slits that go to the holes aren't drawn.
    mesh = wall.shapes[0]
    assert len(mesh.edges) == 12 + 12 + 15
    assert sum(math.dist(*edge) for edge in mesh.edges) == pytest.approx(124 + 28 + 2 * (12 + 2 * 8**0.5) + 5)


def test_colours_and_phases():
    drawing = read("07-phases")
    assert len(drawing.layers) == 22
    items = parts(drawing)
    names = [drawing.layers[item.layer].name for item in items]
    assert names == ["Massing", "Roofs", "People", "Vegetation", "Sketch 1", "Sketch 2"]
    assert [layer.name for layer in drawing.layers.values() if not layer.visible] == ["Massing"]
    assert [item.shapes[0].fill.colour.rgb for item in items[:3]] == [(200, 40, 30), (40, 160, 60), (40, 70, 200)]
    assert len(list(drawing.walk())) == 5
    assert len(read("fine/newphase").layers) == 23
    assert read("fine/newphase").layers[23].name == "Untitled"


def test_materials_and_names():
    found = [item.attributes.get("material") for item in parts(read("08-materials"))]
    assert [one.value for one in found] == [
        "Glass-Clear",
        "Paint-Flat-Red",
        "Metal-Brass",
        "Brick-Norman-Brown",
        "Door-Wood-Glazed",
        "Light-Point",
        "Light-Spot_W_Soft",
    ]
    (item,) = parts(read("fine/name"))
    assert item.name == "Café_ü_°_½"


def test_groups():
    outer, loose = read("09-groups").objects
    assert (outer.name, outer.kind, loose.name) == ("Outer", "group", "Loose")
    pair, block_ = outer.children
    assert (pair.name, len(pair.children)) == ("Pair", 2)
    assert box(pair.children[1]) == block(-4, 0, 0, 4, 4, 4)
    assert box(block_) == block(4, 0, 0, 4, 4, 8)


@pytest.mark.parametrize("name", ("ftin", "ftfr", "inch", "frin", "mile", "km", "cm", "mm"))
def test_units(name):
    drawing = read(f"fine/{name}")
    size = UNITS[drawing.unit] / UNITS["ft"]
    (item,) = parts(drawing)
    low, high = (tuple(value * size for value in point) for point in box(item))
    assert (low, high) == block(0, 0, 0, 10, 6, 8)


def test_the_blind():
    """The list of its timber, in feet."""
    items = parts(read("blind"))
    assert len(items) == 34
    assert box(items[0]) == block(0, 0, 0, 0.5, 0.5, 10.5)
    assert box(items[4]) == block(0, 0.5, 2 + 10 / 12, 8, 1 / 3, 0.5)
    assert box(items[14]) == block(0, 0.5, 3 + 10 / 12, 8, 5, 1 / 6)
    brace = items[10].shapes[0].points
    assert min(math.dist(point, (0.246, -6, 0.091)) for point in brace) < 1e-3
    assert min(math.dist(point, (7.945, -6, 3.280)) for point in brace) < 1e-3


def test_saved_views():
    views = read("11-views").views
    names = ["Front", "Plan", "North", "South", "East", "West", "Axo", "Shaded"]
    assert [view.name for view in views.values()][1:] == names
    assert [view.open for view in views.values()] == [True] + [False] * 8
    # A point 1 east, 2 north and 3 up, as it's seen on the screen from each side.
    sides = {"Plan": (1, 2), "North": (-1, 3), "South": (1, 3), "East": (2, 3), "West": (-2, 3)}
    for view in views.values():
        if view.name in sides:
            middle, seen = view.turn.point((0, 0, 0)), view.turn.point((1, 2, 3))
            assert near(tuple(a - b for a, b in zip(seen, middle, strict=True))[:2])[0] == sides[view.name]
    front = next(view.turn for view in views.values() if view.name == "Front")
    assert front.point((0, 0, 5))[:2] == near((0, 0))[0]
    assert front.eye[2] == pytest.approx(math.dist((29.9014, 51.7907, 32.6138), (0, 0, 5)))


def test_what_is_all_on_the_floor_is_seen_from_above():
    assert [view.name for view in read("fine/circle16").views.values()] == ["plan"]


def test_the_eye_is_never_inside():
    """A model that's much bigger than the floor is seen from further away."""
    lines = (DATA / "03-blocks.dw").read_bytes().replace(b"Spacing: 50, 5", b"Spacing: 1, 0.1")
    small, usual = designworkshop.read(lines), read("03-blocks")
    points = [point for item in parts(small) for point in item.shapes[0].points]
    for drawing in (small, usual):
        turn = drawing.views[1].turn
        seen = [turn.point(point)[2] for point in points]
        assert max(seen) < turn.eye[2]


# Files that are damaged, or belong to something else.


def test_only_its_own_files():
    for path in MODELS:
        assert oldcad.identify(path) == [oldcad.FORMATS["designworkshop"]]
    for path in DATA.rglob("*"):
        if path.is_file() and path.suffix != ".dw":
            assert oldcad.FORMATS["designworkshop"] not in oldcad.identify(path)
    assert not designworkshop.accepts(b"4\r\n//\tC:\\x.dw\r\n")
    assert not designworkshop.accepts(b"")


def test_other_line_ends():
    data = (DATA / "09-groups.dw").read_bytes()
    for ending in (b"\r", b"\n"):
        other = data.replace(b"\r\n", ending)
        drawing = designworkshop.read(other)
        assert len(parts(drawing)) == 4
        assert designworkshop.write(drawing) == (other, [])


def test_cut_off_anywhere():
    data = (DATA / "05-openings.dw").read_bytes()
    for end in [*range(0, len(data), 997), *range(len(data) - 400, len(data) - 30, 7)]:
        for tolerant in (False, True):
            try:
                drawing = designworkshop.read(data[:end], tolerant)
            except oldcad.FormatError:
                assert not tolerant or end < 100
            else:
                assert tolerant
                assert drawing.problem
                assert designworkshop.write(drawing)[0] == data[: len(designworkshop.write(drawing)[0])]


@pytest.mark.parametrize(
    ("old", "new"),
    [
        (b"numVerts: 8", b"numVerts: 999999999"),
        (b"numVerts: 8", b"numVerts: -1"),
        (b"numVerts: 8", b"numVerts: 99999999999999999999"),
        (b"numEdges: 12\r\n0 1", b"numEdges: 12\r\n0 8"),
        (b"faces: 2 4", b"faces: 2 9"),
        (b"-10 0.0 0.0 1", b"nan 0.0 0.0 1"),
        (b"-10 0.0 0.0 1", b"1e999 0.0 0.0 1"),
        (b"-10 0.0 0.0 1", b"-10 0.0 1"),
        (b"\r\nCube:\r\n", b"\r\nSphere:\r\n"),
        (b"numOpenings: 2", b"numOpenings: two"),
        (b"Objects: 2", b"Objects: 3"),
    ],
)
def test_wrong_numbers(old, new):
    data = (DATA / "05-openings.dw").read_bytes()
    assert old in data
    data = data.replace(old, new, 1)
    with pytest.raises(oldcad.FormatError):
        designworkshop.read(data)
    assert designworkshop.read(data, tolerant=True).problem


def test_groups_with_too_much_in_them():
    data = (DATA / "09-groups.dw").read_bytes()
    with pytest.raises(oldcad.FormatError):
        designworkshop.read(data.replace(b"Previous 2", b"Previous 9", 1))
    deep = b"Group:\r\nPrevious 1 objects\r\nName: \r\n\r\n" * 200
    count = data.count(b"Cube:") + data.count(b"Group:") + 200
    with pytest.raises(oldcad.FormatError):
        designworkshop.read(data.replace(b"Objects: 6", b"Objects: %d" % count) + b"\r\n" + deep)


def test_the_older_version():
    """It has no settings, and its materials are only names. An empty line can be anywhere."""
    text = (
        "2\r//\tDisk:Hut\r//\tNumber of Objects: 1\r\rnumPhases: 1\rPhase: Walls\r1  1  1\rCurrPhase: 1\r\r"
        "numMaterials: 0\rMaterial: none\r0\rMaterial: Wood\r1\r\rObjectColor: 0  0  0\r\r"
        "Polyline:\rPhase: 1\rMat: 1\rName: \r\r\rColor: 65535 0 0\rnumVerts: 2\r0 0 0 1\r1 2 3 1\r"
        "numEdges: 1\r0 1\rnumFaces: 0\rnumOpenings: 0\r"
    )
    drawing = designworkshop.read(text.encode("mac_roman"))
    (item,) = drawing.objects
    assert (drawing.unit, item.attributes["material"].value) == ("ft", "Wood")
    assert item.shapes[0].points == [(0, 0, 0), (1, -2, 3)]
