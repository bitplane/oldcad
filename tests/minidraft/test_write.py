"""Drawings that oldcad made or changed, saved for MiniDraft. The program opened and saved some of them again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import minidraft
from oldcad.formats.minidraft import document as raw
from oldcad.formats.minidraft.document import Document, Header, Record
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "minidraft-atari"
FINE = MINE / "fine"
BLACK, WHITE, GREY = (Colour(None, (level,) * 3) for level in (0, 255, 128))
INK = Pen(colour=BLACK)
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = minidraft.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["minidraft"]]
    return Document.parse(data).records, [note.text for note in notes]


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


def forgotten(drawing):
    """The same drawing without what came from the file."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def plain(record):
    """What a record says, with one way to say what the program has several for."""
    look = list(record.look)
    if record.kind in raw.AREAS:
        look = look[:5]
        if look[0] == 1:
            look[0], look[2] = 2, 8
        if not look[0]:
            look[2] = 0
    if record.kind == raw.TEXT:
        look[1] = look[3] = 0  # only for letters that are filled
    return record.kind, tuple(look), record.text, record.guide


SAME = [
    *("line-base", "line-arrow-start", "line-round-ends-width1", "line-white", "line-guide", "line-width3"),
    *("box-base", "box-fill-empty", "box-fill-pattern2", "box-fill-row3-hatch1", "box-no-outline", "box-guide"),
    *("circle-r100", "circle-no-outline", "arc-270-90", "arc-vflip", "ellipse-60x120", "ellarc-hflip"),
    *("polygon-with-hole", "polyline-zigzag", "polyline-width5", "regular-polygon-64", "symbol-bath"),
    *("text-height4", "text-height26", "text-up", "text-slanted", "text-underlined", "text-punctuation"),
    *("vtext-base", "vtext-45deg", "vtext-size50", "vtext-line-font", "vtext-mirrored-tb", "many-60-windows"),
    "mixed-house",
]


