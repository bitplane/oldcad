"""Drawings that oldcad made or changed, saved for MicroCAD. The limits were found by opening files in the program."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import microcad
from oldcad.formats.microcad import document as raw
from oldcad.formats.microcad import tables
from oldcad.formats.microcad.convert import turning
from oldcad.formats.microcad.document import Document
from oldcad.formats.microcad.write import _angles
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Marker, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves
from oldcad.shared.simplify import NO_UNIT
from tests.dimension_sheet import found as dimensions_in
from tests.dimension_sheet import sheet

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "micro-cad"
FINE = OURS / "fine"
DIAGRAMS = sorted(OURS.rglob("DIAGRAM#.*"))
PEN = Pen()
RED, GREEN, BLUE, BLACK, WHITE = (255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 0, 0), (255, 255, 255)
SQUARE = [(0, 0), (40, 0), (40, 40), (0, 40)]
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = microcad.write(drawing)
    assert oldcad.identify(data)[0] is oldcad.FORMATS["microcad"]
    return Document.parse(data), [note.text for note in notes if note.text != NO_UNIT]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def shown(document):
    """The records that show something, apart from the group and size, with their corners from the top left."""
    found = []
    for record in document.records:
        if record.kind not in raw.SHAPES or record.erased:
            continue
        start, end, mode = record.start, record.end, record.mode
        if record.kind == raw.TEXT:
            end = document.text(record)
        elif record.kind == raw.ELLIPSE or record.kind == raw.BOX:
            start, end = tuple(map(min, start, end)), tuple(map(max, start, end))
        if record.kind == raw.RECTANGLE and mode == raw.OUTLINED:
            mode = 0  # which there's nothing to see of without a pattern
        found.append((record.kind, start, end, mode, record.slice % raw.NO_SIZES or record.slice, record.group))
    return found


@pytest.mark.parametrize("path", DIAGRAMS, ids=lambda path: f"{path.parent.name}{path.suffix}")
def test_an_unchanged_one_is_the_same(path):
    assert microcad.write(oldcad.read(path)) == (path.read_bytes(), [])


# Without the ones that are shown at an angle, whose edges are lines, and those with sizes or something moved.
SAME = [*range(1, 13), *range(15, 37), *range(38, 39), *range(48, 53), *range(56, 62), *range(63, 70), 71, 73, 74, 76]
SAME = [*SAME, 78, 80, 81, 83, 84]


@pytest.mark.parametrize("number", SAME)
def test_a_new_file_has_the_same_objects(number):
    path = FINE / f"DIAGRAM#.{number:03}"
    after, notes = written(forgotten(path))
    before = Document.parse(path.read_bytes())
    assert not notes
    assert shown(after) == shown(before)
    settings = ("tilt", "roll", "spin", "projection", "distance")
    if after.view.distance:
        assert [getattr(after.view, name) % 360 for name in settings] == [
            getattr(before.view, name) % 360 for name in settings
        ]


def test_only_what_changed_is_different():
    path = OURS / "stove-wood-rack" / "DIAGRAM#.001"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    first = drawing.objects[0].shapes[0]
    first.points[1] = first.points[1][0] + 20, first.points[1][1]
    drawing.objects.append(model.Object(999, "text", shapes=[Text((-60, 40), "Added", "", 7 / 4, 5 / 4, pen=PEN)]))
    after, _ = written(drawing)
    line, others, text = after.records[0], after.records[1:-1], after.records[-1]
    x, y, z = before.records[0].end
    assert (line.start, line.end) == (before.records[0].start, (x + 20, y, z))
    assert others == before.records[1:]
    assert (after.view, after.letters) == (before.view, before.letters + b"Added\0")
    assert (after.text(text), text.start) == (b"Added", (352 - 60, 240 - 40 - 2, 0))


def test_a_changed_line_keeps_its_size():
    drawing = oldcad.read(FINE / "DIAGRAM#.042")
    drawing.objects[0].shapes[0].points = [(0, 0), (4, 0), (4, 1), (0, 1)]
    after, _ = written(drawing)
    (item,) = microcad.convert(after).objects
    assert [child.drawn[0].text for child in item.children] == ["1", "4"]


def test_what_is_deleted():
    drawing = oldcad.read(OURS / "DIAGRAM#.018")
    del drawing.objects[1]
    after, notes = written(drawing)
    before = Document.parse((OURS / "DIAGRAM#.018").read_bytes())
    assert after.records == [before.records[0], *before.records[2:]]
    assert not notes


def test_shapes():
    after, notes = written(
        made(
            Line(SQUARE, PEN, True),
            Line([(0, 0), (100, 20), (100, 200)], PEN, ends=("", "arrow"), end_sizes=(0, 6)),
            Arc((50, 50), 10, math.pi / 2, 0, PEN),
            Arc((50, 50), 10, 0, math.tau, PEN),
            Ellipse((50, 50), (20, 10), math.pi / 2, 0, math.tau, PEN),
            Marker("point", [(5, 6)]),
        )
    )
    assert after.view.units == raw.OFF
    kinds = [raw.RECTANGLE, raw.LINE, raw.LINE, raw.ELLIPSE, raw.ELLIPSE, raw.ELLIPSE, raw.POINT]
    assert [record.kind for record in after.records if record.kind in raw.SHAPES] == kinds
    square, _, last, quarter, circle, tall, _ = (record for record in after.records if record.kind in raw.SHAPES)
    assert (square.start, square.end) == ((352, 240, 0), (392, 200, 0))
    assert last.mode == raw.RIGHT  # which is the top
    assert (quarter.slice, circle.slice) == (5, 0)
    assert (tall.start, tall.end) == ((392, 170, 0), (412, 210, 0))
    assert not notes


def test_what_there_is_no_shape_for():
    after, notes = written(
        made(
            Arc((50, 50), 40, 0, 1, PEN),
            Line(SQUARE, Pen(width=3)),
            Marker("cross", [(0, 0)]),
            Area([[(0, 0), (100, 0), (50, 100)]], Fill()),
            Text((0, 0), "Up", "", 7, 5, angle=1, pen=PEN),
        )
    )
    assert {record.kind for record in after.records if record.kind in raw.SHAPES} == {raw.LINE, raw.TEXT}
    assert {
        "A curve became short lines",
        "Wide lines are thin",
        "A mark for the screen was left out",
        "A filled area became lines",
        "A text was made level",
    } <= set(notes)


def test_fills():
    brick = tables.PATTERNS[27]
    after, _ = written(
        made(
            Area([SQUARE], Fill()),
            Area([SQUARE], Fill(cover=sum(row.bit_count() for row in brick) / 64, dots=tuple(brick)), PEN),
            Area([Arc((50, 50), 40, 0, math.tau, PEN)], Fill(cover=0.5)),
        )
    )
    solid, pattern, half = (record for record in after.records if record.kind in raw.SHAPES)
    assert (solid.kind, solid.mode) == (raw.RECTANGLE, raw.SOLID)
    assert (pattern.kind, pattern.mode) == (raw.RECTANGLE, 27 << 3 | raw.OUTLINED)
    assert (half.kind, half.mode >> 3) == (raw.ELLIPSE, 22)


def test_four_colours():
    odd = (12, 34, 56)
    pens = [Pen(colour=Colour(rgb=rgb)) for rgb in (RED, odd, GREEN, BLUE, RED, odd, GREEN, BLUE, (250, 0, 0))]
    lines = [Line([(0, 10 * place), (50, 10 * place)], pen) for place, pen in enumerate(pens)]
    after, notes = written(made(*lines, paper=WHITE))
    assert "MicroCAD only has four colours, so some became the nearest one" in notes
    drawing = microcad.convert(after)
    assert drawing.paper == WHITE
    found = [item.shapes[0].pen.colour.rgb for item in drawing.objects]
    assert [found[place] for place in (0, 2, 3, 8)] == [RED, GREEN, BLUE, RED]
    assert found[1] == near(odd, abs=2.1)  # as the screen has 64 levels


def test_sizes_of_drawings():
    def fitted(length, unit):
        after, notes = written(made(Line([(0, 0), (length, 0)], PEN), unit=unit))
        record = after.records[-1]
        drawing = microcad.convert(after)
        (a, _), (b, _) = drawing.objects[0].shapes[0].points
        return (
            b - a,
            drawing.unit,
            "It isn't at its real size, so that it fits on the screen and isn't too coarse" in (notes),
            record,
        )

    assert fitted(100.7, "mm")[:3] == (near(100.7), "", False)
    assert fitted(12.0625, "in")[:3] == (near(12.0625), "in", False)
    assert fitted(20, "ft")[:3] == (near(240), "in", False)
    assert fitted(0.5, "mm")[2]
    long = fitted(1e6, "mm")
    assert long[2] and 1000 <= long[0] < 4500


def test_a_solid():
    corners = [(x, y, z) for z in (30, 0) for x, y in SQUARE]
    faces = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]
    after, _ = written(made(Mesh(corners, faces, PEN), Mesh([(0, 0, 0), (40, 0, 0), (0, 40, 30)], [[0, 1, 2]], PEN)))
    assert [record.kind for record in after.records if record.kind in raw.SHAPES] == [raw.BOX] + [raw.LINE] * 3
    box = next(record for record in after.records if record.kind == raw.BOX)
    assert [abs(a - b) for a, b in zip(box.start, box.end, strict=True)] == [40, 40, 30]
    # It's looked at from above, from as far away as there is.
    assert after.view.distance == 15 and after.view.tilt


def test_text():
    after, _ = written(made(Text((0, 0), "Café", "", 7, 5, pen=PEN), Text((50, 0), "small", "", 7, 5, pen=PEN)))
    large, small = (record for record in after.records if record.kind == raw.TEXT)
    assert (after.text(large), large.mode) == ("Café".encode("cp437"), raw.LARGE)
    assert (after.text(small), small.mode, small.start) == (b"small", 0, (402, 233, 0))


def test_too_much_text():
    """The program stops for good if there's more than this."""
    texts = [Text((0, 10 * place), "x" * 100, "", 7, 5, pen=PEN) for place in range(12)]
    after, notes = written(made(*texts))
    assert len(after.letters) == 10 * 101
    assert any(note.startswith("Some text was left out") for note in notes)


