"""Drawings that oldcad made or changed, saved for MultiCAD. The program opened and saved some of the same kinds again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import multicad
from oldcad.formats.multicad import document as raw
from oldcad.formats.multicad import tables
from oldcad.formats.multicad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Text

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "multicad-atari"
near = pytest.approx
SQUARE = [(1, 1), (3, 1), (3, 2), (1, 2)]
BLACK = Colour(None, (0, 0, 0))


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def on_a_sheet(*shapes, scale=1, **more):
    drawing = made(*shapes, sheets=[model.Sheet("", (210, 297), "mm")], **more)
    drawing.views[1] = model.View(scale=scale, ratio=scale)
    for item in drawing.objects:
        item.view = 1
    return drawing


def written(drawing):
    data, notes = multicad.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def items(*shapes):
    found, notes = written(on_a_sheet(*shapes))
    assert not notes
    return found.items


# These have something that can't be told from the shapes, or that's left out as there's nothing of it to see.
ODD = {"LREV", "TXEMPTY", "TBEFF1", "TBEFF2", "TBEFF3", "TBEFF4", "TBEFF5", "TXFILL", "TXSTEN", "TBSC3", "LNAMED"}
PLAIN = [path for path in sorted(MINE.rglob("*.MDF")) if path.stem not in ODD]


@pytest.mark.parametrize("path", PLAIN, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_items(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = drawing.source
    drawing.source = None
    for item in drawing.objects:
        item.source = None
    after, notes = written(drawing)
    assert [note for note in notes if "free version" not in note] == []
    ours, theirs = after.header, before.header
    assert (ours.unit, ours.size, ours.scale, ours.landscape) == (
        theirs.unit,
        near(theirs.size),
        theirs.scale,
        theirs.landscape,
    )
    for one, other in zip(after.items, before.items, strict=True):
        assert (one.layer, one.text) == (other.layer, other.text)
        if {one.kind, other.kind} == {raw.CIRCLE, raw.ARC}:
            assert one.numbers[:3] == near(other.numbers[:3], abs=1e-3)  # one that goes all the way round
        elif path.stem == "BOXNEG":
            assert one.numbers == (1, 2, 2, 1) and other.numbers == (3, 3, -2, -1)  # the same from another corner
        elif other.kind == raw.TEXT and other.look[6] == 1:
            assert (one.numbers[2], one.look[6]) == (180, 2)  # one mirrored to the left is upside down and turned
        else:
            assert one.kind == other.kind
            angles = slice(3, 5) if one.kind == raw.ARC else slice(0, 0)
            for a, b in zip(one.numbers[angles], other.numbers[angles], strict=True):
                assert math.cos(math.radians(a - b)) == near(1)
            rest = slice(0, 3) if one.kind == raw.ARC else slice(None)
            assert one.numbers[rest] == near(other.numbers[rest], abs=1e-3)


def test_the_places_of_blocks_stay():
    """A changed block is still one, measured from the same corner."""
    drawing = oldcad.read(MINE / "fine" / "LSHAPE.BLK")
    line = drawing.objects[0].shapes[0]
    drawing.objects[0].shapes = [replace(line, points=[(0, 0), *line.points[1:]])]
    after, notes = written(drawing)
    assert after.header is None and not notes
    assert after.items[0].numbers[:2] == (0, 0)
    assert after.items[1] == drawing.source.items[1]


def test_only_what_changed_is_new():
    drawing = oldcad.read(MINE / "CHECKERS.MDF")
    before = drawing.source.items
    moved = next(item for item in drawing.objects if item.word == "text")
    (text,) = moved.shapes
    moved.shapes, moved.drawn = [replace(text, position=(text.position[0] + 1, text.position[1]))], None
    after, notes = written(drawing)
    assert not notes and after.header == drawing.source.header
    different = [place for place, pair in enumerate(zip(after.items, before, strict=True)) if pair[0] != pair[1]]
    assert different == [before.index(moved.source)]
    new = after.items[different[0]]
    assert new.look == moved.source.look and new.text == moved.source.text
    assert new.numbers == near((moved.source.numbers[0] + 1, *moved.source.numbers[1:]))


def test_shapes():
    kinds = [
        (Line([(1, 1), (4, 2)], Pen()), raw.LINE),
        (Line([(1, 1), (4, 2), (5, 5)], Pen()), raw.POLYLINE),
        (Line(SQUARE, Pen(), True), raw.RECTANGLE),
        (Arc((3, 3), 1, 0, 1, Pen()), raw.ARC),
        (Arc((3, 3), 1, 0, math.tau, Pen()), raw.CIRCLE),
        (Ellipse((3, 3), (2, 1), 0, 0, math.tau, Pen()), raw.ELLIPSE),
        (Ellipse((3, 3), (2, 1), 0, 0, 1, Pen()), raw.ELLIPSE_ARC),
        (Area([SQUARE], Fill(BLACK)), raw.RECTANGLE),
        (Area([SQUARE[:3]], Fill(BLACK)), raw.POLYGON),
        (Text((1, 1), "A", "Arial", 0.4, 0.2), raw.TEXT),
    ]
    assert [item.kind for item in items(*(shape for shape, _ in kinds))] == [kind for _, kind in kinds]


def test_an_arc_that_goes_backwards():
    (arc,) = items(Arc((3, 3), 1, math.pi / 2, 0, Pen(), ends=("arrow", "")))
    assert arc.numbers == near((3, 3, 1, 0, 90))
    assert arc.look[3:5] == bytes((0, 1))  # the arrow is still where it was


def test_an_ellipse_turned_by_a_quarter():
    (round_one,) = items(Ellipse((3, 3), (2, 1), math.pi / 2, 0, math.tau, Pen()))
    assert round_one.numbers == near((3, 3, 1, 2))
    found, notes = written(on_a_sheet(Ellipse((3, 3), (2, 1), 0.5, 0, math.tau, Pen())))
    assert notes == ["A curve became short lines"]
    assert found.items[0].kind == raw.POLYLINE


def test_colours():
    grey, red = Colour(None, (128, 128, 128)), Colour(None, (255, 0, 0))
    found, notes = written(on_a_sheet(Area([SQUARE], Fill(grey)), Line([(1, 1), (4, 2)], Pen(colour=red))))
    assert notes == ["Its colours are black and white, as the Atari's screen was"]
    assert found.items[0].look[0] == 2 and found.items[0].look[2] == 4  # the pattern that's half ink
    assert found.items[1].look[1] == 1


def test_long_things_are_cut_up():
    points = [(1 + n / 100, 1 + n % 2) for n in range(600)]
    found, notes = written(on_a_sheet(Line(points, Pen())))
    assert notes == ["A line with more than 255 points was cut up"]
    assert max(len(item.points) for item in found.items) <= 255
    joined = [point for item in found.items for point in item.points]
    assert joined[0] == near(points[0]) and joined[-1] == near(points[-1], abs=1e-6)
    found, notes = written(on_a_sheet(Text((1, 1), "word " * 40, "Arial", 0.1, 0.05)))
    assert notes == ["A text with more than 65 letters was cut up"]
    assert max(len(item.text) for item in found.items) <= 65


def test_letters_it_does_not_have():
    found, notes = written(on_a_sheet(Text((1, 1), "5 £", "Arial", 0.4, 0.3)))
    assert found.items[0].text == b"5 \x9c" and not notes
    found, notes = written(on_a_sheet(Text((1, 1), "5 €", "Arial", 0.4, 0.3)))
    assert notes == ["MultiCAD doesn't have some of the letters"]


def test_a_text_is_no_longer_than_it_was():
    text = Text((1, 1), "GATE", "Arial", 0.4, 0.2, length=0.6)
    data, notes = multicad.write(on_a_sheet(text))
    (new,) = multicad.read(data).objects[0].shapes
    assert new.length <= 0.6 * 1.03 and new.height < 0.4
    assert new.position == near(text.position)
    assert [note.text for note in notes] == ["Some texts are smaller, as MultiCAD's letters are wider"]


def test_scales_and_units():
    found, _ = written(on_a_sheet(Line([(10, 10), (400, 200)], Pen()), unit="mm", scale=50))
    assert (found.header.scale, found.header.unit) == ((50, 1), 5)
    assert found.items[0].numbers == (10, 10, 400, 200)
    found, _ = written(on_a_sheet(Line([(1, 1), (4, 2)], Pen()), scale=0.5))
    assert found.header.scale == (1, 2)
    for number, unit in tables.UNITS.items():
        found, _ = written(on_a_sheet(Line([(1, 1), (4, 2)], Pen()), unit=unit))
        assert found.header.unit == number
        assert found.header.inches == near(model.UNITS[unit] / 25.4)


def test_without_a_sheet():
    """It gets one, at a scale that it fits on, and starts at its corner."""
    found, notes = written(made(Line([(-500, 0), (500, 100)], Pen()), unit="mm"))
    assert notes == ["It was moved, as the corner of the sheet is always at 0"]
    one, other = found.header.scale
    wide = max(found.header.size) if found.header.landscape else min(found.header.size)
    xs = found.items[0].numbers[::2]
    assert min(xs) > 0 and max(xs) * other / one < wide
    assert max(xs) - min(xs) == 1000


def test_too_much_for_it():
    lines = [Line([(1, 1), (4, number / 100)], Pen()) for number in range(209)]
    assert written(on_a_sheet(*lines[:208]))[1] == []  # which is as many as in the program's own file that's just right
    (note,) = written(on_a_sheet(*lines))[1]
    assert "free version" in note and "5016 bytes" in note
    (note,) = written(on_a_sheet(*lines * 50))[1]
    assert "249000" in note


@pytest.mark.parametrize(
    "name", ["macdraft-1/parade-wagon.mdft", "tigercad/funnel-shelf/funnel-shelf.tgc", "jw-cad/curves.jwc"]
)
def test_from_other_programs(name):
    """The program opened these, showed them right and saved the same bytes again, but for its own name."""
    data, _ = multicad.write(oldcad.read(DATA / name))
    assert oldcad.identify(data) == [oldcad.FORMATS["multicad"]]
    assert multicad.write(multicad.read(data)) == (data, [])
    assert all(raw._usual(item) for item in Document.parse(data).items)


def test_nothing_at_all():
    found, notes = written(made())
    assert not found.items and not notes


def test_a_text_that_changed_keeps_its_fill():
    (path,) = DATA.rglob("TXFILL.MDF")
    drawing = oldcad.read(path)
    item = next(item for item in drawing.objects if item.shapes and isinstance(item.shapes[0], Text))
    was = item.source.look
    item.shapes[0].text = "XYZ"
    data, _ = multicad.write(drawing)
    (now,) = [item.look for item in Document.parse(data).items if item.text == b"XYZ"]
    assert now[2:6] == was[2:6] != (1, 1, 1, 1)
