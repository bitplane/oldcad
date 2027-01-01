"""Drawings that oldcad made or changed, saved for CAD project. The program opened some of them and saved them again."""

import itertools
import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import cadprofessional
from oldcad.formats.cadprofessional import document as raw
from oldcad.formats.cadprofessional import patterns
from oldcad.formats.cadprofessional.convert import corners
from oldcad.formats.cadprofessional.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "cad-professional-atari"
FILES = sorted(MINE.rglob("*.CAD"))
BLACK, WHITE, GREY = (Colour(None, (level,) * 3) for level in (0, 255, 128))
INK = Pen(colour=BLACK)
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = cadprofessional.write(drawing)
    return Document.parse(data), [note.text for note in notes]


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
    assert cadprofessional.write(cadprofessional.read(data)) == (data, [])


@pytest.mark.parametrize(
    "name",
    [
        "LINE2",
        "RECT1",
        "RECTBRCK",
        "RECTBLK",
        "ROUND1",
        "CIRCLE1",
        "POLY1",
        "FREE1",
        "LINEDASH",
        "PORTRAIT",
        "fine/ARC",
        "fine/ARROW1",
        "fine/ARROWS",
        "fine/RRECT",
        "fine/ROT45",
        "fine/OVNOLINE",
        "fine/SCALE25",
        "fine/SHA3",
        "fine/TLONG",
        "fine/TLINES",
        "fine/TSYM",
        "fine/TROT90",
        "fine/TKURS",
        "fine/TUNDER",
        "fine/TSIZE6",
    ],
)
def test_a_new_file_is_what_the_program_saved(name):
    """What was read is written from the shapes alone, and it's the same file."""
    path = MINE / f"{name}.CAD"
    assert cadprofessional.write(forgotten(oldcad.read(path))) == (path.read_bytes(), [])


def test_one_change_leaves_the_rest_alone():
    drawing = oldcad.read(MINE / "FERRY.CAD")
    before = drawing.source
    place = next(n for n, item in enumerate(drawing.objects) if item.word == "line")
    old = drawing.objects[place]
    points = [(x + 1, y) for x, y in old.shapes[0].points]
    drawing.objects[place] = replace(old, shapes=[replace(old.shapes[0], points=points)], drawn=None)
    after, notes = written(drawing)
    assert not notes and len(after.records) == len(before.records)
    assert sum(one != other for one, other in zip(after.records, before.records, strict=True)) == 2
    assert after.header.checksum == raw.checksum(after.records) != before.header.checksum


def test_a_change_in_a_group():
    drawing = oldcad.read(MINE / "fine" / "NEST.CAD")
    (group,) = drawing.objects
    group.children.pop()
    records = written(drawing)[0].records
    assert records[0].type == raw.GROUP and records[0].count == len(records) - 1


def test_curves_and_ends():
    document, notes = written(
        made(
            Arc((150, 50), 20, 0.5, 2, INK, ends=("arrow", ""), end_sizes=(3, 0)),
            Arc((150, 50), 20, 2, 0.5, INK, ends=("arrow", ""), end_sizes=(3, 0)),
            Ellipse((150, 50), (30, 10), 0, 0, math.tau, INK),
            Ellipse((150, 50), (30, 10), 0.3, 0, math.tau, INK),
        )
    )
    one, other, ellipse, *rest = document.records
    assert one.angles == other.angles == (286, 1146)
    assert (one.line ^ other.line) == 3 << 12
    assert ellipse.type == raw.CIRCLE and ellipse.box[2] - ellipse.box[0] == 6000000
    assert {record.type for record in rest} == {raw.PATH, raw.CORNERS}
    assert notes == ["A curve became short lines"]


def test_an_area_with_a_hole():
    records = written(made(Area([box(20, 20, 70, 50), box(30, 30, 60, 40)[::-1]], Fill(BLACK))))[0].records
    assert records[0].type == raw.PATH and records[0].count == len(records) - 1
    points = corners(records[1:])
    size = sum(x * v - u * y for (x, y), (u, v) in itertools.pairwise(points)) / 2 / raw.UNITS**2
    assert abs(size) == near(50 * 30 - 30 * 10)


