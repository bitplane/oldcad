"""Drawings that oldcad made or changed, saved for JIL2D. The program opened files like these, and saved the same again."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import CannotWrite
from oldcad.formats import jil2d
from oldcad.formats.jil2d import document as raw
from oldcad.formats.jil2d.document import Document
from oldcad.model.drawing import Drawing, Layer
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Lines, Pen, Text, named
from oldcad.shared import dimensions, raster
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data/jil2d"
DRAWINGS = sorted(DATA.rglob("*.DWG"))
BLACK, WHITE, RED = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0)))
PEN = Pen(colour=BLACK)
NOTHING = "EMPTY", "POINT", "POINTS3", "ARC2"  # what nobody sees
ODD = "TXTACC", "TXTSYM"  # they have letters that the program doesn't


def near(value, off=1e-6):
    return pytest.approx(value, abs=off)


def made(*shapes, unit="in", **more):
    """A drawing that's at its real size on the sheet."""
    new = Drawing("test", [], unit, **{"layers": {1: Layer(1, BLACK, scale=1)}, **more})
    for shape in shapes:
        new.add(shape, layer=1)
    return new


def written(drawing):
    data, notes = jil2d.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["jil2d"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing):
    return oldcad.read(jil2d.write(drawing)[0])


def one(drawing):
    """The one shape that there is after it's written and read."""
    ((shape,),) = (item.shapes for item in again(drawing).objects)
    return shape


