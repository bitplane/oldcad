"""Drawings that oldcad made or changed, saved for SuperCAD. The program opened and saved some of the same kinds again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import supercad
from oldcad.formats.supercad import document as raw
from oldcad.formats.supercad import tables
from oldcad.formats.supercad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import atari, raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "supercad"
UNIT = 25.4 / 320
SHEET = 2560 * UNIT, 3624 * UNIT
BLACK, WHITE = Colour(rgb=(0, 0, 0)), Colour(rgb=(255, 255, 255))
INK = Pen(colour=BLACK)
STAR = [
    (60 + 20 * size * math.cos(turn * math.pi / 5), 200 + 20 * size * math.sin(turn * math.pi / 5))
    for turn, size in enumerate([1, 0.45] * 5)
]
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
    data, notes = supercad.write(drawing)
    assert supercad.accepts(data)
    return Document.parse(data), [note.text for note in notes]


def records(*shapes):
    found, notes = written(made(*shapes))
    assert not notes
    return found.layers[1].records


def dark(drawing):
    """How many black dots a picture of a drawing has."""
    return raster.draw(drawing, dpi=80)[0].convert("L").point(lambda value: 255 * (value < 128)).histogram()[255]


def without_sources(path):
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


# These have something that can't be told from the shapes: dashes in a wide line, a round end, a thick letter, a copy
# of words that are bigger or mirrored, or a symbol that's gone.
ODD = {"arten", "formen", "groesst", "hive", "hiveblk", "kasten", "kleinst", "linien", "symbole", "text"}
PLAIN = [path for path in sorted(MINE.rglob("*.zng")) if path.stem not in ODD]


@pytest.mark.parametrize("path", PLAIN, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_records(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    theirs = Document.parse(path.read_bytes())
    ours, notes = written(without_sources(path))
    assert notes == [] and list(ours.layers) == list(theirs.layers)
    for number, layer in ours.layers.items():
        other = theirs.layers[number]
        assert layer.sheet == other.sheet
        for one, two in zip(layer.records, other.records, strict=True):
            assert (one.kind, one.text) == (two.kind, two.text)
            if one.kind == raw.PLACED:
                assert one.values[2:6] == two.values[2:6]  # it can be in another file, or turned and not mirrored
            elif one.kind == raw.SEED:
                assert one.values[2] == two.values[2]  # it can start anywhere in the same place
            else:
                assert one.values == two.values


@pytest.mark.parametrize("name", ["winkel", "ring", "fine/nest", "fine/grkl"])
def test_new_symbols_are_like_the_programs(name):
    theirs = Document.parse((MINE / f"{name}.smd").read_bytes()).libraries[1].symbols
    ours = written(without_sources(MINE / f"{name}.smd"))[0].libraries[1].symbols
    for one, other in zip(ours, theirs, strict=True):
        assert (one.title, one.records) == (other.title, other.records)
        assert (one.size, one.middle) == (other.size, other.middle)


def test_only_what_changed_is_written_again():
    drawing = oldcad.read(MINE / "kasten.zng")
    before = Document.parse((MINE / "kasten.zng").read_bytes())
    line = next(item for item in drawing.objects if item.word == "line")
    line.shapes = [replace(line.shapes[0], points=[(10, 10), (20, 10)])]
    after, notes = written(drawing)
    assert notes == [] and after.order == before.order and after.libraries == before.libraries
    changed = [
        (one, other)
        for number in before.layers
        for one, other in zip(after.layers[number].records, before.layers[number].records, strict=True)
        if one != other
    ]
    assert [one.values[:4] for one, _ in changed] == [(126, 3498, 252, 3498)]


def test_a_layer_stays_one():
    drawing = oldcad.read(MINE / "symbole.bid")
    drawing.objects.pop()
    after, _ = written(drawing)
    before = Document.parse((MINE / "symbole.bid").read_bytes())
    assert after.kind == raw.LAYER
    assert after.layers[1].records == before.layers[1].records[:-1]
    assert after.layers[1].names == before.layers[1].names
    assert 2 * after.layers[1].length == len(after.to_bytes())


def test_symbols_stay_a_file_of_them():
    drawing = oldcad.read(MINE / "fine/grkl.smd")
    drawing.symbols[0].children[0].shapes = [Line([(0, 0), (10, 0)], INK)]
    after, notes = written(drawing)
    library = after.libraries[1]
    assert (after.kind, notes, 2 * library.length) == (raw.LIBRARY, [], len(after.to_bytes()))
    before = Document.parse((MINE / "fine/grkl.smd").read_bytes()).libraries[1]
    assert [symbol.number for symbol in library.symbols] == [2, 1]
    assert library.symbols[0] == before.symbols[1] and library.highest == 2


def test_lines():
    thick = replace(INK, weight=3)
    points = [(10, 270), (30, 270), (30, 250)]
    assert [record.values for record in records(Line(points, thick, ends=("arrow", "arrow")))] == [
        (126, 222, 378, 222, 1, 0, 1, 3),
        (378, 222, 378, 474, 0, 1, 1, 3),
    ]
    (box,) = records(Line([(10, 270), (30, 270), (30, 250), (10, 250)], INK, True))
    assert (box.kind, box.values) == (raw.BOX, (126, 222, 378, 474, 1, 1))
    (dashed,) = records(Line(points[:2], replace(INK, dots=atari.DASHES[4])))
    assert dashed.values[-2:] == (4, 1)


def test_curves():
    whole, part, back = records(
        Arc((60, 200), 20, 0, math.tau, INK),
        Ellipse((60, 200), (20, 10), math.pi / 2, 0, math.pi, INK),
        Arc((60, 200), 20, math.pi, math.pi / 2, INK, ends=("arrow", "")),
    )
    assert (whole.kind, whole.values[2:5]) == (raw.ARC, (252, 0, 3600))
    assert (part.kind, part.values[2:6]) == (raw.ELLIPSE, (126, 252, 900, 2700))
    assert back.values[3:7] == (900, 1800, 0, 1)
    found, notes = written(made(Ellipse((60, 200), (20, 10), 0.5, 0, math.tau, INK)))
    assert {record.kind for record in found.layers[1].records} == {raw.LINE} and "short lines" in notes[0]


def test_an_area_of_any_shape_is_filled_from_a_point():
    *lines, seed = records(Area([STAR], tables.fill(12), INK))
    assert len(lines) == 10 and {record.kind for record in lines} == {raw.LINE}
    assert seed.kind == raw.SEED and seed.values[2] == 12
    again = supercad.read(supercad.write(made(Area([STAR], tables.fill(12), INK)))[0])
    (area,) = again.objects[-1].shapes
    xs = [x for x, _ in area.boundaries[0]]
    assert (min(xs), max(xs)) == near((min(x for x, _ in STAR), max(x for x, _ in STAR)), abs=1)


def test_a_hole_stays_empty():
    hole = [(55, 195), (65, 195), (65, 205), (55, 205)]
    drawing = made(Area([STAR, hole], Fill(BLACK)))
    image = raster.draw(supercad.read(written(drawing)[0].to_bytes()), dpi=80)[0].convert("L")
    high = image.size[1]
    size = 80 / 25.4
    assert image.getpixel((round(60 * size), high - round(200 * size))) == 255
    assert image.getpixel((round(68 * size), high - round(200 * size))) == 0


def test_what_is_behind_a_black_area_goes():
    lines = [Line([(40 + n, 180), (40 + n, 220)], INK) for n in range(0, 40, 2)]
    after = supercad.read(supercad.write(made(*lines, Area([STAR], Fill(BLACK), INK)))[0])
    alone = supercad.read(supercad.write(made(Area([STAR], Fill(BLACK), INK)))[0])
    assert all(record.kind == raw.LINE for record in after.source.layers[1].records)
    assert dark(alone) < dark(after) < dark(alone) + 20 * 130


def test_fills_in_a_symbol_stay_in_it():
    """Each copy starts its fill at another part of a dot."""
    symbol = model.Object(90, "symbol", name="STAR")
    symbol.children = [model.Object(91, "", shapes=[Area([STAR], tables.fill(12), INK)])]
    turns = [(number, number % 4 * math.pi / 2) for number in range(12)]
    copies = [Reference("STAR", Place.at((60 + 9.13 * n, 100 + 7.77 * n), angle=turn), 90) for n, turn in turns]
    drawing = made(*copies)
    drawing.symbols.append(symbol)
    after = supercad.read(supercad.write(drawing)[0])
    assert len(after.symbols) == 1 and len(after.objects) == 12
    assert dark(after) < 12 * 1500


def test_words():
    text = Text((20, 200), "Größe §", "", 12 * 4 * UNIT, 2.5, math.pi / 2, underlined=True, pen=INK)
    (record,) = records(text)
    assert record.values == (252, 1104, 8, 10, 900)
    assert record.text == b"Gr\x94\x9ee \xdd" and len(record.letters) % 2 == 0
    found, notes = written(made(replace(text, height=5.5), replace(text, text="x" * 70)))
    assert any("nearest size" in note for note in notes)
    assert [len(record.text) for record in found.layers[1].records] == [7, 60, 10]


def test_white_words_need_something_black():
    white = Text((22, 200), "AB", "", 3.8, 2.5, pen=Pen(colour=WHITE))
    black = Area([[(20, 195), (40, 195), (40, 210), (20, 210)]], Fill(BLACK), INK)
    assert [record.kind for record in records(black, white)] == [raw.FILLED_BOX, raw.TEXT]
    found, notes = written(made(white))
    assert found.layers[1].records == [] and "White words" in notes[0]


def test_a_white_line_on_black_paper():
    found, _ = written(made(Line([(10, 10), (50, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)))
    assert len(found.layers[1].records) == 1
    assert dark(supercad.read(found.to_bytes())) > 100


def test_a_drawing_without_a_sheet_gets_one():
    drawing = made(Line([(0, 0), (30, 20)], INK), sheet=False, unit="m")
    found, notes = written(drawing)
    assert found.layers[1].sheet == raw.A4_SIDEWAYS
    assert any("1:200 on the sheet" in note for note in notes)
    x, y, right, low = found.layers[1].records[0].values[:4]
    assert (right - x, y - low) == near((30000 / 200 / UNIT, 20000 / 200 / UNIT), abs=1)


def test_too_many_layers():
    drawing = made(*[Line([(10, 10 + n), (50, 10 + n)], INK) for n in range(8)])
    for number, item in enumerate(drawing.objects, 1):
        item.layer = number
        drawing.layers[number] = model.Layer(number, BLACK)
    found, notes = written(drawing)
    assert list(found.layers) == [1, 2, 3, 4, 5, 6] and any("only has 6 layers" in note for note in notes)
    assert sum(len(layer.records) for layer in found.layers.values()) == 8


def test_nothing_is_still_a_drawing():
    found, _ = written(made())
    assert found.kind == raw.DRAWING and found.layers[1].records == []


def test_a_file_can_be_too_big_for_the_program():
    lines = [Line([(10, 10 + n / 10), (50, 10 + n / 10)], INK) for n in range(1650)]
    assert any("can't open more" in note for note in written(made(*lines))[1])
    assert written(made(*lines[:1600]))[1] == []


def test_something_very_far_away():
    found, notes = written(made(Line([(10, 10), (1e9, 10)], INK), Arc((0, 0), 1e7, 0, 1, INK)))
    assert max(abs(value) for record in found.layers[1].records for value in record.values) <= 8000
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
    ],
)
def test_drawings_from_other_programs(name):
    drawing = oldcad.read(DATA / name)
    data, notes = supercad.write(drawing)
    after = supercad.read(data)
    assert after.problem == "" and notes and dark(after) > 500
    # What has been read is the same when it's written again.
    assert supercad.write(after) == (data, [])
