"""Drawings that oldcad made or changed, saved for Thinking2D. The program opened and saved some of them again."""

import math
import random
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import thinking2d
from oldcad.formats.thinking2d import document as raw
from oldcad.formats.thinking2d import tables
from oldcad.formats.thinking2d.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared import raster
from tests.dimension_sheet import found as dimensions_in
from tests.dimension_sheet import sheet

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "thinking2d"
FILES = sorted(MINE.rglob("*.2d"))
BLACK, WHITE, GREY, RED = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (128, 128, 128), (255, 0, 0)))
INK = Pen(colour=BLACK)
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    more.setdefault("layers", {0: model.Layer(0, BLACK, scale=1)})
    return model.Drawing("test", objects, unit, **more)


def written(*shapes, **more):
    data, notes = thinking2d.write(made(*shapes, **more))
    return Document.parse(data).records, [note.text for note in notes]


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


FRAME = Line(box(0, 0, 250, 170), INK, True)  # keeps a drawing at its size, with its top left at (5, -5)


def places(record):
    """The points of a record in a drawing with that frame."""
    return [(x / 100 - 5, y / 100 + 175) for x, y in record.points]


def forgotten(drawing):
    """The same drawing without what came from the file."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert thinking2d.write(thinking2d.read(data)) == (data, [])


@pytest.mark.parametrize(
    "name",
    [
        *("capture-drag", "concentric-pairs", "fill-styles", "freehand", "line-box", "pen-styles", "plate"),
        *("radial-mode", "shapes", "rubber-stroke", "invert-x", "fine/fchord", "fine/meas-lbl", "fine/cen-on"),
    ],
)
def test_a_new_file_has_the_same_records(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = oldcad.read(MINE / f"{name}.2d")
    theirs = before.source.records
    ours = Document.parse(thinking2d.write(forgotten(before))[0]).records
    assert [(one.kind, one.colour, one.text) for one in ours] == [(one.kind, one.colour, one.text) for one in theirs]

    def corners(records):
        return [[sorted(values) for values in zip(*one.points[:2], strict=True)] for one in records]

    ours_at, theirs_at = corners(ours), corners(theirs)
    away = [one[0] - other[0] for one, other in zip(ours_at[0], theirs_at[0], strict=True)]
    for one, other in zip(ours_at, theirs_at, strict=True):
        for axis in (0, 1):
            assert [value - away[axis] for value in one[axis]] == near(other[axis], abs=2)
    for one, other in zip(ours, theirs, strict=True):
        if one.kind not in (raw.MEASURE, raw.ROUNDED):
            assert one.numbers == other.numbers


def test_one_change_leaves_the_rest_alone():
    """The program opened this one, showed it right, and saved the same bytes."""
    before, after = (Document.parse((MINE / name).read_bytes()) for name in ("piesafe.2d", "written/edit.2d"))
    drawing = oldcad.read(MINE / "piesafe.2d")
    first, last = drawing.objects[0], drawing.objects[-1]
    pen = replace(first.shapes[0].pen, colour=Colour(rgb=(200, 0, 0)))
    first.shapes = [replace(first.shapes[0], pen=pen)]
    last.shapes, last.drawn = [replace(last.shapes[0], text="300 mm high")], None
    triangle = Area([[(110, -60), (170, -60), (140, -30)]], Fill(Colour(rgb=(255, 200, 0))), INK)
    drawing.objects.append(model.Object(900, "", 0, shapes=[triangle]))
    assert thinking2d.write(drawing)[0] == after.to_bytes()
    size = len(before.records)
    assert after.records[1 : size - 1] == before.records[1:-1]
    frame, old = after.records[0], before.records[0]
    assert (frame.colour, frame.numbers) == (200, old.numbers)
    assert [sorted(values) for values in zip(*frame.points, strict=True)] == [
        sorted(values) for values in zip(*old.points, strict=True)
    ]
    assert after.records[size - 1].text == b"300 mm high"


def test_places_and_sizes():
    line, circle = Line([(10, 20), (60, 20.5)], INK), Arc((100, 50), 12, 0, math.tau, INK)
    (_, one, two), notes = written(FRAME, line, circle)
    assert not notes
    assert (one.kind, two.kind) == (raw.LINE, raw.CIRCLE)
    assert places(one) == [near((10, 20)), near((60, 20.5))]
    assert places(two) == [near((88, 38)), near((112, 62))]


def test_whole_numbers_are_millimetres_too():
    """They were once taken for the numbers of the file, in the edge of an area."""
    records, _ = written(FRAME, Area([[(10, 10), (60, 10), (20, 50)]], Fill(RED)))
    points = [point for record in records[1:] for point in places(record)]
    assert min(x for x, _ in points) >= 9.9 and max(y for _, y in points) == near(50, abs=0.1)


def test_arcs():
    (_, arc), notes = written(FRAME, Arc((100, 50), 12, 0.3, 2.2, INK))
    assert arc.kind == raw.ARC and not notes
    start, end = (math.atan2(y - 50, x - 100) for x, y in places(arc)[2:])
    assert (start, end) == near((0.3, 2.2), abs=1e-3)


def test_a_tilted_ellipse_becomes_curves():
    (_, *curves), _ = written(FRAME, Ellipse((100, 50), (30, 10), 0.4, 0, math.tau, INK))
    assert len(curves) == 4 and {record.kind for record in curves} == {raw.BEZIER}
    for record in curves:
        x, y = places(record)[0]
        across, up = (
            (x - 100) * math.cos(0.4) + (y - 50) * math.sin(0.4),
            (y - 50) * math.cos(0.4) - (x - 100) * math.sin(0.4),
        )
        assert math.hypot(across / 30, up / 10) == near(1, abs=0.01)


def test_dashes():
    theirs = tables.DASHES[1]
    plain, wide, long = (
        Line([(0, 50), (100, 50)], Pen(weight=w, dashes=d, colour=BLACK))
        for w, d in ((1, theirs), (3, theirs), (1, (9, 9)))
    )
    assert written(FRAME, plain)[0][1].numbers == (1, 1)
    # The program has no wide dashes, and only one size, so the others are lines.
    many = written(FRAME, wide)[0][1:]
    assert len(many) == math.ceil(100 / sum(theirs)) and all(record.numbers == (3, 0) for record in many)
    many = written(FRAME, long)[0][1:]
    assert len(many) == 6 and math.dist(*places(many[0])) == near(9, abs=0.02)


def test_a_triangle_is_filled_with_lines():
    records, notes = written(FRAME, Area([[(0, 0), (60, 0), (20, 40)]], Fill(RED)))
    assert any("filled with lines" in note for note in notes)
    across = [record for record in records if record.kind == raw.LINE and record.numbers == (2, 0)]
    apart = 1.5 * tables.PIXEL
    size = sum(math.dist(*places(record)) + 2 * tables.PIXEL for record in across) * apart
    assert size == near(60 * 40 / 2, rel=0.03)


def test_a_hole_stays_open():
    drawing = made(FRAME, Area([box(20, 20, 120, 120), box(50, 50, 90, 90)], Fill(BLACK)))
    again = thinking2d.read(thinking2d.write(drawing)[0])
    picture = raster.draw(again, (510, 350))[0].convert("L")
    zoom = picture.width / 250
    assert picture.getpixel((round(70 * zoom), picture.height - round(70 * zoom))) == 255
    assert picture.getpixel((round(35 * zoom), picture.height - round(35 * zoom))) < 100


def test_letters_are_lines():
    records, notes = written(FRAME, Text((20, 100), "Oak ± é 漢", "x", 5, 4, pen=INK))
    assert len(records) > 20 and {record.kind for record in records[1:]} == {raw.LINE}
    assert any("A text became lines" in note for note in notes) and any("nearest ones" in note for note in notes)
    points = [point for record in records[1:] for point in places(record)]
    assert min(x for x, _ in points) == near(20, abs=1) and max(y for _, y in points) == near(105, abs=1)


def test_letters_do_not_go_off_the_sheet():
    records, _ = written(Text((0, 0), "HIGH", "x", 40, 20, pen=INK), Line([(0, -5), (90, -5)], INK))
    assert max(y for record in records for _, y in record.points) == near(-500, abs=20)


@pytest.mark.parametrize("drawn", [True, False])
def test_dimensions_become_measured_lines(drawn):
    data, notes = thinking2d.write(sheet(drawn=drawn))
    made = [record for record in Document.parse(data).records if record.kind == raw.MEASURE]
    words = ["100", "80", "100", "85.2925", "Ø100", "about 100", "see note"]
    assert [record.text.decode("cp1252") for record in made] == words
    # On a sheet that it fits on at half its size.
    assert [size for size, _ in dimensions_in(thinking2d.read(data))][:3] == ["50", "40", "50"]
    # As it has none for angles, and its own has an arrow at each end, which a radius doesn't.
    assert [note.count for note in notes if "dimension became lines" in note.text] == [2]


@pytest.mark.parametrize("unit", ["in", "ft", "m"])
def test_measured_lines_in_any_unit(unit):
    data, _ = thinking2d.write(replace(sheet("level", "aligned"), unit=unit))
    assert [text for _, text in dimensions_in(thinking2d.read(data))] == ["100", "100"]


def test_short_dimensions_have_no_room_for_a_label():
    drawing = sheet("level")
    drawing.add(Line([(0, 0), (4000, 0)], Pen()), layer=0)
    data, _ = thinking2d.write(drawing)
    assert not dimensions_in(thinking2d.read(data))


def test_a_dimension_becomes_lines():
    dimension = Dimension("linear", [(0, 0), (50, 0)], text="50", pen=INK)
    drawing = made(FRAME, dimension)
    drawing.objects[1].drawn = [Line([(0, 0), (50, 0)], INK)]
    data, notes = thinking2d.write(drawing)
    assert {record.kind for record in Document.parse(data).records[1:]} == {raw.LINE} and notes


def test_layers_and_names():
    drawing = made(
        FRAME, Line([(0, 0), (9, 9)], Pen()), layers={0: model.Layer(0, BLACK), 1: model.Layer(1, RED, "WALLS")}
    )
    drawing.objects[1].layer = 1
    data, notes = thinking2d.write(drawing)
    assert Document.parse(data).records[1].colour == 255
    assert any("layers" in note.text for note in notes)


def test_size():
    records, notes = written(Line([(0, 0), (5, 0)], INK), Line([(0, 0), (0, 2)], INK), unit="m")
    assert notes == ["It's 20 times smaller, to fit on the sheet"]
    assert records[0].points == [(500, -10500), (25500, -10500)]
    records, notes = written(Line([(0, 0), (0.5, 0)], INK))
    assert notes == ["It's 100 times bigger, as it would be tiny"]


def test_too_far_away():
    records, notes = written(FRAME, *(Line([(n, 0), (n, 9)], INK) for n in range(50)), Line([(0, 0), (1e12, 0)], INK))
    assert len(records) == 51 and any("too far away" in note for note in notes)


@pytest.mark.parametrize("paper", [None, (0, 0, 0)])
def test_a_white_line(paper):
    """On black paper it has to become dark. The program's paper is always white."""
    drawing = made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), **({"paper": paper} if paper else {}))
    [record] = Document.parse(thinking2d.write(drawing)[0]).records
    assert record.colour == (0 if paper else 0xFFFFFF)


