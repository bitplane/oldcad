"""Every part of X-CAD's files, down to the bytes."""

import struct
from pathlib import Path

import pytest

from oldcad.errors import FormatError
from oldcad.formats.xcad import document as model
from oldcad.formats.xcad.document import Document
from tests.xcad import build
from tests.xcad.build import pack

DATA = Path(__file__).parents[1] / "data" / "xcad"


def read_blocks(*blocks):
    entity = Document.parse(build.plain(build.entity(1025, model.LINE, *blocks))).entities[-1]
    assert [(block.kind, block.sub, block.data) for block in entity.blocks] == list(blocks)
    return [block.value for block in entity.blocks]


def test_reads_one_of_our_drawings():
    document = Document.parse((DATA / "lines.xdr").read_bytes())
    assert (document.revision, document.flags, len(document.entities)) == (100, 0, 38)
    assert (document.sheet.name, document.sheet.width, document.sheet.height) == ("SHEET", 297, 210)
    entity = document.entities[2]
    assert (entity.index, entity.kind, entity.visible, entity.layer, entity.viewport) == (1025, model.LINE, True, 0, 0)
    assert (entity.depth, entity.words) == (3, (0, 0, 0, 0))
    assert entity.one(3) == [(15, 200), (135, 200)]
    (strokes,) = entity.strokes
    assert (strokes.kind, strokes.style) == (model.VECTORS, 0x100)


@pytest.mark.parametrize("path", sorted(DATA.rglob("*.xdr")), ids=lambda path: f"{path.parent.name}-{path.stem}")
def test_understands_every_block_in_our_drawings(path):
    document = Document.parse(path.read_bytes())
    assert document.has_strokes == (path.parent.name != "plain")
    assert all(block.value is not None for entity in document.entities for block in entity.blocks)


def test_reads_settings():
    blocks = [
        (2, 1, build.name("WALLS", 16) + pack("h", 7)),
        (2, 2, build.name("ALL", 16) + pack("16H", 0b11, 0x8000, *[0] * 14)),
        (2, 5, build.name("LAST", 10) + pack("4h", 1, 2, 3, 4)),
        (2, 6, pack("2H", 0x123, 0xFFF)),
        (2, 7, b"symbols:\0\0"),
        (2, 8, b"pats\0\0"),
        (2, 9, b"fonts\0"),
    ]
    document = Document.parse(build.drawing(first=build.settings(*blocks)))
    assert document.setting(1) == model.LayerName("WALLS", 7)
    assert document.setting(2) == model.LayerList("ALL", [0, 1, 31])
    assert document.setting(5) == model.Zoom("LAST", 1, 2, 3, 4)
    assert document.setting(6) == ((17, 34, 51), (255, 255, 255))
    assert [document.setting(sub) for sub in (7, 8, 9, 10)] == ["symbols:", "pats", "fonts", None]


def test_reads_line_fonts():
    named = 4, 2, build.name("FENCE", 16) + pack("f", 2.5)
    polygon = 4, 4, pack("BxBB", 40, 0x68, 5) + build.name("BRICK", 12)
    values = read_blocks(
        (4, 1, b"\x03\x05"), named, build.soft_font(33, 1.5, (4, 2), 2, 7), polygon, (4, 11, b"\x01\2")
    )
    assert values == [
        model.HardFont(3, 5),
        model.NamedFont("FENCE", 2.5),
        model.SoftFont(1, 0, "", 33, 0, "", 2, 7, 1.5, (4, 2)),
        model.PolygonFont(40, 0x68, 5, "BRICK"),
        model.HardFont(1, 2),
    ]
    assert read_blocks(build.soft_font(0, dashes=(1, 2), count=-1))[0].dashes == ()


def test_reads_sizes_and_styles():
    dimension = pack("I4fdhbb2f", 1 << 23, 1, 2, 3, 0.5, 10, 16, 3, -1, 0.25, 0.5)
    details = pack("BB11dBB", 5, 2, *range(1, 11), 15, 1, 2)
    values = read_blocks(
        (5, 0, pack("3d", 1, 2, 3)),
        (6, 0, pack("5d", 1, 2, 3, 4, 5)),
        (7, 0, pack("4d", 1, 2, 3, 4)),
        (8, 0, pack("2d", 1, 2)),
        (16, 0, pack("3dH", 1, 2, 3, 65)),
        (17, 0, dimension),
        (17, 0, dimension[:32]),
        (18, 0, pack("d", 100)),
        (18, 0, b""),
        (19, 0, details),
        (21, 0, pack("h", -1)),
    )
    assert values == [
        model.ArcSize(1, 2, 3),
        model.EllipseSize(1, 2, 3, 4, 5),
        [(1, 2), (3, 4)],
        model.HatchLines(1, 2),
        model.SymbolPlace(1, 2, 3, 65),
        model.DimensionStyle(1 << 23, 1, 2, 3, 0.5, 10, 16, 3, -1, 0.25, 0.5),
        model.DimensionStyle(1 << 23, 1, 2, 3, 0.5, 10, 16, 3, -1, 0, 0),
        100,
        1,
        model.DimensionDetails(5, 2, [(1, 2), (3, 4)], 15, 1, (5, 6)),
        -1,
    ]


