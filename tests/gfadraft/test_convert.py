"""What's read from GFA-Draft's files, against what was typed or clicked when they were drawn."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats import gfadraft
from oldcad.formats.gfadraft import document as raw
from oldcad.formats.gfadraft.document import Document
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Lines, Marker, Text
from oldcad.shared import dimensions

DATA = Path(__file__).parents[1] / "data"
LATER, PLUS, FIRST = (DATA / name for name in ("gfa-draft", "gfa-draft-plus-15e", "gfa-draft-20-fr"))
ENDINGS = ".sym", ".000", ".001", ""
FILES = sorted(
    path
    for folder in (LATER, PLUS, FIRST)
    for path in folder.rglob("*")
    if path.is_file() and path.suffix.lower() in ENDINGS
)


def near(value, off=0.011):
    """About the same, as the program only has 48 places in a millimetre."""
    return pytest.approx(value, abs=off)


def read(folder, name):
    return oldcad.read(folder / (name if folder == FIRST or "." in name else f"{name}.000"))


def shapes(folder, name, kind=None):
    found = [shape for item in read(folder, name).everything() for shape in item.shapes]
    return [shape for shape in found if kind is None or isinstance(shape, kind)]


def one(folder, name, kind=None):
    (shape,) = shapes(folder, name, kind)
    return shape


@pytest.mark.parametrize("path", FILES, ids=lambda path: f"{path.parts[-3][-5:]}-{path.parent.name}-{path.stem}")
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["gfadraft"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert gfadraft.write(drawing) == (data, []) or drawing.source.levels
    # The older programs fill their files up with whatever there was.
    assert data.startswith(Document.parse(data).to_bytes()[6:].rstrip(b"\0"), 6)


def test_there_are_files():
    kinds = [Document.parse(path.read_bytes()).kind for path in FILES]
    assert len(FILES) > 310 and {*kinds} == {*raw.PROGRAMS.values()}


@pytest.mark.parametrize("folder", [LATER, PLUS])
def test_lines(folder):
    assert one(folder, "fine/LBASE").points == [(20, 20), (80, 40)]
    assert one(folder, "fine/FAR").points == [(0, 0), (1000, 700)]
    first, second = shapes(folder, "fine/CROSS", Line)
    assert (first.points, second.points) == ([(20, 30), (80, 30)], [(50, 10), (50, 50)])


def test_lines_below_0_in_the_first_program():
    assert min(value for shape in shapes(FIRST, "fine/INEG", Line) for point in shape.points for value in point) < 0


def test_widths_and_types_of_line():
    assert [one(folder, "fine/W09").pen.width for folder in (LATER, PLUS)] == [0.9, 0.9]
    assert one(FIRST, "fine/WID45").pen.width == 4.5
    assert one(LATER, "fine/LBASE").pen.width == 0
    later = [one(LATER, f"fine/{name}").pen.dots for name in ("LONG", "SHORT", "CHAIN")]
    assert later == [one(FIRST, name).pen.dots for name in ("DASH3", "DASH2", "DASHDOT")]
    assert one(PLUS, "DASH").pen.dots == later[1]
    assert read(LATER, "fine/CODE8").objects[0].attributes["line code"].value == 8


def test_circles():
    circle = one(LATER, "fine/CIRCLE", Arc)
    assert (circle.centre, circle.radius, circle.end - circle.start) == ((60, 50), near(20), math.tau)
    (item,) = read(LATER, "fine/CIRCLE").objects
    assert (item.word, len(item.drawn[0].points), item.exact) == ("circle", 36, True)
    for folder, centre, radius in ((PLUS, (50, 40), 20), (FIRST, (40, 50), 8)):
        circle = one(folder, "CIRCLE", Arc)
        assert circle.radius == near(radius, 0.02) and math.dist(circle.centre, centre) < 0.03
    assert len(one(LATER, "fine/HEXAGON", Line).points) == 6


def test_arcs_start_where_they_should():
    for name in ("fine/ARC3PT", "fine/ARCREV", "fine/ARC0DEG", "fine/SEGMENT"):
        (item,) = read(LATER, name).objects
        (arc,), (line,) = item.shapes, item.drawn
        ends = [
            (arc.centre[0] + arc.radius * math.cos(way), arc.centre[1] + arc.radius * math.sin(way))
            for way in (arc.start, arc.end)
        ]
        for end, point in zip(ends, sorted((line.points[0], line.points[-1]), key=lambda p: math.dist(p, ends[0]))):
            assert end == (near(point[0], 0.03), near(point[1], 0.03))


def test_ellipses():
    for folder, name in ((LATER, "fine/ELLIPSE"), (PLUS, "OVAL"), (FIRST, "ELLIPSE")):
        oval = one(folder, name, Ellipse)
        assert oval.radii[0] > oval.radii[1] * 1.3
    tall = one(LATER, "fine/ELLTALL", Ellipse)
    assert tall.radii[1] > tall.radii[0]


def test_hatchings_are_one_thing():
    for folder, name in ((LATER, "fine/HATCH"), (PLUS, "HATCHED"), (FIRST, "fine/HAT45")):
        item = read(folder, name).objects[1]
        assert item.word == "hatching" and len(item.shapes[0].lines) > 10
    angles = {
        round(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 180)
        for a, b in one(LATER, "fine/HATCH", Lines).lines
        if math.dist(a, b) > 5
    }
    assert angles == {45}


@pytest.mark.parametrize(
    ("folder", "name", "said", "size", "turn"),
    [
        (LATER, "fine/TXT", "cad 313", 5, 0),
        (LATER, "fine/TXT35", "cad 313", 3.5, 0),
        (LATER, "fine/TXTR90", "cad 313", 5, 90),
        (LATER, "fine/TXTTYPED", "AaBbZz 0123456789", 5, 0),
        (PLUS, "fine/TBASE", "cad 15E", 1.75, 0),
        (PLUS, "fine/TR90", "cad 15E", 1.75, 90),
        (PLUS, "fine/TR180", "cad 15E", 1.75, 180),
        (PLUS, "fine/TR270", "cad 15E", 1.75, 270),
        (PLUS, "fine/TSET3", "cad 15E", 1.75, 0),
        (PLUS, "fine/TACC", "αβΓπΣσΦΘΩδ∮ϕ", 1.75, 0),
        (FIRST, "TEXT", "ABC abc 123", 3, 0),
        (FIRST, "fine/TXTSPC", "A B  C   D", 3, 0),
        (FIRST, "fine/TXTR270", "AB", 3, 270),
    ],
)
def test_texts(folder, name, said, size, turn):
    text = one(folder, name, Text)
    assert (text.text, text.height, math.degrees(text.angle)) == (said, size, near(turn))


def test_how_texts_look():
    assert one(PLUS, "fine/TREFL", Text).mirrored and one(LATER, "fine/TXTMIR", Text).mirrored
    assert one(PLUS, "fine/TSET2", Text).bold and not one(PLUS, "fine/TBASE", Text).bold
    heights = [shape.height for shape in shapes(PLUS, "fine/TSIZES", Text)]
    assert heights == [1.25, 1.75, 2.5, 3.5, 5, 7, 10, 14]
    assert [shape.height for shape in shapes(LATER, "fine/TXTSIZES", Text)] == [1.5, 2.5, 3.5, 5, 7, 10, 14, 20]


def test_sizes_are_in_the_other_file():
    path = PLUS / "fine/TBASE.000"
    settings = path.with_suffix(".INF").read_bytes()
    assert settings.count(b"1.750") == 1
    settings = settings.replace(b"1.750", b"6.000")
    drawing = gfadraft.read(path.read_bytes(), beside=lambda name: settings if name == "*.inf" else None)
    assert drawing.objects[0].shapes[0].height == 6


@pytest.mark.parametrize(
    ("folder", "name", "said", "long"),
    [
        (LATER, "fine/DIMH", "60.0", 60),
        (LATER, "fine/DIMVERT", "30.0", 30),
        (LATER, "fine/DIMCROSS", "60.0", 60),
        (LATER, "fine/DIMNONE", "60.0", 60),
        (PLUS, "fine/DBASE", "60", 60),
        (PLUS, "fine/DCROSS", "60", 60),
        (PLUS, "fine/DNONE", "60", 60),
        (FIRST, "fine/DIMARR", "40", 40),
        (FIRST, "fine/DIMTIR", "40", 40),
        (FIRST, "fine/DIMVERT", "25.0", 25),
    ],
)
def test_dimensions(folder, name, said, long):
    (item,) = [item for item in read(folder, name).objects if isinstance(item.shapes[0], Dimension)]
    (shape,) = item.shapes
    assert (shape.text, dimensions.wording(item.drawn)) == (said, said)
    assert dimensions.measure_of(shape).value == near(long, 0.05)
    look = dimensions.look_of(item, 3)
    kind = "slash" if name[5:] in ("DIMCROSS", "DCROSS", "DIMTIR") else "" if "NONE" in name else "arrow"
    assert look.heads[0][0] == look.heads[1][0] == kind


def test_symbols_are_groups():
    drawing = read(PLUS, "fine/SYMNEST")
    (outer,) = drawing.objects
    assert outer.word == "symbol" and outer.name.endswith(".SYM")
    assert any(child.word == "symbol" for child in outer.children)
    (flag,) = oldcad.read(LATER / "fine/FLAG.SYM").objects
    assert flag.name == "FLAG.SYM" and flag.children


def test_guide_lines_are_marks():
    for folder in (LATER, PLUS):
        (mark,) = shapes(folder, "fine/GUIDEX", Marker)
        assert mark.kind == "guide line" and mark.points[0][1] == mark.points[1][1]


def test_levels_are_in_files_of_their_own():
    for folder, name in ((LATER, "STACK"), (PLUS, "LEV")):
        drawing = read(folder, name)
        assert {item.layer for item in drawing.objects} == {1, 2} and len(drawing.source.levels) == 1
        alone = oldcad.read((folder / f"{name}.000").read_bytes())
        assert {item.layer for item in alone.objects} == {1}
        assert len(read(folder, f"{name}.001").layers) == 1


def test_damaged_files():
    data = (LATER / "fine/MIX.000").read_bytes()
    with pytest.raises(FormatError):
        gfadraft.read(data[:600])
    drawing = gfadraft.read(data[:600], tolerant=True)
    assert drawing.problem and drawing.objects
    for wrong in (b"", b"\0", bytes(6), bytes(512), b"\0\4" + bytes(510)):
        with pytest.raises(UnknownFormat):
            gfadraft.read(wrong)


def test_nonsense_does_not_stop_a_tolerant_reader():
    dice = random.Random(313)
    for path in FILES[::12]:
        data = bytearray(path.read_bytes())
        for _ in range(6):
            data[dice.randrange(6, len(data)) if len(data) > 6 else 0] = dice.randrange(256)
        if gfadraft.accepts(bytes(data)):
            gfadraft.read(bytes(data), tolerant=True)
