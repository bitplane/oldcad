"""Cutting drawings down to what a format can hold."""

import itertools
import math
from dataclasses import replace

import pytest

from oldcad import curves, solids
from oldcad.drawing import Drawing, Group, Layer, Object, Sheet, View
from oldcad.errors import FormatError
from oldcad.shapes import (
    Arc,
    Area,
    Bezier,
    Cell,
    Colour,
    Ellipse,
    Fill,
    Line,
    Pen,
    Place,
    Reference,
    Table,
    Text,
)
from oldcad.simplify import Limits, simplify

PEN = Pen()
RED, BLUE = (200, 0, 0), (0, 0, 200)
FEW = Limits(
    "Plain CAD", "mm", (Line,), points=4, layers=3, layer_name=5, text=4, palette=(RED, BLUE), own_colours=False
)
SOME = Limits("Some CAD", "mm", (Line, Arc, Ellipse, Area, Text, Reference), text=9, aligns=("left",), length_of=len)


def cut(limits, *shapes, **fields):
    items = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    fields = {"unit": "mm", "layers": {1: Layer(1, Colour(rgb=RED), "WALLS")}, **fields}
    new = simplify(Drawing("", items, **fields), limits)
    return [shape for item in new.objects for shape in item.shapes], [str(note) for note in new.notes], new


def test_what_fits_stays_the_same():
    arc = Arc((1, 2), 3, 0, 1, PEN)
    assert cut(SOME, arc)[:2] == ([arc], [])


def test_units():
    (line,), notes, _ = cut(FEW, Line([(0, 0), (1, 2)], PEN), unit="in")
    assert (line.points, notes) == ([(0, 0), (25.4, 50.8)], [])
    (line,), notes, _ = cut(FEW, Line([(0, 0), (1, 2)], PEN), unit="")
    assert (line.points[1], "Nobody knows" in notes[0]) == ((1, 2), True)


def test_curves_become_lines_of_a_length_that_fits():
    lines, notes, _ = cut(FEW, Arc((0, 0), 100, 0, math.pi, PEN))
    assert max(len(line.points) for line in lines) == 4
    assert all(a.points[-1] == b.points[0] for a, b in itertools.pairwise(lines))
    assert notes[0].startswith("A curve became short lines, up to 0.0")
    assert "cut up" in notes[1]


def test_colours_become_layers():
    lines = [Line([(0, 0), (1, 0)], Pen(colour=Colour(rgb=rgb))) for rgb in (RED, BLUE, (0, 0, 190), BLUE)]
    _, notes, new = cut(FEW, *lines)
    assert [item.layer for item in new.objects] == [1, 2, 2, 2]
    assert [(layer.name, layer.colour.rgb) for layer in new.layers.values()] == [("WALLS", RED), ("WA-1", BLUE)]
    assert len(notes) == 2


def test_layers_that_are_too_many_or_too_long():
    layers = {n: Layer(n, Colour(rgb=RED), f"LAYER {n}") for n in range(1, 6)}
    items = [Object(n, "", n, shapes=[Line([(0, 0), (n, 0)], PEN)]) for n in layers]
    new = simplify(Drawing("", items, "mm", layers=layers), FEW)
    assert [item.layer for item in new.objects] == [1, 2, 3, 3, 3]
    assert [layer.name for layer in new.layers.values()] == ["LAYER", "LAY-2", "LAY-3"]


def test_holes_are_joined_to_the_outside():
    square = [(0, 0), (9, 0), (9, 9), (0, 9)]
    hole = Arc((5, 5), 1, 0, math.tau, PEN)
    shapes, _, _ = cut(SOME, Area([square, hole], Fill(), PEN))
    line, circle, area = shapes
    assert (line.closed, circle.radius, area.pen) == (True, 1, None)
    (points,) = curves.boundaries(area, 0.01)
    inside = sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(points, [*points[1:], points[0]], strict=True)) / 2
    assert abs(inside) == pytest.approx(81 + math.pi, abs=0.01) or abs(inside) == pytest.approx(81 - math.pi, abs=0.01)


