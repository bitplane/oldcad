"""Making a drawing by hand, and looking inside one."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.model.buildings import Wall
from oldcad.model.drawing import UNITS, Drawing, Layer, Object
from oldcad.model.kinds import KINDS
from oldcad.model.shapes import (
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Line,
    Marker,
    Outline,
    Place,
    Reference,
    Spline,
    Table,
    Text,
)
from oldcad.model.solids import Mesh

DATA = Path(__file__).parent / "data"
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]


def near(value):
    return pytest.approx(value, abs=1e-9)


def test_making_one():
    drawing = Drawing(unit="mm")
    walls, other = drawing.layer("Walls", (255, 0, 0)), drawing.layer()
    line = drawing.add(Line([(0, 0), (100, 0)]), layer=walls)
    group = drawing.add(name="Shed", place=Place.at((5, 5)))
    inner = drawing.add(Arc((0, 0), 10), Text((0, 0), "Door", height=5), inside=group, layer=other.number)
    box = drawing.symbol("Box", Line(SQUARE, closed=True))
    copies = drawing.copy(box, (50, 50), 2), drawing.copy(box, (60, 50), (2, 1), math.pi / 2, layer=walls)
    assert (walls.number, other.number, other.name, walls.colour) == (1, 2, "2", Colour(rgb=(255, 0, 0)))
    assert [item.id for item in (line, group, inner, box, *copies)] == [1, 2, 3, 4, 5, 6]
    assert drawing.objects == [line, group, *copies] and group.children == [inner] and drawing.symbols == [box]
    for name in ("draftchoice", "dxf", "felixcad"):
        again = oldcad.FORMATS[name].read(oldcad.FORMATS[name].write(drawing)[0])
        size = [value * UNITS.get(again.unit, 1) for value in again.extent()[1]]
        assert size == pytest.approx((100, 52), rel=1e-3), name


def test_numbers_are_never_used_twice():
    drawing = Drawing(objects=[Object(7, children=[Object(40)])], symbols=[Object(12)])
    assert [drawing.add().id, drawing.add().id] == [41, 42]
    drawing.objects.append(Object(90))
    assert drawing.add().id == 91
    drawing.symbols.append(Object(95))
    assert drawing.add(inside=drawing.objects[0]).id == 96
    assert drawing.add().id == 97


def test_what_is_usual():
    assert Arc((0, 0), 1).end == math.tau and Ellipse((0, 0), (1, 2)).pen == Line([]).pen
    assert Line([]).pen is not Line([]).pen
    assert Text((0, 0), "A", height=10).width == 8
    with pytest.raises(TypeError, match="height"):
        Text((0, 0), "A")


def test_finding_shapes_where_they_are():
    drawing = Drawing(unit="mm")
    walls = drawing.layer("Walls")
    box = drawing.symbol("Box", Line(SQUARE, closed=True), Text((0, 0), "Hi", height=1))
    drawing.copy(box, (50, 50), 2, layer=walls)
    drawing.add(Line([(0, 0), (9, 9)]))
    drawing.add(Text((0, 0), "Nobody sees it", height=1), visible=False)
    [line] = drawing.find(Line, layer="Walls")
    assert (line.points, line.layer) == ([(50, 50), (52, 50), (52, 52), (50, 52)], 1)
    assert box.shapes[0].points == SQUARE and box.shapes[0].layer is None
    assert [text.height for text in drawing.find(Text)] == [2]
    assert len(list(drawing.find(Text, hidden=True))) == 2
    assert len(list(drawing.find(Line, Text))) == len(list(drawing.find())) == 3
    for layer in (1, walls):
        assert len(list(drawing.find(layer=layer))) == 2
    assert not list(drawing.find(layer="Doors"))


@pytest.mark.parametrize(
    ("shape", "corners"),
    [
        (Line([(1, 2), (-3, 4)]), ((-3, 2), (1, 4))),
        (Line([(1, 2, 3), (4, 5, -6)]), ((1, 2, -6), (4, 5, 3))),
        (Arc((10, 10), 5), ((5, 5), (15, 15))),
        (Arc((0, 0), 5, 0, math.pi / 2), ((0, 0), (5, 5))),
        (
            Arc((0, 0), 5, math.pi / 4, -math.pi / 4),
            ((5 * math.sqrt(0.5), -5 * math.sqrt(0.5)), (5, 5 * math.sqrt(0.5))),
        ),
        (Ellipse((0, 0), (5, 2), math.pi / 2), ((-2, -5), (2, 5))),
        (Ellipse((0, 0), (5, 3), math.pi / 4), ((-math.sqrt(17), -math.sqrt(17)), (math.sqrt(17), math.sqrt(17)))),
        (Text((1, 1), "ABC\nD", height=2, width=1), ((1, -1), (4, 3))),
        (Text((0, 0), "ABC", height=2, width=1, angle=math.pi / 2, align="centre"), ((-2, -1.5), (0, 1.5))),
        (Table((0, 10), [3, 4], [1, 2], {}), ((0, 7), (7, 10))),
        (Area([SQUARE]), ((0, 0), (1, 1))),
    ],
)
def test_how_far_it_goes(shape, corners):
    drawing = Drawing()
    drawing.add(shape)
    low, high = drawing.extent()
    assert (low, high) == (near(corners[0]), near(corners[1]))


def test_nothing_goes_nowhere():
    drawing = Drawing()
    assert drawing.extent() is None
    drawing.add(Line([(math.nan, 1)]))
    assert drawing.extent() is None


@pytest.mark.parametrize(
    ("item", "kind"),
    [
        (Object(1, shapes=[Line(SQUARE)]), "line"),
        (Object(1, "box", shapes=[Outline([SQUARE])]), "line"),
        (Object(1, shapes=[Outline([SQUARE, Arc((0, 0), 1)])]), "curve"),
        (Object(1, shapes=[Spline(SQUARE)]), "curve"),
        (Object(1, "filled pie", shapes=[Area([SQUARE])]), "area"),
        (Object(1, shapes=[Mesh([], [])]), "solid"),
        (Object(1, shapes=[Marker("grid", [(0, 0)])]), "point"),
        (Object(1, "ditto", shapes=[Reference("Box")]), "symbol"),
        (Object(1, drawn=[Text((0, 0), "A", height=1)]), "text"),
        (Object(1, shapes=[Line(SQUARE), Dimension("linear", [])]), "dimension"),
        (Object(1, shapes=[Line(SQUARE), Area([SQUARE])]), "group"),
        (Object(1, children=[Object(2)]), "group"),
        (Object(1, "Garage Door", shapes=[Line(SQUARE)]), "door"),
        (Object(1, "line", trade=Wall((0, 0), (1, 0), 1, 1)), "wall"),
        (Object(1, "anything"), ""),
    ],
)
def test_kinds(item, kind):
    assert item.kind == kind and (not kind or kind in KINDS)


def test_kinds_are_the_same_for_every_program():
    for name in ("draftchoice/arcs.dch", "xcad/lines.xdr"):
        for item in oldcad.read(DATA / name).everything():
            assert item.kind in KINDS and item.word


def test_a_text_with_a_size_on_paper():
    drawing = Drawing(unit="m", layers={1: Layer(1, Colour(), scale=100)})
    drawing.add(Text((0, 0), "ABC", height=2, width=3, on_paper=True), layer=1)
    [text] = drawing.find(Text)
    assert (text.height, text.width, text.on_paper) == (near(0.2), near(0.3), False)
    assert drawing.extent() == ((0, 0), (near(0.9), near(0.2)))
    drawing.layers[1].scale = None  # so it's taken to be as big as a page, with the line
    drawing.add(Line([(0, 0), (270, 0)]), layer=1)
    assert next(drawing.find(Text)).height == near(2)


def test_a_dimension_by_hand_looks_like_one():
    drawing = Drawing(unit="mm")
    drawing.add(Dimension("horizontal", [(0, 0), (500, 30), (250, 100)]))
    data, _ = oldcad.FORMATS["cadintosh"].write(drawing)
    again = oldcad.FORMATS["cadintosh"].read(data)
    assert [text.text for text in again.find(Text)] == ["500"]
    (left, bottom), (right, top) = again.extent()
    assert right - left == pytest.approx(500, rel=0.02) and top - bottom > 100
