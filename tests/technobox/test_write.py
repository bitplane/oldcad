"""Drawings that oldcad made or changed, saved for Technobox CAD4. The program opened files like these."""

import math
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import technobox
from oldcad.formats.technobox import document as raw
from oldcad.formats.technobox import tables
from oldcad.formats.technobox.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared import raster
from oldcad.shared.dimensions import measure_of, picture
from tests.dimension_sheet import found, sheet
from tests.pictures import wrong_pixels

OURS = Path(__file__).parents[1] / "data" / "technobox-cad4-win"
DRAWINGS = sorted(OURS.rglob("*.TCD"))
PEN = Pen(width=0.5, on_paper=True)
near = pytest.approx


def made(*shapes, **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, "mm", **more)


def written(drawing):
    data, notes = technobox.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["technobox"]]
    document = Document.parse(data)
    # The program finds a layer by its place.
    assert all(row.number in (place, raw.GONE) for place, row in enumerate(document.layers))
    assert {record.layer for record in flat(document.records)} <= {row.number for row in document.layers}
    return document, [note.text for note in notes]


def flat(records):
    for record in records:
        yield record
        yield from flat(record.members)


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_records(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = Document.parse(path.read_bytes())
    after, notes = written(forgotten(path))
    assert not notes
    assert (after.scale, after.corner, after.sheet) == (before.scale, before.corner, before.sheet)
    for one, other in zip(_said(after.records), _said(before.records), strict=True):
        assert (one.kind, one.layer, one.members == []) == (other.kind, other.layer, other.members == [])
        if one.kind in (raw.LINE, raw.ARC, raw.ELLIPSE) and path.stem == "CURVE":
            assert one.box == near(other.box, abs=1e-4)  # the lines in it are backwards
        elif one.kind in (raw.LINE, raw.ARC, raw.ELLIPSE):
            assert one.numbers() == near(other.numbers(), abs=1e-6)
            assert one.box == near(other.box, rel=2e-7, abs=1e-4)
        if one.kind == raw.MARK:
            mine, theirs = ([x, y, angle % 360, *size] for x, y, angle, *size in (one.numbers(), other.numbers()))
            assert (one.mark, mine) == (other.mark, near(theirs, abs=1e-5))
        if one.kind == raw.TEXT:
            assert one.numbers() == near(other.numbers(), abs=1e-6)
            # One of the flags is there or not without any difference.
            mine, theirs = (record.body[48:50] + bytes([record.body[50] & ~4]) for record in (one, other))
            assert (one.text, mine) == (other.text, theirs)
            assert one.box == near(other.box, abs=0.02 * other.numbers()[-2] + 0.01)
        if one.kind == raw.SYMBOL:
            assert one.name == other.name
        if one.kind == raw.DIMENSION:
            # Only the program can tell some of them apart.
            groups = tables.LENGTHS, tables.ANGLES, tables.RADII, tables.DIAMETERS, (tables.LEADER,)
            assert any(one.look in kinds and other.look in kinds for kinds in groups)


def _said(records):
    """Everything but the texts without letters that the program has in its dimensions."""
    return [record for record in flat(records) if record.kind != raw.TEXT or record.text.strip()]


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_looks_the_same(path):
    drawing = forgotten(path)
    before, after = (
        raster.draw(one, (400, 400))[0].convert("L") for one in (drawing, oldcad.read(technobox.write(drawing)[0]))
    )
    assert before.size == after.size
    assert wrong_pixels(before, after) == 0


def test_only_what_changed_is_different():
    path = OURS / "fine" / "ALL.TCD"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.append(model.Object(999, "line", 0, shapes=[Line([(1, 1), (2, 3)], PEN)]))
    after, notes = written(drawing)
    assert not notes
    assert after.records[:-1] == before.records
    assert after.records[-1].numbers() == (1, 1, 1, 2)
    assert after.records[-1].number > max(record.number for record in flat(before.records))
    assert (after.numbers, after.switches, after.words, after.layers) == (
        before.numbers,
        before.switches,
        before.words,
        before.layers,
    )


def test_a_library():
    path = OURS / "fine" / "T2.TCB"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    corners = [(0, 0), (9, 0), (9, 9)]
    drawing.objects.append(model.Object(999, "symbol", 0, name="NEU", shapes=[Line(corners, PEN, True)]))
    after, notes = written(drawing)
    assert not notes
    assert after.records[:2] == before.records
    new = after.records[2]
    assert (new.name, {record.options for record in flat([new])}) == (b"NEU", {0x300})
    assert struct.unpack_from("<H", after.head)[0] == 4


def test_shapes():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    after, notes = written(
        made(
            Line(square, PEN, True),
            Arc((1, 2), 3, math.pi / 2, 0, PEN),
            Ellipse((0, 0), (1, 2), 0.5, 0, math.tau, PEN),
            Ellipse((0, 0), (2, 2), math.pi / 2, 0, 1, PEN),
            Area([square], Fill(Colour(rgb=(255, 0, 0)))),
            Marker("point", [(5, 6)]),
        )
    )
    *lines, arc, _, round_one, filled = after.records
    kinds = [record.kind for record in after.records]
    assert kinds == [raw.LINE] * 4 + [raw.ARC, raw.ELLIPSE, raw.ARC, raw.HATCH]
    assert lines[3].numbers() == (0, 4, 0, -4)
    assert arc.numbers() == near((1, 2, 3, 0, 90))
    assert arc.box == near((1, 2, 4, 5))
    assert round_one.numbers()[3:] == near((90, 90 + math.degrees(1)))
    assert {record.kind for record in filled.members} == {raw.LINE}
    assert set(notes) == {"A filled area became lines", "A mark for the screen was left out"}


def test_pens():
    """There are eight pens and six line types, and both can be anything."""
    colours = [Colour(rgb=(20 * number, 0, 0)) for number in range(9)]
    many = [
        Line([(0, number), (9, number)], Pen(width=0.5, on_paper=True, colour=colours[number % 8]))
        for number in range(16)
    ]
    after, notes = written(made(*many))
    assert not notes
    assert {tables.rgb(after.colours[record.pen]) for record in after.records} == {one.rgb for one in colours[:8]}
    after, notes = written(made(*many, Line([(0, 0), (1, 1)], Pen(width=0.5, on_paper=True, colour=colours[8]))))
    assert notes == ["A line has the nearest pen, as there are only 8"]
    assert tables.rgb(after.colours[after.records[-1].pen]) == (140, 0, 0)
    lengths = [Pen(width=0.5, dashes=(number, 1), on_paper=True) for number in range(1, 8)]
    after, notes = written(made(*(Line([(0, 0), (99, 0)], pen) for pen in lengths)))
    assert notes == ["A line has the nearest style, as there are only 6"]
    assert after.patterns[after.records[0].line_type - 1] == (100, 100)


def test_a_changed_line_type():
    """This one has a drawing whose first line type has dashes, so there has to be another one for a solid line."""
    drawing = oldcad.read(OURS / "fine" / "PENTAB.TCD")
    drawing.objects.append(model.Object(99, "", 0, shapes=[Line([(0, 0), (9, 0)], PEN)]))
    after, notes = written(drawing)
    assert (notes, [record.line_type for record in after.records]) == ([], [1, 7])
    assert after.patterns[0] == (500, 200, 100, 200)
    assert after.widths[3] == 80


def test_texts():
    looks = {"height": 5 * tables.CAPITAL, "width": 5 * tables.LETTER, "pen": PEN}
    after, notes = written(
        made(
            Text((10, 10), "One\nTwo", "Arial", line_spacing=1.5, **looks),
            Text((10, 10), "é°", "Courier New", align="right", underlined=True, bold=True, **looks),
            Text((10, 10), "Up", "ROMANS", angle=math.pi / 2, **looks),
            Text((10, 10), "squeezed", "Arial", length=5, **looks),
        )
    )
    one, right, up, small = after.records
    names = {font.number + 1: font.name for font in after.fonts}
    assert (one.text, one.numbers()[3]) == (b"One\r\nTwo", near(1.5 * looks["height"] - 5))
    assert (right.text, names[right.body[51]], right.body[50]) == (b"\xe9\xb0", b"Courier New", 0x43)
    assert (up.numbers()[2], names[up.body[51]]) == (near(90), b"Arial")
    assert small.numbers()[4] == near(5) and small.numbers()[5] < 2
    assert len(notes) == 2


def test_layers():
    lines = [Line([(0, 0), (1, 1)], PEN, layer=number) for number in (3, 70000)]
    drawing = made(*lines)
    drawing.layers = {
        3: model.Layer(3, Colour(3), "three", visible=False),
        70000: model.Layer(70000, Colour(3), "ü" * 40),
    }
    after, _ = written(drawing)
    rows = {row.number: row for row in after.layers if row.number != raw.GONE}
    three, far = (rows[record.layer] for record in after.records)
    assert (three.number, three.name, three.flags) == (3, b"three", raw.HIDDEN)
    # There's always one to draw on, which can be seen.
    assert (far.name, far.flags) == ("ü".encode("cp1252") * 31, raw.VISIBLE | raw.ACTIVE)


def test_groups():
    child = model.Object(2, "", 1, shapes=[Arc((5, 5), 5, 0, math.tau, PEN)])
    drawing = made()
    drawing.objects = [model.Object(1, "", 1, name="a name that's long", children=[child, child])]
    after, notes = written(drawing)
    (group,) = after.records
    assert (group.kind, group.name, group.box) == (raw.SYMBOL, b"a name that's", near((0, 0, 10, 10)))
    assert [record.kind for record in group.members] == [raw.MARK, raw.ARC, raw.ARC]
    assert notes == ["A symbol's name was cut to 13 letters"]


def test_a_dimension_from_another_program():
    after, _ = written(made(Dimension("linear", [(0, 0), (10, 0)], text="10")))
    (group,) = after.records
    assert (group.kind, group.look) == (raw.DIMENSION, 1)
    assert {raw.LINE, raw.TEXT} <= {record.kind for record in group.members}


def test_a_sheet_that_fits():
    after, _ = written(made(Line([(1000, 1000), (3000, 1000)], PEN)))
    left, _ = after.corner
    width, height = after.sheet
    assert (after.scale, width, height) == (0.1, 2970, 2100)
    assert left + width / 2 == near(2000)


def test_a_new_file_starts_like_one_of_its_own():
    after, _ = written(model.Drawing("test", [], "mm", sheets=[model.Sheet("", (297, 210), "mm")]))
    before = Document.parse((OURS / "fine" / "EMPTY.TCD").read_bytes())
    assert after.numbers[:110] == near(before.numbers[:110])
    assert (after.widths[:8], after.colours[:9]) == (before.widths[:8], before.colours[:9])
    assert (after.patterns[:6], after.sheet, after.head[12:14]) == (
        before.patterns[:6],
        before.sheet,
        before.head[12:14],
    )


def test_limits():
    with pytest.raises(FormatError, match="too far away"):
        technobox.write(made(Line([(0, 0), (1e10, 0)], PEN)))


def test_the_original_is_left_alone():
    path = OURS / "DIMS.TCD"
    drawing = oldcad.read(path)
    drawing.objects.pop()
    before = oldcad.read(path)
    before.objects.pop()
    written(drawing)
    assert drawing == before


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    """They have the order that the program gives their parts, which is how they can be told apart."""
    after = oldcad.FORMATS["technobox"].write(sheet(drawn=drawn))[0]
    sizes = [size for size, _ in found(oldcad.FORMATS["technobox"].read(after))]
    assert sizes == ["100", "80", "100", "85.29", "R50", "Ø100", "60.26°", "100", "100"]


def test_open_arrows_become_its_own():
    """The program only has one arrow, so heads of two lines become that."""
    drawing = sheet("level", drawn=False)
    measure = measure_of(drawing.objects[1].shapes[0])
    parts = picture(measure, "100", 6, PEN)
    heads = [part for part in parts if isinstance(part, Area)]
    assert len(heads) == 2
    lines = []
    for head in heads:
        tip = min(measure.tips, key=lambda end: min(math.dist(end, point[:2]) for point in head.boundaries[0]))
        sides = [point for point in head.boundaries[0] if math.dist(point[:2], tip) > 0.1]
        lines.append(Line([sides[0], tip, sides[1]], PEN))
    drawing.objects[1].drawn = [part for part in parts if part not in heads] + lines
    again = technobox.read(technobox.write(drawing)[0])
    assert found(again) == [("100", "100")]
