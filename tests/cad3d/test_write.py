"""Drawings that oldcad made or changed, saved for CAD-3D. The program opened files like these."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cad3d
from oldcad.formats.cad3d import document as raw
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Area, Colour, Fill, Line, Marker, Pen, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from oldcad.shared.strips import volume
from tests.dimension_sheet import sheet
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "cad-3d"
RED, BLUE, WHITE = (Colour(rgb=rgb) for rgb in ((255, 0, 0), (0, 0, 255), (255, 255, 255)))
CORNERS = [(x, y, z) for z in (0, 10) for y in (0, 10) for x in (0, 10)]
SIDES = [[0, 2, 3, 1], [4, 5, 7, 6], [0, 1, 5, 4], [2, 6, 7, 3], [0, 4, 6, 2], [1, 3, 7, 5]]


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    objects = [Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, **{"layers": {1: Layer(1, RED)}, **more})


def written(drawing):
    data, notes = cad3d.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["cad3d"]]
    return raw.parse(data), [note.text for note in notes]


def bare(drawing):
    """Without what it was read from."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def inside(solid):
    return volume([[solid.points[place] for place in face[:3]] for face in solid.faces]) / 6


def cube(way=1):
    return Mesh(CORNERS, [side[::way] for side in SIDES], Pen(), Fill(RED))


@pytest.mark.parametrize("name", ["two", "joinsub", "shades", "flange", "fine/pocket", "fine/sphere3"])
def test_a_new_file_has_the_same_things(name):
    before = oldcad.read(MINE / f"{name}.3d")
    document, _ = written(bare(oldcad.read(MINE / f"{name}.3d")))
    solids = before.source.solids
    assert [solid.name.split(b"\0")[0] for solid in document.solids] == [solid.name.split(b"\0")[0] for solid in solids]
    for new, old in zip(document.solids, solids, strict=True):
        assert sorted(face[4] for face in new.faces) == sorted(face[4] for face in old.faces)
        assert inside(new) == near(inside(old), 0.01)
    after = oldcad.read(document.to_bytes())
    pictures = [raster.draw(drawing, size=(600, 400))[0].convert("L") for drawing in (before, after)]
    # A new one is in the middle of everything, so it's seen from a little nearer or further away.
    assert wrong_pixels(*(picture.resize((600, 400)) for picture in pictures)) < 10


def test_changes_leave_the_rest_alone():
    drawing = oldcad.read(MINE / "two.3d")
    before = raw.parse((MINE / "two.3d").read_bytes())
    drawing.objects[0].shapes[0].points = [(x + 1, y, z) for x, y, z in drawing.objects[0].shapes[0].points]
    document, notes = written(drawing)
    assert not notes and document.lights == before.lights
    assert document.solids[1].to_bytes() == before.solids[1].to_bytes()
    moved = sorted((x + 1, y, z) for x, y, z in before.solids[0].points)
    assert all(new == near(old) for new, old in zip(sorted(document.solids[0].points), moved, strict=True))
    assert [face[3:] for face in document.solids[0].faces] == [face[3:] for face in before.solids[0].faces]
    drawing.objects.pop(0)
    assert [solid.data for solid in written(drawing)[0].solids] == [before.solids[1].data]


def test_another_colour():
    drawing = oldcad.read(MINE / "fine" / "box.3d")
    drawing.objects[0].shapes[0].fill = Fill(Colour(rgb=(0, 0, 136)))
    assert {face[4] for face in written(drawing)[0].solids[0].faces} == {11}


@pytest.mark.parametrize("way", [1, -1])
def test_faces_look_outwards(way):
    (solid,) = written(made(cube(way)))[0].solids
    assert len(solid.points) == 8 and len(solid.faces) == 12 and inside(solid) == near(1000, 0.01)
    (mesh,) = oldcad.read(cad3d.write(made(cube(way)))[0]).objects[0].shapes
    assert len(mesh.edges) == 12


def test_an_object_with_a_hole_in_one_colour():
    """One side has another colour, and looks outwards like the others."""
    for way in (1, -1):
        sides = [side[::way] for side in SIDES]
        item = Object(
            1, "", 1, shapes=[Mesh(CORNERS, sides[1:], Pen(), Fill(RED)), Mesh(CORNERS, sides[:1], Pen(), Fill(BLUE))]
        )
        (solid,) = written(replace(made(), objects=[item]))[0].solids
        assert inside(solid) == near(1000, 0.01) and {face[4] for face in solid.faces} == {7, 14}


def test_a_cube_without_lines_has_its_edges():
    (solid,) = written(made(replace(cube(), pen=None)))[0].solids
    assert sum(face[3].bit_count() for face in solid.faces) == 24


