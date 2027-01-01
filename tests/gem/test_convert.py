"""What's read from GEM metafiles, against what the notes beside the drawings say is in them."""

import math
import random
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import gem
from oldcad.formats.gem import tables
from oldcad.formats.gem.document import Document
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Outline, Reference, Text
from oldcad.shared import atari, raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "easy-draw-atari"
FINE = OURS / "fine"
OTHERS = {
    "beckercad-st/outputs/GEMFILE.GEM",
    "dynacadd-amiga/cradle/output/Cradle.GEM",
    "dynacadd-amiga/surfaces/SurfacesGEM.GEM",
    "dynacadd-atari/ferry-bell/BELL.GEM",
    "dynacadd-atari/plot-gem/PLT.GEM",
    "gfa-draft/RECT.GEM",
    "gfa-draft/nest-box-front/FRONT.GEM",
} | {path.relative_to(DATA).as_posix() for path in DATA.glob("free-dee-atari/fine/*.GEM")}
near = pytest.approx


def shapes(name):
    path = FINE / f"{name}.GEM"
    return oldcad.read(path if path.exists() else OURS / path.name).objects


def inches(*units):
    """Where a point of an Easy-Draw file is on a sheet of Letter paper, from its bottom left corner."""
    x, y = units
    return near(((x + 3640) / 910, (4550 - y) / 910), abs=1e-6)


def test_a_rectangle():
    drawing = oldcad.read(FINE / "RBASE.GEM")
    assert (drawing.program, drawing.unit, drawing.sheet.size) == ("Easy-Draw", "in", (203.2, 254))
    (item,) = drawing.objects
    (area,) = item.shapes
    assert isinstance(area, Area) and area.fill.colour.rgb == atari.WHITE and area.pen.colour.rgb == atari.BLACK
    corners = area.boundaries[0]
    assert {tuple(round(value, 6) for value in point) for point in corners} == {(1, 8.5), (2, 8.5), (2, 9), (1, 9)}


def test_lines():
    (line,) = shapes("LINE1")[0].shapes
    assert [line.points[0], line.points[1]] == [inches(-2730, -3640), inches(-1820, -3185)]
    (line,) = shapes("POLY")[0].drawn or shapes("POLY")[0].shapes
    points = [(-2730, -3640), (-1820, -3640), (-1820, -2730), (-910, -2730)]
    line = line.boundaries[0] if isinstance(line, Area) else line
    assert list(getattr(line, "points", line)) == [inches(*point) for point in points]
    (item,) = shapes("FREEHAND")
    edge = item.shapes[0]
    assert len(getattr(edge, "points", None) or edge.boundaries[0]) == 33


def test_ends_of_lines():
    ends = {"LARRST": ("arrow", ""), "LARREND": ("", "arrow"), "LINE1": ("", "")}
    assert {name: shapes(name)[0].shapes[0].ends for name in ends} == ends
    narrow, wide = (shapes(name)[0].shapes[0].end_sizes[1] for name in ("LARREND", "ARRWIDE"))
    assert wide > 2 * narrow > 0


def test_round_things():
    (circle,) = shapes("CIRCLE")[0].shapes
    edge = circle.boundaries[0]
    assert (edge.centre, edge.radius) == (inches(-910, -2730), near(0.5))
    (ellipse,) = shapes("ELLIPSE")[0].shapes
    assert ellipse.boundaries[0].radii == near((1, 0.5))
    (arc,) = shapes("ARC")[0].shapes
    assert isinstance(arc, Arc) and math.sin(arc.start) == near(-1) and arc.end - arc.start == near(math.pi / 2)
    (arc,) = shapes("EARC")[0].shapes
    assert isinstance(arc, Ellipse) and arc.radii == near((1, 0.5))
    (sector,) = shapes("PIE")[0].shapes
    wedge = sector.boundaries[0]
    assert isinstance(wedge, Outline) and wedge.parts[0].points[0] == inches(-910, -2730)
    assert shapes("PIE")[0].word == shapes("EPIE")[0].word == "sector"


@pytest.mark.parametrize(
    ("name", "style"), [("RFGREY", (2, 2)), ("RFBRICK", (2, 9)), ("RFWEAVE", (2, 16)), ("RFHATCH", (3, 1))]
)
def test_patterns(name, style):
    fill = shapes(name)[0].shapes[0].fill
    assert fill.dots == atari.DOTS[style] and fill.back.rgb == atari.WHITE


