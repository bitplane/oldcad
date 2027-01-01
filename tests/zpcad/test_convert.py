"""What the reader makes of drawings that ZPCAD saved, against its own listings and the numbers they were drawn with."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad import FormatError
from oldcad.formats import zpcad
from oldcad.formats.zpcad import document as raw
from oldcad.model.shapes import Arc, Ellipse, Line, Lines, Marker, Text
from oldcad.shared import lettering

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "zpcad-atari"
FILES = sorted(MINE.rglob("*.[Zz][Nn][Gg]"))
LISTED = [path for path in FILES if path.with_suffix(".TXT").exists()]
NUMBER = re.compile(r"-?\d+\.\d+")
WORDS = {"Line": "line", "Ellarc": "arc", "Text": "text", "Shade": "hatching", "Detail": "detail"}


def read(name):
    return oldcad.read(MINE / f"{name}.ZNG")


def shapes(name):
    return [shape for item in read(name).everything() for shape in item.shapes]


def listing(path):
    """The kind, layer, pen, type, letters and numbers of everything that the program lists."""
    found = []
    for line in path.read_bytes().decode("latin1").splitlines():
        start = re.match(r" *(\w+) plane +(S?\d+), pen +(\d+), typ +(\d+)", line)
        if start:
            layer = int(start[2].replace("S", "")) + 20 * start[2].startswith("S")
            found.append((WORDS[start[1]], layer, int(start[3]), int(start[4]), [], []))
        elif found and ">>" in line:
            found[-1][4].append(line.split(">>")[1].split("<<")[0])
        elif found:
            # The last number in a text is that of its font.
            found[-1][5].extend(float(number) for number in NUMBER.findall(line))
    return found


def theirs_of(entry):
    """The numbers in a listing, with the ways that the program has of saying the same put together."""
    kind, layer, pen, style, _, numbers = entry
    if kind == "arc":
        x, y, across, up, turn, start, end = numbers
        if across == up:
            start, end, turn = start + turn, end + turn, 0
        whole = math.isclose(numbers[5], numbers[6])
        numbers = [x, y, across, up, turn, *((0, 0) if whole else (start % math.tau, end % math.tau))]
    return kind, layer, pen, style, tuple(round(number, 3) + 0.0 for number in numbers)


def ours_of(item, drawing):
    (shape,) = item.shapes
    layer = item.layer
    pen = getattr(shape, "pen", None)
    look = (pen.colour.number + 1, item.source.style + 1) if pen else (1, 1)
    if isinstance(shape, Line):
        numbers = [value for point in shape.points for value in point]
    elif isinstance(shape, Lines):
        numbers = [value for points in shape.lines for point in points for value in point]
    elif isinstance(shape, (Arc, Ellipse)):
        radii = (shape.radius,) * 2 if isinstance(shape, Arc) else shape.radii
        whole = math.isclose(shape.end - shape.start, math.tau)
        ends = (0, 0) if whole else (shape.start % math.tau, shape.end % math.tau)
        numbers = [*shape.centre, *radii, getattr(shape, "angle", 0), *ends]
    elif isinstance(shape, Text):
        numbers = [*shape.position, *item.source.numbers[2:]]
        assert shape.height == abs(numbers[2]) and shape.angle == numbers[4]
    else:
        numbers = [value for point in reversed(shape.points) for value in point]
    return item.kind, layer, *look, tuple(round(number, 3) + 0.0 for number in numbers)


@pytest.mark.parametrize("path", LISTED, ids=lambda path: path.stem)
def test_same_as_the_listing(path):
    drawing = oldcad.read(path)
    ours = [ours_of(item, drawing) for item in drawing.everything() if item.shapes and item.kind != "point"]
    theirs = listing(path.with_suffix(".TXT"))
    assert sorted(ours) == sorted(map(theirs_of, theirs))
    said = [shape.text for item in drawing.everything() for shape in item.shapes if isinstance(shape, Text)]
    if path.stem != "TXTUML":
        assert sorted(said) == sorted(text for entry in theirs for text in entry[4])


def test_every_kind_was_listed():
    kinds = {entry[0] for path in LISTED for entry in listing(path.with_suffix(".TXT"))}
    assert kinds == set(WORDS.values()) and len(LISTED) > 80


def test_typed_numbers():
    assert shapes("POINT") == [Marker("point", [(-300, 100)]), Marker("point", [(300, -100)])]
    (arc,) = shapes("ARC")
    assert (arc.centre, arc.radius, arc.start) == ((0, 0), 250, 0) and arc.end == pytest.approx(1.5708)
    (ellipse,) = shapes("ELLROT")
    assert (ellipse.radii, ellipse.angle) == ((400, 200), pytest.approx(0.5236))
    assert ellipse.end - ellipse.start == math.tau
    big, small = (shapes(f"fine/{name}")[0].points for name in ("NUMBIG", "NUMSMALL"))
    assert big[0] == pytest.approx((-100000, -50000)) and small[1] == pytest.approx((0.4, 0.2), abs=1e-6)


def test_texts():
    (plain,), (slanted,), (wide,) = shapes("TEXT"), shapes("TEXTSL"), shapes("fine/TXTWIDE")
    assert (plain.text, plain.height, plain.slant, plain.font) == ("ZPCAD TEST 123", 60, 0, "ZPCAD Isonorm")
    assert slanted.slant == pytest.approx(math.pi / 2 - 1.2)
    assert wide.length == pytest.approx(shapes("fine/TXTBASE")[0].length / 2)
    assert shapes("fine/TXTUML")[0].text == "ÄÖÜäöüß"
    fonts = [shapes(f"fine/TXTSET{letter}")[0].font for letter in "BCE"]
    assert fonts == ["ZPCAD Roman", "ZPCAD Gothic", "ZPCAD Greek"]
    first, copy = shapes("fine/MIRTXT")
    assert not first.mirrored and copy.mirrored and copy.slant == 0
    # The copy is the other way round, over the line in the middle.
    places = [
        sorted((round(abs(x), 3), round(y, 3)) for points in lettering.lines(text).lines for x, y in points)
        for text in (first, copy)
    ]
    assert places[0] == places[1]


@pytest.mark.parametrize(
    ("name", "kinds"),
    [
        ("fine/UGMIX", ["line", "arc", "text"]),
        ("fine/GRMIX", [["text", "line", "arc"]]),
        ("fine/GRTWO", [["line", "line"], ["line", "line"]]),
        ("fine/GRSHADE2", [["hatching", "hatching"]]),
        ("fine/GRSHADE", [["hatching"] + ["line"] * 4]),
        ("fine/GRDET", [["line", "detail"]]),
        ("fine/ORDERLC", ["line", "arc"]),
        ("fine/ORDERCL", ["arc", "line"]),
    ],
)
def test_groups_and_order(name, kinds):
    found = [[child.kind for child in item.children] or item.kind for item in read(name).objects]
    assert found == kinds


def test_details():
    (outer,) = read("fine/DETNEST").objects
    (inner,) = outer.children
    assert outer.shapes[0].points == [(-300, -200), (300, -200), (300, 200)]
    assert inner.kind == "detail" and inner.shapes[0].points[0] == (-200, -100)
    (detail,) = [item for item in read("DETAIL").objects if item.kind == "detail"]
    assert [(child.kind, child.shapes[0].radius) for child in detail.children] == [("arc", 100)]


def test_layers():
    assert {number: layer.name for number, layer in read("fine/SHPL2").layers.items()} == {1: "", 22: "S2"}
    assert set(read("fine/CURPL3").layers) == {1, 4}


def test_a_line_type_is_only_for_the_plotter():
    (line,) = read("TYPE2").objects
    assert line.shapes[0].pen.dashes == (2.5, 2.5) and line.shapes[0].pen.on_paper
    assert not line.drawn[0].pen.dashes


def test_attributes_that_were_never_set():
    """The program leaves whatever was in its memory there."""
    lines = [item for item in read("TRIM").objects if item.kind == "line" and item.source.look > 0x1000]
    assert len(lines) == 5 and all(0 <= item.shapes[0].pen.colour.number < 8 for item in lines)


def test_only_its_own_files():
    """SuperCAD's drawings have the same ending."""
    assert all(oldcad.identify(path) == [oldcad.FORMATS["zpcad"]] for path in FILES)
    others = [path for path in DATA.rglob("*") if path.is_file() and MINE not in path.parents]
    for path in others:
        with path.open("rb") as file:
            assert not zpcad.accepts(file.read(300)), path


