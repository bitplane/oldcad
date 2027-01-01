"""Drawings that oldcad made or changed, saved for ZPCAD."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import zpcad
from oldcad.formats.zpcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Lines, Pen, Place, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "zpcad-atari"
FILES = sorted(MINE.rglob("*.[Zz][Nn][Gg]"))
BLACK, WHITE, RED, GREY = (Colour(None, rgb) for rgb in ((0, 0, 0), (255,) * 3, (255, 0, 0), (128,) * 3))
INK = Pen(colour=BLACK)


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, layers={1: model.Layer(1, BLACK)}, **more)


def written(drawing):
    data, notes = zpcad.write(drawing)
    return Document.parse(data).drawing.inside, [note.text for note in notes]


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


def what_is_in(detail):
    """Everything in a detail, without what has several ways to be written."""
    found = []
    for record in detail.records:
        numbers = [round(number, 6) + 0.0 for number in record.numbers]
        if record.kind == "t":
            x, y, height, width, turn, lean = numbers
            numbers = [x, y, height, width, round(math.cos(turn), 5), round(math.tan(lean - math.pi / 2), 5) + 0.0]
        if record.kind == "e" and numbers[2] == numbers[3]:
            numbers[4:] = [round((angle + numbers[4]) % math.tau, 5) for angle in numbers[5:]]
        inside = what_is_in(record.inside) if record.inside else None
        layer = None if record.kind == "p" else record.layer
        look = record.pen if record.pen < 8 else 0, record.style  # some were never set
        found.append((record.kind, layer, look, record.linked, numbers, record.font, record.text, inside))
    return found, detail.used


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert zpcad.write(zpcad.read(data)) == (data, [])


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_records(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = what_is_in(drawing.source.drawing.inside)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after, notes = written(drawing)
    assert what_is_in(after) == before and not notes


def test_one_change_leaves_the_rest_alone():
    drawing = oldcad.read(MINE / "fine" / "ALL.ZNG")
    before = drawing.source
    for item in drawing.everything():
        for shape in item.shapes:
            if isinstance(shape, Line) and shape.points[0] == (-600, 250):
                shape.points = [(-600, 250), (-450, 350)]
    data, notes = zpcad.write(drawing)
    after = Document.parse(data)
    assert not notes and after.settings == before.settings
    ours, theirs = after.drawing.inside.records, before.drawing.inside.records
    changed = [(one, other) for one, other in zip(ours, theirs, strict=True) if one != other]
    ((one, other),) = changed
    assert one.inside.frame == other.inside.frame and one.inside.raster == other.inside.raster
    assert one.numbers == pytest.approx(other.numbers, abs=1)
    assert one.inside.records[0].numbers == (-600, 250, -450, 350)
    assert one.inside.records[1:] == other.inside.records[1:]


def test_a_group_that_was_moved():
    """What's in it hasn't changed, but it's somewhere else now."""
    drawing = oldcad.read(MINE / "GROUP.ZNG")
    (group,) = drawing.objects
    group.place = Place.at((100, 50))
    detail, _ = written(drawing)
    assert [(record.linked, record.numbers) for record in detail.records] == [
        (True, (-300, 50, 100, 350)),
        (False, (100, 350, 500, 50)),
    ]


def test_lines_and_groups():
    detail, notes = written(made(Line(box(0, 0, 60, 40), INK, True), Line([(0, 0), (5, 5)], INK)))
    assert [record.linked for record in detail.records] == [False, True, True, True, False] and not notes
    assert detail.records[0].numbers == (0, 0, 5, 5)


def test_arcs():
    """They always go anticlockwise."""
    arcs = Arc((0, 0), 5, 1, -2, INK), Arc((0, 0), 5, 0, math.tau, INK), Ellipse((0, 0), (5, 3), 0.5, 3, 7, INK)
    detail, _ = written(made(*arcs))
    last, whole, first = (record.numbers[2:] for record in detail.records)
    assert first == pytest.approx((5, 5, 0, math.tau - 2, 1)) and whole == (5, 5, 0, 0, 0)
    assert last == pytest.approx((5, 3, 0.5, 3, 7 - math.tau))


def test_an_area_is_a_hatching():
    detail, notes = written(made(Area([box(0, 0, 60, 60), box(10, 10, 50, 50)], Fill(RED)), unit="mm"))
    (hatching,) = [record for record in detail.records if record.kind == "S"]
    numbers = hatching.numbers
    lengths = [end - start for start, end in zip(numbers[::4], numbers[2::4], strict=True)]
    assert sum(lengths) * 0.35 == pytest.approx(60 * 60 - 40 * 40, rel=0.02)
    assert hatching.pen == 1 and len(detail.records) == 9 and "A filled area became lines" in notes


