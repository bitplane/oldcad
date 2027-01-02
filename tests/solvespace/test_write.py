"""Drawings that oldcad made or changed, for SolveSpace."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import solvespace
from oldcad.formats.solvespace.document import Document
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Text,
    named,
)
from oldcad.model.solids import Mesh
from tests.dimension_sheet import BLACK, STRAIGHT, sheet
from tests.dimension_sheet import found as dimensions_in

OURS = Path(__file__).parents[1] / "data" / "solvespace-2"
FILES = sorted(OURS.rglob("*.slvs"))
RED, BLUE = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 0, 255))
SQUARE = [(0, 0), (100, 0), (100, 100), (0, 100)]
near = pytest.approx


def again(original):
    data, notes = solvespace.write(original)
    return solvespace.read(data), [note.text for note in notes]


def made(*shapes, **settings):
    settings = {"unit": "mm", **settings}
    return drawing.Drawing("test", [drawing.Object(1, "thing", shapes=list(shapes))], **settings)


def shapes(new, kind):
    return [shape for item in new.objects for shape in item.shapes if isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_same_drawing_has_the_same_bytes(path):
    data, notes = solvespace.write(oldcad.read(path))
    assert data == path.read_bytes() and not notes


@pytest.mark.parametrize("name", ["flat", "filled"])
def test_the_program_keeps_what_was_written(name):
    ours, kept = ((OURS / f"written/{name}{end}.slvs").read_bytes() for end in ("", "-kept"))
    assert ours == kept


def test_the_program_keeps_what_was_added():
    ours, kept = (oldcad.read(OURS / f"written/added{end}.slvs") for end in ("", "-kept"))
    assert [item.shapes for item in ours.objects if item.word == "line"] == [
        item.shapes for item in kept.objects if item.word == "line"
    ]
    assert len(ours.objects) == len(kept.objects)


def test_adding_something_keeps_what_holds_the_rest_together():
    path = OURS / "axle-block/axleblock.slvs"
    new = oldcad.read(path)
    before, count = Document.parse(path.read_bytes()), len(new.objects)
    new.add(Line([(0, 0), (7, 3)]))
    data, notes = solvespace.write(new)
    after = Document.parse(data)
    assert (
        not notes and len(after.constraints) == len(before.constraints) and len(after.surfaces) == len(before.surfaces)
    )
    assert len(after.groups) == len(before.groups) + 1
    assert len(solvespace.read(data).objects) == count + 1


def test_moving_something_says_what_is_lost():
    new = oldcad.read(OURS / "rect.slvs")
    new.objects[0].shapes[0].points[0] = (-50, -50)
    found, notes = again(new)
    assert any("held it together" in note for note in notes)
    assert (-50, -50) in found.objects[0].shapes[0].points and len(found.objects) == 4


def test_shapes():
    red = Pen(colour=RED, width=0.5, on_paper=True)
    curve = Bezier([(0, 0), (10, 20), (30, 20), (40, 0)], red)
    new, notes = again(
        made(Arc((5, 6), 7, pen=red), Arc((0, 0), 10, math.pi, 0, red), curve, Marker("point", [(3, 4)]))
    )
    circle, arc = shapes(new, Arc)
    assert circle.centre[:2] == (5, 6) and circle.radius == 7 and circle.end - circle.start == near(math.tau)
    assert arc.radius == 10 and (arc.start, arc.end) == (near(0), near(math.pi))
    assert shapes(new, Bezier)[0].points == curve.points and shapes(new, Marker)[0].points == [(3, 4)]
    assert circle.pen.colour == RED and circle.pen.weight == near(2.5)
    assert not notes


def test_a_width_in_the_drawing_stays_one():
    (line,) = shapes(again(made(Line([(0, 0), (10, 0)], Pen(colour=RED, width=2))))[0], Line)
    assert line.pen.width == 2 and not line.pen.on_paper


def test_areas_that_touch_are_still_apart():
    beside = [(x + 100, y) for x, y in SQUARE]
    hole = [(20, 20), (40, 20), (40, 40)]
    new, notes = again(made(Area([SQUARE, hole], Fill(BLUE)), Area([beside], Fill(BLUE)), Line([(0, 0), (100, 0)])))
    found = shapes(new, Area)
    assert sorted(len(area.boundaries) for area in found) == [1, 2] and not notes
    assert {area.fill.colour for area in found} == {BLUE}


def test_an_area_with_part_of_an_ellipse():
    edge = Outline([Ellipse((0, 0), (20, 10), 0, 0, math.pi), Line([(-20, 0), (20, 0)])])
    (found,) = shapes(again(made(Area([edge], Fill(BLUE))))[0], Area)
    assert len(found.boundaries) == 1 and len(found.boundaries[0]) > 10


@pytest.mark.parametrize("align", ["left", "centre", "right"])
def test_texts(align):
    text = Text((10, 20), "Hé", "Arial", 5, angle=math.pi / 2, align=align)
    (found,) = shapes(again(made(text))[0], Text)
    back = {"left": 0, "centre": 0.5, "right": 1}[align] * found.length
    assert (found.text, found.height, found.angle) == ("Hé", near(5), near(math.pi / 2))
    assert found.position[:2] == near((10, 20 - back))


def test_things_with_heights():
    points = [(0, 0, 5), (10, 0, 5), (0, 10, 5), (0, 0, 15)]
    mesh = Mesh(points, [[0, 2, 1], [0, 1, 3], [0, 3, 2], [1, 2, 3]], Pen(colour=RED), Fill(RED))
    new, notes = again(made(mesh, Arc((0, 0, 9), 4), Text((1, 1, 8), "Hi", "", 3)))
    assert any("along its edges" in note for note in notes)
    assert {5, 8, 9, 15} <= {point[2] for line in shapes(new, Line) for point in line.points}


def test_layers_become_groups():
    new = made(Line([(0, 0), (1, 0)]), unit="in")
    new.layers = {3: drawing.Layer(3, RED, "walls", visible=False)}
    new.objects[0].layer = 3
    found, _ = again(new)
    assert [(layer.name, layer.visible) for layer in found.layers.values()] == [("#references", True), ("walls", False)]
    assert shapes(found, Line)[0].points == [(0, 0), (near(25.4), 0)]


def test_a_big_drawing_has_groups_that_it_can_solve():
    new = made(*(Line([(n, 0), (n, 9)], Pen(colour=RED)) for n in range(600)))
    data, _ = solvespace.write(new)
    document = Document.parse(data)
    count = [sum(request.link("group") == group.handle for request in document.requests) for group in document.groups]
    assert count == [3, 225, 225, 150]


def test_an_empty_drawing():
    assert not again(drawing.Drawing("test", []))[0].objects


@pytest.mark.parametrize("drawn", [True, False])
def test_dimensions(drawn):
    data, notes = solvespace.write(sheet(drawn=drawn))
    found = [size for size, _ in dimensions_in(solvespace.read(data))]
    assert found == ["100", "80", "100", "85.29", "Ø100", "60.26°"]
    # It has none for a radius, and can't say other words.
    assert [note.count for note in notes if "dimension became" in note.text] == [3]
    document = Document.parse(data)
    assert all(constraint.link("group") == document.groups[-1].handle for constraint in document.constraints)
    assert not any(constraint.flag("reference") for constraint in document.constraints)


def test_dimensions_in_feet():
    found = Dimension("linear", named(STRAIGHT, [(0, 0), (126, 0), (0, 20), (1, 20)]), text="10'-6\"", pen=BLACK)
    data, _ = solvespace.write(made(found, unit="in"))
    assert [size for size, _ in dimensions_in(solvespace.read(data))] == ["3200.4"]


def test_what_is_given_twice_is_only_measured():
    """Or the program says that it can't solve the sketch."""

    def length(a, b, line):
        return Dimension("aligned", named(STRAIGHT[:3], [a, b, line]), pen=BLACK)

    corners = [(0, 0), (100, 0), (100, 80)]
    new = made(Line(corners, BLACK, closed=True))
    new.add(length(corners[0], corners[1], (50, -20)))
    new.add(length(corners[1], corners[2], (120, 40)))
    new.add(length(corners[0], corners[1], (50, -40)))
    new.add(length(corners[0], corners[2], (30, 50)))
    data, _ = solvespace.write(new)
    document = Document.parse(data)
    assert [constraint.flag("reference") for constraint in document.constraints] == [False, False, True, True]
    lines = [request for request in document.requests if request.type == 200]
    assert len(lines) == 3  # so they hold on to what's there


def test_dimensions_can_be_added_to_a_file():
    path = Path(__file__).parents[1] / "data" / "solvespace-2" / "line_dist50.slvs"
    before = solvespace.read(path.read_bytes())
    before.add(Dimension("aligned", named(STRAIGHT[:3], [(0, 0), (40, 0), (20, 9)]), pen=BLACK))
    data, _ = solvespace.write(before)
    was, now = Document.parse(path.read_bytes()), Document.parse(data)
    assert now.constraints[: len(was.constraints)] == was.constraints
    assert [constraint.number("valA") for constraint in now.constraints[len(was.constraints) :]] == [40]
