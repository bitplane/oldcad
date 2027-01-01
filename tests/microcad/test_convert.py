"""MicroCAD diagrams against what was drawn, and against the DXF files that the program made of them."""

import math
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import microcad
from oldcad.formats.microcad import document as raw
from oldcad.formats.microcad import sizes, tables
from oldcad.formats.microcad.document import Document
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Text
from oldcad.model.solids import Mesh

DATA = Path(__file__).parents[1] / "data" / "micro-cad"
FINE = DATA / "fine"
DIAGRAMS = sorted(DATA.rglob("DIAGRAM#.*"))
GREEN, RED = (0, 255, 0), (255, 0, 0)
near = pytest.approx


def fine(number):
    return oldcad.read(FINE / f"DIAGRAM#.{number:03}")


def only(number):
    (item,) = fine(number).objects
    return item


def placed(x, y):
    """Where a dot of the screen is in a drawing."""
    return x - 352, 240 - y


@pytest.mark.parametrize("path", DIAGRAMS, ids=lambda path: f"{path.parent.name}{path.suffix}")
def test_the_same_bytes_come_back(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["microcad"]]
    assert Document.parse(data).to_bytes() == data


def test_nothing_else_is_taken_for_one():
    others = [path for path in DATA.parent.rglob("*") if path.is_file() and path not in DIAGRAMS]
    wrong = []
    for path in others:
        with path.open("rb") as file:
            start = file.read(raw.VIEW.size + 2 + raw.MOST_BYTES + 2 + raw.MOST_LETTERS)
        if start[:1] == b"." and microcad.accepts(start):
            wrong.append(path)
    assert not wrong


def test_lines():
    first = only(1)
    assert (first.word, first.shapes[0].points) == ("line", [placed(200, 200), placed(400, 300)])
    assert first.shapes[0].pen.colour.rgb == GREEN
    assert only(17).shapes[0].pen.colour.rgb == RED
    styles = [only(number).shapes[0].pen.dashes for number in range(2, 10)]
    assert list(map(len, styles)) == [2, 2, 4, 6, 2, 4, 6, 6]
    ends = [only(number).shapes[0].ends for number in (10, 11, 12, 13, 14)]
    assert ends == [("", ""), ("", "arrow"), ("arrow", ""), ("arrow", "arrow"), ("", "")]
    (arrow,) = (end for end, place in zip(*[only(15).shapes[0].ends, only(15).shapes[0].points], strict=True) if end)
    assert arrow == "arrow"


def test_round_things():
    circle = only(19)
    assert (circle.word, circle.shapes[0].centre, circle.shapes[0].radius) == ("circle", placed(349, 240), 101)
    # The top half, the bottom, the right and the left, and then quarters from the upper right one, clockwise.
    ways = {20: 90, 21: 270, 22: 0, 23: 180, 24: 45, 25: 315, 26: 225, 27: 135}
    for number, way in ways.items():
        arc = only(number).shapes[0]
        assert isinstance(arc, Arc)
        assert math.degrees(arc.end - arc.start) == near(180 if number < 24 else 90)
        assert math.degrees(arc.start + arc.end) / 2 % 360 == near(way)
    ellipse = only(37).shapes[0]
    assert (type(ellipse), ellipse.centre, ellipse.radii) == (Ellipse, placed(350, 240), (100, 50))
    assert not only(75).picture  # nothing shows if it has no width


def test_fills():
    plain, solid, outline, pattern, _, lined, opposite = (only(number).shapes[0] for number in range(28, 35))
    assert isinstance(plain, Line) and isinstance(outline, Line)
    assert (solid.fill.cover, solid.fill.dots, solid.pen) == (1, (), None)
    assert (pattern.fill.dots, pattern.pen) == ((0x80,) * 8, None)
    assert lined.fill == pattern.fill and lined.pen
    assert opposite.fill.dots == (0x7F,) * 8
    # The user added a dot to the first row of pattern 1, but this one has the second.
    edited = Document.parse((FINE / "DIAGRAM#.082").read_bytes())
    assert tables.patterns(edited)[1] == bytes.fromhex("9080808080808080")
    assert isinstance(only(78).shapes[0], Area)


def test_text():
    small, large = only(59).shapes[0], only(60).shapes[0]
    assert (small.text, small.font, small.height) == ("HELLO", "5x7", 7)
    assert (large.text, large.font, large.height) == ("HELLO", "8x14", 10)
    assert [item.shapes[0].text for item in fine(61).objects] == ["AB", "CDEF"]
    assert [item.visible for item in fine(62).objects] == [True, False]


