"""What was typed into Visual CADD, as listed with the drawings, against what's read from them."""

import math
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import visualcadd
from oldcad.formats.visualcadd.document import Document
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Marker, Reference, Text

TESTS = Path(__file__).parents[1] / "data"
DATA = TESTS / "visual-cadd"
FINE = DATA / "fine"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix.lower() in (".vcd", ".vcs"))
near = pytest.approx


def read(name):
    return oldcad.read(FINE / f"{name}.VCD")


def shapes(name):
    return [shape for item in read(name).objects for shape in item.shapes]


@pytest.mark.parametrize(
    ("name", "lines"),
    {
        "BASE": [[(1, 2), (7, 5)]],
        "LINE2": [[(1, 2), (7, 5)], [(1, 4), (7, 7)]],
        "LINENEG": [[(-1, -2), (7, 5)]],
        "LINEREV": [[(7, 5), (1, 2)]],
        "LINEMM": [[(25.4, 50.8), (177.8, 127)]],
        "LINECONT": [[(1, 1), (5, 1), (5, 5)]],
        "RECT3P": [[(2, 1), (8, 3), (7, 6), (1, 4)]],
        "MOVED": [[(2, 4), (8, 7)]],
        "ROTATED": [[(5.5, 0.5), (2.5, 6.5)]],
        "SCALED": [[(1, 2), (10, 6.5)]],
        "ERASED": [[(1, 2), (7, 5)]],
        "UNDONE": [[(1, 2), (7, 5)]],
        "NUMFRAC": [[(1.23456789, 2.3456789), (6.54321, 4.000000001)]],
        "NUMBIG": [[(0, 0), (1000000, 500000)]],
        "NUMSMALL": [[(0.000001, 0.000002), (0.000005, 0.000003)]],
    }.items(),
)
def test_lines(name, lines):
    found = shapes(name)
    assert all(isinstance(line, Line) for line in found)
    assert [line.points for line in found] == [[near(point, rel=1e-9) for point in line] for line in lines]


def test_units():
    assert (read("BASE").unit, read("LINEMM").unit) == ("in", "mm")


def test_closed_lines():
    [box] = shapes("RECT")
    assert box.closed
    assert set(box.points) == {(1, 1), (7, 1), (7, 5), (1, 5)}
    [hexagon] = shapes("POLY")
    assert hexagon.closed
    assert len(hexagon.points) == 6
    assert [math.dist(point, (6, 4)) for point in hexagon.points] == near([2] * 6)


@pytest.mark.parametrize("name", ["CIRC2P", "CIRC3P", "CIRCDIA"])
def test_circles(name):
    [circle] = shapes(name)
    assert isinstance(circle, Arc)
    assert (*circle.centre, circle.radius) == near((6, 4, 2))
    assert circle.end - circle.start == near(math.tau)


@pytest.mark.parametrize(
    ("name", "start", "end"),
    [
        ("ARC3P", 0, math.pi),
        ("ARCCW", 0, math.pi),
        ("ARC0", -math.pi / 6, math.pi / 6),
        ("ARC2P", 0, math.pi / 2),
    ],
)
def test_arcs(name, start, end):
    [arc] = shapes(name)
    assert (*arc.centre, arc.radius) == near((6, 4, 2), abs=1e-3)
    # An arc can go either way, and its angles can have whole turns.
    middle = (arc.start + arc.end) / 2 - (start + end) / 2
    assert math.cos(middle) == near(1, abs=1e-6)
    assert abs(arc.end - arc.start) == near(end - start, abs=1e-3)


def test_ellipses():
    [flat], [turned], [part] = map(shapes, ("ELLIPSE2", "ELLROT", "ELLARC2"))
    for shape in (flat, turned, part):
        assert isinstance(shape, Ellipse)
        assert (*shape.centre, *shape.radii) == near((6, 4, 4, 1.5))
    assert (flat.angle, turned.angle) == near((0, math.radians(30)))
    assert abs(part.end - part.start) == near(math.pi / 2)