@pytest.mark.parametrize("name", SAME)
def test_a_new_file_has_the_same_records(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(FINE / f"{name}.dbd")
    theirs = drawing.source.records
    ours, _ = written(forgotten(drawing))
    if "round" in name:
        # Round ends don't show on a thin line.
        theirs = [replace(one, look=one.look[:3] + bytes(2) + one.look[5:]) for one in theirs]
    assert [plain(one) for one in ours] == [plain(one) for one in theirs]
    away = [a - b for a, b in zip(ours[0].numbers, theirs[0].numbers, strict=True)][:2]
    for one, other in zip(ours, theirs, strict=True):
        count = len(one.numbers) if one.kind in (raw.LINE, raw.POLYGON, raw.POLYLINE) else 2
        moved = [value + away[place % 2] if place < count else value for place, value in enumerate(other.numbers)]
        assert list(one.numbers) == moved


def test_one_change_leaves_the_rest_alone():
    drawing = oldcad.read(MINE / "smokehouse.dbd")
    before = drawing.source
    place = next(n for n, item in enumerate(drawing.objects) if item.word == "polyline")
    old = drawing.objects[place]
    points = [(x + 10, y) for x, y in old.shapes[0].points]
    drawing.objects[place] = replace(old, shapes=[replace(old.shapes[0], points=points)], drawn=None)
    data, notes = minidraft.write(drawing)
    after = Document.parse(data)
    assert not notes and after.header == before.header
    changed = [n for n, pair in enumerate(zip(after.records, before.records, strict=True)) if pair[0] != pair[1]]
    assert changed == [place]
    old, new = before.records[place], after.records[place]
    assert new.look == old.look and new.points == [(x + 10, y) for x, y in old.points]


def test_a_block_stays_one():
    drawing = oldcad.read(FINE / "symbol-door.blk")
    del drawing.objects[1:]
    data, notes = minidraft.write(drawing)
    assert not notes and data == (FINE / "symbol-door.blk").read_bytes()[: len(data)]


@pytest.mark.parametrize("name", ["made", "upright", "wagon", "shelf", "checkers"])
def test_what_the_program_saved(name):
    """It opened our file, showed it right, and saved the same again. Only what its window showed was different."""
    ours, theirs = ((MINE / "written" / f"{name}{end}.dbd").read_bytes() for end in ("", "-saved"))
    assert (ours[:40], ours[44:]) == (theirs[:40], theirs[44:])
    drawing = oldcad.read(ours)
    assert drawing.front and not drawing.notes and minidraft.write(drawing) == (ours, [])


def test_lines_and_curves():
    records, _ = written(
        made(
            Line([(0, 0), (180, 0)], INK),
            Line([(0, 0), (20, 0), (20, 20)], INK, closed=True),
            Line(box(0, 0, 20, 20), INK, closed=True),
            Arc((50, 50), 20, 0.5, 2, INK),
            Arc((50, 50), 20, 2, 0.5, INK, ends=("arrow", "")),
            Arc((50, 50), 20, 0, math.tau, INK),
            Ellipse((50, 50), (30, 10), math.pi / 2, 0, math.pi, INK),
            Ellipse((50, 50), (30, 10), 0.3, 0, math.tau, INK),
        )
    )
    line, triangle, square, one, other, circle, half, turned = records
    dots = (line.numbers[2] - line.numbers[0]) / 180
    assert triangle.kind == raw.POLYLINE and triangle.points[0] == triangle.points[-1]
    assert square.kind == raw.BOX and square.look[0] == 0 and square.look[4] == 2  # which shows what's behind it
    assert one.numbers[2:] == other.numbers[2:] == (20 * dots, 286, 1146)
    assert one.look[3:5] == bytes(2) and other.look[3:5] == b"\0\1"
    assert circle.kind == raw.CIRCLE and circle.numbers[2] == 20 * dots
    assert half.numbers[2:] == (10 * dots, 30 * dots, 900, 2700)
    assert turned.kind == raw.POLYLINE


def test_fits_on_the_sheet():
    """Upright or not, and with the mark where the other drawing had its zero."""
    for wide, high in ((3000, 2000), (2, 3), (0.001, 0.002), (1e6, 1)):
        data, _ = minidraft.write(made(Line([(0, 0), (wide, high)], INK)))
        drawing = oldcad.read(data)
        assert (drawing.front.size[0] > drawing.front.size[1]) == (wide > high)
        ((start, end),) = [shape.points for item in drawing.objects for shape in item.shapes]
        assert start == (0, 0)
        assert max(end[0] / 1977, end[1] / 1438) > 0.35 or wide < high


def test_size_is_in_the_notes():
    _, notes = written(made(Line([(0, 0), (100, 0)], INK)))
    assert notes == ["MiniDraft doesn't have units, and one of its dots is 0.1 mm here"]


def test_lines_with_too_many_points():
    """The program crashed when one had 255."""
    points = [(n / 10, math.sin(n / 30)) for n in range(1000)]
    records, notes = written(made(Line(points, INK), Area([[*points, (50, 50)]], Fill(BLACK))))
    assert all(len(record.numbers) <= 2 * 128 for record in records)
    assert "A line with more than 128 points was cut up" in notes


def test_widths_and_dashes():
    records, _ = written(
        made(
            Line([(0, 0), (180, 0)], replace(INK, weight=5)),
            Line([(0, 9), (180, 9)], replace(INK, width=0.2)),
            Line([(0, 20), (180, 20)], replace(INK, width=8)),
            Line([(0, 40), (180, 40)], replace(INK, dashes=(0.8, 0.8))),
            Line([(0, 40), (180, 40)], replace(INK, dashes=(0.3, 0.9), on_paper=True)),
        )
    )
    assert [record.kind for record in records] == [raw.LINE, raw.LINE, raw.BOX, raw.LINE, raw.LINE]
    assert [records[n].look[0] for n in (0, 1)] == [5, 3]
    assert [records[n].look[2] for n in (3, 4)] == [5, 3]


def test_layers_become_guides():
    drawing = made(Line([(0, 0), (90, 0)], INK), Line([(0, 9), (90, 9)], INK), Text((0, 0), "no", "x", 3, 2))
    drawing.layers = {1: model.Layer(1, BLACK), 2: model.Layer(2, BLACK, "hidden", visible=False)}
    drawing.objects[1].layer = drawing.objects[2].layer = 2
    records, notes = written(drawing)
    assert [record.guide for record in records] == [0, 1]
    assert "What was on hidden layers became guides, which MiniDraft doesn't show or print" in notes
    assert "A hidden text was left out, as MiniDraft can't have one as a guide" in notes


def test_texts():
    records, notes = written(
        made(
            Text((0, 0), "Plain", "x", 6, 5),
            Text((0, 20), "(one)", "x", 6, 5),
            Text((0, 40), "Übergröße", "x", 6, 5, angle=math.pi / 3),
            Text((0, 60), "over", "x", 6, 5, mirrored=True),
            Line([(0, 0), (180, 90)], INK),
        )
    )
    line, brackets, turned, over, _ = records
    assert (line.look[4], brackets.look[4]) == (3, 1)  # as the program's other font has those the wrong way round
    assert turned.numbers[2] == 600 and turned.text == b"Ubergrosse"
    assert over.look[0] & 0x80 and "MiniDraft doesn't have some of the letters" in notes
    again = oldcad.read(Document(Header(), records).to_bytes()).objects
    low = again[4].shapes[0].points[0][1]
    assert [item.shapes[0].position[1] - low for item in again[:4]] == near([0, 200, 400, 600], abs=1)
    assert again[0].shapes[0].height == near(60, rel=0.01)


def test_white_dots_on_black_still_show():
    dots = bytes.fromhex("8800220088002200")
    records, notes = written(made(Area([box(0, 0, 50, 30)], Fill(WHITE, dots=dots, back=BLACK, cover=0.125))))
    assert records[0].look[1] == 1 and "An area has the nearest fill there is" in notes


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
        made(Area([box(0, 0, 50, 30), box(10, 10, 40, 20)], Fill(BLACK))),
    ],
)
def test_there_is_something_to_see(drawing):
    again = minidraft.read(minidraft.write(drawing)[0])
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[0] < 200


def test_an_empty_drawing():
    data, _ = minidraft.write(made())
    assert len(data) == raw.HEADER and not oldcad.read(data).objects


def test_too_much_for_its_memory():
    record = Record(raw.LINE, (1100, 1100, 1900, 1200), bytes((1, 1, 1, 0, 0, 1)))
    drawing = forgotten(minidraft.read(Document(Header(), [record] * 8000).to_bytes()))
    _, notes = written(drawing)
    assert notes == ["It takes up 128000 bytes, and MiniDraft only has room for about 119000"]


@pytest.mark.parametrize(
    "name",
    [
        "macdraft-1/parade-wagon.mdft",
        "tigercad/funnel-shelf/funnel-shelf.tgc",
        "jw-cad/curves.jwc",
        "multicad-atari/CHECKERS.MDF",
        "student-cad2/garten.zei",
    ],
)
def test_other_programs_drawings(name):
    """MiniDraft opened these and showed them right."""
    data, _ = minidraft.write(oldcad.read(DATA / name))
    assert oldcad.identify(data) == [oldcad.FORMATS["minidraft"]]
    again = minidraft.read(data)
    assert again.front and minidraft.write(again) == (data, [])
    assert raster.draw(again, (300, 200))[0].convert("L").getextrema() == (0, 255)