@pytest.mark.parametrize(
    ("number", "wide", "high"),
    [(39, "200", "100"), (40, "20.0", "10.0"), (41, "16'8\"", "8'4\""), (42, "12 1/2", "6 1/4")],
)
def test_sizes(number, wide, high):
    children = only(number).children
    assert [child.drawn[0].text for child in children] == [high, wide]
    assert all(isinstance(child.shapes[0], Dimension) for child in children)
    assert not only(43).children


def test_sizes_are_cut_short():
    assert sizes.written(172.9, raw.WHOLE) == "172"
    assert sizes.written(7, raw.SIXTEENTHS) == "7/16"
    assert sizes.written(32, raw.SIXTEENTHS) == "2"
    assert (sizes.written(36, raw.FEET), sizes.written(7, raw.FEET)) == ("3'", '7"')


def test_units():
    assert [(fine(number).unit, only(number).shapes[0].points[1][0]) for number in (28, 40, 41, 42)] == [
        ("", 98),
        ("", near(9.8)),
        ("in", 98),
        ("in", 98 / 16),
    ]


def test_groups():
    assert [len(group.members) for group in fine(83).groups] == [2, 2]
    assert [len(group.members) for group in fine(65).groups] == [4]
    assert not fine(63).groups


def test_boxes_and_views():
    drawing = fine(38)
    box = drawing.objects[0].shapes[0]
    assert isinstance(box, Mesh)
    assert {point[2] for point in box.points} == {-70, 70}
    assert [view.name for view in drawing.views.values()] == ["3D", "front", "side", "top"]
    assert not fine(28).views


# The DXF files.


def entities(path):
    """The lines of a DXF file from the program, and the middles of its circles."""
    lines = path.read_text("cp437").splitlines()
    pairs = list(zip(map(str.strip, lines[::2]), map(str.strip, lines[1::2]), strict=False))
    found = []
    for code, value in pairs:
        if code == "0":
            found.append((value, {}))
        elif found:
            found[-1][1].setdefault(code, value)
    return found


def ends(entity):
    return [tuple(float(entity[code + side]) for code in "123"[:2]) for side in "01"]


# Those with nothing turned. The program's DXF turns things about another point than its screen does.
FLAT = [1, 2, 10, 14, 16, 17, 18, 28, 36, 63, 66, 67, 68, 71, 73, 74, 38]


@pytest.mark.parametrize("number", FLAT)
def test_the_programs_own_dxf(number):
    """Every end of a line in the DXF file is at the same distance from the others as it is here."""
    theirs = set()
    for kind, codes in entities(FINE / f"D{number:03}.DXF"):
        if kind in ("LINE", "VERTEX", "POINT"):
            theirs |= {(float(codes["10"]), float(codes["20"]))}
            if "11" in codes:
                theirs.add((float(codes["11"]), float(codes["21"])))
    drawing = fine(number)
    ours = set()
    for found in drawing.walk():
        turn = drawing.views[found.view].turn if found.view else None
        shape = found.shape
        for point in shape.points:
            ours.add((turn.point(point) if turn else point)[:2])
    assert theirs
    left, low = (min(place[axis] for place in theirs) - min(place[axis] for place in ours) for axis in (0, 1))
    for one, other in (
        (theirs, {(x + left, y + low) for x, y in ours}),
        ({(x + left, y + low) for x, y in ours}, theirs),
    ):
        assert all(min(math.dist(a, b) for b in other) < 1.5 for a in one)


# Damage.


def test_files_that_are_cut_short():
    data = (DATA / "DIAGRAM#.018").read_bytes()
    counts = set()
    for length in range(len(data)):
        if not microcad.accepts(data[:length]):
            continue
        with pytest.raises(FormatError):
            microcad.read(data[:length])
        drawing = microcad.read(data[:length], tolerant=True)
        assert drawing.problem
        counts.add(len(drawing.objects))
    assert counts == {1, 2, 3, 4}


def test_damaged_files():
    data = (DATA / "DIAGRAM#.007").read_bytes()
    for place in range(len(data)):
        for value in (0, 0x7F, 0xFF):
            wrong = data[:place] + bytes([value]) + data[place + 1 :]
            try:
                drawing = microcad.read(wrong, tolerant=True)
            except FormatError:
                continue
            assert drawing.objects or place < raw.VIEW.size + 2 + raw.RECORD.size


def test_a_text_without_letters():
    data = bytearray((FINE / "DIAGRAM#.059").read_bytes())
    struct.pack_into("<h", data, raw.VIEW.size + 2 + 12, 500)
    with pytest.raises(FormatError):
        microcad.read(bytes(data))
    (item,) = microcad.read(bytes(data), tolerant=True).objects
    assert not item.shapes


def test_every_text_is_in_a_font_that_is_known():
    texts = [shape for path in DIAGRAMS for item in oldcad.read(path).everything() for shape in item.shapes]
    assert {shape.font for shape in texts if isinstance(shape, Text)} == {"5x7", "8x14"}
