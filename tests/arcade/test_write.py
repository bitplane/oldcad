"""Drawings that oldcad made or changed, saved for ARCADE. The program opened and saved some of the same kinds again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import arcade
from oldcad.formats.arcade import document as raw
from oldcad.formats.arcade import tables
from oldcad.formats.arcade.document import Document
from oldcad.formats.arcade.write import MOST_CORNERS, MOST_LETTERS
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "arcade-atari"
SHEET = 16 * 25.4, 11 * 25.4
BLACK, WHITE = Colour(rgb=(0, 0, 0)), Colour(rgb=(255, 255, 255))
INK = Pen(colour=BLACK)
SQUARE = [(50, 50), (150, 50), (150, 150), (50, 150)]
near = pytest.approx


def made(*shapes, sheet=True, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    drawing = model.Drawing("test", objects, unit, layers={1: model.Layer(1, BLACK)}, **more)
    if sheet:
        drawing.sheets, drawing.views = [model.Sheet("", SHEET, "mm")], {1: model.View()}
        for item in objects:
            item.view = 1
    return drawing


def written(drawing):
    data, notes = arcade.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["arcade"]]
    found = Document.parse(data)
    assert found.to_bytes() == data and not found.problem
    return found, [note.text for note in notes]


def drawn(found):
    """The records of a file without the ones of groups, as a shape can need several."""
    return [record for record in found.layers[1].records if record.kind != raw.GROUP]


def records(*shapes):
    found, notes = written(made(*shapes))
    assert notes == []
    return drawn(found)


def dark(drawing):
    """How many black dots a picture of a drawing has."""
    return raster.draw(drawing, dpi=80)[0].convert("L").point(lambda value: 255 * (value < 128)).histogram()[255]


def without_sources(path):
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def _look(record):
    """What can be seen of a record, where several numbers mean the same."""
    if record.kind == raw.TEXT:
        return (*record.values[:6], record.values[7])
    if record.kind == raw.GROUP:
        return record.values
    flag, pattern, style, weight, colour, paint, mode, *places = record.values
    if record.kind == raw.LINE:
        return flag, style, weight, colour, mode, places
    fill = tables.fill(pattern, mode) if paint & 1 else None
    if record.kind == raw.ARC and places[-1] in (0, 3600):
        places[-1] = 0
    return fill and (fill.dots, fill.back), flag, style, weight, colour, paint, places


PLAIN = [path for path in sorted((MINE / "fine").glob("*.BID"))]
# These have something that can't be told from the shapes, such as what one that's see-through would be filled with.
ODD = {"ALL", "RTRANS", "RNOFILL", "RXOR", "UMLAUT", "RREVERS"}


@pytest.mark.parametrize("path", [path for path in PLAIN if path.stem not in ODD], ids=lambda path: path.stem)
def test_a_new_file_has_the_same_records(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    theirs = Document.parse(path.read_bytes()).layers[1]
    ours, notes = written(without_sources(path))
    assert notes == [] and len(ours.layers[1].records) == len(theirs.records)
    for one, two in zip(ours.layers[1].records, theirs.records, strict=True):
        assert (one.kind, one.text) == (two.kind, two.text)
        # The program's boxes are in whole dots, of 25, and the one of a turned text is from before it was turned.
        assert one.box == near(two.box, abs=50 if path.stem == "TANGLE" else 30)
        assert _look(one) == _look(two)


def test_only_what_changed_is_written_again():
    drawing = oldcad.read(MINE / "WIRES.BID")
    before = Document.parse((MINE / "WIRES.BID").read_bytes()).layers[1]
    place = next(place for place, item in enumerate(drawing.objects) if item.word == "line")
    drawing.objects[place].shapes = [replace(drawing.objects[place].shapes[0], points=[(10, 10), (20, 10)])]
    after, notes = written(drawing)
    assert notes == [] and (after.layers[1].check, after.layers[1].spare) == (before.check, before.spare)
    changed = [one for one, two in zip(after.layers[1].records, before.records, strict=True) if one != two]
    assert [record.values[raw.LOOK :] for record in changed] == [(500, 13470, 1000, 13470)]


def test_a_changed_drawing_becomes_a_layer():
    drawing = oldcad.read(MINE / "fine/LAY2.ZNG")
    drawing.objects.pop()
    after, notes = written(drawing)
    assert after.kind == raw.LAYER and any("only has the names" in note for note in notes)
    assert after.layers[1].records == Document.parse((MINE / "fine/L1.BID").read_bytes()).layers[1].records


def test_symbols_stay_a_file_of_them():
    drawing = oldcad.read(MINE / "fine/MINE.SMD")
    wedge = drawing.symbols[0]
    drawing.symbols.append(
        model.Object(
            900, "symbol", name="NEW", children=[model.Object(901, "line", shapes=[Line([(5, 5), (9, 9)], INK)])]
        )
    )
    after, notes = written(drawing)
    library = after.library
    assert (after.kind, notes, library.highest) == (raw.LIBRARY, [], wedge.source.number + 1)
    assert library.symbols[0] == wedge.source and library.symbols[1].title == b"NEW"
    group, line = library.symbols[1].records
    assert (group.kind, group.box) == (raw.GROUP, line.box)
    assert line.box == (0, 0, 200, 200) and line.values[raw.LOOK :] == (0, 200, 200, 0)
    # The little picture is in the middle of its frame, as in the program's own files.
    assert library.symbols[1].scale == near(20 / 200) and library.symbols[1].corner == (44, 3)
    assert wedge.source.corner == (39, 3)
    again = arcade.read(after.to_bytes())
    assert [symbol.name for symbol in again.symbols] == ["WEDGE", "NEW"] and again.problem == ""


def test_lines():
    found = records(Line([(10, 270), (30, 270), (30, 250)], replace(INK, weight=3)))
    assert [(record.kind, record.values[3], record.values[raw.LOOK :]) for record in found] == [
        (raw.LINE, 3, (500, 470, 1500, 470)),
        (raw.LINE, 3, (1500, 470, 1500, 1470)),
    ]
    (box,) = records(Line([(10, 270), (30, 270), (30, 250), (10, 250)], INK, True))
    assert (box.kind, box.values[raw.LOOK :]) == (raw.BOX, (500, 470, 1500, 1470))
    found, notes = written(made(Line([(10, 10), (90, 10)], replace(INK, weight=4))))
    assert found.layers[1].records[0].values[3] == 3 and notes == ["A line has the nearest width there is"]


def test_dashes_of_a_curve():
    """Each line starts them again, so short ones have to be cut up here."""
    points = [(50 + n / 2, 50 + 20 * math.sin(n / 30)) for n in range(200)]
    found, notes = written(made(Line(points, replace(INK, dots=tables.STYLES[2]))))
    assert any("dashes of a curve" in note for note in notes)
    assert {record.values[2] for record in drawn(found)} == {1}
    assert dark(arcade.read(found.to_bytes())) < 0.85 * dark(made(Line(points, INK)))


def test_curves():
    whole, part = records(Arc((60, 200), 20, 0, math.tau, INK), Ellipse((60, 200), (20, 10), 0, 0, math.pi, INK))
    assert whole.values[raw.LOOK + 2 :] == (1000, 1000, 0, 3600)
    assert part.values[raw.LOOK + 2 :] == (1000, 500, 0, 1800)
    found, notes = written(made(Ellipse((60, 200), (20, 10), 0.5, 0, math.tau, INK)))
    assert {record.kind for record in drawn(found)} <= {raw.LINE, raw.POLYGON} and "short lines" in notes[0]


def test_an_area_has_no_more_corners_than_the_program_can_open():
    points = [
        (150 + size * math.cos(n * math.tau / 400), 150 + size * math.sin(n * math.tau / 400))
        for n in range(400)
        for size in [100 if n % 2 else 80]
    ]
    drawing = made(Area([points], Fill(BLACK), INK))
    found, _ = written(drawing)
    corners = [(len(r.values) - raw.LOOK) // 2 for r in drawn(found) if r.kind == raw.POLYGON]
    assert len(corners) > 2 and max(corners) <= MOST_CORNERS
    assert dark(arcade.read(found.to_bytes())) == near(dark(drawing), rel=0.05)


def test_a_hole_stays_empty():
    hole = [(80, 80), (120, 80), (120, 120), (80, 120)]
    image = raster.draw(arcade.read(written(made(Area([SQUARE, hole], Fill(BLACK))))[0].to_bytes()), dpi=80)[0]
    size, high = 80 / 25.4, image.size[1]
    shades = [image.convert("L").getpixel((round(x * size), high - round(100 * size))) for x in (60, 100, 140)]
    assert shades == [0, 255, 0]


@pytest.mark.parametrize("pattern", [1, 9, 20])
def test_white_dots_on_black(pattern):
    fill = replace(tables.fill(pattern), colour=WHITE, back=BLACK)
    drawing = made(Area([SQUARE], fill))
    found, notes = written(drawing)
    assert notes == [] and [record.values[6] for record in drawn(found)] == [1, 4]
    monochrome = dark(arcade.read(found.to_bytes()))
    assert monochrome == near(dark(drawing), rel=0.03)


def test_words():
    text = Text((20, 200), "Größe", "", 7.5, 5, math.pi / 2, math.radians(10), pen=INK)
    (record,) = records(text)
    assert record.text == b"Groesse"
    assert record.values[1:6] == (1000, 3970, 90, 10, 500)
    long = replace(text, text="x " * 90, height=1, width=0.5)
    found, _ = written(made(long))
    assert len(found.layers[1].records) > 1
    assert max(len(record.text) for record in drawn(found)) <= MOST_LETTERS


def test_words_only_have_letters_that_the_program_has():
    """It crashes with some of the others."""
    found, notes = written(made(Text((20, 200), "“½” ÄÖ §≥漢", "", 7.5, 5, pen=INK)))
    (record,) = found.layers[1].records
    assert all(32 <= code < 127 for code in record.text) and b"AeOe" in record.text and notes


def test_white_words_are_left_out():
    found, notes = written(made(Text((22, 200), "AB", "", 3.8, 2.5, pen=Pen(colour=WHITE))))
    assert found.layers[1].records == [] and any("White words" in note for note in notes)


def test_a_white_line_on_black_paper():
    found, _ = written(made(Line([(10, 10), (50, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)))
    assert len(found.layers[1].records) == 1
    assert dark(arcade.read(found.to_bytes())) > 100


def test_a_white_line_over_something_black():
    drawing = made(Area([SQUARE], Fill(BLACK)), Line([(50, 50), (150, 150)], Pen(colour=WHITE)))
    found, _ = written(drawing)
    assert [record.kind for record in found.layers[1].records] == [raw.BOX, raw.POLYGON]
    assert dark(arcade.read(found.to_bytes())) < dark(made(drawing.objects[0].shapes[0]))


def test_groups_in_groups():
    """The program opened one like this, showed it all and took it apart."""
    line = Line([(10, 10), (50, 50)], INK)
    inner = model.Object(2, "group", 1, children=[model.Object(n, "", 1, shapes=[line]) for n in (3, 4)])
    outer = model.Object(1, "group", 1, children=[inner, model.Object(5, "", 1, shapes=[line])])
    drawing = made()
    drawing.objects = [outer]
    found, _ = written(drawing)
    kinds = [(record.kind, record.values[0]) for record in found.layers[1].records]
    assert kinds == [(raw.GROUP, 0), (raw.GROUP, 1), (raw.LINE, 1), (raw.LINE, 1), (raw.LINE, 1)]
    assert [record.values[2] for record in found.layers[1].records[:2]] == [2, 2]
    (again,) = arcade.read(found.to_bytes()).objects
    assert [len(child.children) for child in again.children] == [2, 0]


def test_a_drawing_without_a_sheet_gets_a_scale():
    found, notes = written(made(Line([(0, 0), (30, 20)], INK), sheet=False, unit="m"))
    assert any("1:100 on the sheet" in note for note in notes)
    left, top, right, low = found.layers[1].records[0].box
    assert (right - left, low - top) == near((15000, 10000), abs=1)


def test_nothing_is_still_a_layer():
    found, _ = written(made())
    assert found.kind == raw.LAYER and found.layers[1].records == []


def test_something_very_far_away():
    found, notes = written(made(Line([(10, 10), (1e9, 10)], INK), Arc((0, 0), 1e7, 0, 1, INK)))
    assert max(abs(value) for record in drawn(found) for value in record.values) <= 0x7FFF
    assert any("cut off" in note for note in notes)


@pytest.mark.parametrize(
    "name",
    [
        "xcad/windpump.xdr",
        "xcad/dimensions.xdr",
        "draftchoice/wagon.dch",
        "easy-draw-atari/EGGLABEL.GEM",
        "turbocad-4/tree-bench.dxf",
        "fastcad-32/school-orchard-r12.dxf",
        "designcad/light-tower.dcd",
        "multicad-atari/CHECKERS.MDF",
        "supercad/hive.zng",
    ],
)
def test_drawings_from_other_programs(name):
    data, notes = arcade.write(oldcad.read(DATA / name))
    after = arcade.read(data)
    assert after.problem == "" and notes and dark(after) > 500
    # What has been read is the same when it's written again.
    assert arcade.write(after) == (data, [])
