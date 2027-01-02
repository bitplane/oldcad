"""Malz++Kassner CAD's files as general drawings. The numbers were typed into the program."""

import contextlib
import math
import random
import tracemalloc
import zipfile
from io import BytesIO
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import malzkassner
from oldcad.formats.malzkassner.document import Document, letters, number, quoted, written
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Lines, Marker, Outline, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "malz-kassner-cad-45"
FILES = sorted(OURS.rglob("*.t4g"))
near = pytest.approx


def sample(name):
    return oldcad.read(OURS / f"{name}.t4g")


def only(name):
    (item,) = sample(name).objects
    (shape,) = item.shapes
    return shape


def changed(name, *changes):
    """A drawing after somebody edited its text."""
    data = (OURS / f"{name}.t4g").read_bytes()
    for old, new in changes:
        assert old in data
        data = data.replace(old, new, 1)
    return data


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_reads_and_writes_the_same(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.problem, drawing.notes) == ("", [])
    assert Document.parse(data).to_bytes() == data
    assert malzkassner.write(drawing) == (data, [])


def test_nothing_else_is_one():
    paths = [path for path in sorted(DATA.rglob("*")) if path.is_file() and not path.is_symlink()]
    assert [path for path in paths if malzkassner.accepts(path.read_bytes())] == FILES
    assert all(oldcad.identify(path.read_bytes()) == [oldcad.FORMATS["malzkassner"]] for path in FILES)


def test_lines():
    for name in "line", "width05", "outgreen", "layer1", "title":
        assert only(f"fine/{name}").points == [near((50, 100)), near((150, 100))]
    assert only("01-line").points == [near((20.48, 99.24), abs=0.01), near((119.94, 158.54), abs=0.01)]
    assert only("fine/width05").pen.width == 0.5
    assert (only("fine/line").pen.colour.rgb, only("04-line-screenred").pen.colour.rgb) == ((0, 0, 0), (255, 0, 0))
    assert any(only("fine/lstyle5").pen.dashes) and len(only("fine/lstyle7").pen.dashes) > 2
    assert only("fine/polyline").points == [near(point) for point in ((50, 100), (100, 150), (150, 100), (200, 150))]


def test_layers():
    drawing = sample("fine/layer7")
    assert drawing.layers[drawing.objects[0].layer].name == "Texte"
    drawing = sample("20-two-layers")
    assert [drawing.layers[item.layer].name for item in drawing.objects] == ["Zeichnung"] * 3 + ["Texte"]


def test_round_shapes():
    arc, other = only("fine/arcccw"), only("fine/arccw")
    assert (arc.centre, arc.radius) == (near((100, 150)), near(50))
    assert (arc.start, arc.end - arc.start) == (near(0), near(math.pi / 2))
    assert other.end - other.start == near(-1.5 * math.pi)
    circle = only("fine/circ40")
    assert (circle.radius, circle.end - circle.start) == (near(40), near(math.tau))
    ellipse, turned = only("fine/ellipse"), only("fine/ellrot")
    assert (ellipse.centre, sorted(ellipse.radii)) == (near((100, 150)), near([20, 40]))
    # The ends of its axes aren't square to each other in the file, but at (76, 182) and (76, 132) from the middle.
    assert math.prod(turned.radii) == near(abs(-24 * -18 - 32 * -24))
    part = only("fine/ellarc")
    assert isinstance(part, Ellipse) and part.end - part.start == near(math.pi / 2)
    sector, segment = only("fine/sector"), only("fine/segment")
    assert [len(shape.parts) for shape in (sector, segment)] == [2, 1]
    assert sector.closed and segment.closed


def test_areas():
    triangle = only("fine/triangle")
    assert triangle.closed and triangle.points == [near(point) for point in ((50, 100), (150, 100), (100, 180))]
    half, flat = only("fine/surfsemi"), only("fine/surfflat")
    assert isinstance(half, Outline)
    (arc,), (other,) = ([part for part in shape.parts if isinstance(part, Arc)] for shape in (half, flat))
    assert (arc.centre, arc.radius) == (near((100, 100), abs=1e-6), near(50))
    # Through (50, 100), (150, 100) and (100, 130).
    assert other.radius == near((50**2 + 30**2) / 60)
    filled = [shape for item in sample("rocking7").objects for shape in item.shapes if isinstance(shape, Area)]
    seven = [near(p) for p in ((55, 162), (95, 162), (95, 154), (77, 120), (65, 120), (81, 152), (55, 152))]
    assert seven in [edge for area in filled for edge in area.boundaries]


