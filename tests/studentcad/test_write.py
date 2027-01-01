"""Drawings that oldcad made or changed, saved for STudent-CAD2. The program opened and saved some of them again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import studentcad
from oldcad.formats.studentcad import document as raw
from oldcad.formats.studentcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import raster
from oldcad.shared.simplify import NO_UNIT

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "student-cad2"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix.lower() == ".zei")
BLACK, WHITE, GREY = (Colour(None, (level,) * 3) for level in (0, 255, 128))
INK = Pen(colour=BLACK)
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = studentcad.write(drawing)
    return Document.parse(data).records, [note.text for note in notes if note.text != NO_UNIT]


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


def forgotten(drawing):
    """The same drawing without what came from the file."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert studentcad.write(studentcad.read(data)) == (data, [])


@pytest.mark.parametrize("name", ["formen", "linien", "bogenm", "ventil", "satz", "edit", "table"])
def test_a_new_file_has_the_same_records(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = oldcad.read(MINE / f"{name}.zei")
    theirs = [record for record in before.source.records if record.type == raw.SIMPLE]
    records, _ = written(forgotten(before))
    ours = [record for record in records if record.type == raw.SIMPLE]
    # Those in macros can be in another order.
    ours, theirs = (sorted(some, key=lambda one: (one.kind, one.reach, one.own)) for some in (ours, theirs))
    assert [record.kind for record in ours] == [record.kind for record in theirs]
    across, down = (one - other for one, other in zip(ours[0].reach[:2], theirs[0].reach[:2], strict=True))
    for one, other in zip(ours, theirs, strict=True):
        left, top, right, bottom = one.reach
        assert (left - across, top - down, right - across, bottom - down) == near(other.reach, abs=1)
        if one.kind not in (raw.LINE, raw.TEXT, *raw.BOXES):
            assert one.own == near(other.own, abs=1)


def test_one_change_leaves_the_rest_alone():
    drawing = oldcad.read(MINE / "garten.zei")
    before = drawing.source.records
    place = next(n for n, item in enumerate(drawing.objects) if item.kind == "line")
    old = drawing.objects[place]
    points = [(x + 1, y) for x, y in old.shapes[0].points]
    drawing.objects[place] = replace(old, shapes=[replace(old.shapes[0], points=points)], drawn=None)
    records, notes = written(drawing)
    assert not notes and len(records) == len(before)
    ours = {(one.x, one.y, one.rest) for one in records}
    assert len(ours - {(one.x, one.y, one.rest) for one in before}) == 1


def test_what_the_program_saved():
    """It opened our file, showed it right, and saved the same things again. Only addresses changed."""
    ours, theirs = (Document.parse((MINE / "written" / f"{name}.ZEI").read_bytes()) for name in ("MADE_OURS", "MADE"))
    assert ours.to_bytes() != theirs.to_bytes()
    assert [(one.x, one.y, one.type, one.status, one.rest) for one in ours.records] == [
        (one.x, one.y, one.type, one.status, one.rest) for one in theirs.records
    ]


def test_curves_and_ends():
    records, notes = written(
        made(
            Arc((50, 50), 20, 0.5, 2, INK, ends=("arrow", ""), end_sizes=(1, 0)),
            Arc((50, 50), 20, 2, 0.5, INK, ends=("arrow", ""), end_sizes=(1, 0)),
            Ellipse((50, 50), (30, 10), 0, 0, math.tau, INK),
            Ellipse((50, 50), (30, 10), 0.3, 0, math.tau, INK),
        )
    )
    one, other, ellipse, *rest = records
    assert one.own[:2] == other.own[:2] == (1146, 286)
    assert (one.look.start, other.look.start) == (1, 3) and (one.look.end, other.look.end) == (3, 1)
    assert ellipse.kind == raw.PLAIN_ELLIPSE and ellipse.own == (1000, 3000)
    assert len(rest) > 20 and {record.kind for record in rest} == {raw.LINE}
    assert any("became short lines" in note for note in notes)


def test_an_area_with_a_hole():
    records, notes = written(made(Area([box(0, 0, 50, 30), box(10, 10, 40, 20)], Fill(BLACK))))
    assert notes == ["An area was cut into boxes, as the program can only fill those and round shapes"]
    assert sum((r.corner[0] - r.x) * (r.corner[1] - r.y) for r in records) == 5000 * 3000 - 3000 * 1000
    assert len(records) == 4


def test_a_triangle_has_the_right_size():
    records, _ = written(made(Area([[(0, 0), (60, 0), (20, 40)]], Fill(BLACK))))
    size = sum((record.corner[0] - record.x) * (record.corner[1] - record.y) for record in records)
    assert size == near(6000 * 4000 / 2, rel=0.01)


@pytest.mark.parametrize(
    "drawing",
    [
        made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(GREY))),
        made(Text((0, 0), "white", "x", 3, 2, pen=Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Line([(0, 0), (1e7, 0)], INK)),
        made(Line([(5e6, 5e6), (5e6 + 1e-3, 5e6)], INK)),
        made(Line([(3, 3), (3, 3)], Pen(5, colour=BLACK))),
        made(Line([(0, 0), (90, 40)], replace(INK, width=9))),
    ],
)
def test_there_is_something_to_see(drawing):
    again = studentcad.read(studentcad.write(drawing)[0])
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[0] < 200