def test_text():
    text = Text((10, 10), "one\ntwo and three", "", 2, 1, align="right", line_spacing=1.5)
    texts, notes, _ = cut(SOME, text)
    assert [(found.text, found.position) for found in texts] == [
        ("one", (7, 10)),
        ("two and t", (-3, 7)),
        ("hree", (6, 7)),
    ]
    assert len(notes) == 2
    assert cut(SOME, Text((0, 0), "a→b", "", 2, 1))[0][0].text == "a?b"


def test_paper_sizes_are_at_the_scale_of_the_layer():
    layers = {1: Layer(1, Colour(rgb=RED), scale=20)}
    ((text,), _, _) = cut(SOME, Text((0, 0), "a", "", 2, 1, on_paper=True), layers=layers)
    assert (text.height, text.on_paper) == (40, False)


def test_symbols_are_kept_or_taken_apart():
    symbol = Object(50, "symbol", name="S", children=[Object(51, "arc", shapes=[Arc((1, 0), 1, 0, 1, PEN)])])
    use = Reference("S", Place.at((5, 5), (2, 2)), 50)
    (kept,), _, new = cut(SOME, use, symbols=[symbol], unit="in")
    assert kept.place.origin[:2] == pytest.approx((127, 127))
    assert kept.place.scale == pytest.approx((2, 2))
    assert new.symbols[0].children[0].shapes[0].radius == pytest.approx(25.4)
    lines, notes, _ = cut(FEW, use, symbols=[symbol])
    assert lines[0].points[0] == pytest.approx((9, 5))
    assert "loose shapes" in " ".join(notes)


def test_solids_and_tables():
    cube = solids.Extrusion(Line([(0, 0), (1, 0), (1, 1), (0, 1)], PEN, True), (0, 0, 1))
    lines, notes, _ = cut(FEW, cube)
    assert (len(lines), notes) == (12, ["A solid became the lines of its edges"])
    table = Table((0, 10), [10, 10], [5, 5], {(0, 0): Cell("ab"), (1, 1): Cell(5.0)}, PEN)
    shapes, _, _ = cut(SOME, table)
    assert [shape.text for shape in shapes if isinstance(shape, Text)] == ["ab", "5"]
    assert sum(isinstance(shape, Line) for shape in shapes) == 6


def test_gaps_and_wide_lines():
    line = Line([(0, 0), (10, 0), (10, 10)], PEN, hidden=[((4, 0), (6, 0)), ((10, 5), (10, 6))])
    assert [found.points for found in cut(FEW, line)[0]] == [
        [(0, 0), (4, 0)],
        [(6, 0), (10, 0), (10, 5)],
        [(10, 6), (10, 10)],
    ]
    (area,), _, _ = cut(SOME, Line([(0, 0), (10, 0)], Pen(width=2)))
    assert sorted(area.boundaries[0]) == [(0, -1), (0, 1), (10, -1), (10, 1)]


def test_what_is_dropped_is_written_down():
    items = [Object(1, "", 1, shapes=[Line([(0, 0), (1, 1)], PEN)], attributes={"price": 5})]
    new = simplify(Drawing("", items, "mm", groups=[Group("both", [1])]), FEW)
    assert len(new.notes) == 2
    far = Limits("Small CAD", "mm", (Line,), furthest=100)
    with pytest.raises(FormatError, match="too far"):
        cut(far, Line([(0, 0), (101, 0)], PEN))


def test_a_long_bezier_in_pieces():
    curve = Bezier([(0, 0), (1, 1), (2, 0), (3, -1), (4, 0)], PEN, 2)
    limits = Limits("Curvy CAD", "mm", (Line, Bezier), degree=2)
    assert [len(found.points) for found in cut(limits, curve)[0]] == [3, 3]
    assert isinstance(cut(limits, Bezier([(0, 0), (1, 1), (2, 1), (3, 0)], PEN))[0][0], Line)


