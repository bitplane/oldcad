"""Cutting drawings down to what a format can hold."""

import itertools
import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.model import solids
from oldcad.model.buildings import Room
from oldcad.model.drawing import Drawing, Group, Layer, Object, Sheet, View
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Cell,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Pen,
    Place,
    Reference,
    Table,
    Text,
)
from oldcad.shared import curves, raster
from oldcad.shared.extent import around
from oldcad.shared.ruling import pairs
from oldcad.shared.ruling import ruled as rules_for
from oldcad.shared.simplify import Limits, at_real_size, simplify, with_a_view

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


def test_colours_of_things_without_a_layer_become_layers():
    lines = [
        Object(n, "line", shapes=[Line([(0, n), (9, n)], Pen(colour=Colour(rgb=c)))]) for n, c in ((1, RED), (2, BLUE))
    ]
    new = simplify(Drawing("Test", lines), FEW)
    assert [new.layers[item.layer].colour.rgb for item in new.objects] == [RED, BLUE]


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


def test_what_is_only_drawn():
    """Something can have no shapes of its own, but only what its program drew for it."""
    item = Object(1, "", 0, drawn=[Line([(0, 0), (9, 9)], Pen())])
    new = simplify(Drawing("test", [item], "mm", layers={0: Layer(0, Colour(rgb=RED))}), SOME)
    assert [shape.points for item in new.objects for shape in item.shapes] == [[(0, 0), (9, 9)]]


def test_gaps_and_wide_lines():
    line = Line([(0, 0), (10, 0), (10, 10)], PEN, hidden=[((4, 0), (6, 0)), ((10, 5), (10, 6))])
    assert [found.points for found in cut(FEW, line)[0]] == [
        [(0, 0), (4, 0)],
        [(6, 0), (10, 0), (10, 5)],
        [(10, 6), (10, 10)],
    ]
    (area,), _, _ = cut(SOME, Line([(0, 0), (10, 0)], Pen(width=2)))
    assert sorted(area.boundaries[0]) == [(0, -1), (0, 1), (10, -1), (10, 1)]
    _, notes, _ = cut(SOME, Line([(0, 0), (10, 0)], Pen(width=2, dashes=(1, 1))))
    assert "A wide line lost its dashes" in str(notes)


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


INK = Limits(
    "Ink CAD",
    "mm",
    (Line, Text),
    styles=((), (2, 2), (8, 8), (6, 2)),
    in_dots=True,
    palette=((0, 0, 0), RED, (255, 255, 255)),
    paper=(0, 0, 0),
    layer_name=0,
    hides_layers=False,
    slants=(0, 0.4),
    several=True,
)


def test_paper_of_another_colour():
    colours = [Colour(rgb=rgb) for rgb in ((0, 0, 0), RED, (255, 255, 255))]
    lines, notes, new = cut(INK, *(Line([(0, 0), (9, 9)], Pen(colour=colour)) for colour in (*colours, Colour())))
    assert [line.pen.colour.number for line in lines] == [2, 1, 0, 2]
    assert new.paper == (0, 0, 0)
    assert "Something has another colour, because the paper does (2 times)" in notes


def test_paper_of_another_colour_without_a_palette():
    """A format that can have any colour still has to show what's drawn."""
    colours = [Colour(rgb=rgb) for rgb in ((0, 0, 0), RED, (255, 255, 255))]
    limits = Limits("Test", "", (Line,), paper=(0, 0, 0))
    lines, notes, _ = cut(limits, *(Line([(0, 0), (9, 9)], Pen(colour=colour)) for colour in colours))
    assert [line.pen.colour.rgb for line in lines] == [(255, 255, 255), RED, (0, 0, 0)]
    assert "Something has another colour, because the paper does (2 times)" in notes


def test_paper_of_another_colour_with_colours_from_layers():
    """The colour is only changed for the paper once."""
    line = Object(1, "line", 1, shapes=[Line([(0, 0), (9, 9)], Pen(colour=Colour(rgb=(0, 0, 0))))])
    for in_dots in (False, True):
        new = simplify(Drawing("Test", [line]), replace(INK, own_colours=False, in_dots=in_dots))
        assert new.layers[new.objects[0].layer].colour.rgb == (255, 255, 255)


