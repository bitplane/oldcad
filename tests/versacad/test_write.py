"""Files that oldcad made or changed for VersaCAD on DOS. What's in them was tried in the program itself."""

import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import versacad
from oldcad.formats.versacad import tables
from oldcad.formats.versacadmac.document import ANGULAR, LINEAR, TEXT
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Colour, Ellipse, Line, Pen, Place, Reference, Text
from tests.dimension_sheet import found, sheet

HERE = Path(__file__).parents[1] / "data" / "versacad"
FILES = sorted(HERE.rglob("*.2D*"))
WHITE, RED = (Pen(colour=Colour(rgb=rgb)) for rgb in ((255, 255, 255), (255, 0, 0)))
near = pytest.approx


def made(*shapes, symbols=(), **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, "mm", symbols=list(symbols), paper=(0, 0, 0), **more)


def symbol(number, *shapes):
    children = [model.Object(number + place, "", None, shapes=[shape]) for place, shape in enumerate(shapes, 1)]
    return model.Object(number, "symbol", name=f"s{number}", children=children)


def written(drawing):
    data, notes = versacad.write(drawing)
    assert versacad.accepts(data)
    return versacad.read(data), [note.text for note in notes]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_same_bytes(path):
    data = path.read_bytes()
    drawing = oldcad.read(path)
    assert versacad.write(drawing) == (data, [])
    # That isn't only a copy, as putting the parts together again gives the same, but for how much is empty after it.
    again = tables.DosFile(drawing.source.to_bytes()).to_bytes()
    assert again.rstrip(b"\0") == data.rstrip(b"\0")
    assert path.suffix == ".2DL" or len(again) % 512 == 0


def test_a_changed_drawing():
    drawing = oldcad.read(HERE / "SYMREF.2D")
    before = len(drawing.source.records)
    drawing.objects.append(model.Object(9999, "", 1, shapes=[Line([(1, 1), (20, 2)], RED)]))
    after, notes = written(drawing)
    assert not notes
    old, new = ([record.to_bytes()[:0x7C] for record in part.source.records] for part in (drawing, after))
    assert new[:before] == old
    assert after.objects[-1].shapes[0].points == [(1, 1), (20, 2)]
    assert after.objects[-1].shapes[0].pen.colour.number == 2


def test_a_changed_library():
    drawing = oldcad.read(HERE / "MYLIB.2DL")
    drawing.symbols[0].children.append(model.Object(7000, "", None, shapes=[Line([(0, 0), (3, 3)], RED)]))
    drawing.symbols.append(symbol(8000, Arc((1, 1), 1, pen=RED)))
    after, notes = written(drawing)
    assert after.source.library and not notes
    assert [(part.name, len(part.children)) for part in after.symbols] == [("sym1", 3), ("sym2", 3), ("s8000", 1)]


def test_lines():
    """Widths are in the unit of the drawing, and no line has a width of 0, which the program makes enormous."""
    wide = [Line([(0, y), (60, y)], Pen(width=y, colour=WHITE.colour)) for y in range(4)]
    dots = [tuple(tables.DOTS * length for length in style) for style in tables.STYLES]
    dashed = [Line([(0, 5), (60, 5)], Pen(dots=style, colour=WHITE.colour)) for style in dots]
    after, notes = written(made(*wide, *dashed))
    assert not notes
    assert [item.shapes[0].pen.width for item in after.objects[:4]] == near([0, 1, 2, 3])
    assert all(record.data[4] for record in after.source.records)
    assert [item.shapes[0].pen.dots for item in after.objects[4:]] == dots
    assert [record.data[7] for record in after.source.records[4:]] == [1, 2, 3, 4, 5, 6, 7, 8]


def test_all_its_colours():
    pens = [Pen(colour=Colour(rgb=rgb)) for rgb in tables.COLOURS[1:]]
    after, notes = written(made(*(Line([(0, 0), (9, 9)], pen) for pen in pens)))
    assert not notes
    assert [record.colour for record in after.source.records] == list(range(1, 16))


def test_a_black_line_on_white_can_be_seen():
    drawing = made(Line([(0, 0), (9, 9)], Pen(colour=Colour(rgb=(0, 0, 0)))))
    drawing.paper = 255, 255, 255
    after, _ = written(drawing)
    assert after.source.records[0].colour == tables.INK


def test_other_shapes():
    after, _ = written(
        made(
            Ellipse((90, 70), (20, 8), 0.5, 1, 2, RED),
            Text((0, 0), "ß {Ab9}", "VersaCAD Slant", 5, 4, 0.4, mirrored=True, pen=RED),
            Reference("a", Place.at((120, 90), (1, 2), 0.5), 500),
            symbols=[symbol(500, Line([(5, 5), (15, 5), (15, 10)], RED, True), Arc((10, 5), 3, 0, 2, RED))],
        )
    )
    curve, text, copy = (item.shapes[0] for item in after.objects)
    assert (curve.centre, curve.radii, curve.angle) == (near((90, 70)), near((20, 8)), near(0.5))
    assert (text.text, text.font, text.mirrored) == ("? {Ab9}", "VersaCAD Slant", True)
    assert copy.place.scale == near((1, 2))
    assert [record.kind for record in after.source.records][1] == TEXT


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    after, notes = written(sheet(drawn=drawn))
    assert notes.count("A dimension became lines and text") == 1  # of both circles
    assert found(after) == [
        *(("100", "100"), ("80", "80"), ("100", "100"), ("85.29", "85.2925")),
        *(("60.26°", "60.2551"), ("100", "about 100"), ("100", "see note")),
    ]
    kinds = [record.kind for record in after.source.records]
    assert kinds.count(LINEAR) == 6 and kinds.count(ANGULAR) == 1


@pytest.mark.parametrize("count, symbols, inside", [(4001, 0, 0), (1, 101, 1), (1, 50, 30)])
def test_more_than_it_opens(count, symbols, inside):
    """It says so itself, and its setup has other numbers for these."""
    lines = [Line([(0, y), (1, y)], RED) for y in range(count)]
    parts = [
        symbol(10000 + 100 * part, *[Line([(0, y), (1, y)], RED) for y in range(inside)]) for part in range(symbols)
    ]
    after, notes = written(made(*lines, *(Reference("a", Place(), part.id) for part in parts), symbols=parts))
    assert notes == ["The program has to be set up for more objects or symbols to open it"]
    assert len(after.objects) == count + symbols


def test_later_versions():
    """They have the sizes of a text in fewer bytes, from version 6 on. There isn't a file from one here to try."""
    drawing, _ = written(made(Text((1, 2), "abc", "", 5, 4, pen=RED)))
    (record,) = drawing.source.records
    record.data = record.data[:0x50] + struct.pack(">4f", 2, 2, 3, 0) + record.data[0x60:]
    drawing.source.head = drawing.source.head[:2] + b"\0\x3c" + drawing.source.head[4:]
    later = versacad.read(tables.DosFile(drawing.source.to_bytes()).to_bytes())
    (text,) = later.objects[0].shapes
    assert (text.width, text.height) == (2, 3)
    later.objects.append(model.Object(50, "", 1, shapes=[Text((1, 9), "def", "", 5, 4, pen=RED)]))
    after, _ = written(later)
    assert [(item.shapes[0].width, item.shapes[0].height) for item in after.objects] == [(2, 3), (4, 5)]