def test_reads_relations_and_attributes():
    values = read_blocks(
        (13, 1, pack("2H", 1025, 1026)),
        (14, 100, pack("H", 1027)),
        (15, 3, pack("H", 1028)),
        (20, 0, pack("4d", 1, 2, 3, 4)),
        (22, 1, pack("H", 34)),
        (22, 2, pack("H2i", 34, 5, -6)),
        (22, 3, pack("Hd", 34, 1.5)),
        (22, 4, pack("H", 34) + b"Oak\0"),
    )
    assert values[:4] == [[1025, 1026], [1027], [1028], [(1, 2), (3, 4)]]
    assert values[4:] == [model.Attribute(34, value) for value in (None, [5, -6], [1.5], "Oak")]


def test_keeps_blocks_it_does_not_know():
    data = build.plain(build.entity(1025, 31, (99, 1, b"what")))
    (block,) = Document.parse(data).entities[-1].blocks
    assert block == model.Block(99, 1, b"what", None)


def test_reads_strokes():
    lists = [
        build.strokes(1, 0x203, (0, 0, 10, 0), (0, 0, 0, 10, 10, 10)),
        build.strokes(2, 0x40, (0, 0, 10, 0, 0, 0), pattern="BRICK", extents=(0xFFFF,)),
        build.strokes(3, 0, (0, 0, 10, 0, 0, 0)),
        build.mark(2, 5, 5, 6, 6),
        (9, b"\1\2\3\4"),
    ]
    entity = Document.parse(build.drawing(build.entity(1025, model.LINE, lists=lists, layer_offset=3))).entities[-1]
    lines, area, wide, mark, unknown = entity.strokes
    assert (lines.style, lines.lists) == (0x203, [[(0, 10000), (1000, 10000)], [(0, 10000), (0, 9000), (1000, 9000)]])
    assert (area.pattern, len(area.lists[0]), wide.width) == ("BRICK", 3, 100)
    assert mark.lists == [[(500, 9500), (600, 9400)]]
    assert (unknown.kind, unknown.lists, unknown.data) == (9, [], b"\1\2\3\4")
    assert {strokes.layer_offset for strokes in entity.strokes} == {3}


def test_first_revision_has_shorter_numbers_and_strokes_despite_its_flags():
    numbers = 200, 100, 0, 0, 0, build.SCALE, 0, 0, 20000, 10000, 0, 0, 20000, 10000, 1, 0, 0
    sheet = build.entity(2, 1, (1, 0, build.name("SHEET", 22) + pack("ffhfff9hff", *numbers)))
    block = 3, 0, pack("4f", 10, 10, 60, 10)
    line = build.entity(1025, model.LINE, block, lists=[build.strokes(1, 256, (10, 10, 60, 10))])
    document = Document.parse(build.drawing(line, second=sheet, revision=1, flags=1))
    assert document.has_strokes
    assert (document.sheet.width, document.sheet.scale, document.sheet.sheet_y) == (200, build.SCALE, 0)
    assert document.entities[-1].one(3) == [(10, 10), (60, 10)]
    assert document.entities[-1].strokes[0].lists == [[(1000, 9000), (6000, 9000)]]


def test_details_in_the_first_revision():
    details = 19, 0, pack("BB11fBB", 0, 0, *range(1, 12), 0, 5)
    document = Document.parse(build.drawing(build.entity(1025, model.DIMENSION, details), revision=1))
    assert document.entities[-1].one(19).points[-1] == (9, 10)


@pytest.mark.parametrize(
    ("data", "message"),
    [
        (b"", "Not an X-CAD"),
        (b"ACDX" + build.drawing()[4:], "Not an X-CAD"),
        (build.drawing()[:15], "cut short"),
        (build.drawing(revision=0), "revision 0"),
        (build.drawing(count=3), "cut short"),
        (build.drawing()[:-1], "cut short"),
        (build.drawing(count=0), "no sheet"),
        (build.drawing(build.entity(1025, 8, build.points(0, float("nan")))), "far too big"),
        (build.drawing(build.entity(1025, 8, build.points(0, 1e13))), "far too big"),
        (build.drawing(build.entity(1025, 8, lists=[(1, b"\1\0")])), "stroke list"),
        (build.drawing(build.entity(1025, 8, lists=[(1, pack("4H", 0, 0xFFFF, 1, 0))])), "stroke list"),
        (build.drawing(build.entity(1025, 8, lists=[(1, pack("6H", 0, 0xFFFF, 1, 0, 1, 5))])), "stroke list"),
    ],
)
def test_refuses_damage(data, message):
    with pytest.raises(FormatError, match=message):
        Document.parse(data)


def test_ignores_what_x_cad_ignores():
    data = build.drawing(flags=2, revision=200)
    wrong_size = data[:10] + struct.pack(">I", 5) + data[14:] + b"more"
    assert Document.parse(wrong_size).sheet.width == build.WIDTH


def test_tolerant_reading_keeps_what_comes_before_the_damage():
    data = build.drawing(
        build.entity(1025, 8, build.points(0, 0, 1, 1)), build.entity(1026, 8, build.points(0, 0, 1, 1))
    )
    document = Document.parse(data[:-20], tolerant=True)
    assert [entity.index for entity in document.entities] == [1, 2, 1025]
    assert document.problem == "The X-CAD drawing is cut short"
    with pytest.raises(FormatError, match="cut short"):
        Document.parse(data[:100], tolerant=True)