def test_a_line_that_shows_does_not_become_the_paper():
    limits = Limits("Mono", "", (Line,), palette=((255, 255, 255), (0, 0, 0)))
    colours = [Colour(rgb=rgb) for rgb in ((255, 128, 64), (250, 250, 250), (255, 255, 255))]
    lines, _, _ = cut(limits, *(Line([(0, 0), (9, 9)], Pen(colour=colour)) for colour in colours))
    assert [line.pen.colour.number for line in lines] == [1, 0, 0]


def test_a_line_that_shows_does_not_become_nearly_the_paper():
    limits = Limits("Old", "mm", (Line,), palette=((20, 20, 20), (200, 200, 200)), paper=(0, 0, 0))
    (line,), _, new = cut(limits, Line([(0, 0), (1, 1)], Pen(colour=Colour(rgb=(0, 0, 0)))), paper=(102, 102, 153))
    assert new.rgb(line.pen.colour) == (200, 200, 200)


def test_symbols_go_if_there_can_not_be_copies_of_them():
    symbol = Object(2, "symbol", children=[Object(3, "line", shapes=[Line([(0, 0), (1, 1)], Pen())])])
    drawn = Drawing("New", [Object(1, "copy", shapes=[Reference("s", Place(), 2)])], "mm", symbols=[symbol])
    assert not simplify(drawn, Limits("Old", "mm", (Line,))).symbols
    assert simplify(drawn, Limits("Old", "mm", (Line, Reference))).symbols


@pytest.mark.parametrize("shapes", [(Line, Marker), (Line, Marker, Reference)])
def test_a_dimension_that_came_apart_has_no_points(shapes):
    picture = [Line([(0, 0), (5, 0)], Pen()), Marker("point", [(0, 0)])]
    symbol = Object(2, "symbol", children=[Object(3 + n, "part", shapes=[part]) for n, part in enumerate(picture)])
    size = Object(1, "dimension", shapes=[Dimension("linear", [(0, 0), (5, 0)])], drawn=[Reference("*D", Place(), 2)])
    point = Object(9, "point", shapes=[Marker("point", [(7, 7)])])
    new = simplify(Drawing("New", [size, point], "mm", symbols=[symbol]), Limits("Old", "mm", shapes))
    markers = [found.shape for found in new.walk() if isinstance(found.shape, Marker)]
    assert [marker.points for marker in markers] == [[(7, 7)]]


def test_a_background_goes_if_it_would_hide_what_is_on_it():
    limits = Limits("Old", "mm", (Line, Area), fills=(Fill(),), areas_on_top=True)
    white = Area([[(0, 0), (9, 0), (9, 9), (0, 9)]], Fill(Colour(rgb=(255, 255, 255))))
    line = Line([(1, 1), (8, 8)], Pen())
    assert [type(shape) for shape in cut(limits, white, line)[0]] == [Line]
    # Here there's something that it's meant to hide.
    assert [type(shape) for shape in cut(limits, line, white)[0]] == [Line, Area]
    # A frame round it isn't behind it.
    frame = Line([(-9, -9), (20, -9), (20, 20), (-9, 20)], Pen(), True)
    assert [type(shape) for shape in cut(limits, frame, white, line)[0]] == [Line, Line]
    # Its outline stays.
    framed = replace(white, pen=Pen())
    assert [type(shape) for shape in cut(limits, framed, line)[0]] == [Line, Line]


def test_the_scale_of_all_the_layers_is_the_scale_of_the_sheet():
    line = Object(1, "line", layer=1, shapes=[Line([(0, 0), (240, 0)], Pen())])
    drawing = Drawing(
        "Test", unit="in", sheets=[Sheet("", (8, 10), "in")], layers={1: Layer("", None, scale=24)}, objects=[line]
    )
    seen = with_a_view(drawing)
    assert seen.views[1].scale == 24 and seen.objects[0].view == 1 and seen.layers[1].scale is None
    assert at_real_size(seen).layers == drawing.layers
    drawing.layers[2] = Layer("", None, scale=48)
    assert with_a_view(drawing) is drawing