def test_curves():
    [curve] = oldcad.read(DATA / "bezier.vcd").objects[0].shapes
    assert isinstance(curve, Bezier)
    assert curve.points == [near(point) for point in ((0, 0), (1, 5), (6, -3), (8, 2))]
    # It goes through what was typed.
    [curve] = shapes("CURVE")
    assert curve.points[::3] == [near(point) for point in ((1, 1), (3, 5), (5, 2), (8, 6))]


def test_a_point():
    assert shapes("POINT") == [Marker("point", [(3, 4)])]


def test_how_lines_look():
    pens = {name: shapes(name)[0].pen for name in ("BASE", "COLOR1", "COLOR3", "COLOR255", "WIDTH1", "WIDTH5")}
    assert [pen.colour.number for pen in pens.values()] == [12, 1, 3, 255, 12, 12]
    assert [pen.weight for pen in pens.values()] == [1, 1, 1, 1, 1, 5]
    # The types come from the file, and their dashes are as long on paper as they are on the screen.
    dashed = shapes("LTYPE1")[0].pen
    assert dashed.on_paper
    assert dashed.dashes == near((0.87 * 25.4, 0.13 * 25.4))


def test_layers():
    assert [read(name).objects[0].layer for name in ("BASE", "LAYER1", "LAYER200")] == [0, 1, 200]
    for name, shown in (("LAYSHO2", True), ("LAYHID2", False), ("LAYHIDE", False)):
        drawing = read(name)
        assert [item.layer for item in drawing.objects] == [0, 1]
        assert (drawing.layers[0].visible, drawing.layers[1].visible) == (True, shown)


@pytest.mark.parametrize(
    ("name", "text", "position", "height"),
    [
        ("TEXTABC", "ABC", (1, 1), 1.2),
        ("TEXTABD", "ABD", (1, 1), 1.2),
        ("TEXTMOVE", "ABC", (1, 3), 1.2),
        ("TEXTH2", "ABC", (1, 1), 2),
        ("TEXT2LN", "ABC\nDEFGH", (6, 4), 1.2),
        ("TEXTACC", "é ü ñ ß ° ± ø", (1, 1), 1.2),
    ],
)
def test_text(name, text, position, height):
    [found] = shapes(name)
    assert isinstance(found, Text)
    assert (found.text, found.position, found.height) == (text, near(position), near(height))
    assert found.font.upper() == "HELVET"


def test_how_text_looks():
    looks = {
        name: shapes(name)[0]
        for name in ("TEXTABC", "TEXTR90", "TEXTCENT", "TEXTRGHT", "TEXTSPC", "TEXTSLNT", "TEXTASP", "TEXTMONO")
    }
    assert looks["TEXTR90"].angle == near(math.pi / 2)
    assert (looks["TEXTCENT"].align, looks["TEXTRGHT"].align) == ("centre", "right")
    assert (looks["TEXTABC"].line_spacing, looks["TEXTSPC"].line_spacing) == (1.5, 2.5)
    assert looks["TEXTSLNT"].slant == near(math.radians(15))
    assert looks["TEXTASP"].length == near(2 * looks["TEXTABC"].length)
    assert not looks["TEXTMONO"].proportional
    assert shapes("TEXTFONT")[0].font == "Liberation Sans"


@pytest.mark.parametrize(
    ("name", "label"),
    # Feet are its usual unit for a dimension, whatever the drawing is in.
    [("DIMHOR", "0.5000'"), ("DIMHOR8", "0.6667'"), ("DIMVER", "0.5000'"), ("DIMHORS", "0.5000'")],
)
def test_dimensions(name, label):
    [item] = [item for item in read(name).objects if isinstance(item.shapes[0], Dimension)]
    assert item.worked_out
    assert [shape.text for shape in item.drawn if isinstance(shape, Text)] == [label]


