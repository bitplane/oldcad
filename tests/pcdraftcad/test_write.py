"""Drawings saved for PC-Draft-CAD. The program opened files like these, showed them right and saved them again."""

import itertools
import math
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import pcdraftcad
from oldcad.formats.pcdraftcad import document as raw
from oldcad.formats.pcdraftcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Area,
    Colour,
    Conic,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import dimensions, raster
from tests.dimension_sheet import BLACK, STRAIGHT
from tests.dimension_sheet import found as dimensions_in

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "pc-draft-cad"
FILES = [path for path in sorted(MINE.rglob("*")) if path.suffix in (".dwg", ".lib", ".cav")]
near = pytest.approx
WHITE = Colour(rgb=(255, 255, 255))


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = pcdraftcad.write(drawing)
    document = Document.parse(data)
    assert document.to_bytes() == data
    assert [item.number for item in document.objects] == list(range(1, len(document.objects) + 1))
    assert all(layer.placements for layer in document.layers)  # as the program makes something up for an empty one
    return document, [note.text for note in notes]


def elements(*shapes, **more):
    document, _ = written(made(*shapes, **more))
    return [element for item in document.objects for element in item.elements]


def without_source(drawing):
    left = [drawing, *drawing.objects, *drawing.symbols]
    while left:
        thing = left.pop()
        thing.source = None
        left += getattr(thing, "children", [])
    return drawing


def dark(drawing):
    found = raster.draw(drawing, (200, 150))[0].convert("L").histogram()
    return 1 - max(found) / sum(found)


@pytest.mark.parametrize("path", FILES, ids=lambda path: str(path.relative_to(MINE)))
def test_unchanged(path):
    data = path.read_bytes()
    assert pcdraftcad.write(pcdraftcad.read(data)) == (data, [])


@pytest.mark.parametrize("path", FILES, ids=lambda path: str(path.relative_to(MINE)))
def test_from_the_shapes_alone(path):
    drawing = without_source(oldcad.read(path))
    data, _ = pcdraftcad.write(drawing)
    assert dark(pcdraftcad.read(data)) == near(dark(drawing), abs=0.002)


def test_new_shapes():
    found = elements(
        Line([(0, 0), (1, 1)], Pen()),
        Line([(0, 0), (4, 0), (4, 2), (0, 2)], Pen(dots=(12, 4)), True),
        Arc((2, 1), 1, 0, math.tau, Pen(width=0.5)),
        Arc((2, 1), 1, 0, math.pi / 2, Pen()),
        Ellipse((2, 1), (2, 1), 0, 0, math.tau, Pen()),
        Conic((0, 0), (1, 1), (2, 0), math.sqrt(0.5), Pen()),
        Line([(0, 0), (1, 1), (2, 0)], Pen()),
        Text((0, 1), "Hello", "", 0.5, 0.3, math.pi / 2, pen=Pen()),
    )
    assert [part.kind for part in found] == [
        raw.LINE,
        raw.BOX,
        raw.CIRCLE,
        raw.ARC,
        raw.ELLIPSE,
        raw.CURVE,
        raw.JOINED,
        raw.TEXT,
    ]
    line, box, circle, arc, *_, text = found
    unit = line.numbers[2] - line.numbers[0]
    assert line.numbers[1] - line.numbers[3] == unit  # y goes down
    assert (box.style, line.style) == (2, 1)
    assert (circle.width, circle.numbers[2] - circle.numbers[0]) == (unit / 2, unit)
    (x, y), edge = arc.points
    assert (edge, arc.angle) == ((x, y - unit), near(math.pi / 2))  # from the top, clockwise
    assert (text.text, text.turn) == (b"Hello", 90)


def test_white_on_black_is_seen():
    drawing = made(Line([(0, 0), (4, 3)], Pen(colour=WHITE)), paper=(0, 0, 0))
    data, _ = pcdraftcad.write(drawing)
    assert dark(pcdraftcad.read(data)) > 0.002