def test_too_many_objects():
    lines = [Line([(0, place), (300, place)], PEN) for place in range(1490)]
    after, _ = written(made(*lines[:1489]))
    assert len(after.records) == 1489
    with pytest.raises(FormatError, match="1489"):
        microcad.write(made(*lines))


def test_a_group_that_turned_and_lost_a_part():
    """Its parts turn about the middle of them all, so the rest would go somewhere else."""
    document = Document.parse((FINE / "DIAGRAM#.064").read_bytes())
    for record in document.records:
        record.roll = 30
    drawing = microcad.convert(document)
    before = [drawing.objects[0].place.point(point) for point in drawing.objects[0].shapes[0].points]
    del drawing.objects[1]
    drawing.groups[0].members.pop()
    after = microcad.convert(written(drawing)[0])
    found = [point for item in after.objects for point in item.shapes[0].points]
    assert all(min(math.dist(point[:2], other[:2]) for other in found) < 1 for point in before)


@pytest.mark.parametrize("name", ["xcad/fills.xdr", "xcad/dimensions.xdr", "justcad/mixed.dxf", "allycad/BUSLOOP.DRG"])
def test_other_drawings(name):
    after, _ = written(oldcad.read(DATA / name))
    drawing = microcad.convert(after)
    assert drawing.objects
    # All of it is on the screen.
    size = 2**after.view.zoom
    for record in after.records:
        if record.kind in raw.SHAPES:
            assert abs(record.start[0] - 352) <= 290 * size and abs(record.start[1] - 240) <= 230 * size