def test_styles_with_one_size():
    pens = [Pen(dots=(8, 8)), Pen(dashes=(1.05, 1.05)), Pen(dashes=(2, 0.7), on_paper=True), Pen(dots=(7, 1)), PEN]
    lines, notes, _ = cut(INK, *(Line([(0, 0), (9, 9)], pen) for pen in pens))
    assert [line.pen.dots for line in lines] == [(8, 8), (2, 2), (6, 2), (6, 2), ()]
    assert "A line has the nearest style there is (3 times)" in notes


def test_an_area_becomes_lines():
    square = [(0, 0), (70, 0), (70, 70), (0, 70)]
    lines, notes, new = cut(INK, Area([square], Fill(Colour(rgb=RED))))
    assert len(new.objects) == 1
    assert len(lines) == 200
    assert (lines[-1].points, lines[-1].closed) == (square, True)
    assert "A filled area became lines" in notes
    lines, _, _ = cut(INK, Area([square], Fill(rules=rules_for(((0, 10),))), PEN))
    assert len(lines) == 7
    lines, notes, _ = cut(INK, Area([square], Fill(Colour(rgb=(255, 255, 255)))))
    assert (lines, "doesn't hide" in " ".join(notes)) == ([], True)


def test_objects_with_several_shapes():
    line = Line([(0, 0), (9, 9)], PEN)
    inside = Object(8, "part", 3, shapes=[line])
    symbol = Object(9, "symbol", name="BOLT", children=[inside, replace(inside, id=7, layer=None)])
    layers = {number: Layer(number, Colour(rgb=RED), visible=number != 2) for number in (1, 2, 3)}
    shapes = line, replace(line, layer=2), Reference("BOLT", Place((5, 5, 0)), 9)
    drawing = Drawing("", [Object(1, "thing", 1, shapes=list(shapes))], "mm", layers=layers, symbols=[symbol])
    new = simplify(drawing, INK)
    (item,) = new.objects
    assert (item.layer, [shape.layer for shape in item.shapes]) == (1, [None, 3, None])
    assert item.shapes[1].points == [(5, 5), (14, 14)]
    assert "Something hidden was left out" in [note.text for note in new.notes]
    # In a format with one shape to an object, each has its own layer.
    new = simplify(drawing, replace(INK, several=False))
    assert [(item.layer, item.shapes[0].layer) for item in new.objects] == [(1, None), (3, None), (1, None)]


def test_underlined_and_slanted_texts():
    text = Text((0, 0), "ABC", "", 10, 10, slant=0.4, underlined=True, length=30)
    (line, kept), notes, _ = cut(INK, text)
    assert (line.points, kept.slant, kept.underlined) == ([(0, -2), (30, -2)], 0.4, False)
    assert not any("slant" in note for note in notes)
    (kept,), _, _ = cut(replace(INK, underlines=True), text)
    assert kept.underlined


def test_dashes_that_are_measured_on_paper():
    layers = {1: Layer(1, Colour(rgb=RED), "WALLS", scale=10)}
    line = Line([(0, 0), (100, 0)], Pen(dashes=(3, 1), on_paper=True))
    styles = replace(SOME, styles=((), (2, 1)))
    (found,), notes, _ = cut(styles, line, layers=layers)
    assert sum(found.pen.dashes) == pytest.approx(40)
    assert notes == ["A line has the nearest style there is"]
    # A format where they can have any length has them on paper too.
    free = replace(SOME, dashes=4)
    (found,), notes, _ = cut(free, line, layers=layers)
    assert (found.pen.dashes, found.pen.on_paper, notes) == ((3, 1), True, [])
    (found,), _, _ = cut(free, replace(line, pen=Pen(dashes=(30, 10))), layers=layers)
    assert (found.pen.dashes, found.pen.on_paper) == ((3, 1), True)