def test_a_pattern_on_its_own_colour_is_not_used():
    """Black dots on black would only be a solid area."""
    square = [(0, 0), (9, 0), (9, 9), (0, 9)]
    black, dots = Colour(rgb=(0, 0, 0)), (0xE0, 0x70, 0x38, 0x1C, 0x0E, 0x07, 0x83, 0xC1)
    fills = (Fill(cover=0.4, dots=dots, back=black), Fill(cover=0.25), Fill())
    limits = replace(SOME, fills=fills, own_colours=False)
    nearest, other = "An area has the nearest fill there is", "The background of a pattern has another colour"
    for colour, cover, note in ((black, 0.25, nearest), (Colour(rgb=RED), 0.4, other)):
        (area,), notes, _ = cut(limits, Area([square], Fill(colour, cover=0.4, dots=dots, back=Colour(rgb=(255,) * 3))))
        assert area.fill.cover == cover
        assert note in notes


DEEP = Limits("Deep CAD", "mm", (Line, Arc, Area, Text), styles=None, heights=True, wide_lines=True, slanted_text=True)


def test_heights_stay_if_there_is_room_for_them():
    box = solids.Extrusion(Line([(0, 0), (1, 0), (1, 1)], PEN, True), (0, 0, 2))
    up = Line([(0, 0, 0), (0, 0, 5)], PEN)
    (mesh, line), notes, _ = cut(DEEP, box, up)
    assert (line, len(mesh.faces), max(z for _, _, z in mesh.points)) == (up, 5, 2)
    assert notes == ["A solid became a mesh"]
    lines, notes, _ = cut(FEW, box, up)
    assert all(len(point) == 2 for line in lines for point in line.points)


def test_any_style_width_and_slant():
    pen = Pen(width=0.5, dashes=(3, 1, 0, 1))
    line = Line([(0, 0), (9, 0)], pen)
    text = Text((0, 0), "a", "", 2, 1, slant=0.2, mirrored=True)
    (wide, leaning), notes, _ = cut(DEEP, line, text)
    assert (wide.pen.width, wide.pen.dashes) == (0.5, (3, 1, 0, 1))
    assert (leaning.slant, leaning.mirrored, notes) == (0.2, True, [])
    (arc,), _, _ = cut(DEEP, Arc((0, 0), 5, 0, 1, pen))
    assert (type(arc), arc.pen.width) == (Line, 0.5)


def test_windows_on_the_same_objects():
    views = {1: View(open=False), 2: View(), 3: View(same_as=1, scale=2, corner=(50, 0))}
    items = [Object(1, "line", 1, 1, shapes=[Line([(0, 0), (10, 0)], PEN)])]
    drawing = Drawing(
        "", items, "mm", sheet=Sheet("A4", (297, 210), "mm"), layers={1: Layer(1, Colour(rgb=RED))}, views=views
    )
    (item,) = simplify(drawing, SOME).objects
    assert item.shapes[0].points == [(50, 0), (55, 0)]


def test_a_copy_of_a_symbol_keeps_its_colour():
    symbol = Object(5, "symbol", name="A", children=[Object(6, "line", 1, shapes=[Line([(0, 0), (1, 1)], PEN)])])
    (copy,), _, _ = cut(SOME, Reference("A", Place(), 5, Colour(rgb=BLUE)), symbols=[symbol])
    assert copy.colour.rgb == BLUE


def test_a_fill_in_the_colour_of_its_layer():
    limits = replace(SOME, palette=(RED, BLUE), fills=(Fill(),))
    (area,), _, _ = cut(limits, Area([[(0, 0), (1, 0), (1, 1)]], Fill()))
    assert area.fill.colour.by == "layer"
