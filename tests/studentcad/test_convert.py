"""What's read from STudent-CAD2 files, against the numbers that were typed and noted when they were drawn."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import studentcad
from oldcad.formats.studentcad import document as raw
from oldcad.formats.studentcad.convert import OWN_PICTURE, convert
from oldcad.formats.studentcad.document import Document, Look, Record
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Outline, Text

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "student-cad2"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix.lower() == ".zei")
near = pytest.approx


def read(name):
    return oldcad.read(MINE / name)


def shapes(name):
    return [shape for item in read(name).everything() for shape in item.shapes]


def box(shape):
    """The upper left and the lower right in the units of the file, as the notes have them."""
    points = shape.points if isinstance(shape, Line) else shape.boundaries[0]
    xs, ys = zip(*points, strict=True)
    return tuple(round(value * 100) for value in (min(xs), -max(ys), max(xs), -min(ys)))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    if data:
        assert oldcad.identify(data) == [oldcad.FORMATS["studentcad"]]
        assert not oldcad.read(path).problem


def test_an_empty_file_is_an_empty_drawing():
    assert studentcad.read(b"").objects == []


def test_one_of_each():
    found = shapes("formen.zei")
    assert found[0].points == [near((5, -5)), near((15, -10))]
    assert box(found[1]) == (2000, 500, 3000, 900)
    assert isinstance(found[2], Outline)
    assert isinstance(found[3], Arc) and (found[3].centre, found[3].radius) == (near((53, -7)), near(4))
    assert isinstance(found[4], Ellipse) and found[4].radii == near((8, 3))
    arc, part = found[5:7]
    assert (arc.centre, arc.radius, arc.start, arc.end) == (near((25, -20)), near(5), 0, near(math.pi / 2))
    assert (part.centre, part.radii, part.start, part.end) == (near((40, -20)), near((8, 3)), 0, near(math.pi / 2))
    assert all(isinstance(shape, Area) for shape in found[7:]) and len(found) == 13
    assert box(found[7]) == (300, 2300, 700, 2900)
    assert found[9].boundaries[0].radius == near(2.9)


def test_lines():
    found = shapes("linien.zei")
    assert len(found) == 23
    assert [shape.points[0] for shape in found[:6]] == [near((5, -5 - 2 * row)) for row in range(6)]
    assert found[0].pen.dots == () and len({shape.pen.dots for shape in found[:6]}) == 6
    assert [shape.pen.weight for shape in found[6:11]] == [1, 3, 5, 7, 9]
    ends = [shape.ends for shape in found[11:20]]
    assert ends == [("arrow" * (begin == 1), "arrow" * (end == 1)) for begin in (1, 2, 3) for end in (1, 2, 3)]


def test_texts():
    found = shapes("text.zei")
    texts = {shape.text: shape for shape in found}
    assert list(texts)[:6] == ["Tuer 90", "Holz", "Blech", "Rohr", "Dach", "Tor"]
    assert texts["Holz"].position == near((5, -8))
    assert texts["Schief"].slant and texts["Strich"].underlined
    assert [round(math.degrees(texts[f"W{angle}"].angle)) for angle in (90, 180, 270)] == [90, 180, 270]
    assert texts["Holz"].height < texts["Blech"].height < texts["Tuer 90"].height < texts["Dach"].height


def test_letters():
    assert [shape.text for shape in shapes("fine/UMLAUT.ZEI")] == ["äöü ÄÖÜ ß §"]
    assert [shape.text for shape in shapes("fine/TEXT40.ZEI")] == ["123456789A123456789B123456789C1234D"]


def test_fillings():
    fills = [shape.fill for shape in shapes("muster.zei")]
    assert len(fills) == 41 and fills[1] == fills[2] != fills[3]
    assert len({fill.dots for fill in fills}) > 25
    assert shapes("fine/BOXF04.ZEI")[0].fill.pattern == OWN_PICTURE
    assert shapes("fine/BOXF01.ZEI")[0].pen and not shapes("fine/BOXF02.ZEI")[0].pen


def test_macros():
    drawing = read("macros.zei")
    assert len(drawing.source.records) == 31
    assert [item.name for item in drawing.objects].count("PAAR") == 1
    (pair,) = (item for item in drawing.objects if item.name == "PAAR")
    assert [item.name for item in pair.children] == ["VENTIL", "VENTIL"]
    assert [item.visible for item in drawing.objects].count(False) == 1


def test_a_hall_has_macros_six_deep():
    def deep(item):
        return 1 + max(map(deep, item.children), default=-1)

    drawing = read("hall.zei")
    assert len(drawing.source.records) == 301
    assert max(map(deep, drawing.objects)) == 6
    assert sum(item.name == "CHAIR" for item in drawing.everything()) == 64
    assert any("zoom factor" in str(note) for note in drawing.notes)
    assert not convert(drawing.source, 1).notes


def test_a_hidden_macro_shows_nothing():
    assert list(read("fine/MACRHD.ZEI").walk()) == []
    assert len(list(read("fine/MACR01.ZEI").walk())) == 2


def test_the_place_of_a_macro_in_the_file_does_not_matter():
    """The program draws things in the order of their own records."""
    names = [item.kind if not item.children else item.name for item in read("written/ORDR.ZEI").objects]
    assert names.index("LATE") == 1 and names.index("EARLY") == 2


def test_other_programs_files_are_not_taken():
    taken = []
    for folder in DATA.iterdir():
        if folder.name == "student-cad2" or not folder.is_dir():
            continue
        for path in folder.rglob("*"):
            if path.is_file() and studentcad.accepts(path.read_bytes()[:200_000]):
                taken.append(path)
    assert not taken


def line(number, parent=0):
    return Record.simple(number, (100, 100), raw.LINE, Look(), (500, 500), parent=parent)


def test_macros_in_a_ring():
    one = Record.macro(2, b"ONE", (0, 0, 0, 0), parent=4)
    two = Record.macro(4, b"TWO", (0, 0, 0, 0), parent=2)
    drawing = convert(Document([one, two, line(6, 4), line(8, 99)]))
    assert len(list(drawing.walk())) == 2
    assert {"A macro that's inside itself was taken out", "Something is in a macro that isn't in the file"} == {
        note.text for note in drawing.notes
    }


def test_macros_too_deep():
    records = [Record.macro(2 * n + 2, b"M", (0, 0, 0, 0), parent=2 * n) for n in range(500)]
    drawing = convert(Document([*records, line(2000, 1000)]))
    assert len(list(drawing.walk())) == 1 and any("macros in each other" in note.text for note in drawing.notes)


def test_an_unknown_kind_is_kept_and_noted():
    data = bytearray((MINE / "fine/MACR00.ZEI").read_bytes())
    records = Document.parse(bytes(data)).records
    odd = Record.simple(4, (1, 1), 9, Look(), (5, 5))
    drawing = convert(Document([*records, odd]))
    assert any("kind 9" in note.text for note in drawing.notes)
    assert studentcad.write(drawing)[0].endswith(odd.to_bytes())


@pytest.mark.parametrize("size", [1, 60, 109, 111, 500, 1000])
def test_cut_short(size):
    data = (MINE / "garten.zei").read_bytes()[:size]
    if size < 110:
        with pytest.raises(FormatError):
            studentcad.read(data)
        return
    with pytest.raises(FormatError):
        studentcad.read(data)
    drawing = studentcad.read(data, tolerant=True)
    assert drawing.problem and isinstance(drawing, model.Drawing)
    assert len(drawing.source.records) == size // 110
    assert studentcad.write(drawing)[0] == data


@pytest.mark.parametrize("seed", range(60))
def test_damage(seed):
    chance = random.Random(seed)
    data = bytearray((MINE / chance.choice(["garten.zei", "macros.zei", "text.zei"])).read_bytes())
    for _ in range(chance.choice([1, 5, 50])):
        data[chance.randrange(len(data))] = chance.randrange(256)
    try:
        drawing = studentcad.read(bytes(data))
    except FormatError:
        return
    assert studentcad.write(drawing)[0] == bytes(data)
    list(drawing.walk())
    assert all(isinstance(found.shape, (Arc, Area, Ellipse, Line, Outline, Text)) for found in drawing.walk())