@pytest.mark.parametrize("angles", [(0, 0, 0), (60, 325, 0), (10, 20, 30), (200, 350, 40), (0, 0, 90)])
def test_the_settings_for_a_turn(angles):
    turn = turning(*angles)
    again = turning(*_angles(turn))
    for axis in "xyz":
        assert getattr(again, axis) == near(getattr(turn, axis), abs=1e-9)


def test_dimensions():
    """It writes how many dots a line is long, or tenths of that, and has no other kinds."""
    data, notes = microcad.write(sheet())
    drawing = microcad.read(data)
    texts = [item.drawn[0].text for item in drawing.everything() if item.word == "dimension"]
    assert texts == ["100", "80", "100"] and len(dimensions_in(drawing)) == 3
    assert "A dimension became lines and text" in [note.text for note in notes]
    # Nothing else says how long it is.
    records = [record for record in Document.parse(data).records if record.kind == raw.LINE]
    assert sum(record.slice != raw.NO_SIZES for record in records) == 3


def test_a_dimension_that_would_say_something_else():
    drawing = sheet("level", "worded")
    for item in drawing.objects:
        item.shapes = [curves.moved(shape, Place((0, 0, 0), (0.01, 0, 0), (0, 0.01, 0)), 0.01) for shape in item.shapes]
        item.drawn = None
    assert not dimensions_in(microcad.read(microcad.write(drawing)[0]))


def test_both_arrows_of_a_leaning_line():
    after, _ = written(made(Line([(0, 0), (100, 50)], PEN, ends=("arrow", "arrow"), end_sizes=(6, 6))))
    line, *heads = after.records
    assert [head.start for head in heads] == [line.start, line.start, line.end, line.end]
