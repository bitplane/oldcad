"""Test drawings from ARCADE, against the numbers that were typed for them and what its screen shows."""

import math
import shutil
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import arcade, supercad
from oldcad.formats.arcade import document as raw
from oldcad.formats.arcade import tables
from oldcad.formats.arcade.document import Document, Layer, Record
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Text
from oldcad.shared import atari

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "arcade-atari"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix in (".BID", ".ZNG", ".SMD"))
near = pytest.approx


def shapes(name):
    return [shape for item in oldcad.read(MINE / name).objects for shape in item.shapes]


def fine(name):
    (shape,) = shapes(f"fine/{name}.BID")
    return shape


def places(points, high=27.94):
    """Points as the lists of test drawings have them, in centimetres from the top left."""
    return [(round(x / 10, 3), round(high - y / 10, 3)) for x, y in points]


def record(kind, *places, pattern=0, style=1, weight=1, paint=3, mode=1):
    return Record(kind, (0, 0, 0, 0), (0, pattern, style, weight, 0, paint, mode, 0, 0, *places))


def bid(*records):
    return Document(raw.LAYER, {1: Layer(list(records))}).to_bytes()


@pytest.mark.parametrize("path", FILES, ids=lambda path: f"{path.parent.name}-{path.name}")
def test_every_file_is_read_whole(path):
    data = path.read_bytes()
    found = Document.parse(data)
    assert (found.problem, found.damaged) == ("", b"")
    assert found.to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["arcade"]]
    records = [record for layer in found.layers.values() for record in layer.records]
    records += [record for symbol in (found.library.symbols if found.library else []) for record in symbol.records]
    assert all(record.known for record in records)
    assert not any(layer.rest for layer in found.layers.values())
    assert arcade.write(oldcad.read(path)) == (data, [])


def test_each_program_has_its_own_files():
    """SuperCAD's files have the same names, and nothing else is taken for one of these."""
    others = [path for path in DATA.rglob("*") if path.is_file() and MINE not in path.parents]
    assert len(others) > 1000
    assert [path for path in others if arcade.accepts(path.read_bytes())] == []
    assert not any(supercad.accepts(path.read_bytes()) for path in FILES)
    assert not any(map(arcade.accepts, (b"", b"\0" * 24, b"\0" * 800, b"\xff" * 800, bytes(range(256)))))


@pytest.mark.parametrize(
    "name, points",
    [
        ("LINE.BID", [(2, 2), (10, 2)]),
        ("RECT.BID", [(2, 4), (8, 4), (8, 8), (2, 8)]),
        ("ORTHO.BID", [(10, 4), (16, 4), (16, 8), (10, 8)]),
        ("fine/LTOOL1.BID", [(2, 4), (10, 7)]),
        ("fine/TRI.BID", [(2, 4), (8, 4), (8, 7.9)]),
        ("fine/TINY.BID", [(2, 4), (2.1, 4), (2.1, 4.1), (2, 4.1)]),
        ("fine/BIG.BID", [(0.1, 0.1), (28, 0.1), (28, 16), (0.1, 16)]),
        ("fine/MOVED.BID", [(12, 8), (18, 8), (18, 12), (12, 12)]),
    ],
)
def test_corners(name, points):
    (shape,) = shapes(name)
    assert places(shape.points if isinstance(shape, Line) else shape.boundaries[0]) == points


@pytest.mark.parametrize(
    "name, centre, radii, angles",
    [
        ("CIRCLE.BID", (10, 8), (3, 3), (0, 360)),
        ("ELLIPSE.BID", (10, 8), (4, 2), (0, 360)),
        ("QUARTER.BID", (8, 10), (6, 4), (180, 270)),
        ("fine/CARCA.BID", (10, 8), (2, 2), (135, 360)),
        ("fine/CARCB.BID", (10, 8), (2, 2), (210, 435)),
        ("fine/EARCA.BID", (10, 8), (4, 1), (135, 285)),
        ("fine/QTR1.BID", (8, 8), (6, 4), (90, 180)),
        ("fine/QTR2.BID", (2, 4), (6, 4), (270, 360)),
    ],
)
def test_round_shapes(name, centre, radii, angles):
    (shape,) = shapes(name)
    edge = shape.boundaries[0]
    if angles != (0, 360):
        edge = edge.parts[1]  # of a slice
    found = (edge.radius,) * 2 if isinstance(edge, Arc) else edge.radii
    assert places([edge.centre]) == [centre] and found == near([10 * radius for radius in radii])
    assert [math.degrees(edge.start), math.degrees(edge.end)] == near(angles)


