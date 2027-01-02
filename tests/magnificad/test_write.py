"""Changed drawings, and new ones.

The program itself opened files like the ones that are made here, and saved them again with the same places.
"""

import math
from dataclasses import replace

import pytest

from oldcad.formats import magnificad
from oldcad.formats.magnificad import document as raw
from oldcad.model.drawing import Attribute, Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, BSpline, Colour, Ellipse, Fill, Line, Marker, Pen, Place, Reference, Text
from oldcad.shared import curves, geometry
from oldcad.shared.ruling import pairs
from oldcad.shared.ruling import ruled as rules_for
from tests.magnificad.test_convert import FILES, FINE, fine

near = pytest.approx
BLACK, RED = Colour(rgb=(0, 0, 0)), Colour(rgb=(255, 0, 0))
PEN = Pen(colour=BLACK)


def written(*shapes, unit="mm", layers=None):
    """What's in a new file with some shapes, and what was lost."""
    items = [Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = layers or {0: Layer(0, BLACK, "Plan")}
    data, notes = magnificad.write(Drawing("", items, unit, layers=layers))
    return magnificad.read(data), [note.text for note in notes]


@pytest.mark.parametrize("path", [path for path in FILES if "text" not in path.stem], ids=lambda path: path.stem)
def test_a_new_file_has_the_same_shapes(path):
    drawing = magnificad.read(path.read_bytes())
    for item in drawing.everything():
        # Another drawing's symbols aren't in it.
        item.shapes = [shape for shape in item.shapes if not isinstance(shape, Reference)]
    data, _ = magnificad.write(replace(drawing, source=None))
    again = magnificad.read(data)
    before, after = ([shape for item in one.everything() for shape in item.shapes] for one in (drawing, again))
    assert len(before) == len(after)
    if drawing.unit:
        assert before == after
        assert again.unit == drawing.unit
    assert [(layer.name, layer.visible) for layer in again.layers.values()] == [
        (layer.name, layer.visible) for layer in drawing.layers.values()
    ]


def test_a_change_leaves_the_rest_as_it_was():
    drawing = fine("mixed")
    drawing.objects[0].shapes[0].points[0] = (110, 100)
    data, notes = magnificad.write(drawing)
    old, new = (FINE / "mixed.cd2").read_bytes().split(b"\n"), data.split(b"\n")
    assert not notes
    assert len(old) == len(new)
    changed = [(a, b) for a, b in zip(old, new, strict=True) if a != b]
    # It can't be told from the general drawing that the line had a fill, which doesn't show.
    assert changed == [(b"1", b"0"), (b"100.000000", b"110.000000")]


def test_symbols_can_be_moved_but_not_turned():
    drawing = fine("symbol-moved")
    drawing.objects[0].shapes[0].place = Place.at((10, 20))
    data, notes = magnificad.write(drawing)
    assert magnificad.read(data).objects[0].shapes[0].place.origin == (10, 20, 0)
    assert not notes
    drawing.objects[0].shapes[0].place = Place.at((10, 20), angle=1)
    assert "can't turn or scale" in str(magnificad.write(drawing)[1][0])


def test_a_symbol_stays_one():
    path = FINE / "Symbols" / "Standard" / "flag.symbol"
    drawing = magnificad.read(path.read_bytes())
    del drawing.objects[1]
    data, _ = magnificad.write(drawing)
    assert data.startswith(b"MCAD1\n2D_SYMBOL\n2\n")
    assert data.endswith(b"XYEND\nEOF\n")
    assert data[: data.index(b"XYEND")] == path.read_bytes()[: data.index(b"XYEND")]


def test_round_things():
    arc = Arc((5, 5), 10, math.pi, math.pi / 2, PEN)
    ellipse = Ellipse((5, 5), (10, 4), math.pi / 2, 0, math.tau, PEN)
    turned = Ellipse((5, 5), (10, 4), 1, 0, math.tau, PEN)
    drawing, notes = written(Arc((1, 2), 3, 0, math.tau, PEN), arc, ellipse, turned)
    kinds = [item.word for item in drawing.objects]
    assert kinds == ["circle", "arc", "ellipse", "polyline"]
    assert notes == ["A curve became short lines"]
    circle, arc, ellipse, _ = (item.shapes[0] for item in drawing.objects)
    assert (circle.centre, circle.radius) == ((1, 2), 3)
    # The program only has them anticlockwise.
    assert (arc.start, arc.end) == (near(math.pi / 2), near(math.pi))
    assert ellipse.radii == (4, 10)


def test_only_its_own_kind_of_curve_stays_one():
    ours = BSpline([(-10, -10), (0, 0), (10, 10), (20, 0), (30, -10)], PEN)
    other = BSpline([(0, 0), (10, 30), (20, 0), (30, -10)], PEN)
    drawing, _ = written(ours, other)
    assert [item.word for item in drawing.objects] == ["curve", "polyline"]
    assert drawing.objects[0].shapes[0].points == ours.points
    line = drawing.objects[1].shapes[0].points
    assert line[0] == near(curves.flatten(other, 0.1)[0], abs=1e-5)


def test_areas():
    square = [(0, 0), (30, 0), (30, 30), (0, 30)]
    hole = [(10, 10), (20, 10), (20, 20), (10, 20)]
    drawing, _ = written(
        Area([square], Fill(BLACK), PEN),
        Area([square], Fill(BLACK), Pen(3, colour=RED)),
        Area([square, hole], Fill(BLACK)),
        Area([[(0, 0), (5, 0), (5, 5)]], Fill(BLACK, rules=rules_for(((math.pi / 4, 9),)))),
    )
    plain, edged, holed, ruled = drawing.objects
    assert plain.shapes[0].pen
    assert [child.word for child in edged.children] == ["polyline", "polyline"]
    assert edged.children[0].shapes[0].pen is None
    assert edged.children[1].shapes[0].pen.weight == 3
    assert holed.shapes[0].pen is None
    # The program leaves out whatever is inside an even number of lines.
    lines = geometry.hatch_lines(holed.shapes[0].boundaries, 1, 0.01, 1e6)
    assert sum(math.dist(*line) for line in lines) == near(800, rel=0.05)
    assert pairs(ruled.shapes[0].fill)[0][0] == near(math.pi / 4)


def test_nothing_has_too_many_corners_to_be_filled():
    round_edge = Arc((0, 0), 50, 0, math.tau, PEN)
    many = [(50 * math.cos(math.tau * step / 300), 50 * math.sin(math.tau * step / 300)) for step in range(300)]
    drawing, notes = written(Area([round_edge], Fill(BLACK), PEN), Area([many], Fill(BLACK)))
    areas = [[shape for shape in _shapes(item) if isinstance(shape, Area)] for item in drawing.objects]
    assert [len(found) for found in areas] == [1, near(6, abs=3)]
    for found in areas:
        assert all(len(shape.boundaries[0]) <= 79 for shape in found)
        assert sum(map(_size, found)) == near(math.pi * 50**2, rel=0.01)
    assert drawing.objects[0].children[1].word == "circle"
    assert any("cut up" in note for note in notes)


def _shapes(item):
    return [*item.shapes, *(shape for child in item.children for shape in _shapes(child))]


def _size(area):
    points = area.boundaries[0]
    return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(points, points[1:] + points[:1], strict=True))) / 2


