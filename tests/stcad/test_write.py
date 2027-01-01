"""Drawings that oldcad made or changed, saved for ST CAD."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import stcad
from oldcad.formats.stcad.document import Document, Record
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Marker, Pen, Place, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "st-cad-kidron"
FILES = sorted(MINE.rglob("*.cad"))
BLACK, WHITE, GREY = (Colour(None, (level,) * 3) for level in (0, 255, 128))
INK = Pen(colour=BLACK)
SCREEN = 640, 400


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = stcad.write(drawing)
    records = Document.parse(data).records
    assert records.pop() == Record()  # as the program leaves out the last one
    return records, [note.text for note in notes]


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


def on_the_screen(records):
    return all(
        0 <= x <= 639 and 16 <= y <= 400 for r in records if r.kind in "LF" for x, y in ((r.x, r.y), (r.x2, r.y2))
    )


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert stcad.write(stcad.read(data)) == (data, [])


def test_a_new_file_has_the_same_records():
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = oldcad.read(MINE / "nestbox.cad")
    theirs = [record for record in before.source.objects if record.kind != "\0"]
    before.source = None
    for item in before.objects:
        item.source = None
    ours, notes = written(before)
    assert not notes and len(ours) == len(theirs)
    theirs.sort(key=lambda record: record.kind != "X")  # as their paper would hide lines that were there before
    for one, other in zip(ours, theirs, strict=True):
        if one.kind == "F":
            assert {one.x, one.x2} == {other.x, other.x2} and {one.y, one.y2} == {other.y, other.y2}
        elif one.kind == "X":
            assert (one.x, one.y, one.text) == (other.x, other.y, other.text.rstrip()) or one.text == other.text
        else:
            assert {(one.x, one.y), (one.x2, one.y2)} == {(other.x, other.y), (other.x2, other.y2)}


def test_one_change_leaves_the_rest_alone():
    """The circle that was there still has its own record, but a new one has to be lines."""
    drawing = oldcad.read(MINE / "kinds.cad")
    before = drawing.source.objects
    drawing.objects.append(model.Object(99, "", shapes=[Arc((500, -100), 40, 0, math.tau, INK)]))
    records, notes = written(drawing)
    assert records[: len(before)] == before
    more = records[len(before) :]
    assert len(more) > 8 and {record.kind for record in more} == {"L"}
    assert all(abs(math.dist((r.x, r.y), (500, 100)) - 40) < 1 for r in more)
    assert notes == ["Round shapes became short lines, as the program opens its own with the wrong size"]


def test_size():
    records, notes = written(made(Line([(0, 0), (6, 3)], INK), Line([(0, 0), (6, 0)], INK), unit="m"))
    assert notes == ["Each dot of the screen is 0.01 m"]
    assert [(r.x2 - r.x, r.y2 - r.y) for r in records] == [(600, -300), (600, 0)]
    assert on_the_screen(records)


def test_texts():
    texts = (
        Text((0, 1000), "more than ten letters", "x", 12, 8, pen=INK),
        Text((3000, 1000), "mid", "x", 12, 8, align="centre", pen=INK),
        Text((5800, 500), "far right", "x", 12, 8, pen=INK),
        Text((1000, 500), "ä€", "x", 12, 8, pen=INK),
    )
    records, notes = written(made(Line(box(0, 0, 6190, 3000), INK, True), *texts))
    said = [record for record in records if record.kind == "X"]
    assert [r.text for r in said] == ["more than ", "ten letter", "s", "mid", "far right", "ä?"]
    assert [r.x - said[0].x for r in said] == [0, 80, 160, 288, 640 - 72 - 10, 100]
    assert {"A text was moved to be on the screen", "ST CAD doesn't have some of the letters"} <= set(notes)


def test_a_filled_area_with_a_hole():
    records, _ = written(made(Area([box(0, 0, 600, 60), box(100, 20, 500, 40)], Fill(BLACK))))
    rows = [record for record in records if record.kind == "L"]
    assert sum(abs(r.x2 - r.x) for r in rows) == pytest.approx(600 * 60 - 400 * 20, rel=0.03)


def test_no_more_than_there_is_room_for():
    """The program can open 800 records, and adds one when it saves. Fillings go first, and then what's smallest."""
    lines = [Line([(x * 10, y * 10), (x * 10 + 3 + x % 5, y * 10)], INK) for x in range(50) for y in range(20)]
    records, notes = written(made(*lines, Area([box(0, 0, 500, 200)], Fill(BLACK))))
    assert len(records) == 798
    assert any("smallest" in note for note in notes) and any("isn't filled" in note for note in notes)
    assert min(abs(r.x2 - r.x) for r in records if r.kind == "L") > 3
    circles = [Arc((x * 50, y * 50), 24, 0, math.tau, INK) for x in range(12) for y in range(7)]
    records, notes = written(made(*circles))
    assert 84 * 5 < len(records) <= 798 and any("rougher" in note for note in notes)


@pytest.mark.parametrize(
    "drawing",
    [
        made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(GREY))),
        made(Text((0, 0), "white", "x", 3, 2, pen=Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Text((0, 0), "a very long text " * 20, "x", 3, 2, pen=INK)),
        made(Line([(0, 0), (1e7, 0)], INK)),
        made(Line([(5e6, 5e6), (5e6 + 1e-3, 5e6)], INK)),
        made(Line([(3, 3), (3, 3)], Pen(5, colour=BLACK))),
        made(Line([(0, 0), (90, 40)], Pen(colour=BLACK, width=9))),
        made(Marker("point", [(4, 4)])),
        made(Arc((0, 0), 1e6, 1, 1.0001, INK)),
        model.Drawing(
            "test",
            [model.Object(1, "", shapes=[Reference("box", Place.at((5, 5), (2, 3), 0.5), 2)])],
            symbols=[model.Object(2, "", shapes=[Line(box(0, 0, 9, 5), INK, True)])],
        ),
    ],
)
def test_there_is_something_to_see(drawing):
    data = stcad.write(drawing)[0]
    assert on_the_screen(stcad.Document.parse(data).objects)
    assert raster.draw(stcad.read(data), (200, 200))[0].convert("L").getextrema()[0] < 200


@pytest.mark.parametrize("folder", ["student-cad2", "draftchoice", "multicad-atari", "easy-draw-atari"])
def test_other_programs_drawings(folder):
    """Each of them fits, and still has something in it if it had."""
    paths = [path for path in sorted((DATA / folder).rglob("*")) if path.is_file() and path.stat().st_size < 60000]
    paths = [path for path in paths if path.suffix.lower() in (".zei", ".dch", ".mdf", ".gem")][:12]
    for path in paths:
        drawing = oldcad.read(path)
        records, notes = written(drawing)
        assert len(records) <= 798 and on_the_screen(records)
        inked = raster.draw(drawing, (200, 200))[0].convert("L").getextrema()[0] < 100
        assert records or not inked or "A symbol that isn't in the file was left out" in notes