@pytest.mark.parametrize(
    "drawing",
    [
        made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(GREY))),
        made(Line([(0, 0), (9, 0), (0, 9)], INK, True)),
        made(Text((0, 0), "white", "x", 3, 2, pen=Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Line([(0, 0), (1e7, 0)], INK)),
        made(Line([(5e6, 5e6), (5e6 + 1e-3, 5e6)], INK)),
        made(Line([(3, 3), (3, 3)], INK)),
        made(Marker("point", [(3, 3)])),
        made(Bezier([(0, 0), (9, 30), (20, 30), (30, 0)], INK)),
        made(Line([(0, 0), (90, 40)], replace(INK, width=9))),
    ],
)
def test_there_is_something_to_see(drawing):
    again = thinking2d.read(thinking2d.write(drawing)[0])
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[0] < 200


def test_very_many():
    """The program opened files with 33000 and 70000 lines and then circles, and saved the same bytes.

    A circle after the first then needs the long sort of tag, and more than 65534 things the long sort of count.
    """
    lines = [Line([(n % 200, n // 200), (n % 200 + 0.7, n // 200 + 0.7)], INK) for n in range(33000)]
    data, _ = thinking2d.write(made(*lines, *(Arc((x, 60), 20, 0, math.tau, INK) for x in (60, 120))))
    assert data[-38:-32] == b"\xff\x7f" + (33002 | 0x80000000).to_bytes(4, "little")
    assert Document.parse(data).to_bytes() == data
    record = raw.Record(raw.LINE, [(0, 0), (5, 5)], 0, (1, 0))
    data = Document([replace(record) for _ in range(70000)]).to_bytes()
    assert data[:6] == b"\xff\xff" + (70000).to_bytes(4, "little")
    assert len(Document.parse(data).records) == 70000


@pytest.mark.parametrize("seed", range(20))
def test_odd_numbers(seed):
    chance = random.Random(seed)

    def place():
        return tuple(chance.choice([0, 1, -5.5, 1e-9, 1e6, 1e15, 300]) for _ in range(2))

    shapes = [
        Line([place() for _ in range(chance.randrange(2, 6))], Pen(chance.randrange(9)), chance.random() < 0.5),
        Ellipse(place(), place(), chance.random(), chance.random(), 6 * chance.random(), INK),
        Area([[place() for _ in range(4)]], Fill(RED)),
        Text(place(), "x", "", chance.random(), 0),
        Bezier([place() for _ in range(4)], INK),
    ]
    data, _ = thinking2d.write(made(*chance.sample(shapes, 3)))
    assert Document.parse(data).to_bytes() == data


@pytest.mark.parametrize(
    "name",
    ["macdraft-1/parade-wagon.mdft", "tigercad/funnel-shelf/funnel-shelf.tgc", "multicad-atari/CHECKERS.MDF"],
)
def test_other_programs_drawings(name):
    """Thinking2D opened these three, showed them right, and saved the same bytes."""
    data, _ = thinking2d.write(oldcad.read(DATA / name))
    assert oldcad.identify(data) == [oldcad.FORMATS["thinking2d"]]
    again = thinking2d.read(data)
    assert thinking2d.write(again) == (data, [])
    assert max(y for record in again.source.records for _, y in record.points[:2]) < 0
    assert raster.draw(again, (300, 200))[0].convert("L").getextrema()[0] < 60