def test_areas_with_holes():
    square = [(0, 0), (9, 0), (9, 9), (0, 9)]
    hole = Arc((4, 4), 2, 0, math.tau, PEN)
    curve = Bezier([(1, 1), (2, 1), (2, 2), (1, 2)], PEN, 3)
    area = Area([square, hole, curve], Fill(Colour(rgb=RED)))
    (found,), notes, _ = cut(replace(SOME, holes=True), area)
    assert found.boundaries[:2] == [square, hole]
    assert isinstance(found.boundaries[2], list)
    assert len(notes) == 1
    (joined,), _, _ = cut(SOME, area)
    assert len(joined.boundaries) == 1


def test_an_area_with_a_hole_and_too_many_corners():
    corners = [(50 * math.cos(angle / 50 * math.pi), 50 * math.sin(angle / 50 * math.pi)) for angle in range(100)]
    area = Area([corners, Arc((0, 0), 9, 0, math.tau, PEN)], Fill(Colour(rgb=RED)), PEN)
    found, notes, _ = cut(replace(SOME, holes=True, points=20), area)
    areas = [shape for shape in found if isinstance(shape, Area)]
    assert len(areas) > 1
    assert all(len(edge) < 20 and not one.pen for one in areas for edge in one.boundaries)
    assert any(isinstance(shape, Arc) for shape in found)
    assert "An area with too many corners was cut up" in notes


def test_slanted_text():
    text = Text((0, 0), "abc", "", 2, 1, slant=0.2)
    (found,), notes, _ = cut(SOME, text)
    assert (found.slant, len(notes)) == (0, 1)
    (found,), notes, _ = cut(replace(SOME, slants=True), text)
    assert (found.slant, notes) == (0.2, [])


def test_fills_that_a_format_keeps():
    square = [(0, 0), (9, 0), (9, 9), (0, 9)]
    lines = Fill(Colour(by="layer"), rules=rules_for(((0.5, 2),)))
    limits = replace(SOME, fills=(Fill(Colour(by="layer")),), keeps_fill=lambda fill: bool(pairs(fill)))
    (found,), notes, _ = cut(limits, Area([square], lines))
    assert (found.fill, notes) == (lines, [])


DEEP = Limits(
    "Deep CAD",
    "mm",
    (Line, Arc, Area, Text),
    styles=None,
    heights=True,
    wide_lines=True,
    slants=True,
    mirrored_text=True,
)


def test_heights_stay_if_there_is_room_for_them():
    box = solids.Extrusion(Line([(0, 0), (1, 0), (1, 1)], PEN, True), (0, 0, 2))
    up = Line([(0, 0, 0), (0, 0, 5)], PEN)
    (mesh, line), notes, _ = cut(DEEP, box, up)
    assert (line, len(mesh.faces), max(z for _, _, z in mesh.points)) == (up, 5, 2)
    assert notes == ["A solid became a mesh"]
    lines, notes, _ = cut(FEW, box, up)
    assert all(len(point) == 2 for line in lines for point in line.points)


def test_a_hatch_is_not_a_solid_area():
    limits = replace(SOME, shapes=(Line, Area), fills=(Fill(Colour(rgb=(0, 0, 0))),))
    square = [[(0, 0), (10, 0), (10, 10), (0, 10)]]
    lines, _, _ = cut(limits, Area(square, Fill(Colour(rgb=(0, 0, 0)), rules=rules_for(((0, 2),)))))
    assert len(lines) > 3
    assert all(isinstance(line, Line) for line in lines)
    (area,), _, _ = cut(limits, Area(square, Fill(Colour(rgb=(0, 0, 0)))))
    assert isinstance(area, Area)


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
        "", items, "mm", sheets=[Sheet("A4", (297, 210), "mm")], layers={1: Layer(1, Colour(rgb=RED))}, views=views
    )
    (item,) = simplify(drawing, SOME).objects
    assert item.shapes[0].points == [(50, 0), (55, 0)]


def test_a_stretched_copy_of_a_symbol_comes_apart_if_it_has_to():
    symbol = Object(50, "symbol", shapes=[Line([(0, 0), (1, 1)], PEN)])
    for size, kept in (((2, 2), True), ((2, -2), True), ((2, 3), False)):
        copy = Reference("S", Place.at((5, 5), size), 50)
        assert isinstance(cut(SOME, copy, symbols=[symbol])[0][0], Reference)
        (shape,), _, _ = cut(replace(SOME, even=True), copy, symbols=[symbol])
        assert isinstance(shape, Reference) == kept


