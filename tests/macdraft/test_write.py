"""Drawings that oldcad made or changed, saved for MacDraft. What stops the program was found by loading files in it."""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import macdraft
from oldcad.formats.macdraft import document as raw
from oldcad.formats.macdraft.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Line, Pen, Text
from oldcad.shared.dimensions import measure_of, picture
from tests.dimension_sheet import found as dimensions_in
from tests.dimension_sheet import sheet as dimension_sheet

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "macdraft-1"
FINE = OURS / "fine"
BLACK = Colour(1, (0, 0, 0))
PEN = Pen(width=25.4 / 72, on_paper=True, colour=BLACK)
near = pytest.approx


def made(*shapes, unit="in", scale=1, sheet=(8, 10), **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {1: model.Layer(1, BLACK, scale=scale)}
    sheets = [model.Sheet("", sheet, "in")] if sheet else []
    return model.Drawing("test", objects, unit, sheets=sheets, layers=layers, **more)


def written(drawing):
    data, notes = macdraft.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def bare(name):
    """A drawing without the file that it's from, and that file."""
    drawing = oldcad.read(FINE / f"{name}.mdft")
    source, drawing.source = drawing.source, None
    return drawing, source


def every(records):
    for record in records:
        yield record
        yield from every(record.members)


# The ones whose shapes aren't turned, and have no labels in a unit that another setting picks.
SAME = [
    "arc-270",
    "arc-3pt",
    "arc-45",
    "arc-across-zero",
    "arc-black",
    "arc-e-n",
    "arc-half",
    "circle-black",
    "circle-d",
    "circle-d-slant",
    "dim-level",
    "dim-odd",
    "dim-slant",
    "edit-two",
    "fills-all",
    "grid-off",
    "group-2",
    "group-mixed",
    "group-moved",
    "group-nested",
    "line-back",
    "line-dash",
    "line-long",
    "line-up",
    "line-w4",
    "many-240",
    "metric-1to50",
    "polygon-5",
    "polygon-crossed",
    "oval",
    "rect-dash",
    "rect-fill-brick",
    "rect-fill-none",
    "rect-fill-white",
    "rect-w2",
    "rect-w8",
    "rrect-c",
    "rrect-p-small",
    "scale-1-4in",
    "scale-20ft",
    "scale-2x",
    "size-2x2-far",
    "smooth-closed",
    "smooth-crossed",
    "text",
    "text-bold",
    "text-lines",
    "text-lines-center",
    "text-lines-right",
    "turn-180",
    "turn-30",
    "turn-5",
    "units-cm",
    "units-dm",
    "units-mm",
]
POINTS = raw.LEVEL, raw.UPRIGHT


@pytest.mark.parametrize("name", SAME)
def test_a_new_file_has_the_same_records(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing, before = bare(name)
    after, notes = written(drawing)
    assert not notes
    for ours, theirs in zip(every(after.records), every(before.records), strict=True):
        if theirs.kind in (raw.CIRCLE, raw.WIDE_CIRCLE, raw.ARC, raw.WIDE_ARC):
            assert ours.kind in (raw.CIRCLE, raw.ARC)
        else:
            assert ours.kind == (raw.POLYGON if theirs.kind in POINTS else theirs.kind)
        if theirs.kind == raw.LABEL:
            # The box is a little wider or narrower, but it's at the same height.
            assert ours.page_box[::2] == near(theirs.page_box[::2], abs=9)
            continue
        assert ours.page_box == near(theirs.page_box, abs=9)  # a dot, and a bit
        assert (ours.weight, ours.ink, ours.scale) == (theirs.weight, theirs.ink, theirs.scale)
        # Lines and groups keep the fill that was picked, which they have no use for.
        unused = theirs.kind == raw.GROUP or (theirs.kind in raw.WITH_POINTS and len(theirs.points) == 2)
        assert ours.fill == theirs.fill or unused
        assert ours.flags & 0x78 == theirs.flags & 0x78
        if theirs.kind in raw.WITH_POINTS and theirs.kind != raw.UPRIGHT:
            one, other = ([(y + r.position[0], x + r.position[1]) for y, x in r.points] for r in (ours, theirs))
            assert one == other
    # The scale, the units and the paper.
    for place in (raw.SCALE, raw.RATIO, raw.RATIO + 2, raw.METRIC, raw.HEIGHT, raw.WIDTH, raw.PAGES, raw.PAGES + 2):
        assert after.number(place) == before.number(place)


def test_what_the_program_needs():
    """It stops with a message, and has to be started again, if one of these is missing."""
    data, _ = macdraft.write(bare("dim-level")[0])
    assert data[65:73] == b"DRWGMDFT"
    document = Document.parse(data)
    line, label = document.records
    assert line.data[28] == 1 and label.kind == raw.LABEL
    assert document.end == bytes(8) + struct.pack(">I", 120) + bytes(120)


def test_only_what_changed_is_different():
    drawing = oldcad.read(FINE / "everything.mdft")
    before = Document.parse((FINE / "everything.mdft").read_bytes())
    drawing.objects.append(model.Object(999, "line", 1, shapes=[Line([(1, 1), (2, 1)], PEN)]))
    after, notes = written(drawing)
    assert not notes
    assert after.records[:-1] == before.records
    assert (after.settings, after.end) == (before.settings, before.end)
    del drawing.objects[2:]
    assert len(written(drawing)[0].records) == 2


def test_a_moved_dimension_stays_one():
    drawing = oldcad.read(FINE / "dim-level.mdft")
    [item] = drawing.objects
    points = [(x + 1, y) for x, y in item.shapes[0].points]
    drawing.objects = [replace(item, shapes=[replace(item.shapes[0], points=points)])]
    after, notes = written(drawing)
    assert not notes and [record.kind for record in after.records] == [raw.POLYGON, raw.LABEL]
    assert macdraft.read(after.to_bytes()).objects[0].shapes[0].text == '2"'


def test_dimensions_of_other_programs():
    after, notes = written(dimension_sheet())
    assert [text for _, text in dimensions_in(macdraft.read(after.to_bytes()))] == ["80mm", "100mm"]
    assert "A dimension became lines and text" in notes  # as the program has no other kinds, or no room for its label


@pytest.mark.parametrize(
    ("unit", "length", "text", "found"),
    [
        ("mm", 200, "200", "200mm"),
        ("mm", 200.5, "200.5", None),  # the program garbles it
        ("cm", 20, "20", "20cm"),
        ("m", 12, "12", "12m"),
        ("in", 8, '8"', '8"'),
        ("in", 8.5, "8 1/2", '8  1/2"'),
        ("in", 8.25, "8.25", '8.25"'),
        ("ft", 12.5, "12.5", "12.5'"),
        ("mm", 200, "205", None),
        ("mm", 200, "ca. 200", None),
    ],
)
def test_the_words_of_a_dimension(unit, length, text, found):
    shape = Dimension("linear", [(0, 0), (length, 0), (0, length / 4)], text=text, pen=PEN)
    drawing = model.Drawing("test", unit=unit, layers={1: model.Layer(1, BLACK)})
    drawing.add(shape, drawn=picture(measure_of(shape), text, length / 30, PEN), layer=1)
    after, _ = written(drawing)
    assert [said for _, said in dimensions_in(macdraft.read(after.to_bytes()))] == ([found] if found else [])


def test_a_dimension_that_says_something_else():
    after, notes = written(made(Dimension("linear", [(1, 1), (3, 1)], text="TWO", pen=PEN)))
    assert notes == ["A dimension became lines and text"]
    assert after.records[-1].text[0] == "TWO"


def test_shapes():
    square = [(1, 1), (2, 1), (2, 2), (1, 2)]
    after, notes = written(
        made(
            Area([square], Fill(BLACK), PEN),
            Arc((4, 4), 1, 0, math.tau, PEN),
            Arc((4, 4), 1, 0, math.radians(30), PEN),
            Ellipse((4, 4), (2, 1), math.radians(20), 0, math.tau, PEN),
            Line([(1, 5), (2, 6), (3, 5)], PEN),
        )
    )
    assert not notes
    kinds = [record.kind for record in after.records]
    assert kinds == [raw.RECTANGLE, raw.CIRCLE, raw.ARC, raw.OVAL, raw.POLYGON]
    assert after.records[2].numbers("2h", 40) == (60, 30)
    assert after.records[3].turn == (340, False)


def test_lines_with_several_parts_have_ends():
    """The program draws arrowheads on these too."""
    line = Line([(1, 5), (2, 6), (3, 5)], PEN, ends=("arrow", "arrow"))
    data, notes = macdraft.write(made(line))
    [again] = macdraft.read(data).objects[0].shapes
    assert not notes and again.ends == line.ends and len(macdraft.read(data).objects[0].drawn) == 3


def test_an_open_smoothed_line():
    """It goes from the first point to the last, as the program drew it."""
    data, _ = macdraft.write(made(Line([(1, 5), (2, 6), (3, 5), (4, 6)], PEN)))
    document = Document.parse(data)
    [record] = document.records
    smoothed = bytearray(record.data)
    smoothed[8] = smoothed[8] & ~0x7C | raw.SMOOTHED
    document.records = [raw.Record(bytes(smoothed))]
    [curve] = macdraft.read(document.to_bytes()).objects[0].shapes
    [line] = macdraft.read(data).objects[0].shapes
    assert [curve.points[0], curve.points[-1]] == [line.points[0], line.points[-1]]


def test_arcs_between_degrees():
    """The program only has whole ones, so a big arc would end too far away."""
    small, big = (Arc((4, 4), size, math.radians(20.5), 1.0, PEN) for size in (0.5, 3.5))
    after, notes = written(made(small, big))
    assert [record.kind for record in after.records] == [raw.ARC, raw.POLYGON]
    assert notes == ["An arc became short lines, as the program only has whole degrees"]


def test_texts():
    shapes = [
        Text((1, 2), "Word", "Times", 0.125, 0.1, angle=angle, align=align, pen=Pen(colour=BLACK))
        for angle, align in ((0, "left"), (math.pi / 2, "left"), (0, "centre"), (0, "right"), (0.3, "left"))
    ]
    data, notes = macdraft.write(made(*shapes))
    assert [note.text for note in notes] == ["A text has the nearest angle there is"]
    for item, shape in zip(macdraft.read(data).objects, shapes, strict=True):
        [text] = item.shapes
        # The page is taller than the sheet, and has it at the top.
        x, y = shape.position
        assert text.position[:2] == near((x, y + 6016 / 576 - 10), abs=0.02)
        assert (text.text, text.align, text.font) == ("Word", shape.align, "Times 12")
        assert text.angle == near(0 if shape.angle == 0.3 else shape.angle)


@pytest.mark.parametrize(
    ("unit", "ratio", "code", "shown"),
    [("in", 48, 0x25, 48), ("mm", 100, 0x23, 100), ("ft", 96, 0x2A, 96), ("m", 25, 0x1F, 50), ("in", 3, 0x11, 4)],
)
def test_scales(unit, ratio, code, shown):
    size = 25.4 * ratio / model.UNITS[unit]  # an inch on paper
    after, notes = written(made(Line([(size, size), (2 * size, size)], PEN), unit=unit, scale=ratio))
    assert after.scale == code
    assert notes == ([] if shown == ratio else [f"MacDraft doesn't have the scale 1:{ratio}, so it's at 1:{shown}"])


def test_a_drawing_without_a_sheet_gets_one():
    points = [(-500, -500), (9000, 4000)]
    for size, code in ((1, 0x2F), (1000, None)):
        drawing = made(Line([(x * size, y * size) for x, y in points], PEN), unit="mm", scale=0, sheet=None)
        if not code:
            with pytest.raises(oldcad.FormatError, match="too big"):
                macdraft.write(drawing)
            continue
        after, _ = written(drawing)
        top, left, bottom, right = after.records[0].page_box
        assert 0 < top < bottom < 6016 and 0 < left < right < 4608


def test_a_bigger_sheet():
    after, notes = written(made(Line([(1, 1), (20, 15)], PEN), sheet=(24, 18)))
    assert not notes
    assert [after.number(place) for place in (raw.PAGES, raw.PAGES + 2)] == [3, 2]
    assert (after.number(raw.WIDTH), after.number(raw.HEIGHT)) == (3 * 4608, 2 * 6016)


def test_what_it_does_not_have():
    red = replace(PEN, colour=Colour(2, (255, 0, 0)), width=10 * 25.4 / 72)
    _, notes = written(made(Line([(1, 1), (2, 2)], red)))
    assert notes == ["A colour became the nearest one there is", "A line has the nearest width there is"]


@pytest.mark.parametrize("name", ["risccad-8/coach,020", "claris-cad/seed-drying-screen.cad.bin", "risccad-8/all,020"])
def test_drawings_from_other_programs(name):
    data, _ = macdraft.write(oldcad.read(DATA / name))
    drawing = oldcad.read(data)
    assert drawing.program == "MacDraft" and macdraft.write(drawing)[0] == data


def test_a_slice_keeps_the_line_around_it():
    """The program doesn't draw the straight sides of a slice, so those are lines of their own."""
    found = oldcad.read(oldcad.dumps(oldcad.read(DATA / "easy-draw-atari/fine/PIEFLIP.GEM"), "macdraft"))
    shapes = [shape for item in found.objects for shape in item.picture]
    assert sorted(type(shape).__name__ for shape in shapes if shape.pen) == ["Arc", "Line"]
    [sides] = [shape for shape in shapes if isinstance(shape, Line)]
    assert [math.dist(*pair) for pair in zip(sides.points, sides.points[1:])] == near([0.5, 0.5], abs=0.01)