def test_a_spline_goes_through_its_points():
    curve = only("09-spline")
    assert isinstance(curve, Bezier) and curve.degree == 4
    ends = curve.points[::4]
    assert len(ends) == 4
    assert {round(y, 2) for _, y in ends} == {99.24, 158.54}


def test_hatching():
    found = [shape for item in sample("16-hatch").objects for shape in item.shapes if isinstance(shape, Lines)]
    points = [point for shape in found for line in shape.lines for point in line]
    x, y = zip(*points, strict=True)
    assert (min(y), max(y)) == near((59.08, 105.77), abs=0.01)
    assert min(x) >= 51.29 and max(x) <= 144.7


def test_texts():
    plain = only("fine/text1")
    assert (plain.text, plain.position, plain.angle) == ("TEXT1", near((100, 150)), 0)
    turned = only("fine/textrght")
    assert (turned.angle, turned.align, turned.underlined) == (near(math.pi / 2), "right", True)
    assert only("fine/text2ln").text == "TEXT1\nZEILE2"
    assert only("12-text-height10").height == near(2 * only("11-text").height)


def test_a_mark():
    assert only("fine/marker") == Marker("point", [near((100, 150))])


@pytest.mark.parametrize(
    ("name", "kind", "text"),
    [
        ("dim120", "aligned", "100"),
        ("dimvert", "aligned", "100"),
        ("radius", "radius", "R 42,43"),
        ("diameter", "diameter", "Ø84,85"),
        ("angle", "angle", "90°"),
    ],
)
def test_dimensions(name, kind, text):
    (item,) = sample(f"fine/{name}").objects
    (shape,) = item.shapes
    assert isinstance(shape, Dimension)
    assert (shape.kind, shape.text) == (kind, text)
    assert [part.text for part in item.drawn if isinstance(part, Text)] == [text]


def test_where_a_dimension_is():
    for name, height in ("dim120", 120), ("dim130", 130):
        (item,) = sample(f"fine/{name}").objects
        assert item.shapes[0].places[:2] == [near((50, 100)), near((150, 100))]
        lines = [part.points for part in item.drawn if isinstance(part, Line)]
        assert [near((50, height)), near((150, height))] in lines


def test_blocks():
    drawing = sample("fine/blkrot30")
    (block,) = drawing.symbols
    assert block.name == "ECK"
    corners = {tuple(round(value, 6) for value in point) for item in block.children for point in item.shapes[0].points}
    assert corners == {(0, 0), (20, 0), (20, 10)}
    first, second = [item.shapes[0] for item in drawing.objects]
    assert isinstance(first, Reference) and first.target == block.id
    assert (first.place.origin[:2], first.place.angle) == (near((50, 100)), near(0))
    assert (second.place.origin[:2], second.place.angle) == (near((100, 150)), near(math.pi / 6))


def test_the_sheet():
    drawing = sample("rocking7")
    assert (drawing.front.size, drawing.unit, drawing.front.unit) == ((297, 210), "mm", "mm")


def test_older_files():
    """The program opened a file with this first line too."""
    data = changed("fine/line", (b"Malz++Kassner TVG 4.50;", b"TommySoftware TVG 4.20;"))
    assert oldcad.identify(data) == [oldcad.FORMATS["malzkassner"]]
    assert oldcad.read(data).objects[0].shapes[0].points[0] == near((50, 100))


def test_other_first_lines():
    for name in b"TommySoftware TVG 4.50;", b"Malz++Kassner TVG 4.00;", b"Malz++Kassner TVG 5.00;":
        data = changed("fine/line", (b"Malz++Kassner TVG 4.50;", name))
        assert not malzkassner.accepts(data)


def test_what_is_not_known_stays():
    odd = b'|OBJ RefText|\r\n,,,,,,,,,,1,99;\r\n,777,"a;|b\\"\xff",1;\r\n,999,,;\r\n'
    data = changed("fine/line", (b"=OBJECT=;\r\n", b"=NEW=;\r\n1,2;\r\n=END=;\r\n\r\n=OBJECT=;\r\n" + odd))
    drawing = oldcad.read(data)
    assert [note.text for note in drawing.notes] == ["There's something that oldcad doesn't know"]
    assert malzkassner.write(drawing)[0] == data
    drawing.objects.pop()
    kept = malzkassner.write(drawing)[0]
    assert odd in kept and b"=NEW=;\r\n1,2;\r\n=END=;" in kept