def test_a_white_text_becomes_black():
    """The program would draw a white block."""
    shapes = Area([box(0, 0, 50, 30)], Fill(BLACK)), Text((5, 5), "A", "x", 1.2, 0.8, pen=Pen(colour=WHITE))
    records, notes = written(made(*shapes))
    assert records[1].look.colour == 1 and "A white text became black" in notes


def test_size():
    records, notes = written(made(Line([(0, 0), (5, 0)], INK), Line([(0, 0), (0, 2)], INK), unit="m"))
    assert notes == ["It's 100 times smaller, to fit on the sheet"]
    assert records[0].corner[0] - records[0].x == 5000


def test_long_words():
    text = Text((0, 0), "Donaudampfschifffahrtsgesellschaftskapitän 漢", "x", 1.2, 0.8)
    records, notes = written(made(text))
    assert all(len(record.text[0]) <= raw.MOST_LETTERS for record in records)
    assert any("letters" in note for note in notes)
    group = model.Object(1, "group", name="A very long name", children=[model.Object(2, "", shapes=[text])])
    records, notes = written(model.Drawing("test", [group], "mm"))
    assert records[0].title == "A very long" and "The name of a group was cut to 11 letters" in notes


def test_symbols_become_macros():
    bolt = model.Object(
        1, "symbol", name="BOLT", children=[model.Object(2, "", shapes=[Arc((0, 0), 5, 0, math.tau, INK)])]
    )
    copies = [
        model.Object(number, "copy", shapes=[Reference(name="BOLT", place=Place((x, 0, 0)), target=1)])
        for number, x in ((3, 10), (4, 40))
    ]
    drawing = model.Drawing("test", copies, "mm", symbols=[bolt])
    records, _ = written(drawing)
    assert [record.title for record in records if record.type == raw.MACRO] == ["BOLT", "BOLT"]
    first, second = (record for record in records if record.type == raw.SIMPLE)
    assert second.x - first.x == 3000 and first.parent != second.parent


@pytest.mark.parametrize(
    "name",
    [
        "macdraft-1/parade-wagon.mdft",
        "tigercad/funnel-shelf/funnel-shelf.tgc",
        "jw-cad/curves.jwc",
        "multicad-atari/CHECKERS.MDF",
    ],
)
def test_other_programs_drawings(name):
    """STudent-CAD2 opened these four, showed them right, and saved them again."""
    data, _ = studentcad.write(oldcad.read(DATA / name))
    assert oldcad.identify(data) == [oldcad.FORMATS["studentcad"]]
    again = studentcad.read(data)
    assert studentcad.write(again) == (data, [])
    assert raster.draw(again, (300, 200))[0].convert("L").getextrema() == (0, 255)