def test_damaged():
    data = (MINE / "fine" / "ALL.ZNG").read_bytes()
    whole = zpcad.read(data)
    assert len(list(whole.everything())) == 19
    most = 0
    for size in range(0, len(data), 7):
        with pytest.raises(FormatError):
            zpcad.read(data[:size])
        try:
            found = zpcad.read(data[:size], tolerant=True)
        except FormatError:
            continue
        assert found.problem and zpcad.write(found) == (data[:size], [])
        count = len(list(found.everything()))
        assert count >= most
        most = count
    assert most > 15


@pytest.mark.parametrize("value", [0, 1, 0x7F, 0xFF])
def test_any_wrong_byte(value):
    data = bytearray((MINE / "fine" / "GRSHADE.ZNG").read_bytes())
    for place in range(raw.SETTINGS, len(data)):
        was, data[place] = data[place], value
        try:
            found = zpcad.read(bytes(data), tolerant=True)
            assert zpcad.write(found)[0] == bytes(data)
        except FormatError:
            pass
        data[place] = was


def test_details_in_details():
    """A file can't have so many that reading it never ends."""
    start = (MINE / "fine" / "EMPTY.ZNG").read_bytes()
    deep = start[:-2] + b"\0d" + start[raw.SETTINGS + 2 : -2]
    with pytest.raises(FormatError):
        zpcad.read(deep + start[raw.SETTINGS : -2] * 2000)


def test_numbers():
    values = (1.5, -400, 0, 1e-30, 1 / 3, -math.pi, 1e30)
    assert raw.numbers(raw.pack(*values)) == values
    with pytest.raises(FormatError):
        raw.pack(1e39)
