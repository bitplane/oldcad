"""Drawings that oldcad made or changed, saved for Drafix. The limits were found by loading files in the program."""

import math
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import drafix
from oldcad.formats.drafix import tables
from oldcad.formats.drafix.document import ARC, INSERT, LINE, NOTE, POLY, Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared.ruling import ruled

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "drafix-atari" / "fine"
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="in", symbols=(), **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, symbols=list(symbols), **more)


def written(drawing):
    data, notes = drafix.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def look(item):
    return item.kind, item.layer, item.pen, item.style, *(near(value, abs=1e-3) for value in item.numbers)


# The ones without markers, which would become loose lines and arcs.
PLAIN = [
    path for path in sorted(FINE.parent.rglob("*.DWG")) if all(i.word != "marker" for i in oldcad.read(path).objects)
]


@pytest.mark.parametrize("path", PLAIN, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_items(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = drawing.source
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after, notes = written(drawing)
    assert not notes
    for name in ("items", "group", "hidden"):
        for ours, theirs in zip(getattr(after, name), getattr(before, name), strict=True):
            one, other = ours.numbers, theirs.numbers
            assert (ours.kind, ours.layer, ours.pen) == (theirs.kind, theirs.layer, theirs.pen)
            assert ours.kind == INSERT or (ours.style, ours.text) == (theirs.style, theirs.text)
            if ours.kind == INSERT:
                # One turned by nearly 0 can have a whole turn more.
                one, other = (
                    (*values[:3], math.cos(values[3] / 4), math.sin(values[3] / 4)) for values in (one, other)
                )
            assert one == near(other, abs=2e-3)
    assert [symbol.uses for symbol in after.symbols] == [symbol.uses for symbol in before.symbols]
    for ours, theirs in zip(after.symbols, before.symbols, strict=True):
        # The program's box goes round the ends of what's in it.
        assert ours.box == near(theirs.box, abs=1e-3)
    assert (after.unit, after.scale) == (before.unit, near(before.scale))
    # The sheet, its margins, the scale and where the drawing is on it.
    for place, count in ((0x2A, 7), (0x4E, 4)):
        assert after.number(place, count) == near(before.number(place, count), abs=1e-3)


def test_only_what_changed_is_different():
    drawing = oldcad.read(FINE / "SYMNEST.DWG")
    before = Document.parse((FINE / "SYMNEST.DWG").read_bytes())
    drawing.objects.append(model.Object(999, "line", 5, 1, [Line([(-7, -4), (7, -4)], Pen(colour=Colour(1)))]))
    drawing.layers[5] = model.Layer(5, Colour(1), "ADDED")
    after, notes = written(drawing)
    assert not notes
    assert after.items[1:] == before.items
    assert (after.symbols, after.header) == (before.symbols, before.header)
    assert look(after.items[0]) == (LINE, 5, 1, 0, 28, -16, -28, -16)
    assert after.names == {5: b"ADDED\0"}


def test_a_changed_symbol_file_stays_one():
    drawing = oldcad.read(FINE / "ELLF.SYM")
    drawing.objects.append(model.Object(99, "", 0, shapes=[Arc((0, 0), 1, 0, math.tau, PEN)]))
    after, _ = written(drawing)
    assert not after.header
    assert [item.kind for item in after.symbols[0].items] == [ARC, LINE, LINE]
    assert after.symbols[0].box == near((-4, -4, 4, 4))


def test_the_newest_is_first():
    after, _ = written(made(Line([(0, 0), (1, 0)], PEN), Line([(0, 1), (1, 1)], PEN)))
    # The end of a line comes before its start, and there are 4 to an inch.
    assert [item.numbers for item in after.items] == [(4, 4, 0, 4), (4, 0, 0, 0)]


def test_shapes():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    after, _ = written(
        made(
            Line(square, PEN, True),
            Line(square, PEN),
            Area([square], Fill(Colour(rgb=(0, 0, 0))), Pen(colour=Colour(rgb=(0, 0, 0)))),
            Arc((1, 1), 2, 0, math.tau, PEN),
            Text((1, 1), "One\nTwo", "Block", 1, tables.LETTER, 0.5, line_spacing=1.5),
        )
    )
    note, circle, area, line, box = after.items
    assert [item.codes[2] for item in (area, line, box)] == [11, 8, 10]
    assert look(circle) == (ARC, 0, 1, 0, 4, 4, 8, 0, near(4 * math.tau))
    assert (note.text, look(note)) == (b"LMOne\nTwo\n", (NOTE, 0, 1, 0, 4, 4, 4, 2))


def test_what_would_stop_the_program():
    """It crashes with a poly of 500 points, a note of 300 letters or a line of 120, and with letters that it lacks."""
    ring = Ellipse((0, 0), (400, 300), 0, 0, math.tau, PEN)
    points = [(math.cos(turn / 100) * turn, math.sin(turn / 100) * turn) for turn in range(2000)]
    texts = (
        Text((0, 0), "word " * 40, "Block", 1, tables.LETTER),
        Text((0, 0), "\n".join(["forty letters in each of many short lines"] * 20), "Block", 1, 0.5, line_spacing=1.5),
        Text((0, 0), "Ø5 ±1° é", "Block", 1, tables.LETTER),
    )
    after, notes = written(made(ring, Line(points, PEN), *texts))
    polys = [item for item in after.items if item.kind == POLY]
    words = [item.text[2:] for item in after.items if item.kind == NOTE]
    assert 8 <= len(polys) and max(len(item.points) for item in polys) <= 256
    assert max(len(text) for text in words) <= 250
    assert max(len(line) for text in words for line in text.split(b"\n")) <= 60
    assert words[0] == b"?5 ?1\xf8 ?\n"
    assert "Drafix 1 doesn't have some of the letters" in notes


def test_letters_that_would_be_wider():
    """The letters have one width, so a narrow text has to be smaller for its length to stay right."""
    after, notes = written(made(Text((0, 0), "ABC", "Block", 1, 0.2, length=0.6)))
    height = after.items[0].numbers[2] / 4
    assert tables.width("ABC") * height == near(0.6)
    assert "A text is smaller, as the letters are wider" in notes


def test_symbols():
    inner = model.Object(
        50, "symbol", name="A long name", children=[model.Object(51, "", 1, shapes=[Line([(0, 0), (2, 1)], PEN)])]
    )
    outer = model.Object(
        60,
        "symbol",
        name="A long name too",
        children=[model.Object(61, "", 1, shapes=[Reference("", Place.at((1, 1)), 50)])],
    )
    after, notes = written(
        made(
            Reference("", Place.at((3, 3), (2, 2), 1), 60),
            Reference("", Place.at((9, 3)), 60),
            Reference("", Place.at((5, 5), (-1, 1)), 50),
            Reference("", Place.at((5, 5), (2, 1)), 50),
            symbols=[outer, inner],
        )
    )
    # What's in another symbol comes first, and the names can be those of files.
    assert [(symbol.name, symbol.uses) for symbol in after.symbols] == [(b"Alongna2.sym", 2), (b"Alongnam.sym", 2)]
    assert [symbol.box for symbol in after.symbols] == [near((0, 0, 8, 4)), near((4, 4, 12, 8))]
    # A copy can't be mirrored or stretched more one way.
    lines = [item for item in after.items if item.kind == LINE]
    assert [item.numbers for item in lines] == [near((36, 24, 20, 20)), near((12, 24, 20, 20))]
    assert "A copy of a symbol became loose shapes" in notes
    copy = after.items[-1]
    assert copy.numbers == near((12, 12, 8, 4))


def test_layers_and_colours():
    colours = [Colour(rgb=rgb) for rgb in ((255, 0, 0), (0, 0, 255), (0, 0, 0), (255, 255, 255), (255, 0, 0))]
    drawing = made(*(Line([(0, 0), (1, 1)], Pen(colour=colour)) for colour in colours))
    drawing.layers = {1: model.Layer(1, Colour(rgb=(0, 0, 0)), "WALLS"), 2: model.Layer(2, Colour(), "AWAY", False)}
    drawing.objects[0].layer = 2
    drawing.layer_lists = {"HOUSE": list(range(16)), "ODD": [3, 9]}
    after, notes = written(drawing)
    # The first of them is on the hidden layer.
    assert [item.pen for item in after.items] == [2, 0, 1, 3]
    assert [(item.layer, item.pen) for item in after.hidden] == [(2, 2)]
    assert (after.names, after.ranges) == ({1: b"WALLS\0", 2: b"AWAY\0"}, {0: b"HOUSE\0"})
    assert "Its colours became numbers of pens, which are all black on the Atari" in notes
    assert "A list of layers was left out, as it isn't 16 in a row" in notes


@pytest.mark.parametrize(("unit", "size"), [("mm", 25.4), ("m", 0.0254), ("ft", 1 / 12), ("cm", 2.54)])
def test_a_sheet_that_everything_is_on(unit, size):
    """A new drawing gets a sheet at a round scale, and is in the middle of it."""
    line = Line([(1000 * size, 0), (1090 * size, 50 * size)], PEN)
    after = drafix.read(drafix.write(made(line, unit=unit))[0])
    (view,) = after.views.values()
    assert (after.unit, after.front.size, view.scale) == (unit, (17, 11), near(10))
    assert after.objects[0].shapes[0].points[0] == near((1000 * size, 0), abs=1e-4 * size)
    left = 1000 + view.origin[0] / size, view.origin[1] / size
    assert left == (near(85 - 45, abs=0.01), near(55 - 25, abs=0.01))


def test_the_scale_of_another_drawing():
    drawing = oldcad.read(DATA / "draftchoice" / "wagon.dch")
    after = drafix.read(drafix.write(drawing)[0])
    (view,) = after.views.values()
    assert view.scale == near(36)
    assert [len(after.layers), after.unit] == [len({item.layer for item in drawing.objects}), "m"]


def test_far_away_and_big():
    with pytest.raises(oldcad.FormatError):
        drafix.write(made(Line([(0, 0), (1e35, 0)], PEN)))
    tracemalloc.start()
    hatch = Area([[(0, 0), (1, 0), (1, 1), (0, 1)]], Fill(rules=ruled(((0.5, 1e-9),))), PEN)
    drafix.write(made(hatch))
    assert tracemalloc.get_traced_memory()[1] < 3e8
    tracemalloc.stop()


def test_a_drawing_without_a_unit_is_in_the_same_place_on_the_sheet():
    """Its 0 is inside the sheet, and the numbers are taken to be millimetres."""
    (path,) = (Path(__file__).parents[1] / "data" / "minidraft-atari").rglob("block-pasted.dbd")
    old = oldcad.read(path)
    new = oldcad.read(oldcad.dumps(old, "drafix"))
    (was,), (now,) = old.views.values(), new.views.values()
    assert now.origin == pytest.approx([start / 25.4 for start in was.origin], rel=1e-4)