def test_fills():
    assert shapes("RFSOLID")[0].shapes[0].fill.colour.rgb == atari.BLACK
    assert shapes("RFCOL2")[0].shapes[0].fill.colour.number == 2
    assert shapes("TBRICK")[0].shapes[0].fill.back is None
    assert all(isinstance(shape, Line) for shape in shapes("RTRANSP")[0].shapes)
    assert shapes("RNOLINE")[0].shapes[0].pen is None
    shadow, box = shapes("RSHADOW")[0].shapes
    assert shadow.fill.colour.rgb == atari.BLACK and box.fill.colour.rgb == atari.WHITE


def test_the_users_own_pattern():
    """One dot in each of the first eight rows, going right by one each time."""
    dots = shapes("UPAT")[0].shapes[0].fill.dots
    assert dots == b"".join((0x8000 >> row).to_bytes(2, "big") if row < 8 else bytes(2) for row in range(16))


def test_line_styles():
    pens = [shapes(f"RLINE{number}")[0].shapes[0].pen for number in range(2, 7)]
    assert len({pen.dashes for pen in pens}) == 5 and all(pen.dashes for pen in pens)
    assert shapes("RCOLLN")[0].shapes[0].pen.colour.number == 2
    widths = [shapes(f"RWIDTH{number}")[0].shapes[0].pen.width * 910 for number in range(1, 5)]
    assert widths == near([23, 43, 63, 83])


def test_texts():
    (item,) = shapes("TEXT1")
    (text,) = item.shapes
    assert (item.word, text.text, text.font) == ("text", "ABC 123", "Swiss")
    assert text.height == near(7 / 72 * tables.CAPITALS, rel=0.02)
    assert shapes("TSIZE24")[0].shapes[0].height == near(24 / 72 * tables.CAPITALS, rel=0.02)
    assert shapes("TITALIC")[0].shapes[0].slant and shapes("TUNDER")[0].shapes[0].underlined
    assert shapes("TDUTCH")[0].shapes[0].font == "Dutch"
    assert shapes("TCOL2")[0].shapes[0].pen.colour.number == 2
    assert [line.text for line in shapes("TEXT2")[0].shapes] == ["ABC", "DEF"]


def test_groups():
    (outer,) = shapes("NEST")
    inner, alone = outer.children
    assert (outer.word, inner.word, len(inner.children)) == ("group", "group", 2)
    assert alone.word == "rectangle"
    assert [item.word for item in shapes("NESTEXPL")] == ["group", "rectangle"]
    assert len(shapes("GROUPED")[0].children) == 3


def test_how_many():
    assert len(shapes("MANY")) == 128
    assert not shapes("EMPTY") and not shapes("PIXEL")[1:]
    assert [item.word for item in shapes("MIX")] == ["rectangle", "line", "ellipse", "sector", "text"]


def test_a_placed_picture():
    (item,) = shapes("PLACED")
    (picture,) = item.shapes
    assert isinstance(picture, Reference) and picture.name.endswith("PIXEL.IMG") and picture.target is None


@pytest.mark.parametrize(
    ("name", "size"),
    [
        ("PLAND", (254, 203.2)),
        ("PLEGAL", (203.2, 330.2)),
        ("PLEGL", (330.2, 203.2)),
        ("PDBLP", (279.4, 431.8)),
        ("PDBLL", (431.8, 279.4)),
        ("PA4", (196, 284)),
        ("PA4L", (284, 196)),
        ("PA3P", (284, 420)),
        ("PA3L", (420, 284)),
        ("PB5P", (170, 246)),
        ("PB5L", (246, 170)),
    ],
)
def test_pages(name, size):
    drawing = oldcad.read(FINE / f"{name}.GEM")
    assert drawing.sheet.size == near(size)
    corners = drawing.objects[0].shapes[0].boundaries[0]
    # The same box, so the same number of units, on every page: 910 to an inch, or 36 to a millimetre.
    wide = max(x for x, _ in corners) - min(x for x, _ in corners)
    assert wide == near(1 if drawing.unit == "in" else 910 / 36, rel=1e-3)