def test_a_packed_drawing():
    """The program can save one, but we don't have any of those."""
    data, packed = (OURS / "fine/line.t4g").read_bytes(), BytesIO()
    with zipfile.ZipFile(packed, "w") as archive:
        archive.writestr("line.t4g", data)
    packed = packed.getvalue()
    assert malzkassner.accepts(packed)
    assert malzkassner.write(oldcad.read(packed)) == (packed, [])


def test_fields():
    assert [number(text) for text in ("", ".5", "-1.25", "1e+300", "3e-005")] == [0, 0.5, -1.25, 1e300, 3e-5]
    assert [written(value) for value in (0, 0.5, -1.25, 100, 3e-5)] == ["", ".5", "-1.25", "100", "3e-005"]
    for text in 'a "b" \\ c', "Ø°²€", "\x81":
        assert letters(quoted(text)) == text
    assert quoted("Ω") == '"?"'
    for text in "x", "1.2.3", "nan", "inf", "1e999":
        with pytest.raises(FormatError):
            number(text)


def test_damaged_files():
    """Any of them gives what could be read, or a FormatError."""
    chance = random.Random(4)
    for name in "fine/angle", "fine/blkrot30", "19-area", "fine/text2ln", "20-two-layers":
        data = (OURS / f"{name}.t4g").read_bytes()
        for size in chance.sample(range(len(data)), 15):
            _try(data[:size])
        for _ in range(60):
            broken = bytearray(data)
            for _ in range(chance.choice((1, 4, 30))):
                # What's drawn is at the end, after a lot of tables.
                place = chance.randrange(len(data) - 900 if chance.random() < 0.7 else 0, len(data))
                broken[place] = chance.choice(b'0123456789,;"|=/-.e\\ \xff')
            _try(bytes(broken))
    data = (OURS / "20-two-layers.t4g").read_bytes()
    cut = oldcad.read(data[: data.rindex(b"|OBJ") + 40], tolerant=True)
    assert cut.problem and len(cut.objects) == 3


def _try(data):
    with contextlib.suppress(FormatError):
        malzkassner.read(data)
    with contextlib.suppress(FormatError):
        drawing = malzkassner.read(data, tolerant=True)
        raster.draw(drawing, (60, 60))
        malzkassner.write(drawing)


def test_an_object_without_points():
    line, points = b"|OBJ Line|", b",1,3,1,-55,-48.5;"
    data = (OURS / "fine/line.t4g").read_bytes()
    place = data.index(points, data.index(line))
    drawing = oldcad.read(data[:place] + data[place + len(points) :], tolerant=True)
    assert (drawing.problem, drawing.objects[0].shapes) == ("An object doesn't have all of its points", [])
    raster.draw(drawing, (60, 60))


def test_a_huge_copy():
    data = (OURS / "fine/blkrot30.t4g").read_bytes()
    place = data.index(b'"ECK",', data.index(b"|INS|")) + 6
    end = data.index(b",", place + 3)
    drawing = oldcad.read(data[:place] + b"\r\n1e+200" + data[end:], tolerant=True)
    assert "too big" in drawing.problem
    raster.draw(drawing, (60, 60))


def test_a_block_in_itself():
    data = (OURS / "fine/blkrot30.t4g").read_bytes()
    copy = data[data.rindex(b"|INS|") : data.rindex(b"|END|")]
    data = data.replace(b"|OBJ Line|", copy + b"|OBJ Line|", 1)
    drawing = oldcad.read(data)
    raster.draw(drawing, (60, 60))
    drawing.source = None
    malzkassner.write(drawing)


def test_memory():
    data = (OURS / "fine/line.t4g").read_bytes()
    start, end = data.index(b"|OBJ Line|"), data.rindex(b"|END|")
    tracemalloc.start()
    drawing = oldcad.read(data[:start] + data[start:end] * 10000 + data[end:])
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert len(drawing.objects) == 10000
    assert peak < 100e6
