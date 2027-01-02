import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats.aegisdraw import letters, tables
from oldcad.formats.aegisdraw.convert import figure
from oldcad.formats.aegisdraw.document import Document
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Reference, Text

DATA = Path(__file__).parents[1] / "data"
PLUS, NEWER = DATA / "aegis-draw-plus", DATA / "aegis-draw-2000"
OTHERS = {"SETBASE", "SETGRID"}
DRAWINGS = sorted(
    path
    for name in (PLUS, NEWER)
    for path in (*name.glob("*"), *name.glob("fine/*"))
    if path.is_file() and path.suffix in ("", ".part") and path.name not in OTHERS
)


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def shapes(path):
    return [shape for item in oldcad.read(path).objects for shape in item.shapes]


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: f"{path.relative_to(DATA).parts[0]}-{path.name}")
def test_every_drawing(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["aegisdraw"]]
    document = Document.parse(data)
    again = Document.parse(document.to_bytes())
    assert (again.elements, again.parts, again.sheet) == (document.elements, document.parts, document.sheet)
    assert document.is_2000 == (path.is_relative_to(NEWER) and bool(document.elements or document.parts))
    assert not oldcad.read(data).notes


def test_forms():
    line, box, circle, oval, text, triangle, arc = shapes(PLUS / "FORMS")
    assert line.points == [(15, 15), (50, 45)] and line.pen.colour.rgb == (170, 0, 136)
    assert isinstance(box, Line) and box.closed and box.points[::2] == [(60, 10), (90, 25)]
    assert isinstance(circle, Arc) and (circle.centre, circle.radius) == ((120, 20), near(21.2132))
    assert isinstance(oval, Ellipse) and (oval.centre, oval.radii) == ((87.5, 52.5), (7.5, 2.5))
    assert isinstance(text, Text) and text.text == "TAB"
    assert triangle.closed and len(triangle.points) == 3
    assert (arc.centre, arc.radius, arc.start, arc.end) == ((30, 65), 15, near(0), near(math.pi / 2))


def test_arcs():
    for name, start, turn in (("arc-0-90", 0, 90), ("arc-90-0", 90, 270), ("arc-across-0", 315, 90)):
        (arc,) = shapes(PLUS / "fine" / name)
        assert math.degrees(arc.start) % 360 == near(start, 0.01)
        assert math.degrees(arc.end - arc.start) == near(turn, 0.01)


def test_smooth_lines():
    plain, smooth = shapes(PLUS / "CURVES")
    assert plain.points == [(50, 50), (40, 35), (25, 50), (10, 30)]
    assert isinstance(smooth, Bezier) and {*smooth.points[::3]} == {(90, 30), (105, 50), (120, 35), (130, 50)}


def test_fills():
    for number in range(1, 9):
        (area,) = shapes(PLUS / f"fine/rect-fill-{number}")
        assert isinstance(area, Area) and tuple(area.fill.dots) == tables.FILLS[number - 1]


def test_dimensions():
    for name, text in (("dim-horizontal", "80"), ("dim-vertical", "50"), ("dim-turned-30", "50")):
        item = oldcad.read(PLUS / "fine" / name).objects[0]
        assert isinstance(item.shapes[0], Dimension) and item.worked_out
        said = [shape.text for shape in item.drawn if isinstance(shape, Text)]
        assert len(said) == 1 and float(said[0]) == near(math.dist(*item.shapes[0].places[:2]), 0.0001)
        assert name != "dim-horizontal" or said == [text]


@pytest.mark.parametrize(
    ("length", "text"),
    [
        (12.3456789, "12.3457"), (1.00005, "1.0001"), (99.99999, "100"), (0.5, "0.5"), (7.12345, "7.1235"),
        (100.123456, "100.1235"), (0.001, "0.001"), (20.1, "20.1"), (3.14159, "3.1416"), (150, "150"),
    ],
)  # fmt: skip
def test_numbers_are_as_the_program_writes_them(length, text):
    assert figure(length) == text


def test_parts():
    drawing = oldcad.read(PLUS / "PLACED")
    (part,) = drawing.symbols
    copies = [shape for item in drawing.objects for shape in item.shapes if isinstance(shape, Reference)]
    assert part.name == "CLIP" and [copy.target for copy in copies] == [part.id, part.id]
    assert [copy.place.origin[:2] for copy in copies] == [(155, 65), (60, 45)]
    alone = oldcad.read(PLUS / "CLIP.part")
    assert not alone.symbols and len(alone.objects) == 1


STRETCHED = b"""81086 0 0 168 120 0 1 "TEST"
0 0 "ALL" 0 0 45 45
2 44 0 0 20 20 5 0 0 0 0 10 10 8
7 52 0 0 9 9 4 0 0 0 0 20 10 8 4 0.4
6 52 0 0 9 9 7 0 0 0 0 10 30 8 0.5 2
3 56 0 0 20 5 0 0 0 0 0 25 25 4 8 0.3 "Ab"
4 56 0 0 30 3 0 0 0 0 0 0 0 40 0 2 4
-1 -1
5 60 0 0 9 9 3 0 0 0 0 "ALL" 40 5 2 1 0 0
-1 """


def test_a_stretched_part():
    """The program leaves circles round and letters upright. These numbers are from a plot of it."""
    circle, oval, arc, text, *dimension = shapes(STRETCHED)
    assert (circle.centre[:2], circle.radius) == ((60, 15), 8)
    assert (oval.centre[:2], oval.radii, oval.angle) == ((80, 15), (near(15.06, 0.01), near(4.25, 0.01)), near(0.208))
    assert isinstance(arc, Arc) and arc.centre[:2] == (60, 35)
    assert text.slant == 0 and text.position[:2] == (near(89.68, 0.03), near(32.04, 0.03))
    assert [shape.text for shape in dimension if isinstance(shape, Text)] == ["80"]
    assert {shape.width for shape in dimension if isinstance(shape, Text)} == {2}


def test_layers_and_scale():
    drawing = oldcad.read(PLUS / "LAYER")
    assert {layer.name for layer in drawing.layers.values()} == {"A0", "B0"}
    assert [layer.name for layer in oldcad.read(PLUS / "fine/line-layer-y9").layers.values()][-1] == "Y9"
    sheet = oldcad.read(PLUS / "SHEET")
    assert sheet.last_view.box == (-10, -5, 170, 100)
    assert sheet.layers[0].scale == near(2 / 25.4) and sheet.unit not in UNITS


def test_its_first_program_wrote_other_numbers():
    data = STRETCHED.replace(b"81086", b"32086")
    assert len(oldcad.read(data).objects) == 1


def test_each_paper():
    assert oldcad.read(PLUS / "FORMS").paper == (255, 255, 255)
    assert oldcad.read(NEWER / "FORMS").paper == (68, 68, 68)


def test_every_letter_has_a_shape():
    assert letters.known("".join(map(chr, range(33, 127)))) == "".join(map(chr, range(33, 127)))


def test_damage():
    data = (PLUS / "PLACED").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:700], format="aegisdraw")
    drawing = oldcad.read(data[:700], format="aegisdraw", tolerant=True)
    assert drawing.problem and drawing.objects
    with pytest.raises(FormatError):
        oldcad.read(b"81086 notes on a part", format="aegisdraw")