def test_symbols_inside_symbols():
    inner = Object(50, "symbol", name="A", children=[Object(51, "line", 1, shapes=[Line([(0, 0), (1, 1)], PEN)])])
    use = Object(61, "symbol", 1, shapes=[Reference("A", Place.at((2, 0)), 50)])
    outer = Object(60, "symbol", name="B", children=[use])
    for nested, kind in ((True, Reference), (False, Line)):
        limits = replace(SOME, nested=nested)
        (copy,), _, new = cut(limits, Reference("B", Place.at((5, 5)), 60), symbols=[inner, outer])
        assert copy.target == 60
        assert isinstance(new.symbols[1].children[0].shapes[0], kind)
    assert new.symbols[1].children[0].shapes[0].points[0] == pytest.approx((2, 0))


def test_a_copy_of_a_symbol_keeps_its_colour():
    symbol = Object(5, "symbol", name="A", children=[Object(6, "line", 1, shapes=[Line([(0, 0), (1, 1)], PEN)])])
    (copy,), _, _ = cut(SOME, Reference("A", Place(), 5, Colour(rgb=BLUE)), symbols=[symbol])
    assert copy.colour.rgb == BLUE


def test_a_fill_in_the_colour_of_its_layer():
    limits = replace(SOME, palette=(RED, BLUE), fills=(Fill(),))
    (area,), _, _ = cut(limits, Area([[(0, 0), (1, 0), (1, 1)]], Fill()))
    assert area.fill.colour.by == "layer"


def test_the_ends_of_arcs_and_what_can_only_be_ruled():
    arc = Arc((0, 0), 50, 0, 2, PEN, ends=("", "arrow"), end_sizes=(0, 9))
    assert cut(replace(SOME, ends=True), arc)[0] == [arc]
    assert [type(shape) for shape in cut(SOME, arc)[0]] == [Arc, Area]
    square = [(0, 0), (40, 0), (40, 40), (0, 40)]
    ruled = Fill(rules=rules_for(((1, 3),)))
    limits = replace(SOME, fills=(ruled,))
    assert cut(limits, Area([square], ruled))[0] == [Area([square], ruled)]
    lines, notes, _ = cut(limits, Area([square], Fill()))
    assert {type(shape) for shape in lines} == {Line}
    assert "became lines" in " ".join(notes)


def test_a_dimension_that_can_stay():
    dimension = Dimension("linear", [(0, 0), (9, 0)], pen=PEN)
    limits = replace(SOME, keeps=lambda shape: isinstance(shape, Dimension))
    assert cut(limits, dimension)[0] == [dimension]
    assert isinstance(cut(SOME, dimension)[0][0], Line)


def test_styles_with_one_size_keep_what_the_format_knows():
    pens = [Pen(width=2, on_paper=True), Pen(name="odd"), Pen(name="other")]
    limits = replace(INK, wide_pens=True, keeps=lambda thing: isinstance(thing, Pen) and thing.name == "odd")
    lines, notes, _ = cut(limits, *(Line([(0, 0), (9, 9)], pen) for pen in pens))
    assert [(line.pen.width, line.pen.name) for line in lines] == [(2, ""), (0, "odd"), (0, "")]
    assert "The line style other isn't in the file" in notes
    assert not any("odd" in note for note in notes)


def test_text_with_only_some_angles():
    texts = [Text((0, 0), "abc", "", 4, 3, angle=math.radians(turn)) for turn in (90, 60, 350)]
    found, notes, _ = cut(replace(SOME, turned_text=(0, 90)), *texts)
    assert [text.angle for text in found] == pytest.approx([math.pi / 2, math.pi / 2, 0])
    assert "A text has the nearest angle there is (2 times)" in notes


