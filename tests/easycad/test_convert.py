"""What's in EasyCAD's drawings, against the numbers that were typed to make them."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Reference, Text

DATA = Path(__file__).parents[1] / "data" / "easycad"
GREEN, RED, BLUE, YELLOW = (0, 255, 0), (255, 0, 0), (0, 0, 255), (255, 255, 0)


def read(name):
    folder = "native" if name.endswith("450") else "gasket" if name == "GASKET" else "fine"
    return oldcad.read(DATA / folder / f"{name}.ECW")


def shapes(drawing, kind=object):
    return [shape for item in drawing.objects for shape in item.shapes if isinstance(shape, kind)]


def near(points):
    return [pytest.approx(point, abs=1e-5) for point in points]


def test_bracket():
    box, *holes, size = [item.shapes[0] for item in read("BRKT450").objects]
    assert box.closed and sorted(box.points) == near([(1, 1), (1, 5), (9, 1), (9, 5)])
    assert [hole.centre for hole in holes] == [(2, 2), (8, 2)]
    assert [hole.radius for hole in holes] == pytest.approx([0.3, 0.3])
    assert isinstance(size, Dimension) and size.kind == "linear"
    words = [part.text for part in read("BRKT450").objects[-1].drawn if isinstance(part, Text)]
    assert words == ["8.000"]


def test_the_same_as_its_dxf():
    ours, theirs = read("BRKT450"), oldcad.read(DATA / "exports" / "BRKT450.DXF")
    circles = [sorted((arc.centre, round(arc.radius, 5)) for arc in shapes(one, Arc)) for one in (ours, theirs)]
    assert circles[0] == [(near([centre])[0], radius) for centre, radius in circles[1]] and len(circles[0]) == 2


def test_details():
    drawing = read("DETL450")
    wide, box = shapes(drawing, Line)[:2]
    assert wide.points == [(1, 7), (3, 7), (4, 8)] and not wide.closed and wide.pen.width == 0.25
    assert not wide.pen.filled
    assert box.points == [(5, 7), (8, 7), (8, 8), (5, 8)] and box.closed
    (oval,), (arc,), (text,) = (shapes(drawing, kind) for kind in (Ellipse, Arc, Text))
    assert (oval.centre, oval.radii) == ((3, 4), pytest.approx((1.5, 0.7)))
    assert (arc.centre, arc.radius, arc.start, arc.end) == ((7, 4), 1, 0, pytest.approx(math.pi / 2))
    assert text.text == "Gauge" and text.position == near([(4, 2)])[0] and text.angle == pytest.approx(math.pi / 6)
    assert text.pen.colour.rgb == RED
    notes = {number for number, layer in drawing.layers.items() if layer.name == "Notes"}
    assert {item.layer for item in drawing.objects if item.kind in ("text", "point")} == notes


def test_holes():
    (area,) = shapes(read("FILL450"))
    assert isinstance(area, Area) and len(area.boundaries) == 3 and area.fill.cover == 1 and not area.fill.dots


def test_symbols():
    drawing = read("SYMB450")
    assert [symbol.name for symbol in drawing.symbols] == ["TAB"]
    places = [shape.place for shape in shapes(drawing, Reference)]
    assert [place.origin[:2] for place in places] == [(1, 1), (4, 1), (8, 1)]
    assert places[2].x[:2] == near([(0, 1)])[0]
    outer = read("SYM2")
    assert {symbol.name: len(symbol.children) for symbol in outer.symbols} == {"ELL": 2, "TWO": 2}


def test_groups():
    drawing = read("PRTI450")
    assert [len(group.members) for group in drawing.groups] == [3, 3]
    lines = {item.id: item.shapes[0].points[0][1] for item in read("GRP2").objects}
    inside = sorted(sorted(lines[member] for member in group.members) for group in read("GRP2").groups)
    assert [0, 1, 2, 3] in inside and [0] in inside and len(inside) == 5
    assert len(read("GR70").groups) == 70


def test_layers():
    drawing = read("LAYR")
    assert {layer.name: layer.visible for layer in drawing.layers.values()} == {
        "Merge": True,
        "Standard": True,
        "Shown": True,
        "Hidden": False,
        "Frozen": True,
    }
    found = [(drawing.layers[item.layer].name, item.shapes[0].pen.colour.rgb) for item in drawing.objects]
    assert found == [("Shown", RED), ("Hidden", BLUE), ("Frozen", YELLOW), ("Standard", YELLOW)]


def test_units_and_paper():
    assert (read("UNIT").unit, read("UNIT").paper) == ("mm", (0, 0, 0))
    assert (read("MISC").unit, read("MISC").paper) == ("in", BLUE)


def test_styles():
    dashes = [shape.pen.dashes for shape in shapes(read("LSTY"))]
    assert (
        dashes[0] == ()
        and dashes[2] == pytest.approx((1 / 16, 1 / 16))
        and dashes[17] == pytest.approx((11 / 16, 5 / 16))
    )
    pens = [shape.pen for shape in shapes(read("LSTW"))]
    assert [pen.weight for pen in pens] == [1, 2, 3, 3, 4, 5, 5, 6, 7]
    assert [pen.on_paper for pen in pens] == [False, False, True, False, False, True, False, False, True]


def test_curves():
    green, red, purple = shapes(read("CURV450"))
    assert green.points == near([(1, 5), (2, 7), (4, 4), (5, 5)])
    for curve, ends in ((red, [(1, 3), (5, 4)]), (purple, [(1, 1), (5, 2)])):
        points = oldcad.shared.curves.flatten(curve, 0.01)
        assert [points[0], points[-1]] == near(ends)


def test_a_text_in_another_file():
    data = bytearray((DATA / "fine" / "TEXT1.ECW").read_bytes())
    place = data.index(b"Plain Text\0")
    data[place - 2] = 1
    drawing = oldcad.read(bytes(data))
    assert not drawing.objects[0].shapes and drawing.objects[0].attributes["file"].value == "Plain Text"
    assert any("another file" in note.text for note in drawing.notes)


def test_wide_lines_with_dashes():
    """They only show along the edges, and only if there's nothing between those."""
    hollow, solid, dots, box = [item.shapes for item in read("WDSH").objects]
    assert [(len(shape.points), len(shape.pen.dashes), shape.pen.width) for shape in hollow] == [(6, 4, 0)]
    assert solid[0].pen.width == pytest.approx(0.4) and solid[0].pen.filled and not solid[0].pen.dashes
    assert dots[0].fill.dots and dots[0].pen and len(box[0].boundaries) == 2


def test_wide_lines_without_points():
    data = bytearray((DATA / "fine" / "WDSH.ECW").read_bytes())
    wide = oldcad.read(bytes(data)).objects[0].source
    data[wide.place + 14 : wide.place + 16] = b"\0\0"
    assert not oldcad.read(bytes(data), tolerant=True).objects[0].shapes
