"""What the reader makes of the drawings, against the lists of what went into them."""

import math
import re
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import multicad
from oldcad.formats.multicad import letters
from oldcad.formats.multicad.document import HEADER, LAYERS, LINE, MAGIC, TEXT, Document, Item
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Text
from oldcad.shared import lettering

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "multicad-atari"
FINE = MINE / "fine"
ALL = [path for path in sorted(MINE.rglob("*")) if path.suffix in (".MDF", ".BLK")]
near = pytest.approx


def read(name):
    return oldcad.read(MINE / f"{name}.MDF")


def only(name):
    (item,) = read(name).objects
    return item


@pytest.mark.parametrize("path", ALL, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["multicad"]]
    drawing = oldcad.read(path)
    assert not drawing.problem
    assert multicad.write(drawing) == (data, [])


def test_what_is_in_them():
    """The table says how many there are of each kind."""
    names = {
        "arc": "arc",
        "bitmap text": "bit image text",
        "circle": "circle",
        "ellipse": "ellipse",
        "elliptical arc": "elliptical arc",
        "line": "line",
        "polygon": "polygon",
        "polyline": "polyline",
        "rectangle": "rectangle",
        "vector text": "text",
    }
    checked = 0
    for row in (FINE / "README.md").read_text().splitlines():
        cells = [cell.strip() for cell in row.split("|")]
        if len(cells) != 7 or not re.fullmatch("[A-Z0-9]+", cells[1]) or not re.match(r"\d|none", cells[4]):
            continue
        wanted = {names[kind]: int(count) for count, kind in re.findall(r"(\d+) ([a-z ]+)", cells[4])}
        found = {}
        for item in read(f"fine/{cells[1]}").objects:
            found[item.word] = found.get(item.word, 0) + 1
        assert found == wanted, cells[1]
        checked += 1
    assert checked > 100


def test_lines():
    assert only("LINE").shapes == [Line([(1, 1), (4, 2)], only("LINE").shapes[0].pen)]
    assert only("fine/LFRAC").shapes[0].points == [near((1.234567, 0.333)), near((2.5, 3.14159))]
    assert only("fine/LWID3").shapes[0].pen.weight == 3
    assert only("fine/LEARROW").shapes[0].ends == ("", "arrow")
    assert only("fine/LSARROW").shapes[0].ends == ("arrow", "")
    assert [only(f"fine/LSTY{number}").shapes[0].pen.dots for number in range(2, 7)] == [
        near(only(f"fine/LSTY{number}").shapes[0].pen.dots) for number in range(2, 7)
    ]
    assert len({only(f"fine/LSTY{number}").shapes[0].pen.dots for number in range(2, 7)}) == 5
    assert only("fine/LREV").drawn == []


def test_round_things():
    (arc,) = only("ARC90").shapes
    assert (arc.centre, arc.radius, arc.start, arc.end) == ((3, 2), 1, 0, near(math.pi / 2))
    (arc,) = only("fine/ARCW").shapes  # across 0
    assert (arc.start, arc.end) == (near(1.5 * math.pi), near(2.5 * math.pi))
    (arc,) = only("fine/ARCREV").shapes  # the long way round
    assert arc.end - arc.start == near(1.5 * math.pi)
    (circle,) = [shape for shape in only("CIRCLE15").shapes if isinstance(shape, (Arc, Area))]
    circle = circle.boundaries[0] if isinstance(circle, Area) else circle
    assert (circle.centre, circle.radius) == ((3, 2), 1.5)
    (part,) = only("fine/EARC9027").shapes
    assert isinstance(part, Ellipse) and part.radii == (2, 1)
    assert (part.start, part.end) == (near(math.pi / 2), near(1.5 * math.pi))
    # One that was imported goes to 359.9, and is meant to be whole.
    circle = next(item for item in read("IMPDXF").objects if item.word == "arc").shapes[0]
    assert (circle.centre, circle.radius, circle.end - circle.start) == ((60, 60), 20, near(math.tau))


@pytest.mark.parametrize(
    ("name", "font", "angle", "mirrored"),
    [
        ("TXBASE", "MultiCAD Line", 0, False),
        ("TXFILL", "MultiCAD Filled", 0, False),
        ("TXSTEN", "MultiCAD Stencil", 0, False),
        ("TXCADJA", "MultiCAD CADja", 0, False),
        ("TXA45", "MultiCAD Line", 45, False),
        ("TXORI2", "MultiCAD Line", 180, True),
        ("TXORI3", "MultiCAD Line", 0, True),
    ],
)
def test_texts(name, font, angle, mirrored):
    (text,) = only(f"fine/{name}").shapes
    assert (text.text, text.font, text.mirrored) == ("ABC123", font, mirrored)
    assert math.degrees(text.angle) == near(angle)
    # The place in the file is under the line that the letters stand on, by a fifth of the size.
    assert math.dist(text.position, (1, 2)) == near(0.1)
    assert text.height == near(0.5 * (19 / 31 if name == "TXSTEN" else 0.8))