def test_a_flat_drawing_faces_the_camera():
    document, notes = written(made(Area([[(0, 0), (40, 0), (40, 20), (0, 20)]], Fill(BLUE)), Line([(0, 10), (40, 10)])))
    area, line = document.solids
    assert {point[0] for point in area.points} == {0} and {face[4] for face in area.faces} == {14}
    assert sorted({point[1:] for point in area.points}) == [(-20, -10), (-20, 10), (20, -10), (20, 10)]
    assert min(point[0] for point in line.points) > 0  # as it's drawn over the area
    assert {face[4] for face in line.faces} == {7} and document.lights[6:9] == (1, 2, 1)
    assert any("stands up" in note for note in notes)
    (a, b, c) = (area.points[place] for place in area.faces[0][:3])
    assert (b[1] - a[1]) * (c[2] - a[2]) > (b[2] - a[2]) * (c[1] - a[1])


def test_many_things_on_top_of_each_other():
    """They'd come past the camera otherwise."""
    square = [(0, 0), (40, 0), (40, 20), (0, 20)]
    document, _ = written(made(*[Area([square], Fill((RED, BLUE)[number % 2])) for number in range(20)]))
    assert [solid.points[0][0] for solid in document.solids] == [near(30 * number / 19) for number in range(20)]


def test_an_area_like_the_paper_only_stays_if_it_hides_something():
    square = Area([[(0, 0), (40, 0), (40, 20), (0, 20)]], Fill(WHITE))
    line = Line([(5, 5), (30, 5)], Pen(colour=RED))
    counts = [len(written(made(*shapes))[0].solids) for shapes in ((square, line), (line, square))]
    assert counts == [1, 2]


def test_no_side_of_a_line_shows():
    """But one in the whole object has to, or the program gives them all to it."""
    (solid,) = written(made(Line([(0, 0), (10, 0), (10, 10), (20, 10)])))[0].solids
    assert sorted(face[3] for face in solid.faces) == [0] * (len(solid.faces) - 1) + [4]


def test_big_and_small_ones_fit():
    for size in (0.01, 1, 5000):
        (solid,) = written(made(Line([(0, 0), (40 * size, 0), (40 * size, 20 * size)])))[0].solids
        wide, tall = (max(values) - min(values) for values in list(zip(*solid.points, strict=True))[1:])
        assert 7 < wide < 81 and tall < 37


def test_more_objects_than_there_can_be():
    document, notes = written(made(*[Line([(0, number), (50, number)]) for number in range(45)]))
    assert len(document.solids) == raw.MOST and any("put together" in note for note in notes)
    assert sum(len(solid.faces) for solid in document.solids) == 90
    assert len({solid.name.split(b"\0")[0] for solid in document.solids}) == raw.MOST


def test_names():
    drawing = made(cube(), cube(), cube(), cube())
    for item, name in zip(drawing.objects, ["Left bracket", "Left bracket", "é", ""], strict=True):
        item.name = name
    assert [solid.name.split(b"\0")[0] for solid in written(drawing)[0].solids] == [
        b"Left bra",
        b"Left br2",
        b"PART",
        b"PART2",
    ]


def test_lines_with_depth_are_rods():
    (solid,) = written(made(Line([(0, 0, 0), (30, 0, 30)])))[0].solids
    assert len(solid.faces) == 6 and len(solid.points) == 6


def test_texts_are_strips():
    document, notes = written(made(Text((0, 0), "N", height=20)))
    assert any("thin strips" in note for note in notes)
    (solid,) = document.solids
    assert max(point[2] for point in solid.points) - min(point[2] for point in solid.points) < 23


def test_an_animation_that_changed():
    drawing = oldcad.read(MINE / "solid.ani")
    drawing.objects.pop()
    document, notes = written(drawing)
    assert document.solids and any("animation" in note for note in notes)


def test_what_cant_be():
    for drawing in (made(), made(Marker("point", [(0, 0)]))):
        with pytest.raises(FormatError):
            cad3d.write(drawing)


def test_white_lines_are_the_brightest():
    (solid,) = written(made(Line([(0, 0), (9, 9)], Pen(colour=WHITE)), paper=(0, 0, 0)))[0].solids
    assert {face[4] for face in solid.faces} <= {7, 14}


def test_everything_fits():
    document, _ = written(sheet())
    assert all(math.dist(point, (0, 0, 0)) < 64 for solid in document.solids for point in solid.points)


def test_the_program_opened_what_is_written_now():
    made = {
        "flange": bare(oldcad.read(MINE / "flange.3d")),
        "door": oldcad.read(DATA / "st-cad" / "20DOOR.DVG"),
        "everything": oldcad.read(DATA / "x-cad-designer" / "written" / "everything.xdr"),
    }
    for name, drawing in made.items():
        assert cad3d.write(drawing)[0] == (MINE / "written" / f"{name}.3d").read_bytes(), name