def test_looks():
    plain = fine("RBASE")
    assert plain.fill == tables.fill(atari.NO_DOTS) and plain.pen.weight == 1 and plain.pen.dots == ()
    assert [fine(name).fill for name in ("RPAT02", "RPAT09", "RPAT36")] == [tables.fill(n) for n in (9, 8, 35)]
    assert [fine(name).pen.weight for name in ("RWIDTH2", "RWIDTH5")] == [3, 9]
    assert [fine(name).pen.dots for name in ("RLINE3", "RLINE6")] == [tables.STYLES[3], tables.STYLES[6]]
    assert isinstance(fine("RNOFILL"), Line) and isinstance(fine("RTRANS"), Line) and isinstance(fine("RBRNOFIL"), Line)
    assert fine("RBRNOOUT").pen is None
    assert fine("RREVERS").fill == tables.fill(atari.ALL_DOTS)


def test_a_pattern_turns_with_its_object():
    level, upright = fine("HATCH").fill.dots, fine("HATCHROT").fill.dots
    assert [row for row in struct.unpack(">16H", level) if row] == [0xFFFF]
    assert len({*struct.unpack(">16H", upright)}) == 1
    brick = tables.fill(9).dots
    assert tables.turned(brick, 4) == brick != tables.turned(brick, 2) != tables.turned(brick, 1)


@pytest.mark.parametrize(
    "name, said, place, height, angle, slant",
    [
        ("TEXT.BID", "Pla 13", (2, 2), 2, 0, 0),
        ("TEXTBIG.BID", "Pla 13", (2, 2), 6, 0, 0),
        ("fine/TBASE.BID", "AB1", (4, 5), 5, 0, 0),
        ("fine/TSLANT.BID", "AB1", (4, 5), 5, 0, 5),
        ("fine/TANGLE.BID", "AB1", (4, 5), 5, 5, 0),
        ("fine/T90.BID", "TURN", (4, 5), 2, 90, 0),
        ("fine/UMLAUT.BID", "äöü- ÄÖÜ", (4, 5), 5, 0, 0),
    ],
)
def test_texts(name, said, place, height, angle, slant):
    (text,) = shapes(name)
    assert isinstance(text, Text) and text.text == said and places([text.position]) == [place]
    # The height has room for what goes over and under the line, as a capital is three quarters of it.
    assert text.height == near(0.75 * height)
    assert (math.degrees(text.angle), math.degrees(text.slant)) == near((angle, slant))
    assert fine("TTHICK").pen.weight == 2


def test_groups():
    (group,) = oldcad.read(MINE / "fine/GROUP.BID").objects
    assert group.word == "group" and [child.word for child in group.children] == ["rectangle"] * 2
    assert places(group.children[1].shapes[0].boundaries[0])[0] == (13, 4)
    assert len(oldcad.read(MINE / "fine/UNGROUP.BID").objects) == 2
    # Symbols are groups as well.
    plan = oldcad.read(MINE / "WIRES.BID")
    assert sum(item.word == "group" for item in plan.objects) == 10
    assert sum(len(item.children) for item in plan.objects) == 26


def test_groups_in_groups():
    """The program opens and shows one of these, though it's ours."""
    line = record(raw.LINE, 0, 0, 100, 100)
    inner = Record(raw.GROUP, (0,) * 4, (1, raw.GROUP_SIZE + 2 * line.words, 2, 0, 0))
    outer = Record(raw.GROUP, (0,) * 4, (0, 2 * raw.GROUP_SIZE + 3 * line.words, 2, 0, 0))
    found = arcade.read(bid(outer, inner, line, line, line, line)).objects
    assert [len(item.children) for item in found] == [2, 0]
    assert [len(item.children) for item in found[0].children] == [2, 0]


def test_drawings_have_their_layers_in_other_files(tmp_path):
    drawing = oldcad.read(MINE / "fine/LAY6.ZNG")
    assert {number: layer.name for number, layer in drawing.layers.items()} == {1: "L61.BID", 6: "L66.BID"}
    assert [(item.layer, item.word) for item in drawing.objects] == [(1, "rectangle"), (6, "arc")]
    hidden = oldcad.read(MINE / "fine/LAYHID.ZNG")
    assert [layer.visible for layer in hidden.layers.values()] == [True, False]
    shutil.copy(MINE / "fine/LAY2.ZNG", tmp_path)
    shutil.copy(MINE / "fine/L1.BID", tmp_path / "l1.bid")
    alone = oldcad.read(tmp_path / "LAY2.ZNG")
    assert len(alone.objects) == 1 and [note.text for note in alone.notes] == [
        "The layer L2.BID is in another file, which wasn't found"
    ]
    assert arcade.write(alone)[0] == (MINE / "fine/LAY2.ZNG").read_bytes()


def test_layers_can_be_in_a_folder_beside_the_drawings(tmp_path):
    """The program comes with its drawings like that, and each says which folder it was. These say C:\\ARCADE\\T."""
    for name in ("zeich", "t"):
        (tmp_path / name).mkdir()
    shutil.copy(MINE / "fine/LAY2.ZNG", tmp_path / "zeich")
    shutil.copy(MINE / "fine/L1.BID", tmp_path / "t")
    shutil.copy(MINE / "fine/L2.BID", tmp_path / "t")
    drawing = oldcad.read(tmp_path / "zeich/LAY2.ZNG")
    assert len(drawing.objects) == 2 and drawing.notes == []