def bare(drawing):
    """Without what it was read from."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                shape.style = None
    return drawing


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_looks_the_same(path):
    drawing = bare(oldcad.read(path))
    after = again(drawing)
    if path.stem not in (*NOTHING, *ODD):
        pictures = (raster.draw(each, size=(600, 440))[0].convert("L") for each in (drawing, after))
        assert wrong_pixels(*pictures) < 0.5


def test_changes_leave_the_rest_alone():
    drawing = oldcad.read(DATA / "fine/MIXED.DWG")
    before = drawing.source
    drawing.objects[0].shapes[0].points[0] = (0.5, 1)
    drawing.layers[5] = Layer(5, BLACK)
    drawing.add(Line([(0, 0), (1, 0)], PEN), layer=5)
    after, _ = written(drawing)
    assert after.records[0].points[0][:2] == (0.5, 1)
    assert after.records[1:-1] == before.records[1:]
    assert (after.records[-1].layer, after.copies) == (5, before.copies)


def test_a_copy_of_a_figure_stays_one_when_it_moves():
    drawing = oldcad.read(DATA / "fine/MYFIGTWO.DWG")
    shape = drawing.objects[0].shapes[0]
    shape.place = type(shape.place).at((7, 3), (2, 2), math.pi / 3)
    after, notes = written(drawing)
    assert not notes
    assert (after.copies[0].name, after.copies[0].place) == (b"flag", (7, 3))
    assert (after.copies[0].angle, after.copies[0].scale) == (near(math.pi / 3), near(2))


def test_a_figure_that_is_not_here_stays_one():
    drawing = oldcad.read((DATA / "fine/MYFIGTWO.DWG").read_bytes())
    drawing.add(Line([(0, 0), (1, 0)], PEN), layer=0)
    after, _ = written(drawing)
    assert after.copies == drawing.source.copies


def test_lines_and_arcs():
    assert one(made(Line([(0, 0), (3, 0), (3, 2)], PEN))).points == [(0, 0), (3, 0), (3, 2)]
    assert one(made(Line([(0, 0), (3, 0), (3, 2)], PEN, closed=True))).closed
    for start, end in ((0.5, 2), (2, 0.5), (-1, 4), (0, math.tau)):
        arc = one(made(Arc((1, 2), 1.5, start, end, PEN)))
        assert (arc.centre, arc.radius) == (near((1, 2)), near(1.5))
        assert (math.cos(arc.start - start), arc.end - arc.start) == (near(1), near(end - start))


def test_what_goes_on_from_the_line_before_is_one_line():
    drawing = made()
    drawing.add(Line([(0, 0), (2, 0)], PEN), Arc((2, 1), 1, -math.pi / 2, math.pi / 2, PEN), layer=1)
    document, _ = written(drawing)
    ((*_, last),) = (record.points for record in document.records)
    assert last == (near(2), near(2), raw.ON_ARC)


def test_long_lines_are_several():
    points = [(x / 10, math.sin(x / 10)) for x in range(1000)]
    document, notes = written(made(Line(points, PEN)))
    assert [len(record.points) for record in document.records] == [300, 300, 300, 103]
    assert document.records[1].points[0][:2] == document.records[0].points[-1][:2]
    assert any("300 points" in note for note in notes)


@pytest.mark.parametrize(
    ("pen", "style"),
    [(Pen(), 1), (Pen(dots=(10, 4)), 2), (Pen(weight=3), 3), (Pen(dots=(1, 3)), 4), (Pen(dots=(9, 3, 2, 3)), 6)],
)
def test_line_styles(pen, style):
    document, _ = written(made(Line([(0, 0), (9, 0)], pen)))
    assert document.records[0].look >> raw.STYLE == style


@pytest.mark.parametrize("align", ["left", "centre", "right"])
@pytest.mark.parametrize("angle", [0, 0.5, -2])
def test_texts(align, angle):
    text = Text((3, 4), "Gate 12", "", 0.25, 0.2, angle, align=align, pen=PEN, length=6.83 * 0.25)
    after = one(made(text))
    assert (after.text, after.align) == ("Gate 12", align)
    assert (after.position, after.height, after.angle) == (near((3, 4)), near(0.25), near(angle))


def test_texts_keep_their_length_with_smaller_letters():
    after = one(made(Text((0, 0), "Narrow", "", 0.25, 0.1, pen=PEN, length=1.2)))
    assert after.length == near(1.2)
    assert after.height < 0.25


def test_several_rows():
    rows = Text((0, 5), "one\ntwo", "", 0.25, 0.2, line_spacing=1.5, pen=PEN, length=0.7)
    after = one(made(rows))
    assert (after.text, after.position) == ("one\ntwo", near((0, 5)))


def test_letters_that_it_does_not_have():
    # An @ makes the program draw for ever.
    document, notes = written(made(Text((0, 0), "Ørsted @ 20° ± “é”", "", 0.25, 0.2, pen=PEN)))
    assert document.records[0].words == b'\x0frsted ? 20\x01 \x14 "e"'
    assert "Some of the letters became the nearest ones that the program has" in notes


def test_slanted_and_mirrored_texts_are_lines():
    for look in ({"slant": 0.3}, {"mirrored": True}):
        document, _ = written(made(Text((0, 0), "HI", "", 0.25, 0.2, pen=PEN, **look)))
        assert document.records and not any(record.is_text for record in document.records)


def test_areas():
    square = [(0, 0), (2, 0), (2, 1), (0, 1)]
    for shape in (Area([square], Fill(BLACK)), hatched([square], 0.25, 0.5, PEN)):
        document, _ = written(made(shape))
        assert {record.layer for record in document.records} == {raw.HATCHES}
        assert all([point[2] for point in record.points] == [0, 8] * (len(record.points) // 2)
                   for record in document.records)  # fmt: skip
    _, notes = written(made(Area([square], Fill(WHITE))))
    assert "An area that's the colour of the paper doesn't hide what's behind it" in notes


def test_everything_is_black():
    document, notes = written(made(Line([(0, 0), (1, 0)], Pen(colour=RED)), Line([(0, 1), (1, 1)], Pen(colour=WHITE))))
    assert len(document.records) == 1
    assert "Everything is black" in notes


@pytest.mark.parametrize("unit", ["mm", "in"])
@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(unit, drawn):
    drawing = sheet(drawn=drawn)
    drawing.unit = unit
    after = again(drawing)
    assert after.unit == unit
    assert found(after) == [
        ("100", "100"), ("80", "80"), ("100", "100"), ("R50", "R50"), ("Ø100", "Ø100"), ("60.26°", "60.2551°"),
        ("100", "about 100"),
    ]  # fmt: skip


@pytest.mark.parametrize(("start", "end"), [(0.3, 1.5), (2, 3.4), (3.5, 5.2), (5.5, 6.8)])
def test_angles_all_the_way_round(start, end):
    first, second, on = ((9 * math.cos(way), 9 * math.sin(way)) for way in (start, end, (start + end) / 2))
    roles = "corner", "first", "second", "line"
    drawing = made()
    drawing.add(Dimension("angle", named(roles, [(0, 0), first, second, on]), pen=PEN), layer=1, word="dimension")
    after = again(drawing)
    ((measured, says),) = found(after)
    assert float(measured.rstrip("°")) == near(math.degrees(end - start), 0.006)
    assert float(says.rstrip("°")) == near(math.degrees(end - start), 1e-4)
    text = next(shape for shape in after.objects[0].drawn if isinstance(shape, Text))
    assert dimensions.middle_of(text, text.length) == near(on, 0.1)


@pytest.mark.parametrize(
    ("unit", "length", "says", "words"),
    [
        ("in", 30.09375, "2' 6 3/32\"", b"#:'\":"),
        ("in", 4.75, "4 3/4", b"#:frac:"),
        ("in", 0.75, "0.75 in", b"0#.## in"),
        ("mm", 12.5, "12,5", b"#.#"),
        ("mm", 1445, "1445 mm", b"#:frac: mm"),
        ("m", 2.5, "2.50", b"#:dimval/1000:"),
    ],
)
def test_ways_to_write_a_number(unit, length, says, words):
    drawing = Drawing("test", [], unit, layers={1: Layer(1, BLACK)})
    drawing.add(
        Dimension("horizontal", [(0, 0), (length, 0), (0, length / 4)], text=says, pen=PEN), layer=1, word="dimension"
    )
    document, _ = written(drawing)
    assert [record.words for record in document.records if record.is_dimension] == [words]
    ((_, after),) = found(oldcad.read(document.to_bytes()))
    assert after == says.replace(",", ".")


def test_a_number_that_it_could_not_write_is_lines():
    drawing = sheet("level")
    item = drawing.objects[-1]
    item.shapes[0].text = "one hundred"
    item.drawn = None
    document, notes = written(drawing)
    assert not any(record.is_dimension for record in document.records)
    assert "A dimension became lines and text" in notes


def test_the_scale_and_the_unit_are_in_text_buffers():
    drawing = made(Text((0, 0), "Hall", "", 250, 200, pen=PEN), unit="mm")
    drawing.layers[1].scale = 50
    document, _ = written(drawing)
    assert document.values == {"DWGSCALE": "0.0007874016", "UNITS": "mm"}
    # The program only uses the last one if there's another before it, which says to do that.
    assert [buffer[:2] for buffer in document.buffers][:2] == [(b"DWGSCALE", b"1"), (b"DWGSCALE", b"0.0007874016")]
    assert document.records[0].height == near(200 / 254 * 250 / 1270, 0.1)
    after = oldcad.read(document.to_bytes())
    assert (after.unit, after.layers[raw.TEXTS].scale) == ("mm", near(50, 1e-4))
    # An inch on paper that's an inch in the drawing is what the program starts with.
    assert not written(made(Line([(0, 0), (1, 0)], PEN)))[0].buffers


def test_too_much_for_it():
    lines = [[(x, 0), (x, 1)] for x in range(66000)]
    with pytest.raises(CannotWrite, match="room"):
        jil2d.write(made(Lines(lines, PEN)))
    _, notes = written(made(Lines(lines[:500], PEN)))
    assert "The shareware can open and show it, but only saves 400 lines" in notes