def test_a_leader():
    [item] = read("LEADER").objects
    assert [shape.text for shape in item.drawn if isinstance(shape, Text)] == ["NOTE"]


def test_areas():
    [area] = [shape for shape in shapes("FILL") if isinstance(shape, Area)]
    assert len(area.boundaries) == 1
    [area] = [shape for shape in shapes("FILLISL") if isinstance(shape, Area)]
    assert len(area.boundaries) == 2


def test_symbols():
    drawing = read("SYMTWICE")
    [symbol] = drawing.symbols
    copies = [shape for item in drawing.objects for shape in item.shapes if isinstance(shape, Reference)]
    assert symbol.name == "BRACKET"
    assert [(copy.target, copy.place.origin) for copy in copies] == [(symbol.id, (6, 4, 0)), (symbol.id, (9, 6, 0))]
    # The copies have the colour of their own, not what's in the symbol.
    assert {shape.pen.colour.by for item in symbol.children for shape in item.shapes} == {"symbol"}
    assert {copy.colour.number for copy in copies} == {12}


@pytest.mark.parametrize(
    ("name", "corners"),
    {
        "SYMBOL": [(6, 4), (8, 4), (8, 5)],
        "SYMROT90": [(6, 4), (6, 6), (5, 6)],
        "SYMSCALE": [(6, 4), (10, 4), (10, 4.5)],
        "SYMMIRR": [(6, 4), (4, 4), (4, 5)],
    }.items(),
)
def test_placed_symbols(name, corners):
    seen = [
        seen.place.point(point)
        for seen in read(name).walk()
        if seen.place
        for point in getattr(seen.shape, "points", ())
    ]
    assert len(seen) == 4
    assert all(any(point == near(corner, abs=1e-6) for point in seen) for corner in corners)


def test_symbols_in_symbols():
    drawing = read("SYMNEST")
    assert {symbol.name for symbol in drawing.symbols} == {"BRACKET", "OUTER"}
    assert len([seen for seen in drawing.walk() if isinstance(seen.shape, Line)]) == 3


def test_a_symbol_file():
    drawing = oldcad.read(DATA / "bracket.vcs")
    points = [shape.points for item in drawing.objects for shape in item.shapes]
    assert points == [[(0, 0), (4, 0)], [(4, 0), (4, 2)]]


def test_only_this_format():
    """No other program's file is taken for one, and these aren't taken for anything else."""
    for path in TESTS.rglob("*"):
        if path.is_file() and path.suffix.lower() not in (".png", ".md"):
            assert visualcadd.accepts(path.read_bytes()) == (path in FILES), path
    for path in FILES:
        assert oldcad.identify(path) == [oldcad.FORMATS["visualcadd"]]


@pytest.mark.parametrize("name", ["fine/MIX.VCD", "fine/SYMNEST.VCD", "bracket.vcs"])
def test_damaged_files(name):
    data = (DATA / name).read_bytes()
    count = len(oldcad.read(data).objects)
    places = [*range(0, 200, 7), *range(200, len(data), max(1, len(data) // 60))]
    for place in places:
        for damaged in (data[:place], data[:place] + b"\xff" * 4 + data[place + 4 :], data[:place] + data[place + 1 :]):
            try:
                drawing = visualcadd.read(damaged, tolerant=True)
            except oldcad.FormatError:
                continue
            assert len(drawing.objects) <= count + 1000
            list(drawing.walk())


def test_the_end_missing():
    data = (FINE / "MIX.VCD").read_bytes()
    start = Document.parse(data).offsets[6]
    cut = data[: start + (len(data) - start) // 3]
    with pytest.raises(oldcad.FormatError):
        oldcad.read(cut)
    drawing = oldcad.read(cut, tolerant=True)
    assert drawing.problem
    assert drawing.objects == oldcad.read(data).objects[: len(drawing.objects)]


def test_memory():
    data = (FINE / "MIX.VCD").read_bytes()
    tracemalloc.start()
    oldcad.read(data)
    most = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert most < 20e6