def test_white_on_white_is_not():
    assert elements(Line([(0, 0), (4, 3)], Pen(colour=WHITE)), Line([(0, 0), (1, 1)], Pen())) != []
    assert len(elements(Line([(0, 0), (4, 3)], Pen(colour=WHITE)), Line([(0, 0), (1, 1)], Pen()))) == 1


@pytest.mark.parametrize("size", [1e-5, 1e-3, 1, 1e6, 1e12])
@pytest.mark.parametrize("unit", ["in", "mm", ""])
def test_any_size(size, unit):
    """The numbers in the file are small ones, so it's the scale that has to change."""
    drawing = made(Line([(size, 0), (3 * size, size)], Pen(weight=3)), Text((size, 0), "A", "", size, size), unit=unit)
    data, _ = pcdraftcad.write(drawing)
    assert pcdraftcad.accepts(data)
    line = pcdraftcad.read(data).source.objects[0].elements[0]
    assert abs(line.numbers[2] - line.numbers[0]) > 5


def test_nothing_in_it():
    document, notes = written(made())
    assert (document.layers, document.objects, notes) == ([], [], [])


def test_empty_layers():
    layers = {number: model.Layer(number, Colour(rgb=(0, 0, 0)), f"L{number}") for number in (1, 2)}
    document, notes = written(made(Line([(0, 0), (1, 1)], Pen()), layers=layers))
    assert [layer.name.strip(b"\0") for layer in document.layers] == [b"L1"]
    assert notes == ["Layers with nothing on them were left out"]


def test_a_dot_has_a_length():
    (dot,) = elements(Line([(1, 1), (1, 1)], Pen()))
    assert dot.points[0] != dot.points[1]


def test_long_lines_are_cut_up():
    points = [(number, number % 2) for number in range(200)]
    found = elements(Line(points, Pen()))
    assert max(len(part.path) for part in found) == raw.MOST_POINTS
    assert all(a.path[-1] == (b.path or b.points)[0] for a, b in itertools.pairwise(found))


def test_a_shallow_arc_becomes_lines():
    found = elements(Arc((0, 0), 9000, 1.5, 1.501, Pen()))
    assert {part.kind for part in found} <= {raw.LINE, raw.JOINED}


def test_very_wide_lines():
    drawing = made(Line([(0, 0), (1, 1)], Pen(width=1e9)))
    document, notes = written(drawing)
    assert document.objects[0].elements[0].width == 3000
    assert any("narrower" in note for note in notes)


def test_areas_become_lines():
    found = elements(Area([[(0, 0), (4, 0), (4, 3), (0, 3)]], Fill(Colour(rgb=(0, 0, 0)))))
    assert found


def test_symbols():
    line = model.Object(11, "", 1, shapes=[Line([(0, 0), (1, 0)], Pen())])
    symbol = model.Object(12, "", name="a chair with arms", children=[line])
    copies = [
        Reference("a", Place.at((x, 0), (size, size), turn), 12)
        for x, size, turn in ((0, 1, 0), (5, 2, math.pi / 2), (9, 1, 0.123))
    ]
    document, _ = written(made(*copies, symbols=[symbol]))
    placed = [placement for layer in document.layers for placement in layer.placements]
    assert document.objects[0].name == b"a chair \0"
    assert [(item.number, item.turn) for item in placed[:2]] == [(1, 0), (1, 90)]
    assert placed[1].size / placed[0].size == near(2)
    assert placed[2].number == 2  # turned by a part of a degree, so it came apart


def measured(*shapes, unit="in", drawn=True):
    new = model.Drawing("test", unit=unit)
    for shape in shapes:
        measure = dimensions.measure_of(shape)
        size = measure.value / 20
        new.add(shape, drawn=dimensions.picture(measure, shape.text, size, BLACK) if drawn else None)
    return new


def length(x, y, text="", line=(0, 50)):
    upright = not x
    points = [(0, 0), (x, y), line, (line[0] + (not upright), line[1] + upright)]
    return Dimension("linear", named(STRAIGHT, points), text=text, pen=BLACK)