def test_bit_image_texts():
    (small,), (large,), (up,) = (only(f"fine/{name}").shapes for name in ("TBBASE", "TB26", "TBUP"))
    assert small.font == "Atari" and small.text == "ABC123"
    assert large.height == near(2 * small.height) and large.height == near(24 / 300)
    assert math.degrees(up.angle) == near(90)
    assert only("fine/TBSC3").shapes[0].height == near(large.height)  # which is as big as they get
    assert only("fine/TBEFF3").shapes[0].slant > 0
    assert only("fine/TBEFF4").shapes[0].underlined


def test_units_and_sheets():
    base, millimetres, centimetres = (read(f"fine/{name}") for name in ("LBASE", "LMM", "LCM"))
    assert [drawing.unit for drawing in (base, millimetres, centimetres)] == ["in", "mm", "cm"]
    assert millimetres.objects[0].shapes[0].points == [near((25.4, 25.4)), near((101.6, 50.8))]
    assert base.front.size == (210, 297)
    assert read("fine/LA3LAND").front.size == (420, 297)
    (view,) = read("fine/LSCALE2").views.values()
    assert view.scale == 0.5  # as what's on the sheet is twice as big


def test_the_names_of_layers():
    names = read("fine/LNAMED").layers
    assert (names[1].name, names[2].name, names[16].name) == ("WALLS", "Level 2", "Guides")
    # The file with them isn't there.
    assert oldcad.read((FINE / "LNAMED.MDF").read_bytes()).layers[1].name == "Level 1"


def test_names_beside_the_program(tmp_path):
    """The program has its drawings in one folder and the other settings in another."""
    for folder, end in (("DRGS", "MDF"), ("INFFILES", "INF")):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / f"LNAMED.{end}").write_bytes((FINE / f"LNAMED.{end}").read_bytes())
    assert oldcad.read(tmp_path / "DRGS" / "LNAMED.MDF").layers[1].name == "WALLS"
    (tmp_path / "INFFILES" / "LNAMED.INF").write_bytes(b"\0" * 3)
    assert oldcad.read(tmp_path / "DRGS" / "LNAMED.MDF").layers[1].name == "Level 1"


def test_a_block():
    block = oldcad.read(FINE / "MIXED.BLK")
    drawing = read("fine/MIXED")
    assert block.front is None
    assert [item.word for item in block.objects] == [item.word for item in drawing.objects]


def test_damage():
    whole = (MINE / "CHECKERS.MDF").read_bytes()
    count = len(Document.parse(whole).items)
    for size in (*range(HEADER, HEADER + 80), len(whole) - 1):
        cut = whole[:size]
        try:
            multicad.read(cut)
        except oldcad.FormatError:
            drawing = multicad.read(cut, tolerant=True)
            assert drawing.problem
            assert len(drawing.objects) < count
    for size in range(HEADER):
        assert not multicad.accepts(whole[:size])
    drawing = multicad.read(cut, tolerant=True)
    drawing.objects[0].layer = 2
    assert not multicad.read(multicad.write(drawing)[0]).problem  # what couldn't be read is left out


def test_any_byte_can_be_wrong():
    for name in ("fine/MIXED", "fine/TBEFF4", "fine/DIMDOT", "fine/TXSTEN"):
        whole = (MINE / f"{name}.MDF").read_bytes()
        for place in range(len(MAGIC), len(whole)):
            for value in (0, 127, 255):
                data = bytearray(whole)
                data[place] = value
                try:
                    drawing = oldcad.read(bytes(data), tolerant=True)
                except oldcad.FormatError:
                    continue
                assert multicad.write(drawing)[0] == data


def test_blocks_have_to_look_right():
    """Nothing else says what they are."""
    line = Item(LINE, 1, (1, 1, 4, 2), bytes((1, 1, 1, 0, 0, 1)))
    data = line.to_bytes()
    assert multicad.accepts(data) and multicad.accepts(2 * data)
    assert not multicad.accepts(b"")
    assert not multicad.accepts(data[:-1]) and not multicad.accepts(data + b"\0")
    for wrong in (
        Item(LINE, LAYERS + 1, line.numbers, line.look),
        Item(LINE, 1, (1, 1, 4, 1e-30), line.look),
        Item(LINE, 1, line.numbers, bytes((1, 9, 1, 0, 0, 1))),
        Item(LINE, 1, line.numbers, bytes((1, 1, 9, 0, 0, 1))),
        Item(TEXT, 4, (1, 1, 0, 0.5), bytes((0, 7, 1, 1, 1, 1, 0, 1)), b"A"),
        Item(TEXT, 4, (1, 1, 0, 0.5), bytes((0, 1, 1, 1, 1, 1, 0, 1)), b"\7"),
    ):
        assert not multicad.accepts(wrong.to_bytes())
    bad = struct.pack(">4f", 1, 1, 4, math.nan)
    assert not multicad.accepts(data[:2] + bad + data[18:])


def test_letters():
    assert set(letters.KNOWN[letters.LINE].letters) >= {chr(code) for code in range(33, 127)}
    square = {(x, y) for x in range(3) for y in range(3)} - {(1, 1)}
    outside, inside = sorted(lettering.edges(square), key=len, reverse=True), None
    assert [len(edge) for edge in outside] == [5, 5] and inside is None
    # Two that only touch at a corner.
    assert sorted(map(len, lettering.edges({(0, 0), (1, 1)}))) in ([5, 5], [9])
    assert all(isinstance(shape, Text) for item in read("TEXTB").objects for shape in item.shapes)