def test_a_text_becomes_lines_in_a_group():
    drawing, notes = written(Text((10, 20), "Tén\nup", "Times", 7, 5, pen=PEN))
    (item,) = drawing.objects
    assert item.word == "group"
    assert raw.TEXT not in {found.source.kind for found in drawing.everything()}
    points = [point for shape in _shapes(item) for point in shape.points]
    assert min(x for x, _ in points) == near(10, abs=0.1)
    assert max(y for _, y in points) == near(27, abs=0.1)
    assert any("became lines" in note for note in notes)
    assert any("nearest ones" in note for note in notes)


def test_a_kept_text_has_a_warning():
    drawing = fine("text-two")
    del drawing.objects[1]
    data, notes = magnificad.write(drawing)
    assert magnificad.read(data).objects[0].shapes[0].text == "Second"
    assert "can't open its own drawings" in str(notes[0])


def test_units_layers_and_what_is_left_out():
    layers = {number: Layer(number, RED, f"{number}", number != 4) for number in range(12)}
    items = [Object(number + 1, "", number, shapes=[Line([(0, 0), (1, 1)], PEN)]) for number in range(12)]
    items[3].attributes["price"] = Attribute(3)
    data, notes = magnificad.write(Drawing("", items, "in", layers=layers))
    drawing = magnificad.read(data)
    assert drawing.unit == "mm"
    assert drawing.objects[0].shapes[0].points[1] == near((25.4, 25.4))
    assert [layer.visible for layer in drawing.layers.values()] == [number != 4 for number in range(12)]
    assert "Things written about an object were left out" in [note.text for note in notes]
    left, right, bottom, top = drawing.source.area
    assert max(left, bottom) < 0
    assert min(right, top) > 25.4


def test_colours_points_and_dashes():
    red = Line([(0, 0), (9, 0)], Pen(9, (8, 8), colour=RED))
    drawing, notes = written(red, Marker("point", [(3, 4)]))
    line, point = (item.shapes[0] for item in drawing.objects)
    assert line.pen == Pen(4, (8, 8), colour=Colour(5, (204, 68, 68)))
    assert point.points == [(3, 4)]
    assert "A colour became the nearest one there is" in notes
    drawing, notes = written(*[Line([(0, 0), (9, 0)], Pen(width=wide, on_paper=True)) for wide in (0.1, 0.7, 5)])
    assert [item.shapes[0].pen.weight for item in drawing.objects] == [1, 2, 4]
    assert any("widths" in note for note in notes)


def test_groups_with_several_layers_come_apart():
    layers = {0: Layer(0, BLACK, "a"), 1: Layer(1, BLACK, "b")}
    parts = [Object(number, "", number - 2, shapes=[Line([(0, 0), (number, 1)], PEN)]) for number in (2, 3)]
    drawing = Drawing("", [Object(1, "", 0, children=parts)], "mm", layers=layers)
    data, notes = magnificad.write(drawing)
    assert [item.layer for item in magnificad.read(data).objects] == [0, 1]
    assert [note.text for note in notes] == ["A group with things on several layers came apart"]


def test_more_than_an_unregistered_copy_opens():
    _, notes = written(*[Line([(0, 0), (number, 1)], PEN) for number in range(101)])
    assert "101 elements" in notes[0]


def test_an_empty_drawing():
    data, notes = magnificad.write(Drawing("", [], "mm"))
    assert magnificad.read(data).objects == []
    assert not notes
