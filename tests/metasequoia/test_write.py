"""Models that oldcad made or changed, for Metasequoia."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import metasequoia
from oldcad.formats.metasequoia.document import Document
from oldcad.model import drawing
from oldcad.model.shapes import Area, Colour, Fill, Line, Lines, Pen, Place, Text
from oldcad.model.solids import Mesh

OURS = Path(__file__).parents[1] / "data" / "metasequoia-le"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix in (".mqo", ".mqm"))
RED, GREEN = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 255, 0))
SQUARE = [(0, 0), (100, 0), (100, 100), (0, 100)]
near = pytest.approx


def read(name):
    return oldcad.read(OURS / name)


def again(original):
    data, notes = metasequoia.write(original)
    return metasequoia.read(data), [note.text for note in notes]


def made(*shapes, **settings):
    return drawing.Drawing("test", [drawing.Object(1, "thing", shapes=list(shapes))], **settings)


def shapes(model, kind):
    return [shape for item in model.objects for shape in item.picture if isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_same_drawing_has_the_same_bytes(path):
    data, notes = metasequoia.write(oldcad.read(path))
    assert data == path.read_bytes() and not notes


@pytest.mark.parametrize("name", ["flat", "lawn", "moved"])
def test_the_program_keeps_what_was_written(name):
    ours, kept = ((OURS / f"written/{name}{end}.mqo").read_bytes() for end in ("", "-kept"))
    assert ours.replace(b"ortho 1", b"ortho 0") == kept


def test_moving_an_object_keeps_its_settings():
    model = read("box_spline2.mqo")
    model.objects[0].place = Place((150, 20, 0))
    model.objects[0].name = 'my "box"'
    new, notes = again(model)
    (item,) = new.objects
    assert item.name == "my box" and not notes
    assert item.attributes["patch"].value == "spline type 2"
    before = shapes(read("box_spline2.mqo"), Mesh)[0].points
    for old, now in zip(before, shapes(new, Mesh)[0].points, strict=True):
        assert now == near((old[0] + 150, old[1] + 20, old[2]), abs=1e-3)


def test_other_objects_keep_their_text():
    model = read("owl.mqo")
    del model.objects[0]
    model.add(Area([[(0, 0, 0), (50, 0, 0), (50, 0, 50)]], Fill(GREEN)), name="leaf")
    data, _ = metasequoia.write(model)
    old, new = Document.parse((OURS / "owl.mqo").read_bytes()), Document.parse(data)
    assert [solid.block.text for solid in new.solids[:-1]] == [solid.block.text for solid in old.solids[1:]]
    assert len(new.materials) == len(old.materials) + 1
    # It can be seen from both sides.
    assert [len(face.corners) for face in new.solids[-1].faces] == [3, 3]


def test_a_mesh_keeps_its_faces():
    model = read("box.mqo")
    model.source = None
    new, _ = again(model)
    (old,), (now,) = shapes(read("box.mqo"), Mesh), shapes(new, Mesh)
    was, is_ = (sorted(sorted(mesh.points[n] for n in face) for face in mesh.faces) for mesh in (old, now))
    assert was == is_


def test_faces_with_more_corners_are_cut_up():
    points = [(100 * math.cos(math.tau * n / 6), 100 * math.sin(math.tau * n / 6), 0) for n in range(6)]
    new, _ = again(made(Mesh(points, [list(range(6))], None, Fill(RED))))
    (mesh,) = shapes(new, Mesh)
    assert [len(face) for face in mesh.faces] == [3] * 4
    assert mesh.fill.colour.rgb == (255, 0, 0)


def test_lines_have_an_object_for_each_colour():
    new, _ = again(made(Line(SQUARE, Pen(colour=RED), closed=True), Line(SQUARE[:2], Pen(colour=GREEN))))
    assert [lines.pen.colour.rgb for lines in shapes(new, Lines)] == [(255, 0, 0), (0, 255, 0)]
    assert [len(lines.lines) for lines in shapes(new, Lines)] == [4, 1]


def test_an_area_keeps_its_hole():
    hole = [(25, 25), (75, 25), (75, 75), (25, 75)]
    new, _ = again(made(Area([SQUARE, hole], Fill(RED))))
    size = 0
    for mesh in shapes(new, Mesh):
        for face in mesh.faces:
            (ax, ay, _), (bx, by, _), (cx, cy, _) = (mesh.points[corner] for corner in face)
            part = ((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) / 2
            assert part > 0  # all of it looks up
            size += part
    assert size == near(7500)


def test_texts_are_lines():
    new, notes = again(made(Text((0, 0), "Ab", height=100, width=80)))
    assert shapes(new, Lines) and "A text became the lines of its letters" in notes


def test_sizes_fit_the_view():
    for size, said in (0.01, "times bigger"), (40000, "times smaller"):
        new, notes = again(made(Line([(0, 0), (size, 0)])))
        ((a, b),) = shapes(new, Lines)[0].lines
        assert 100 < math.dist(a, b) <= 1000
        assert any(said in note for note in notes)


def test_up_stays_up():
    new, _ = again(made(Line([(0, 0, 0), (0, 0, 100)]), up="z"))
    assert shapes(new, Lines)[0].lines == [[(0, 0, 0), (0, 100, 0)]]


def test_an_empty_drawing_is_an_empty_model():
    new, notes = again(drawing.Drawing("test", []))
    assert not new.objects and "There's nothing in it that can be seen" in notes


def test_materials_keep_their_names():
    box = Mesh([(0, 0, 0), (9, 0, 0), (0, 9, 0)], [[0, 1, 2]], None, Fill(Colour(rgb=(9, 99, 200)), material="Sea"))
    spare = Fill(Colour(rgb=(9, 99, 200)), material="Sky")
    found = drawing.Drawing("", [drawing.Object(1, "", shapes=[box])], materials={"Sea": box.fill, "Sky": spare})
    again = oldcad.read(oldcad.dumps(found, "metasequoia"))
    assert list(again.materials) == ["Sea", "Sky"]
    assert again.objects[0].shapes[0].fill.material == "Sea"
    moved = oldcad.read(oldcad.dumps(again, "anim8or"))
    assert "Sea" in moved.materials