@pytest.mark.parametrize("count", [249, 1000])
def test_many_corners(count):
    turns = [math.tau * number / count for number in range(count)]
    shape = Area([[(100 + 60 * math.cos(turn), 100 + 60 * math.sin(turn)) for turn in turns]], Fill(BLACK), INK)
    records, notes = written(made(shape))
    assert max(record.count for record in records.records) <= 125
    assert bool(notes) == (count > 249)


def test_only_patterns_that_there_are():
    """It stops with an error if there's another number."""
    fills = [replace(patterns.pattern(28), dots=(row,) * 8) for row in range(1, 200, 7)]
    fills += [Fill(GREY), Fill(Colour(None, (255, 0, 0))), Fill(WHITE, back=BLACK, cover=0.3, dots=(1, 2, 4, 8))]
    for record in written(made(*(Area([box(20, 20, 70, 50)], fill) for fill in fills)))[0].records:
        assert (record.look >> 4 & 63) in patterns.DOTS and (record.look >> 1 & 7) in (1, 2, 4)


def test_texts():
    long = Text((20, 50), "Averylongwordwithoutaspace and more", "x", 4.5, 3, pen=INK)
    up = Text((20, 60), "Up there", "x", 4.5, 3, angle=math.pi / 2, pen=INK)
    document, notes = written(made(long, up))
    assert not notes
    assert [record.type for record in document.records] == [
        raw.WORD,
        *[raw.TEXT] * 5,
        *[raw.TURNED] * 2,
    ]
    again = cadprofessional.read(document.to_bytes())
    assert [item.shapes[0].text for item in again.objects] == [long.text, up.text]


def test_copies_of_a_symbol_are_groups():
    symbol = model.Object(
        1, "symbol", 1, visible=False, shapes=[Line([(0, 0), (9, 9)], INK), Line([(0, 9), (9, 0)], INK)]
    )
    copies = [Reference(name="x", place=Place((at, 50, 0)), target=1) for at in (20, 60)]
    drawing = model.Drawing(
        "test", [symbol, *(model.Object(n, "", 1, shapes=[c]) for n, c in enumerate(copies, 2))], "mm"
    )
    groups = [record for record in written(drawing)[0].records if record.type == raw.GROUP]
    assert [group.count for group in groups] == [4, 4]


@pytest.mark.parametrize(
    "drawing",
    [
        made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(GREY))),
        made(Text((0, 0), "white", "x", 3, 2, pen=Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Line([(0, 0), (1e7, 0)], INK)),
        made(Line([(0, 0), (0, 50)], INK)),
        made(Line([(5e6, 5e6), (5e6 + 1e-3, 5e6)], INK)),
        made(Line([(3, 3), (3, 3)], Pen(5, colour=BLACK))),
        made(Line([(0, 0), (90, 40)], replace(INK, width=9))),
    ],
)
def test_there_is_something_to_see(drawing):
    again = cadprofessional.read(cadprofessional.write(drawing)[0])
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[0] < 200


def test_scale():
    """A room of 5 meters goes on A4 at 1 to 20."""
    document, _ = written(made(Line([(0, 0), (5, 0)], INK), Line([(0, 0), (0, 2)], INK), unit="m"))
    assert (document.header.sheet, document.header.scale) == (4, 20)
    assert document.records[0].box[2] - document.records[0].box[0] == 250 * raw.UNITS


def test_its_own_sheet():
    sheet = model.Sheet("A3", (297, 420), "mm")
    header = written(made(Line([(20, 20), (90, 90)], INK), sheets=[sheet]))[0].header
    assert (header.sheet, header.upright, header.scale) == (3, True, 1)


def test_more_than_the_demo_opens():
    lines = [Line([(n / 10, 10), (n / 10, 90)], INK) for n in range(20, 1000)]
    assert any("the demo of CAD project only takes 1500" in note for note in written(made(*lines))[1])