@pytest.mark.parametrize("name", sorted(OTHERS))
def test_other_programs(name):
    drawing = oldcad.read(DATA / name)
    empty = Path(name).stem in {"empty", "point", "point-origin"}  # no lines, or one with a single point
    assert drawing.program == "GEM metafile" and not drawing.problem
    assert bool(drawing.objects) != empty


def test_an_upside_down_page():
    """DynaCADD's pages start at the other end, so its words would be upside down."""
    drawing = oldcad.read(DATA / "dynacadd-atari/ferry-bell/BELL.GEM")
    assert "upside down" in drawing.notes[0].text
    points = [point for item in drawing.objects for shape in item.shapes for point in getattr(shape, "points", [])]
    # The title is under the bell, and there's more room above it.
    assert min(y for _, y in points) < drawing.sheet.size[1] / 4


def test_what_is_a_metafile():
    """Every other file in the tests is something else."""
    known = {DATA / name for name in OTHERS}
    for path in DATA.rglob("*"):
        if path.is_file() and path.suffix != ".png" and path not in known:
            with path.open("rb") as file:
                assert gem.accepts(file.read()) == (OURS in path.parents and path.suffix == ".GEM"), path
    for name in OTHERS:
        data = (DATA / name).read_bytes()
        assert [reader for reader in oldcad.FORMATS.values() if reader.accepts(data)] == [oldcad.FORMATS["gem"]], name
    for path in OURS.rglob("*.GEM"):
        assert [reader for reader in oldcad.FORMATS.values() if reader.accepts(path.read_bytes())] == [
            oldcad.FORMATS["gem"]
        ]
    assert not gem.accepts(b"\xff\xff" + bytes(100))
    assert not gem.accepts(b"")


def test_other_byte_order():
    document = Document.parse((FINE / "MIX.GEM").read_bytes())
    document.big_endian = True
    drawing = gem.read(document.to_bytes())
    assert len(drawing.objects) == 5


def test_damage():
    chance = random.Random(1)
    for path in (OURS / "EGGLABEL.GEM", FINE / "MIX.GEM", FINE / "NEST.GEM", DATA / "dynacadd-atari/plot-gem/PLT.GEM"):
        data = path.read_bytes()[:6000]
        for turn in range(120):
            broken = bytearray(data)
            for _ in range(chance.choice((1, 4, 30))):
                broken[chance.randrange(len(data))] = chance.randrange(256)
            if turn % 3 == 0:
                del broken[chance.randrange(len(data)) :]
            broken = bytes(broken)
            for tolerant in (False, True):
                try:
                    drawing = gem.read(broken, tolerant)
                except oldcad.FormatError:
                    continue
                sum(1 for _ in drawing.walk())
                try:
                    gem.write(drawing)
                except oldcad.FormatError:
                    continue
                if turn % 10 == 0:
                    raster.draw(drawing, (100, 100))


def test_a_file_that_is_cut_short():
    data = (OURS / "EGGLABEL.GEM").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        gem.read(data[:800])
    drawing = gem.read(data[:800], tolerant=True)
    assert drawing.objects and "cut short" in drawing.problem


def test_a_call_that_says_it_is_long():
    data = (FINE / "EMPTY.GEM").read_bytes()[:-2] + struct.pack("<4H", 6, 65535, 65535, 0) + bytes(4000)
    tracemalloc.start()
    with pytest.raises(oldcad.FormatError):
        gem.read(data)
    assert tracemalloc.get_traced_memory()[1] < 5e6
    tracemalloc.stop()


def test_groups_without_end():
    """Each group holds the one before it, which mustn't run out of stack."""
    document = Document.parse((FINE / "GROUP2.GEM").read_bytes())
    group = next(record for record in document.records if record.extra == 151)
    document.records += [type(group)(5, (), (151, 1), 99)] * 20000
    drawing = gem.read(document.to_bytes())
    sum(1 for _ in drawing.walk())
    gem.write(drawing)


def test_words_are_texts():
    words = [shape.text for item in shapes("EGGLABEL") for shape in item.shapes if isinstance(shape, Text)]
    assert sorted(words) == ["FARM EGGS", "ONE DOZEN", "PACKED ON", "PLEASE RETURN CARTON"]