@pytest.mark.parametrize("drawn", [True, False])
def test_dimensions(drawn):
    document, notes = written(measured(length(120, 0), length(0, 84.5, line=(-20, 0)), drawn=drawn))
    assert [element.kind for item in document.objects for element in item.elements] == [raw.ACROSS, raw.UP]
    found = dimensions_in(pcdraftcad.read(document.to_bytes()))
    assert [text for _, text in found] == ["10'- 0\"", "7'- 0  1/2\""]
    assert not notes


@pytest.mark.parametrize(
    "shape",
    [
        length(120, 0, "about 10'"),
        length(120.03, 0),
        Dimension("aligned", named(STRAIGHT[:3], [(0, 0), (80, 60), (-18, 24)])),
    ],
    ids=["words", "no sixteenth", "leaning"],
)
def test_dimensions_that_it_cannot_say(shape):
    data, _ = pcdraftcad.write(measured(shape))
    assert not dimensions_in(pcdraftcad.read(data))


def test_a_symbol_that_is_far_from_its_corner():
    line = model.Object(11, "", 1, shapes=[Line([(1000, 1000), (1010, 1005)], Pen())])
    symbol = model.Object(12, "", name="far", children=[line])
    copy = Reference("far", Place.at((0, 0), (1, 1), 0), 12)
    data, _ = pcdraftcad.write(made(copy, symbols=[symbol]))
    assert dark(pcdraftcad.read(data)) > 0.002


def test_a_change_leaves_the_rest_alone():
    drawing = oldcad.read(MINE / "smithy.dwg")
    before = drawing.source
    gone = next(item for item in drawing.objects if item.name == "anvil")
    drawing.objects.remove(gone)
    drawing.objects.append(model.Object(9999, "", 1, shapes=[Line([(1840, -1700), (2060, -1860)], Pen())]))
    document, notes = written_as_it_is(drawing)
    assert notes == []
    assert document.header == before.header
    old, new = ({item.number: item for item in found.objects} for found in (before, document))
    assert all(new[number] == old[number] for number in new if number in old)
    assert 10 in new  # the bricks that the floor's pattern is made of
    assert len(new) == len(old) + 1  # an object can be there without being anywhere
    added = document.layers[0].placements[-1]
    end = new[added.number].elements[0].points
    assert {(added.x + x, added.y + y) for x, y in end} == {(14720, 13600), (16480, 14880)}


def written_as_it_is(drawing):
    data, notes = pcdraftcad.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def test_texts_are_as_long_as_they_were():
    text = Text((0, 0), "WIDE", "", 1, 0.2, pen=Pen(), length=1)
    document, notes = written(made(text))
    (part,) = document.objects[0].elements
    (_, _, width, *_) = struct.unpack_from("<3h", document.header.views)
    assert part.text == b"WIDE" and width > 0
    assert any("smaller" in note for note in notes)


@pytest.mark.parametrize("name", ["xcad/windpump.xdr", "multicad-atari/GUIDE.MDF"])
def test_other_programs_drawings(name):
    path = next((DATA / name.split("/")[0]).rglob(name.split("/")[1]))
    document, _ = written(oldcad.read(path))
    assert dark(pcdraftcad.read(document.to_bytes())) > 0.01


def test_something_hidden_and_far_away():
    lines = [Line([(0, 0), (100, 100)], Pen()), Line([(0, 0), (500, 300)], Pen())]
    items = [model.Object(number, "", number, shapes=[line]) for number, line in enumerate(lines, 1)]
    layers = {1: model.Layer(1, Colour(rgb=(0, 0, 0))), 2: model.Layer(2, Colour(rgb=(0, 0, 0)), visible=False)}
    found = oldcad.read(oldcad.dumps(model.Drawing("", items, "in", layers=layers), "pcdraftcad"))
    sizes = [round(math.dist(*item.shape.points)) for item in found.walk(hidden=True)]
    assert sorted(sizes) == [141, 583]