def test_copies_that_a_format_can_not_have():
    """It's asked about each place, with what goes there."""
    line = Object(9, "symbol", 1, shapes=[Line([(0, 0), (9, 9)], PEN)])
    asked = []

    def keeps_copy(item, place):
        asked.append(item.id)
        return place.scale == pytest.approx((1, 1))

    places = Place.at((5, 5)), Place.at((5, 5), scale=(2, 2))
    found, notes, _ = cut(
        replace(SOME, keeps_copy=keeps_copy), *(Reference("S", place, 9) for place in places), symbols=[line]
    )
    assert asked == [9, 9]
    assert [type(shape) for shape in found] == [Reference, Line]
    assert found[1].points == [(5, 5), (23, 23)]
    assert "A copy of a symbol became loose shapes" in notes


def test_groups_stay_for_a_format_that_has_them():
    dot = Object(3, "dot", shapes=[Arc((1, 1), 1, 0, 1, PEN)])
    group = Object(1, "group", 1, children=[Object(2, "line", shapes=[Line([(0, 0), (1, 2)], PEN)]), dot])
    drawing = Drawing("", [group], "mm", layers={1: Layer(1, Colour(rgb=RED))})
    new = simplify(drawing, replace(SOME, groups=True))
    assert [len(item.children) for item in new.objects] == [2]
    assert not new.notes
    assert "came apart" in str(simplify(drawing, SOME).notes[0])


def test_layers_can_start_from_0_and_never_share_a_number():
    lines = [Object(number, "line", number, shapes=[Line([(0, 0), (1, 2)], PEN)]) for number in (2, 40, 50)]
    drawing = Drawing("", lines, "mm", layers={number: Layer(number, Colour(rgb=RED)) for number in range(1, 99)})
    new = simplify(drawing, replace(SOME, layers=3, first_layer=0))
    assert [item.layer for item in new.objects] == [2, 0, 1]
    assert [item.layer for item in simplify(drawing, replace(SOME, layers=3)).objects] == [2, 1, 3]


def test_curves_are_as_fine_as_the_sheet_that_they_are_on():
    drawing = Drawing(
        "",
        [Object(1, "arc", 1, 1, shapes=[Arc((0, 0), 1e6, 0, math.pi, PEN)])],
        "mm",
        sheets=[Sheet("", (420, 297), "mm")],
        layers={1: Layer(1, Colour(rgb=RED))},
        views={1: View(scale=1e4)},
    )
    new = simplify(drawing, replace(FEW, points=9999))
    assert len(new.objects[0].shapes[0].points) > 50


def test_how_big_a_drawing_is():
    line = Line([(0, 0), (2, 1)], PEN)
    items = [Object(number, "line", shapes=[line]) for number in range(3)]
    assert around(Drawing("", items, "in")) == (0, 0, 50.8, 25.4)
    far = Object(9, "line", shapes=[Line([(1e6, 0), (1e6, 1)], PEN)])
    assert around(Drawing("", [*items, far], "in")) == (0, 0, 50.8, 25.4)
    assert around(Drawing("", [], "in")) == (0, 0, 0, 0)


def test_a_text_with_several_lines_can_stay():
    text = Text((10, 10), "one\ntwo", "", 2, 1, line_spacing=1.5)
    drawing = Drawing("", [Object(1, "text", 1, shapes=[text])], "mm", layers={1: Layer(1, Colour(1))})
    (kept,) = simplify(drawing, replace(SOME, line_spacing=1.5)).objects
    assert kept.shapes[0].text == "one\ntwo"
    # These lines would be somewhere else.
    assert len(simplify(drawing, replace(SOME, line_spacing=2)).objects) == 2
    (kept,) = simplify(drawing, replace(SOME, line_spacing=True)).objects
    assert kept.shapes[0].text == "one\ntwo" and kept.shapes[0].line_spacing == 1.5


def test_a_symbol_is_not_a_group_as_well():
    inside = [Object(3, "line", 1, shapes=[Line([(0, 0), (1, 1)], PEN)])]
    use = Object(1, "symbol", 1, shapes=[Reference("Part", Place(), 2)])
    symbol = Object(2, "symbol", name="Part", children=inside)
    drawing = Drawing("", [use], "mm", layers={1: Layer(1, Colour(1))}, symbols=[symbol])
    (found,) = simplify(drawing, replace(SOME, groups=True)).symbols
    (child,) = found.children
    assert not child.children and child.shapes == inside[0].shapes


