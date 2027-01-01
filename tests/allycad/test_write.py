"""Drawings written as AllyCAD files."""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import allycad
from oldcad.formats.allycad import document as raw
from oldcad.formats.allycad import patterns, tables
from oldcad.formats.allycad.write import SOLID, _line_type, pattern_of
from oldcad.model.drawing import Drawing, Layer, Object, Sheet
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Outline, Pen, Text
from oldcad.shared import curves, raster
from tests.dimension_sheet import found, sheet
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "allycad" / "fine"
RED, BLUE = (Colour(number, tables.PENS[number]) for number in (1, 8))
PEN = Pen(colour=BLUE)


def written(*shapes, scale=1.0, **fields):
    """The drawing that comes back, and the notes."""
    items = [Object(number, "thing", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    fields = {"unit": "mm", "layers": {0: Layer(0, RED, "0", scale=scale)}, **fields}
    data, notes = allycad.write(Drawing("", items, **fields))
    return allycad.read(data), [str(note) for note in notes]


def test_symbols_are_at_the_scale_of_the_drawing():
    """The program shows nothing of them otherwise."""
    after = allycad.read(allycad.write(oldcad.read(DATA / "draftchoice" / "wagon.dch"))[0])
    scales = {symbol.source.record.get("d", 34) for symbol in after.symbols}
    assert scales == {after.source.scale} != {1}
    records = [
        record if record.kind != raw.BLOCK else record.changed("d", 34, after.source.scale * 2)
        for record in after.source.records
    ]
    twice = allycad.read(b"".join(record.data for record in records))
    sizes = [
        max(abs(value) for line in _lines(one.symbols[0]) for point in line for value in point)
        for one in (after, twice)
    ]
    assert sizes[1] == pytest.approx(2 * sizes[0])


def _lines(symbol):
    return [
        curves.flatten(shape, 1) for item in symbol.children for shape in item.shapes if isinstance(shape, (Line, Arc))
    ]


def _flat(points):
    return [value for point in points for value in point]


def only(*shapes, **fields):
    drawing, notes = written(*shapes, **fields)
    assert notes == []
    return [shape for item in drawing.objects for shape in item.shapes]


PATHS = sorted(path for path in (DATA / "allycad").rglob("*.[dD][rR][gG]") if path.parent.name != "dos")


@pytest.mark.parametrize("path", PATHS, ids=lambda path: path.stem)
def test_unchanged_files_are_the_same(path):
    assert allycad.write(oldcad.read(path)) == (path.read_bytes(), [])


@pytest.mark.parametrize("number", [2, 3, 4, 8, 11, 14, 17])
def test_line_types_are_the_ones_that_it_writes(number):
    kind = next(kind for kind in tables.LINE_TYPES if kind[0] == number)
    records = [
        record.data
        for path in [*FINE.glob("line-*.drg"), *(DATA / "allycad").glob("*.DRG")]
        for record in oldcad.read(path).source.settings
        if record.kind == raw.LINE_TYPE and record.get("H", 10) == number
    ]
    if not records:
        pytest.skip("no file has one")
    assert _line_type(*kind).data == records[0]


def test_records_are_the_ones_that_it_writes():
    """The line, circle and arc of a file, made again from the general drawing."""
    for name in (
        "line",
        "circle",
        "arc-cw",
        "ellipse-30deg",
        "line-width7",
        "line-pen8",
        "polyline",
        "polyline-bezier4",
    ):
        drawing = oldcad.read(FINE / f"{name}.drg")
        theirs = [part.data for item in drawing.source.tree()[1] for part in item.parts]
        ours = allycad.read(allycad.write(replace(drawing, source=None))[0])
        mine = [part.data for item in ours.source.tree()[1] for part in item.parts]
        assert len(mine) == len(theirs) == 1
        numbers = [struct.unpack_from("<4d", data, 12) for data in (mine[0], theirs[0])]
        if name.startswith("polyline"):
            assert mine[0][36:52] == theirs[0][36:52]
            continue
        assert numbers[0] == pytest.approx(numbers[1], abs=1e-3)
        assert mine[0][48:] == theirs[0][48:] or mine[0][60:74] == theirs[0][60:74], name


def test_changing_one_thing():
    """Everything else keeps its records."""
    drawing = oldcad.read(FINE / "everything.drg")
    records = [record.data for item in drawing.source.tree()[1] for record in [item.record, *item.parts]]
    drawing.objects.append(Object(9999, "line", 0, shapes=[Line([(0, 0), (1, 1)], PEN)]))
    drawing.layers[9] = Layer(9, BLUE, "ADDED", scale=1.0)
    data, notes = allycad.write(drawing)
    after = allycad.read(data)
    assert notes == []
    assert [record.data for item in after.source.tree()[1] for record in [item.record, *item.parts]][
        : len(records)
    ] == records
    assert after.objects[-1].shapes[0].points[1] == pytest.approx((1, 1))
    assert [layer.name for layer in after.layers.values()] == [
        *(layer.name for layer in oldcad.read(FINE / "everything.drg").layers.values()),
        "ADDED",
    ]


def test_changes_with_blocks():
    drawing = oldcad.read(FINE / "block-nested.drg")
    drawing.objects.append(replace(drawing.objects[0], id=9999, source=None))
    after = allycad.read(allycad.write(drawing)[0])
    assert [symbol.name for symbol in after.symbols] == ["FLAG", "OUTER"]
    assert after.objects[-1].shapes[0].name == "OUTER"


def test_lines_and_curves():
    curve = Bezier([(0, 0), (10, 20), (20, 0), (30, 10), (40, 20), (50, 0), (60, 10)], PEN, 3)
    outline = Outline([Line([(0, 0), (9, 0)], PEN), Arc((9, 5), 5, -math.pi / 2, math.pi / 2, PEN)], PEN)
    turned = Ellipse((5, 5), (6, 14), 0.5, 0.3, 2, PEN)
    line, bend, round_, oval, back = only(
        Line([(0, 0), (1, 2), (3, 4)], PEN), curve, outline, turned, Arc((0, 0), 5, 2, 1, PEN)
    )
    assert _flat(line.points) == pytest.approx((0, 0, 1, 2, 3, 4))
    assert (bend.degree, _flat(bend.points)) == (3, pytest.approx(_flat(curve.points)))
    assert [type(part) for part in round_.parts] == [Line, Arc]
    assert (oval.radii, oval.angle, oval.start, oval.end) == (
        pytest.approx((6, 14)),
        *map(pytest.approx, (0.5, 0.3, 2)),
    )
    assert (back.start, back.end) == pytest.approx((2, 1))


def test_pens():
    wide, thick, dashed = only(
        Line([(0, 0), (9, 0)], Pen(width=0.7, on_paper=True, colour=BLUE)),
        Line([(0, 0), (9, 0)], Pen(3, colour=RED)),
        Line([(0, 0), (90, 0)], Pen(dashes=(4.95, 2.55), on_paper=True, colour=Colour(by="layer"))),
    )
    assert (wide.pen.width, wide.pen.colour) == (pytest.approx(0.7), BLUE)
    assert thick.pen.width == pytest.approx(0.7)
    assert dashed.pen.dashes == pytest.approx((4.95, 2.55))
    assert dashed.pen.colour.by == "layer"


def test_dashes_that_it_doesn_t_have():
    drawing, notes = written(Line([(0, 0), (90, 0)], Pen(dashes=(1, 9), on_paper=True)))
    assert notes == ["A line has the nearest style there is"]
    assert drawing.objects[0].shapes[0].pen.dashes


def test_areas():
    square = [(0, 0), (20, 0), (20, 20), (0, 20)]
    hole = Arc((10, 10), 5, 0, math.tau, PEN)
    black = Fill(Colour(14, (0, 0, 0)))
    solid, filled = only(Area([square, hole], black), Area([square], Fill(BLUE), Pen(colour=RED)))
    assert (solid.pen, len(solid.boundaries), solid.fill.colour.rgb) == (None, 2, (0, 0, 0))
    assert (filled.pen.colour, filled.fill.colour.rgb) == (RED, (0, 0, 255))


def test_hatches():
    square = [(0, 0), (20, 0), (20, 20), (0, 20)]
    for number in patterns.KNOWN[1:]:
        lines, marks = patterns.lines(number, 2), patterns.marks(number, 2)
        fill = Fill(BLUE, lines=lines) if lines else Fill(BLUE, marks=marks)
        same, size = pattern_of(fill)
        # Some are others at another size.
        assert size == pytest.approx(2) or same < number
        assert _flat(patterns.lines(same, size)) == pytest.approx(_flat(lines))
        ours, theirs = ([(*mark.end, *mark.row) for mark in found] for found in (patterns.marks(same, size), marks))
        assert _flat(ours) == pytest.approx(_flat(theirs))
    (area,) = only(Area([square], Fill(BLUE, lines=((math.pi / 4, 2.5),))))
    assert area.fill.lines[0] == pytest.approx((math.pi / 4, 2.5))
    assert pattern_of(Fill(BLUE)) is None


@pytest.mark.parametrize("align", ["left", "centre", "right"])
def test_text_stays_where_it_is(align):
    text = Text((10, 20), "Abc", "Times New Roman", 4, 3, 0.5, 0.2, align, bold=True, pen=PEN)
    (found,) = only(text)
    assert (found.text, found.font, found.bold, found.pen.colour) == ("Abc", "Times New Roman", True, BLUE)
    assert found.height == pytest.approx(4)
    assert found.angle == pytest.approx(0.5, abs=0.001)
    assert found.slant > 0
    left = {"left": 0, "centre": -0.5, "right": -1}
    # It's always read as being from the left.
    ends = [
        tuple(
            one.position[n] + left[one.align] * one.length * turn(one.angle)
            for n, turn in enumerate((math.cos, math.sin))
        )
        for one in (found, replace(text, length=found.length))
    ]
    assert ends[0] == pytest.approx(ends[1], abs=0.02)


@pytest.mark.parametrize(("unit", "number"), [("mm", 0), ("m", 1), ("in", 2), ("ft", 5), ("km", 3)])
def test_units(unit, number):
    drawing, _ = written(Line([(1, 2), (3, 4)], PEN), unit=unit, scale=None)
    assert drawing.unit == unit
    assert drawing.source.one(raw.PAPER).get("H", 52) == number
    # The program only looks at the ones in the first record.
    about = drawing.source.records[0]
    assert (about.data[33], about.get("f", 36)) == (number, pytest.approx(drawing.source.scale))
    assert about.get("d", 386) == drawing.source.one(raw.PAPER).get("d", 238)
    assert drawing.objects[0].shapes[0].points[1] == pytest.approx((3, 4))


def test_scales():
    """A drawing without a scale fits on the paper, with a scale that people use."""
    for size, scale in ((200, 1), (1000, 5), (30000, 100)):
        drawing, _ = written(Line([(0, 0), (size, 0)], PEN), scale=None)
        assert drawing.source.scale == scale
    drawing, _ = written(Line([(0, 0), (1, 0)], PEN), unit="m", sheets=[Sheet(1, 1, "in")])
    assert drawing.unit == "in"


def test_the_background():
    drawing, _ = written(paper=(85, 85, 85))
    assert drawing.paper == (85, 85, 85)
    assert drawing.source.one(raw.SCREEN).data[65] == SOLID


@pytest.mark.parametrize("name", ["testsheet", "wagon", "shed", "symbols", "dims"])
def test_drawings_from_another_program(name):
    """They look the same but for the letters and colours, which was also so in the program."""
    before = oldcad.read(DATA / "draftchoice" / f"{name}.dch")
    after = allycad.read(allycad.write(before)[0])
    size, frame = (600, 440), raster.frame(before)
    scale = min(size[0] / frame.millimetres[0], size[1] / frame.millimetres[1])
    # The scale isn't the same, so neither is the size on paper.
    other = raster.frame(after)
    times = other.millimetres[0] / frame.millimetres[0]
    pictures = [
        raster.render(before, size, (scale, scale), 1 / scale, frame),
        raster.render(after, size, (scale / times, scale / times), times / scale, other),
    ]
    assert wrong_pixels(*(picture.convert("L") for picture in pictures), reach=2) < 25


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    """An angle of the program's own always has the end of its arc twice."""
    after = allycad.read(allycad.write(sheet(drawn=drawn))[0])
    assert [size for size, _ in found(after)] == ["100", "80", "100", "85.29", "R50", "Ø100", "60.26°", "100", "100"]
    (angle,) = [part for item in after.source.tree()[1] for part in item.parts if part.kind == raw.ANGLE]
    assert angle.all("2d", 44) == angle.all("2d", 98)


def test_dimensions_are_the_ones_that_it_writes():
    """One of its own, made again from the general drawing."""
    for name in ("dim-horizontal", "dim-vertical", "dim-slope", "dim-radius", "dim-radius-arc"):
        drawing = oldcad.read(FINE / f"{name}.drg")
        again = allycad.read(allycad.write(replace(drawing, source=None))[0])
        theirs, mine = (
            next(part for item in one.source.tree()[1] for part in item.parts if part.kind in (7, 8, 9))
            for one in (drawing, again)
        )
        assert mine.kind == theirs.kind
        assert mine.all("6d", 12) == pytest.approx(theirs.all("6d", 12), abs=100), name
        assert mine.all("2H", 92) == theirs.all("2H", 92)
        assert len(mine.data) == len(theirs.data)


def test_new_dimensions_in_an_old_file():
    """They get the sizes that are there, unless that would look quite different."""
    drawing = oldcad.read(FINE / "dim-horizontal.drg")
    settings = drawing.source.one(raw.DIMENSION_STYLE).data
    for number, size in enumerate((2.4, 9)):
        item = sheet("level", size=size).objects[1]
        drawing.objects.append(replace(item, id=900 + number, layer=next(iter(drawing.layers))))
    data, notes = allycad.write(drawing)
    after = allycad.read(data)
    assert after.source.one(raw.DIMENSION_STYLE).data == settings
    assert [size for size, _ in found(after)] == ["50", "100"]
    assert [note.text for note in notes] == ["A dimension became lines and text"]


def test_an_area_whose_edge_is_a_line():
    square = Line([(0, 0), (4, 0), (4, 4), (0, 4)], PEN, True)
    drawing = oldcad.read(FINE / "line.drg")
    drawing.objects[0].shapes = [Area([square, [(1, 1), (2, 1), (2, 2)]], Fill(BLUE))]
    after = allycad.read(allycad.write(drawing)[0])
    assert len(after.objects[0].source.parts) == 7
