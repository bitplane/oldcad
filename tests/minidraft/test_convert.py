"""What the reader makes of the drawings, against the lists of what went into them."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import minidraft
from oldcad.formats.minidraft import document as raw
from oldcad.formats.minidraft.document import Document, Header, Record
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Text

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "minidraft-atari"
FINE = MINE / "fine"
ALL = [path for path in sorted(MINE.rglob("*")) if path.suffix in (".dbd", ".blk")]
near = pytest.approx


def read(name):
    return oldcad.read(FINE / f"{name}.dbd")


def only(name):
    (item,) = read(name).objects
    return item


def shape(name):
    (found,) = only(name).shapes
    return found


def from_mark(*points):
    """Places in the lists, which are measured from the corner that numbers start at, and not from the mark."""
    return [(x - 1100, y - 1100) for x, y in points]


@pytest.mark.parametrize("path", ALL, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["minidraft"]]
    drawing = oldcad.read(path)
    assert not drawing.problem
    assert minidraft.write(drawing) == (data, [])


def test_lines():
    assert shape("line-base").points == from_mark((1200, 1150), (1400, 1250))
    assert shape("line-reversed").points == from_mark((1400, 1250), (1200, 1150))
    assert [shape(f"line-width{width}").pen.width for width in (2, 3, 10)] == [0, 3, 9]  # the Atari only has odd ones
    assert shape("line-arrow-start").ends == ("arrow", "") and shape("line-arrow-end").ends == ("", "arrow")
    styles = ["line-style2-longdash", "line-style3-dot", "line-style4-dashdot", "line-style5-dash"]
    assert len({shape(name).pen.dashes for name in [*styles, "line-style6-dashdotdot", "line-base"]}) == 6
    assert shape("line-white").pen.colour.rgb == (255, 255, 255)
    assert only("line-mode-reverse").drawn == []
    assert shape("polyline-zigzag").points == from_mark((1200, 1150), (1250, 1250), (1300, 1150), (1350, 1250))
    five = shape("regular-polyline-5")
    assert five.closed and len(five.points) == 5


def test_areas():
    assert shape("box-base").boundaries == [from_mark((1200, 1200), (1320, 1200), (1320, 1280), (1200, 1280))]
    assert shape("box-base").pen and not shape("box-no-outline").pen
    assert shape("box-fill-solid").fill == Fill(shape("box-base").fill.colour)
    assert shape("box-fill-white").fill.colour.rgb == (255, 255, 255)
    assert shape("box-fill-pattern1").fill.cover < shape("box-fill-pattern2").fill.cover
    assert shape("polygon-triangle").boundaries == [from_mark((1200, 1150), (1400, 1150), (1300, 1280))]
    assert len(shape("polygon-with-hole").boundaries[0]) == 10
    assert len(shape("regular-polygon-64").boundaries[0]) == 64


def test_round_things():
    for name, radius in (("circle-r5", 5), ("circle-r100", 100), ("circle-r2000", 2000)):
        (edge,) = shape(name).boundaries
        assert isinstance(edge, Arc) and (edge.centre, edge.radius) == ((200, 100), radius)
    (edge,) = shape("ellipse-120x60").boundaries
    assert isinstance(edge, Ellipse) and edge.radii == (120, 60)
    for start, end in ((0, 90), (90, 180), (270, 90)):
        arc = shape(f"arc-{start}-{end}")
        assert (arc.centre, arc.radius) == ((200, 100), 100)
        assert (arc.start, arc.end - arc.start) == (near(math.radians(start)), near(math.radians((end - start) % 360)))
    for name in ("arc-0-359.9", "arc-0-360"):  # which are both circles in their pictures
        assert shape(name).end - shape(name).start == near(math.tau)


def test_guides():
    """Nothing of them shows, once the program has drawn its window again."""
    drawing = read("box-guide")
    assert [layer.name for layer in drawing.layers.values()] == ["", "Guides"]
    assert not list(drawing.walk()) and len(list(drawing.walk(hidden=True))) == 1


def test_texts():
    found = [shape(f"text-height{height}") for height in (4, 6, 13, 26)]
    assert {text.text for text in found} == {"ABC 123"}
    assert [text.width for text in found] == [6, 8, 8, 16]
    assert [math.degrees(shape(f"text-{way}").angle) for way in ("up", "left", "down")] == near([90, 180, 270])
    assert shape("text-underlined").underlined and shape("text-slanted").slant
    assert shape("text-long").text == "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 ABCE"
    plain, big, small = (shape(f"vtext-{name}") for name in ("base", "size200", "size50"))
    assert big.height == 2 * plain.height == 4 * small.height
    assert math.degrees(shape("vtext-45deg").angle) == near(45)
    assert shape("vtext-mirrored-tb").mirrored and shape("vtext-mirrored-tb").angle == 0
    assert shape("vtext-mirrored-lr").mirrored and shape("vtext-mirrored-lr").angle == near(math.pi)
    assert {shape("vtext-base").font, shape("vtext-line-font").font} == {"MiniDraft Filled", "MiniDraft Line"}


def test_the_smokehouse():
    """One unit is an inch, and zero is the lower left corner of the wall."""
    objects = oldcad.read(MINE / "smokehouse.dbd").objects
    wall, gable = objects[0].shapes[0], objects[1].shapes[0]
    assert wall.boundaries == [[(0, 0), (96, 0), (96, 84), (0, 84)]]
    assert gable.boundaries == [[(0, 84), (48, 120), (96, 84)]]
    texts = [shape.text for item in objects for shape in item.shapes if isinstance(shape, Text)]
    assert texts == ["8 FT", "7 FT", "10 FT", "SMOKEHOUSE", "FRONT", "400 BRICK"]


def test_symbols_are_loose_shapes():
    assert len(read("symbol-door").objects) == 6 and len(read("symbol-door-twice").objects) == 12
    assert len(read("many-60-windows").objects) == 240
    door = oldcad.read(FINE / "symbol-door.blk").objects[0].shapes[0]
    assert door.boundaries == [[(0, 0), (30, 0), (30, 72), (0, 72)]]


@pytest.mark.parametrize(
    ("name", "size", "dots"),
    [
        ("line-base", (279, 202), 719),
        ("header-print-1to3", (279, 203), 1438),
        ("header-print-portrait", (203, 279), 719),
        ("header-print-a3", (420, 297), None),
        ("header-print-9pin-a4-portrait", (210, 297), 594),
    ],
)
def test_sheet(name, size, dots):
    """The program works out how many dots fit across the paper, and has that in the file too."""
    drawing = read(name)
    assert drawing.sheet.size == size
    if dots:
        assert min(size) * drawing.views[1].scale == near(dots, abs=4)


def test_something_off_the_sheet_is_still_shown():
    drawing = read("circle-r2000")
    assert drawing.sheet is None
    assert [note.text for note in drawing.notes] == ["The sheet was left out, as some of the drawing isn't on it"]


def test_old_headers():
    """Drawings of earlier versions say so, and have dots where nothing was."""
    data = bytearray((FINE / "line-base.dbd").read_bytes())
    data[:36] = b"MINIDRAF v0.30 Nov 1990 Jim Taylor\r\n"
    data[54:64] = b"." * 10
    drawing = oldcad.read(bytes(data))
    assert drawing.sheet is None and not drawing.notes
    assert drawing.objects[0].shapes[0].points == shape("line-base").points
    assert minidraft.write(drawing) == (bytes(data), [])


@pytest.mark.parametrize("name", ["mixed-house", "line-base", "text-long"])
def test_damaged_files(name):
    data = (FINE / f"{name}.dbd").read_bytes()
    for length in range(1, len(data), 7):
        drawing = None
        try:
            drawing = oldcad.read(data[:length], tolerant=True)
        except oldcad.FormatError:
            assert length < 64
        if drawing:
            assert len(drawing.objects) <= len(read(name).objects)
            assert minidraft.write(drawing) == (data[:length], [])
    for place in range(64, len(data), 5):
        for value in (0, 127, 255):
            broken = data[:place] + bytes([value]) + data[place + 1 :]
            drawing = minidraft.read(broken, tolerant=True)
            list(drawing.walk())
            assert minidraft.write(drawing)[0] == broken


@pytest.mark.parametrize(
    "data", [b"", b"\0" * 16, b"\0" * 14, b"\0\1" * 8, b"MiniDraft", b"\0\3\0\0\0\0", bytes(range(64))]
)
def test_other_things(data):
    assert oldcad.FORMATS["minidraft"] not in oldcad.identify(data)


def test_strange_numbers():
    records = [
        Record(raw.POLYLINE, (5, 5), bytes((1, 1, 1, 0, 0, 1))),
        Record(raw.CIRCLE, (0, 0, -32768), bytes((9, 9, 99, 1, 9, 9))),
        Record(raw.LINE, (-32768, 0, 32767, 0), bytes((255, 9, 9, 9, 9, 9))),
        Record(raw.ARC, (0, 0, 10, 32767, -32768), bytes(6)),
    ]
    data = Document(Header(), records).to_bytes()
    drawing = oldcad.read(data)
    assert len(drawing.objects) == 4 and not drawing.objects[0].shapes
    assert minidraft.write(drawing) == (data, [])


def test_every_kind_has_shapes():
    kinds = {item.word: {type(found) for found in item.shapes} for item in read("mixed-house").objects}
    assert kinds == {
        "polygon": {Area},
        "rectangle": {Area},
        "circle": {Area},
        "line": {Line},
        "arc": {Arc},
        "ellipse": {Area},
        "elliptical arc": {Ellipse},
        "polyline": {Line},
        "system text": {Text},
        "text": {Text},
    }


def test_the_lists_say_which_are_alike():
    """Two drawings in a pair differ where the list says so, and not when it says byte for byte."""
    rows = re.findall(r"\| ([\w.-]+\.dbd) \|[^|]*byte for byte ([\w-]+)", (FINE / "README.md").read_text())
    assert rows
    for name, other in rows:
        assert [item.shapes for item in oldcad.read(FINE / name).objects] == [
            item.shapes for item in read(other).objects
        ]
