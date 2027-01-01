"""Models from Metasequoia LE, against its own exports and the numbers typed for them."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import DamagedFile, UnknownFormat
from oldcad.formats import metasequoia
from oldcad.formats.metasequoia.document import Document
from oldcad.model.shapes import Lines
from oldcad.model.solids import Mesh
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "metasequoia-le"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix in (".mqo", ".mqm"))
EXPORTED = sorted(path.stem for path in (OURS / "fine").glob("*.dxf") if not path.stem.startswith("blob"))
CLOSE = 0.0011  # as the exports have three decimals
near = pytest.approx


def read(name):
    return oldcad.read(OURS / name)


def exported(path):
    """The corners of each face in one of the program's DXF files, by layer, with x the right way round."""
    lines = [line.strip() for line in path.read_text("latin-1").splitlines()]
    faces, face, layer = {}, None, ""
    for code, value in [*zip(lines[::2], lines[1::2], strict=False), ("0", "EOF")]:
        if code == "0":
            if face:
                corners = [(-face[10 + n], face[20 + n], face[30 + n]) for n in range(4) if 10 + n in face]
                faces.setdefault(layer, []).append(corners)
            face = {} if value == "3DFACE" else None
        elif face is not None and code == "8":
            layer = value
        elif face is not None:
            face[int(code)] = float(value)
    return faces


def meshes(items):
    return [shape for item in items for shape in item.picture if isinstance(shape, Mesh)]


def middle(corners):
    return tuple(sum(axis) / len(corners) for axis in zip(*corners, strict=True))


def assert_same_faces(solids, faces):
    """That every face of the program's is one of ours, and the other way round, whichever side it's seen from."""
    ours = [middle([mesh.points[corner] for corner in face]) for mesh in solids for face in mesh.faces]
    theirs = list(map(middle, faces))
    assert bool(ours) == bool(theirs)
    for some, others in (ours, theirs), (theirs, ours):
        assert all(min(math.dist(point, other) for other in others) < CLOSE for point in some)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file_is_read_and_drawn(path):
    drawing = oldcad.read(path)
    assert drawing.program == "Metasequoia" and not drawing.problem
    image, _ = raster.draw(drawing, (120, 90))
    assert image.width <= 120 and image.height <= 90


@pytest.mark.parametrize("name", EXPORTED)
def test_faces_are_the_ones_that_the_program_exports(name):
    faces = [face for layer in exported(OURS / f"fine/{name}.dxf").values() for face in layer]
    assert_same_faces(meshes(read(f"fine/{name}.mqo").objects), faces)


@pytest.mark.parametrize("item", read("written/cages.mqo").objects, ids=lambda item: item.name)
def test_curved_patches_lathes_and_mirrors_are_the_ones_that_the_program_makes(item):
    assert_same_faces(meshes([item]), exported(OURS / "written/cages.dxf")[item.name])


def test_a_line_has_the_colour_of_its_object():
    (item,) = read("fine/line-xyz.mqo").objects
    (lines,) = item.shapes
    assert isinstance(lines, Lines) and lines.lines == [[(10, 20, 30), (40, 50, 60)]]
    assert lines.pen.colour.rgb == (229, 127, 178)


def test_faces_look_out():
    (mesh,) = meshes(read("box.mqo").objects)
    for face in mesh.faces:
        a, b, c = (mesh.points[corner] for corner in face[:3])
        one, two = ([q - p for p, q in zip(a, other, strict=True)] for other in (b, c))
        out = one[1] * two[2] - one[2] * two[1], one[2] * two[0] - one[0] * two[2], one[0] * two[1] - one[1] * two[0]
        assert sum(x * y for x, y in zip(out, a, strict=True)) > 0


def test_materials_have_a_colour_and_a_cover():
    fills = [mesh.fill for mesh in meshes(read("fine/mat-two.mqo").objects)]
    assert [fill.colour.rgb for fill in fills] == [(255, 0, 0), (0, 255, 0)]
    assert meshes(read("fine/mat-alpha.mqo").objects)[0].fill.cover == 0.5
    assert meshes(read("fine/tex.mqo").objects)[0].fill.texture.name == "check.bmp"


def test_settings_are_attributes():
    found = {item.name: {name: value.value for name, value in item.attributes.items()} for item in _cages()}
    assert found["l1"] == {"lathe": "12 round y"}
    assert found["mxy"] == {"mirror": "joined, x y"}
    assert found["fan 5"] == {"patch": "spline type 2", "segments": 4}


def _cages():
    return read("written/cages.mqo").objects


def test_hidden_objects_stay_hidden():
    assert [item.visible for item in read("fine/objects-two-hidden.mqo").objects] == [False, True]


def test_names_are_japanese():
    assert read("fine/name-japanese.mqo").objects[0].name == "部品テスト"
    assert read("fine/name-spaces.mqo").objects[0].name == "two words (1) {x}"


def test_it_is_seen_from_where_it_was():
    view = read("fine/quad.mqo").views[1].turn
    assert view.eye == (0, 0, 1500)
    # Turned by 30 degrees each way, and a little bigger as it's nearer.
    nearer = 1500 / (1500 - 100 * math.sin(math.pi / 6) * math.cos(math.pi / 6))
    x, y, *_ = view.point((100, 0, 0))
    assert (x, y) == near((86.6 * nearer, -25 * nearer), abs=0.1)


@pytest.mark.parametrize(
    "name", ["sphere", "cylinder", "cube", "torus", "cone", "pyramid", "shape7", "shape8", "shape9"]
)
def test_blobs_are_about_as_big_as_they_say(name):
    (mesh,) = meshes(read(f"fine/blob-{name}.mqo").objects)
    for axis, middle in zip(zip(*mesh.points, strict=True), (-62.5488, -12.7355, 44.6034), strict=True):
        assert min(axis) < middle < max(axis)
        assert 20 < max(axis) - min(axis) < 140


def test_triangles_in_a_patch_do_not_show():
    drawing = read("fine/mixed.mqo")
    assert next(item for item in drawing.objects if item.name == "patch").picture == []
    assert any("Triangles" in note.text for note in drawing.notes)


def test_what_is_not_a_model_is_refused():
    with pytest.raises(UnknownFormat):
        Document.parse(b"Metasequoia Documentary\r\n")


@pytest.mark.parametrize(
    ("old", "new"),
    [
        (b"Ver 1.0", b"Ver 9.9"),
        (b"Eof", b""),
        (b"V(3 2 1 0)", b"V(3 2 1 9)"),
        (b"V(3 2 1 0)", b"V(3 2 1 x)"),
        (b"100.0000 0.0000 0.0000", b"nan 0 0"),
        (b"100.0000 0.0000 0.0000", b"1 2"),
        (b"Scene {", b"Scene {\r\n" + b"a {\r\n" * 50),
    ],
)
def test_damage_is_reported(old, new):
    data = (OURS / "fine/quad.mqo").read_bytes()
    assert old in data
    broken = data.replace(old, new)
    with pytest.raises(DamagedFile):
        oldcad.read(broken)
    assert oldcad.read(broken, tolerant=True).problem


def test_settings_that_are_far_too_big_do_not_fill_the_memory():
    data = (OURS / "box_spline2.mqo").read_bytes()
    assert b"segment 4" in data
    drawing = metasequoia.read(data.replace(b"segment 4", b"segment 99999999"))
    assert len(drawing.objects) == 1
