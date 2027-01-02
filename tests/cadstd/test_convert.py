"""What's read from CadStd files, against the numbers that were typed when they were drawn."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadstd
from oldcad.formats.cadstd import tables
from oldcad.formats.cadstd.document import Document
from oldcad.model.shapes import Arc, BSpline, Dimension, Line, Text

MINE = Path(__file__).parents[1] / "data" / "cadstd-lite"
FILES = sorted(MINE.rglob("*.cad"))


def near(value, off=0.002):
    return pytest.approx(value, abs=off)


def read(name):
    return oldcad.read(MINE / f"{name}.cad")


def shapes(name, kind=None):
    found = [shape for item in read(name).objects for shape in item.shapes]
    return [shape for shape in found if kind is None or isinstance(shape, kind)]


def said(item):
    return [shape.text for shape in item.drawn if isinstance(shape, Text)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["cadstd"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert cadstd.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in FILES if path.parent.name != "written"]) == 107


def test_types_of_line():
    lines = shapes("02-line-types")
    assert [line.points[0][1] for line in lines] == [near(10 * number) for number in range(1, 13)]
    assert all([x for x, _ in line.points] == [near(10), near(100)] for line in lines)
    assert [line.pen.width for line in lines[-2:]] == [near(3), near(5)]
    assert not any(line.pen.dashes for line in (lines[0], lines[1], *lines[-2:]))
    assert len({line.pen.dashes for line in lines[2:10]}) == 7 and lines[0].pen.width > lines[1].pen.width


def test_each_layer_has_a_colour():
    drawing = read("03-layers")
    assert [item.layer for item in drawing.objects] == list(range(16))
    assert [drawing.layers[number].colour.rgb for number in range(16)] == list(tables.COLOURS)
    assert drawing.paper == (0, 0, 0)


def test_circles_and_arcs():
    circle, *arcs, ellipse = shapes("04-circles-arcs")
    assert isinstance(circle, Arc) and circle.centre == near((50, 50)) and circle.radius == near(30)
    assert circle.end - circle.start == near(math.tau)
    assert [arc.centre for arc in arcs[:2]] == [near((130, 50), 0.005), near((210, 50), 0.005)]
    assert (arcs[0].start, arcs[0].end) == (near(0), near(math.pi / 2))
    assert isinstance(ellipse, Line) and ellipse.closed or ellipse.points[0] == ellipse.points[-1]
    assert max(x for x, _ in ellipse.points) == near(90, 0.1) and max(y for _, y in ellipse.points) == near(150, 0.1)


def test_lines_curves_and_arrows():
    drawing = read("05-polylines-splines-arrow")
    lines = [item.shapes[0] for item in drawing.objects]
    assert lines[1].points == [near(point) for point in ((80, 20), (100, 50), (120, 20), (140, 50))]
    curve, closed = (line for line in lines if isinstance(line, BSpline))
    assert curve.points[2:-2] == [near(point) for point in ((20, 80), (50, 120), (80, 60), (110, 100))]
    assert closed.points[0] == closed.points[-1]
    arrow = lines[-1]
    assert arrow.ends == ("arrow", "") and arrow.points == [near((100, 140)), near((140, 170))]


@pytest.mark.parametrize(
    ("name", "texts"),
    [
        ("06-dimensions", ["60.000", "60.000", "72.111"]),
        ("07-dimensions-aligned", ["60.0", "40.0", "72.1"]),
        ("09-dimensions-ticks", ["60", "40", "72"]),
        ("bicycle", ["42", "26"]),
    ],
)
def test_dimensions(name, texts):
    found = [item for item in read(name).objects if item.word == "dimension"]
    assert [text for item in found for text in said(item)] == texts
    assert all(isinstance(item.shapes[0], Dimension) for item in found)


def test_where_a_dimension_is():
    level, upright, aligned = shapes("06-dimensions", Dimension)
    assert (level.kind, upright.kind, aligned.kind) == ("horizontal", "vertical", "aligned")
    assert level.places == [near((20, 20)), near((80, 20)), near((50, 40))]


def test_texts():
    texts = shapes("10-text", Text)
    assert [text.position[1] for text in texts[:5]] == [near(y) for y in (20, 35, 50, 70, 90)]
    heights = [text.height for text in texts[:5]]
    assert heights == sorted(heights) and heights[0] == near(1.75, 0.01) and heights[4] == near(7, 0.01)
    assert sorted(round(math.degrees(text.angle)) for text in texts if text.angle) == [45, 90, 180]
    assert any("±" in text.text and "°" in text.text and "Ø" in text.text.replace("⌀", "Ø") for text in texts)


def test_sheets_scales_and_hidden_layers():
    assert read("01-empty").front.size == near((297, 210), 0.01) and not read("01-empty").objects
    assert read("18-upright-paper").front.size == near((210, 297), 0.01)
    drawing = read("19-a3-half-scale")
    assert drawing.front.size == near((420, 297), 0.01)
    assert drawing.views[1].scale == 2 and drawing.views[1].origin == near((-10, -20), 0.01)
    assert read("20-custom-paper").front.size == near((100, 80), 0.01)
    layers = read("17-hidden-layers").layers
    assert [number for number, layer in layers.items() if not layer.visible] == [3, 5]
    assert read("bicycle").unit == "in" and read("bicycle").views[1].scale == 8
    (line,) = shapes("21-inches")
    assert line.points == [near((20 / 25.4, 20 / 25.4)), near((60 / 25.4, 50 / 25.4))]


def test_dashes_start_again_at_each_point():
    drawing = read("12-one-of-each")
    ellipse = next(item for item in drawing.objects if item.layer == 6)
    (line,) = ellipse.shapes
    assert line.pen.dashes and len(ellipse.drawn) == len(line.points) - 1


def test_the_window_it_was_saved_with():
    left, bottom, right, top = read("01-empty").last_view.box
    assert left < 0 and bottom < 0 and right > 297 and top > 210


def test_other_files_arent_taken():
    data = (MINE / "wheel.cad").read_bytes()
    assert cadstd.accepts(data) and not cadstd.accepts(b"") and not cadstd.accepts(b"\0" * len(data))


def test_damaged_files():
    data = (MINE / "12-one-of-each.cad").read_bytes()
    for size in (*range(0, len(data), 97), len(data) - 1, len(data) - 5):
        try:
            cadstd.read(data[:size], tolerant=True)
        except FormatError:
            pass
    chance = random.Random(1)
    for _ in range(400):
        bad = bytearray(data)
        for _ in range(chance.choice((1, 3, 30))):
            bad[chance.randrange(len(bad))] = chance.randrange(256)
        for tolerant in (False, True):
            try:
                drawing = cadstd.read(bytes(bad), tolerant=tolerant)
                list(drawing.walk())
            except FormatError:
                pass