def test_what_is_in_the_only_view_is_still_seen():
    lines = [Object(number, "line", 1, view=number, shapes=[Line([(0, 0), (1, 1)], PEN)]) for number in (1, 2)]
    group = Object(3, "group", 1, view=1, children=[Object(4, "circle", 1, shapes=[Arc((0, 0), 9, 0, 6.28, PEN)])])
    drawing = Drawing("", [*lines, group], "m", sheets=[Sheet("", (17, 11), "in")], views={1: View(scale=50)})
    plain = at_real_size(drawing)
    # Nothing shows the second, as there isn't a view with that number.
    assert [found.object.id for found in drawing.walk()] == [found.object.id for found in plain.walk()] == [1, 4]
    assert drawing.objects[0].view == 1


def test_a_sheet_with_one_view_of_everything():
    drawing = Drawing("", [], "m", layers={1: Layer(1, Colour(1))}, sheets=[Sheet("", (17, 11), "in")])
    assert at_real_size(drawing) is drawing
    drawing.views = {1: View(scale=50)}
    plain = at_real_size(drawing)
    assert (plain.front, plain.views, plain.layers[1].scale) == (None, {}, 50)
    # A view that only shows some of it, or that isn't the only one, needs the sheet.
    for views in ({1: View(scale=50, size=(1, 1))}, {1: View(scale=50), 2: View(scale=20)}):
        drawing.views = views
        assert at_real_size(drawing) is drawing


def test_dashes_in_the_unit_of_the_drawing():
    """Some formats keep those apart from the ones on paper, so neither has to become the other."""
    pens = [Pen(dashes=(3, 1)), Pen(dashes=(3, 1), on_paper=True)]
    lines = [Line([(0, 0), (100, 0)], pen) for pen in pens]
    found, notes, _ = cut(replace(SOME, dashes=4, real_dashes=True), *lines)
    assert not notes
    assert [(line.pen.dashes, line.pen.on_paper) for line in found] == [((3, 1), False), ((3, 1), True)]


def test_the_edges_of_a_solid_are_flat():
    """If they weren't, a writer would measure them as something that's seen from a corner, and miss its sheet."""
    drawing = oldcad.read(Path(__file__).parent / "data" / "easymodel" / "box.emd")
    new = simplify(drawing, Limits("test", unit="mm", shapes=(Line, Lines)))
    points = [point for item in new.objects for shape in item.shapes for line in shape.lines for point in line]
    assert points and all(len(point) == 2 for point in points)
    for name in ("malzkassner", "gem"):
        found = oldcad.read(oldcad.FORMATS[name].write(drawing)[0], format=name)
        assert len(raster.draw(found, (200, 150))[0].convert("RGB").getcolors()) > 1


def test_the_outline_of_a_wide_line_has_a_colour_from_the_palette():
    line = Line([(0, 0), (90, 0)], Pen(width=5, filled=False, colour=Colour(rgb=(250, 10, 10))))
    (found,), _, _ = cut(replace(FEW, points=9, own_colours=True), line)
    assert found.pen.colour.rgb == RED


def test_a_layer_of_lines_shows_on_the_paper():
    limits = replace(FEW, palette=((255, 255, 255), (0, 0, 0)), paper=(255, 255, 255))
    layers = {1: Layer(1, Colour(rgb=(255, 255, 0)))}
    _, _, new = cut(limits, Line([(0, 0), (9, 9)], Pen(colour=BY_LAYER)), layers=layers)
    assert new.layers[1].colour.rgb == (0, 0, 0)


def test_a_room_is_what_is_drawn_of_it_at_any_height():
    for level in (0, 20):
        edge = Line([(0, 0, level), (9, 0, level), (9, 9, level)], closed=True)
        name = Text((4, 4), "Hall", "", 1)
        room = Object(1, "room", 1, shapes=[edge], drawn=[name], trade=Room("Hall", edge.points))
        new = simplify(Drawing("", [room], "mm", layers={1: Layer(1, Colour(rgb=RED))}), SOME)
        assert [shape.text for item in new.objects for shape in item.shapes] == ["Hall"], level