def test_a_hatching_has_at_most_1023_lines():
    """The program opened one with 1023, and gave up on the whole file with 1024."""
    lines = Lines([[(0, y / 4), (300, y / 4)] for y in range(2500)], INK)
    detail, notes = written(made(lines))
    assert [(record.kind, len(record.numbers) // 4) for record in detail.records] == [
        ("S", 454),
        ("S", 1023),
        ("S", 1023),
    ]
    assert [record.linked for record in detail.records] == [True, True, False] and not notes


def test_texts():
    texts = (
        Text((0, 0), "Maß €", "x", 5, 4, pen=INK),
        Text((0, 10), "right", "x", 5, 4, align="right", length=20, slant=0.3, pen=INK),
        Text((0, 20), "round", "x", 5, 4, mirrored=True, slant=0.3, pen=INK),
    )
    detail, notes = written(made(*texts))
    mirrored, right, plain = detail.records
    assert plain.text == b"Ma\x9e ?\0" and "The Atari doesn't have some of the letters" in notes
    assert right.numbers[0] == pytest.approx(-20) and right.numbers[5] == pytest.approx(math.pi / 2 - 0.3)
    assert mirrored.numbers[2] == -5
    data = zpcad.write(made(*texts))[0]
    slants = [(shape.mirrored, shape.slant) for item in zpcad.read(data).objects for shape in item.shapes]
    assert slants == [(False, 0), (False, pytest.approx(0.3)), (True, pytest.approx(0.3))]


def test_size_and_area():
    """An inch is 25.4 units, as one is a millimetre on paper, and the whole drawing is on the screen."""
    detail = zpcad.write(made(Line([(100, 200), (300, 200)], INK), unit="in"))[0]
    document = Document.parse(detail)
    (line,) = document.drawing.inside.records
    assert line.numbers == pytest.approx((2540, 5080, 7620, 5080)) and document.scale == 1
    left, bottom, right, top = document.drawing.numbers
    assert left < 2540 and right > 7620 and bottom < 5080 < top
    assert (right - left) / (top - bottom) == pytest.approx(1.568306)


def test_scale():
    drawing = made(Line([(0, 0), (30, 0)], INK), unit="m")
    drawing.layers[1].scale = 100
    data, _ = zpcad.write(drawing)
    assert Document.parse(data).scale == pytest.approx(0.01)
    assert zpcad.read(data).layers[1].scale == pytest.approx(100)


@pytest.mark.parametrize(
    "drawing",
    [
        made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE, back=BLACK, cover=0.5, dots=b"\xaa\x55" * 4))),
        made(Area([box(0, 0, 9, 9)], Fill(GREY))),
        made(Text((0, 0), "a very long text " * 20, "x", 3, 2, pen=INK)),
        made(Line([(5e6, 5e6), (5e6 + 1e-3, 5e6)], INK)),
        made(Line([(3, 3), (3, 3)], Pen(5, colour=BLACK))),
        made(Line([(0, 0), (90, 40)], Pen(colour=BLACK, width=9))),
        made(Line([(0, 0), (90, 40)], Pen())),
        model.Drawing(
            "test",
            [model.Object(1, "", shapes=[Reference("box", Place.at((5, 5), (2, 3), 0.5), 2)])],
            symbols=[model.Object(2, "", shapes=[Line(box(0, 0, 9, 5), INK, True)])],
        ),
    ],
)
def test_there_is_something_to_see(drawing):
    data = zpcad.write(drawing)[0]
    assert raster.draw(zpcad.read(data), (200, 200))[0].convert("L").getextrema()[0] < 200


@pytest.mark.parametrize("folder", ["draftchoice", "multicad-atari", "minidraft-atari", "qcad-1"])
def test_other_programs_drawings(folder):
    """Each of them still has something in it if it had."""
    endings = ".dch", ".mdf", ".dbd", ".dxf"
    paths = [path for path in sorted((DATA / folder).rglob("*")) if path.suffix.lower() in endings][:10]
    assert paths
    for path in paths:
        drawing = oldcad.read(path)
        again = zpcad.read(zpcad.write(drawing)[0])
        before, after = (raster.draw(one, (200, 200))[0].convert("L").getextrema()[0] for one in (drawing, again))
        assert after < 100 or before >= 100, path