def test_a_layer_has_to_be_as_long_as_the_drawing_says(tmp_path):
    """The program only says that there was an error, and opens nothing."""
    for name in ("LAY2.ZNG", "L1.BID"):
        shutil.copy(MINE / "fine" / name, tmp_path)
    shutil.copy(MINE / "fine/L1.BID", tmp_path / "L2.BID")
    assert any("isn't as long" in note.text for note in oldcad.read(tmp_path / "LAY2.ZNG").notes)


@pytest.mark.parametrize(
    "number, size",
    [(0, (8, 11)), (1, (11, 8)), (2, (11, 16)), (3, (16, 11)), (4, (16, 22)), (5, (22, 16))],
)
def test_sheets(number, size):
    """Each of these was opened in the program, which shows where the sheet ends."""
    data = bytearray((MINE / "fine/PAGE.ZNG").read_bytes())
    assert arcade.read(bytes(data)).front.size == near((16 * 25.4, 11 * 25.4))
    data[742:744] = struct.pack(">H", number)
    assert arcade.read(bytes(data)).front.size == near([inches * 25.4 for inches in size])


def test_the_users_own_sheet():
    data = bytearray((MINE / "fine/PAGE.ZNG").read_bytes())
    for number, size in ((6, (200, 290)), (7, (290, 200))):
        data[742:744] = struct.pack(">H", number)
        assert arcade.read(bytes(data)).front.size == near(size)


def test_symbols():
    drawing = oldcad.read(MINE / "fine/MINE.SMD")
    (symbol,) = drawing.symbols
    assert symbol.name == "WEDGE"
    assert places(symbol.children[0].shapes[0].boundaries[0], 0) == [(0, 0), (6, 0), (6, 4)]
    assert len(list(drawing.walk())) == 1


def test_slices():
    """What's filled is a slice with thin lines to its middle, and the line round it is only an arc."""
    places_ = 5000, 4000, 1000, 1000, 300, 2700
    filled, line, both = (
        arcade.read(bid(record(raw.ARC, *places_, pattern=9, weight=5, paint=paint))).objects[0].shapes
        for paint in (1, 2, 3)
    )
    assert [type(shape) for shape in filled] == [Area] and filled[0].pen is None
    assert [type(shape) for shape in line] == [Arc]
    assert [type(shape) for shape in both] == [Area, Arc] and (both[0].pen.weight, both[1].pen.weight) == (1, 5)


def test_what_is_drawn_reversed():
    box = 1000, 1000, 3000, 3000
    found = arcade.read(
        bid(
            *(
                record(raw.BOX, *box, pattern=pattern, style=style, mode=4)
                for pattern, style in ((9, 1), (8, 1), (8, 2))
            )
        )
    )
    brick, nothing, gaps = found.objects
    assert brick.shapes[0].fill.dots == bytes(255 - row for row in tables.fill(9).dots) and not brick.shapes[0].pen
    assert nothing.picture == []
    assert gaps.picture[0].pen.dots == (4, 12)


def test_an_unknown_record_is_kept():
    odd, line = Record(30, (1, 2, 3, 4), (5, 6)), record(raw.LINE, 0, 0, 100, 100)
    drawing = arcade.read(bid(line, odd, line))
    assert [len(item.shapes) for item in drawing.objects] == [1, 0, 1]
    assert any("doesn't know" in note.text for note in drawing.notes)
    drawing.objects.pop()
    assert Document.parse(arcade.write(drawing)[0]).layers[1].records[1] == odd


@pytest.mark.parametrize("name", ["WIRES.BID", "fine/MINE.SMD", "fine/LAY2.ZNG"])
def test_damaged_files(name):
    data = (MINE / name).read_bytes()
    whole = len(arcade.read(data).objects)
    for end in range(0, len(data), 7):
        cut = data[:end]
        with pytest.raises(FormatError):
            arcade.read(cut)
        try:
            drawing = arcade.read(cut, tolerant=True)
        except FormatError:
            continue
        assert drawing.problem and len(drawing.objects) <= whole
        assert arcade.write(drawing)[0] == cut
    for place in range(14, len(data), 3):
        broken = bytearray(data)
        broken[place] ^= 0xFF
        try:
            drawing = arcade.read(bytes(broken), tolerant=True)
        except FormatError:
            continue
        assert arcade.write(drawing)[0] == bytes(broken)
        list(drawing.walk())


def test_kinds():
    kinds = {type(shape) for name in ("SHAPES.BID", "fine/ALL.BID", "WALLS.BID") for shape in shapes(name)}
    assert kinds == {Arc, Area, Ellipse, Line, Text}
