"""Models that oldcad made or changed, for Anim8or."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import anim8or
from oldcad.formats.anim8or.document import Document
from oldcad.model import drawing
from oldcad.model.shapes import Area, Bezier, Colour, Fill, Line, Pen, Place, Text
from oldcad.model.solids import Mesh, turned
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OWN = DATA / "anim8or"
RED, WHITE, BLACK = Colour(rgb=(255, 0, 0)), Colour(rgb=(255, 255, 255)), (0, 0, 0)
near = pytest.approx


def again(original):
    data, notes = anim8or.write(original)
    return anim8or.read(data), [note.text for note in notes]


def made(*shapes, **settings):
    return drawing.Drawing("test", [drawing.Object(1, "thing", shapes=list(shapes))], **settings)


def places(model, kind=Mesh):
    return [
        tuple(found.place.point(point) if found.place else point)
        for found in model.walk()
        if isinstance(found.shape, kind)
        for point in found.shape.points
    ]


def assert_same_places(one, other):
    ours, theirs = places(one), places(other)
    assert len(ours) == len(theirs)
    assert all(min(math.dist(point, there) for there in theirs) < 1e-4 for point in ours)


@pytest.mark.parametrize("path", sorted(OWN.rglob("*.an8")), ids=lambda path: path.stem)
def test_the_same_drawing_has_the_same_bytes(path):
    data, notes = anim8or.write(oldcad.read(path))
    assert data == path.read_bytes()
    assert not notes


def test_something_that_moved_is_still_a_block():
    original = oldcad.read(OWN / "mailbox.an8")
    original.objects[0].children[1].place = Place((1, 20, 0))
    original.objects[0].children[0].name = "post"
    data, notes = anim8or.write(original)
    assert not notes
    text, was = data.decode("latin-1"), (OWN / "mailbox.an8").read_bytes().decode("latin-1")
    assert "origin { (1 20 0) }" in text
    assert 'name { "post" }' in text
    # Everything after that object is as it was, with the figure and the scene.
    assert text[text.index('object { "object02"') :] == was[was.index('object { "object02"') :]
    assert text.count("cube {") == was.count("cube {")


@pytest.mark.parametrize("turn", [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 3)])
@pytest.mark.parametrize("angle", [0.3, 3, math.pi])
def test_something_that_turned(turn, angle):
    axes = [turned(axis, (0, 0, 0), turn, angle) for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    original = oldcad.read(OWN / "cube-tall.an8")
    original.objects[0].children[0].place = Place((5, 6, 7), *axes)
    new, notes = again(original)
    assert not notes
    for ours, theirs in zip(places(new), places(original), strict=True):
        assert ours == near(theirs, abs=1e-4)


def test_changes_to_the_second_object():
    original = oldcad.read(OWN / "mailbox.an8")
    del original.objects[1].children[0]
    original.objects[1].children[0].shapes[0].fill = Fill(WHITE)
    new, _ = again(original)
    assert [len(item.children) for item in new.objects] == [4, 1]
    assert new.objects[1].children[0].shapes[0].fill.colour == WHITE
    assert new.objects[0] == oldcad.read(OWN / "mailbox.an8").objects[0]


def test_without_an_object():
    original = oldcad.read(OWN / "mailbox.an8")
    del original.objects[0]
    new, _ = again(original)
    assert [item.name for item in new.objects] == ["object02"]


@pytest.mark.parametrize("name", ["cube-red", "fine/empty-project", "fine/scene-light", "fine/box-cut"])
def test_something_new_in_an_old_file(name):
    original = oldcad.read(OWN / f"{name}.an8")
    count = len(list(original.walk()))
    original.objects.append(drawing.Object(99, "line", shapes=[Line([(0, 0), (30, 0)], Pen())]))
    data, _ = anim8or.write(original)
    new = anim8or.read(data)
    assert len(new.objects) == 1
    assert len(list(new.walk())) == count + 1
    # Objects come before scenes.
    names = [chunk.name for chunk in Document.parse(data).chunks]
    assert "scene" not in names or names.index("object") < names.index("scene")


def test_group_that_changed():
    original = oldcad.read(OWN / "fine" / "group-boxes.an8")
    original.objects[0].children[0].children[0].shapes[0].fill = Fill(RED)
    new, _ = again(original)
    assert_same_places(new, oldcad.read(OWN / "fine" / "group-ungrouped.an8"))
    assert [item.word for item in new.objects[0].children] == ["group"]


def test_bent_things_stay_bent():
    original = oldcad.read(OWN / "fine" / "mod-bend45.an8")
    original.objects[0].children[0].children[0].shapes[0].fill = Fill(RED)
    new, _ = again(original)
    assert_same_places(new, original)


def test_new_shapes():
    square = [(0, 0), (40, 0), (40, 40), (0, 40)]
    hole = [(10, 10), (30, 10), (30, 30), (10, 30)]
    new, notes = again(
        made(
            Area([square, hole], Fill(RED)),
            Line([(0, 0), (40, 0), (40, -20)], Pen(colour=RED)),
            Bezier([(40, 0), (50, 20), (60, 20), (70, 0), (75, -20), (80, -20), (90, 0)], Pen()),
            Text((-20, 0), 'Café "1"', "Arial", 9.2, 7, angle=math.pi / 2, bold=True),
        )
    )
    shapes = [found.shape for found in new.walk()]
    assert [type(shape) for shape in shapes] == [Mesh, Line, Bezier, Text]
    mesh, line, curve, text = shapes
    assert mesh.fill.colour == RED
    size = sum(
        abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
        for a, b, c in ([mesh.points[corner] for corner in face] for face in mesh.faces)
    )
    assert size == near(1600 - 400, rel=1e-5)
    assert [point[:2] for point in line.points] == [near(point) for point in ((0, 0), (40, 0), (40, -20))]
    assert len(curve.points) == 7
    assert text.text == 'Café "1"'
    assert text.height == near(9.2)
    assert text.bold
    (item,) = [item for item in new.everything() if item.word == "text"]
    assert item.place.angle == near(math.pi / 2)
    assert any("black" in note for note in notes)


def test_a_model_with_z_up_stands_on_its_feet():
    points = [(0, 0, 0), (30, 0, 0), (30, 20, 0), (0, 20, 0), (15, 10, 60)]
    faces = [[3, 2, 1, 0], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
    new, _ = again(made(Mesh(points, faces, None, Fill(RED))))
    assert max(y for _, y, _ in places(new)) == 60
    (shape,) = [found.shape for found in new.walk()]
    # They still go round the same way.
    assert [[shape.points[corner] for corner in face] for face in shape.faces] == [
        [(x, z, -y) for x, y, z in (points[corner] for corner in face)] for face in faces
    ]
    assert sorted(places(again(made(Mesh(points, faces, None, Fill(RED)), up="y"))[0])) == sorted(points)


@pytest.mark.parametrize("size", [0.001, 1, 5000, 3e6])
def test_any_size_fits(size):
    new, _ = again(made(Line([(9 * size, 0), (10 * size, size)], Pen())))
    xs, ys, _ = zip(*places(new, Line), strict=True)
    assert max(xs) - min(xs) > 15 or max(ys) - min(ys) > 15
    assert max(map(abs, xs)) <= 95.01
    assert max(map(abs, ys)) <= 65.01


def test_a_white_line_on_black_shows():
    new, _ = again(made(Line([(0, 0), (100, 0)], Pen(colour=WHITE)), paper=BLACK))
    picture, _ = raster.draw(new, (100, 100))
    assert len(picture.getcolors()) > 1


@pytest.mark.parametrize("name", ["draftchoice/wagon.dch", "xcad/windpump.xdr", "easymodel/stacker.emd"])
def test_other_programs(name):
    original = oldcad.read(DATA / name)
    data, _ = anim8or.write(original)
    assert max(map(len, data.splitlines())) < 100
    new = anim8or.read(data)
    picture, _ = raster.draw(new, (200, 200))
    assert len(picture.getcolors(99999)) > 2


def test_numbers_are_ones_that_it_reads():
    data, _ = anim8or.write(made(Line([(0, 0), (1e-7, 100 / 3)], Pen())))
    for number in re.findall(rb"[-\d.]+e[-+]\d+", data):
        assert abs(float(number)) < 1e-3


@pytest.mark.parametrize("name", ["changed", "plate"])
def test_what_the_program_saved_of_ours(name):
    ours, theirs = (oldcad.read(OWN / "written" / f"{name}{end}.an8") for end in ("", "-saved"))
    ours, theirs = ([found.shape for found in drawing.walk()] for drawing in (ours, theirs))
    assert [type(shape) for shape in ours] == [type(shape) for shape in theirs]
    for one, other in zip(ours, theirs, strict=True):
        if isinstance(one, Text):
            assert one == other
            continue
        assert all(math.dist(a, b) < 0.001 for a, b in zip(one.points, other.points, strict=True))
        if isinstance(one, Mesh):
            assert (one.faces, one.fill) == (other.faces, other.fill)


def test_it_saved_what_is_written_now():
    """The program's file is of this one, so it has to be tried again if it changes."""
    data, _ = anim8or.write(oldcad.read(DATA / "deltacad" / "PLATE.DC"))
    assert data == (OWN / "written" / "plate.an8").read_bytes()
