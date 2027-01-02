"""Drawings that oldcad made or changed, saved for Rad CAD. The program opened the ones in `written` and saved them again."""

import itertools
import math
import random
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import radcad
from oldcad.formats.radcad import document as raw
from oldcad.formats.radcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Marker, Pen, Place, Spline, Text
from oldcad.model.solids import Extrusion, Mesh, Turned
from oldcad.shared import raster
from oldcad.shared.ruling import ruled as rules_for

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "rad-cad"
FILES = sorted(MINE.rglob("*.cad"))
BLACK, WHITE, GREY = (Colour(rgb=(level,) * 3) for level in (0, 255, 128))
INK = Pen(colour=BLACK)
SCREEN = 10, 27, 629, 445  # where a new drawing goes
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    more.setdefault("layers", {0: model.Layer(0, BLACK)})
    return model.Drawing("test", objects, unit, **more)


def written(*shapes, **more):
    data, notes = radcad.write(made(*shapes, **more))
    return Document.parse(data).records, [note.text for note in notes]


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


FRAME = Line(box(0, 0, 619, 418), INK, True)  # which makes a unit a dot


def places(record):
    """The points of a record in a drawing with that frame, without their heights."""
    return [(x - SCREEN[0], SCREEN[3] - y) for x, y, _ in record.points]


def forgotten(drawing):
    """The same drawing without what came from the file."""
    drawing.source = None
    for item in drawing.objects:
        item.source = None
    return drawing


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert radcad.write(radcad.read(data)) == (data, [])


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_objects(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = oldcad.read(path)
    down, theirs = before.source.down, before.source.records
    ours = Document.parse(radcad.write(forgotten(before))[0]).records
    assert len(ours) == len(theirs)
    for one, other in zip(ours, theirs, strict=True):
        for mine, state in ((one, other), (one.other, other.other)):
            assert (mine is None) == (state is None)
            if state is None:
                continue
            lonely = state.kind == raw.SPUN and state.per == 1
            assert lonely or mine.kind == state.kind
            # It's on a VGA screen now, as far from the bottom as it was. A point that was there twice is once.
            points = [(x, y - raw.DOWN[0] + down, z) for x, y, z in mine.points]
            for point in state.points:
                assert min(math.dist(point, place) for place in points) < 0.02
            assert lonely or len(state.points) - len(points) in (0, 1)


def test_one_change_leaves_the_rest_alone():
    """The platform was moved, the spout erased, and a word and a circle added. The handle still goes up and down."""
    source = oldcad.read(MINE / "handpump.cad")
    drawing = oldcad.read(MINE / "handpump.cad")
    platform = drawing.objects[0]
    platform.shapes = [replace(platform.shapes[0], points=[(x + 20, y - 10) for x, y in platform.shapes[0].points])]
    erased = drawing.objects.pop(3)
    word = Text((420, 380), "PUMP", "", 20, 14, pen=Pen())
    drawing.objects += [
        model.Object(900, "", 0, shapes=[word]),
        model.Object(901, "", 0, shapes=[Arc((560, 330), 30, 0, math.tau, Pen())]),
    ]
    data, notes = radcad.write(drawing)
    assert data == (MINE / "written" / "edit.cad").read_bytes()
    assert not any("colour" in note.text for note in notes)
    records, before = Document.parse(data).records, source.source.records
    old = {record.data: record for record in before}
    kept = [record for record in records if record.data in old]
    assert all(record == old[record.data] for record in kept)
    assert len(kept) == len(before) - 2 and erased.source.data not in {record.data for record in records}
    assert sum(record.other is not None for record in records) == 4
    assert [(a[0] - b[0], a[1] - b[1]) for a, b in zip(records[0].points, before[0].points, strict=True)] == [
        (20, 10)
    ] * len(before[0].points)


def test_what_the_program_opened():
    """A bit of everything. This has to be opened in the program again if it ever has other bytes."""
    shapes = [
        Line(box(0, 0, 300, 200), INK, True),
        Line([(10, 10), (60, 10), (60, 40)], INK),
        Arc((40, 80), 25, 0, math.tau, INK),
        Arc((110, 80), 25, 0.5, 4, INK),
        Ellipse((180, 80), (35, 15), 0.5, 0, math.tau, INK),
        Spline([(10, 130), (40, 160), (70, 125), (100, 160)], INK),
        Bezier([(120, 130), (140, 190), (160, 90), (190, 150)], INK),
        Area([box(210, 20, 280, 90), box(230, 40, 260, 70)], Fill(Colour(rgb=(200, 0, 0))), INK),
        Area([[(210, 110), (290, 110), (250, 180)]], Fill(BLACK, rules=rules_for(((math.pi / 4, 5),)))),
        Line([(80, 20), (200, 20)], replace(INK, dashes=(8, 4))),
        Line([(80, 35), (200, 35)], replace(INK, width=5)),
        Text((15, 175), "Pump rod ± 3", "", 14, 11, pen=INK),
        Text((200, 185), "Äé 50%", "", 8, 6, pen=INK),
        Marker("point", [(150, 50)]),
    ]
    data, _ = radcad.write(made(*shapes))
    theirs = (MINE / "written" / "made.cad").read_bytes()
    assert [(record.kind, len(record.points)) for record in Document.parse(data).records] == [
        (record.kind, len(record.points)) for record in Document.parse(theirs).records
    ]
    ours, theirs = ([point for r in Document.parse(one).records for point in r.points] for one in (data, theirs))
    assert all(math.dist(one, other) < 0.01 for one, other in zip(ours, theirs, strict=True))


def test_places():
    (_, line, outline, closed), notes = written(
        FRAME,
        Line([(10, 20), (60, 20.5)], INK),
        Line([(0, 0), (9, 9), (30, 0)], INK),
        Line(box(20, 30, 40, 70), INK, True),
    )
    assert [record.kind for record in (line, outline, closed)] == [raw.LINE, raw.OUTLINE, raw.OUTLINE]
    assert places(line) == [near((10, 20)), near((60, 20.5))]
    assert places(closed) == [near(place) for place in [*box(20, 30, 40, 70), (20, 30)]]
    assert "Rad CAD has no units. Here, 1 dots are 1 mm" in notes


def test_it_fills_the_screen():
    for size, unit in ((1e-4, "km"), (1, "mm"), (1e5, "")):
        [record], _ = written(Line(box(size, size, 4 * size, 2 * size), INK, True), unit=unit)
        xs, ys, _ = zip(*record.points, strict=True)
        assert (min(xs), max(xs)) == near((SCREEN[0], SCREEN[2]), abs=0.01)
        assert max(ys) - min(ys) == near((SCREEN[2] - SCREEN[0]) / 3, abs=0.01)


def test_curves():
    (_, circle, arc), _ = written(FRAME, Arc((200, 200), 100, 0, math.tau, INK), Arc((300, 200), 50, 0, 1, INK))
    assert [math.dist(place, (200, 200)) for place in places(circle)] == near([100] * len(circle.points), abs=0.01)
    assert circle.points[0] == near(circle.points[-1], abs=0.01) and 30 < len(circle.points) < 200
    assert places(arc)[-1] == near((300 + 50 * math.cos(1), 200 + 50 * math.sin(1)), abs=0.01)


def test_an_object_of_many_lines():
    """Those that meet are one object, as the program has no groups."""
    corners = [*box(0, 0, 100, 100), (0, 0)]
    lines = [Line([a, b], INK) for a, b in itertools.pairwise(corners)]
    drawing = made(FRAME, lines[2])
    drawing.objects[1].shapes = [lines[2], lines[0], replace(lines[1], points=lines[1].points[::-1]), lines[3]]
    _, record = Document.parse(radcad.write(drawing)[0]).records
    assert len(record.points) == 5 and sorted(set(places(record))) == sorted(map(near, box(0, 0, 100, 100)), key=str)


def test_dashes():
    def dashed(*lengths, **more):
        return written(FRAME, Line([(0, 50), (300, 50)], Pen(dashes=lengths, colour=BLACK, **more)))

    (_, *dashes), notes = dashed(20, 10)
    assert len(dashes) == 10 and math.dist(*places(dashes[0])) == near(20, abs=0.01)
    assert any("dashes" in note for note in notes)
    (_, *dashes), notes = dashed(1, 1)
    assert len(dashes) == 1 and any("small dashes" in note for note in notes)


def test_wide_lines():
    (_, wide, thin), notes = written(
        FRAME, Line([(10, 50), (110, 50)], replace(INK, width=10)), Line([(10, 90), (110, 90)], replace(INK, width=1))
    )
    assert sorted(set(places(wide))) == [near(place) for place in sorted(box(10, 45, 110, 55))]
    assert len(thin.points) == 2 and len([note for note in notes if "wide line" in note]) == 2


def test_areas_are_edges():
    """White all over, one would hide what's on top of it."""
    area = Area([box(20, 20, 120, 120), box(50, 50, 90, 90)], Fill(GREY))
    (_, *edges), notes = written(FRAME, area)
    assert [len(record.points) for record in edges] == [5, 5]
    assert "A filled area became its edges" in notes
    (_, *edges), _ = written(FRAME, replace(area, fill=Fill(WHITE)))
    assert not edges
    (_, *edges), _ = written(FRAME, replace(area, fill=Fill(WHITE), pen=INK))
    assert len(edges) == 2


def test_hatching():
    ruled = Fill(BLACK, rules=rules_for(((0, 10),)))  # millimetres on paper, which is 270 across
    (_, *lines, edge), _ = written(FRAME, Area([box(0, 0, 200, 200)], ruled))
    assert len(edge.points) == 5 and len(lines) == int(200 / (10 * 619 / 270))
    assert all(a[1] == near(b[1]) for a, b in map(places, lines))
    (_, *lines, _), notes = written(FRAME, Area([box(0, 0, 200, 200)], replace(ruled, rules=rules_for(((0, 0.1),)))))
    assert len(lines) == near(200 / 4, abs=1) and "The lines of a hatch are further apart" in notes


def test_letters_are_lines():
    records, notes = written(FRAME, Text((20, 100), "Oak ± é 漢", "x", 30, 24, pen=INK))
    points = [point for record in records[1:] for point in places(record)]
    assert min(x for x, _ in points) == near(20, abs=5) and max(y for _, y in points) == near(130, abs=5)
    assert any("A text became lines" in note for note in notes) and any("nearest ones" in note for note in notes)
    _, notes = written(FRAME, Text((20, 100), "small", "x", 3, 2, pen=INK))
    assert "A text is too small to read on the screen" in notes


def test_a_spun_shape():
    """One with flat sides is the program's own kind, and is turned to be looked at with its depth."""
    outline = Line([(30, 0, 0), (50, 0, 20), (20, 0, 60)], INK)
    records, _ = written(Turned(outline, (0, 0, 0), (0, 0, 1), step=math.pi / 6, pen=INK))
    assert [(record.kind, record.per, len(record.points)) for record in records] == [(raw.SPUN, 3, 36)]
    size = math.dist(*records[0].points[:2]) / math.dist(*outline.points[:2])
    for start, radius in enumerate((30, 50, 20)):
        ring = records[0].points[start::3]
        assert [math.dist(a, b) for a, b in zip(ring, ring[6:], strict=False)] == near(
            [2 * radius * size] * 6, rel=1e-4
        )
    closed = Turned(Arc((90, 0), 20, 0, math.tau, INK), (0, 0), (0, 1, 0), step=math.pi / 5, pen=INK)
    [record], _ = written(closed)
    assert record.kind == raw.SPUN and len(record.points) == 10 * record.per
    assert record.points[0] == record.points[record.per - 1]


def test_other_solids_are_edges():
    drawing = made(Extrusion(Line(box(0, 0, 30, 30), INK, True), (0, 0, 30), INK))
    data, _ = radcad.write(drawing)
    records = Document.parse(data).records
    assert {record.kind for record in records} <= {raw.LINE, raw.OUTLINE}
    assert sum(len(record.points) - 1 for record in records) == 12
    lengths = [math.dist(a, b) for record in records for a, b in zip(record.points, record.points[1:], strict=False)]
    assert lengths == near([lengths[0]] * 12, rel=1e-4)
    assert radcad.read(data).views


def test_views_that_are_turned_differently():
    """They can only be flat, next to each other."""
    drawing = made(Line(box(0, 0, 30, 30), INK, True), Line([(0, 0, 0), (0, 0, 50)], INK))
    drawing.views = {1: model.View("plan"), 2: model.View("front", turn=Place(y=(0, 0, -1), z=(0, 1, 0)))}
    drawing.objects[0].view, drawing.objects[1].view = 1, 2
    records = Document.parse(radcad.write(drawing)[0]).records
    assert all(z == 0 for record in records for _, _, z in record.points)
    assert math.dist(*records[1].points) == near(50 / 30 * math.dist(*records[0].points[:2]), rel=1e-3)


def test_something_that_moves():
    """An object that's followed by its other position. The program went to and fro between them."""
    flag = Line([(60, 30), (100, 100), (78, 20)], INK, True)
    drawing = made(FRAME, Line([(90, 20), (100, 100), (110, 20)], INK, True), flag)
    drawing.objects[2] = replace(drawing.objects[2], word="other position", visible=False)
    data, notes = radcad.write(drawing)
    _, record = Document.parse(data).records
    assert places(record.other)[:3] == [near(point) for point in flag.points]
    assert not any("hidden" in note.text for note in notes)
    assert [item.visible for item in radcad.read(data).objects] == [True, True, False]
    # One that became two objects can't have any.
    drawing.objects[1].shapes.append(Line([(200, 200), (300, 300)], INK))
    data, notes = radcad.write(drawing)
    assert not any(record.other for record in Document.parse(data).records)
    assert any("other position" in note.text for note in notes)


@pytest.mark.parametrize("paper", [None, (0, 0, 0)])
def test_a_white_line(paper):
    """The program's paper is black, so it's the black line that has to change."""
    white, black = (Line([(0, n), (100, n)], Pen(colour=colour)) for n, colour in ((0, WHITE), (9, BLACK)))
    records, _ = written(FRAME, white, black, **({"paper": paper} if paper else {}))
    assert [places(record) for record in records[-1:]] == [
        [near((0, 0 if paper else 9)), near((100, 0 if paper else 9))]
    ]


@pytest.mark.parametrize(
    "drawing",
    [
        made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)),
        made(Line([(0, 0), (100, 50)], Pen(colour=Colour(rgb=(0, 0, 90)))), paper=(0, 0, 0)),
        made(Line([(0, 0), (100, 50)], Pen(colour=Colour()))),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE)), paper=(0, 0, 0)),
        made(Area([box(0, 0, 9, 9)], Fill(BLACK))),
        made(Area([box(0, 0, 9, 9)], Fill(WHITE, back=BLACK))),
        made(Mesh([(0, 0, 0), (9, 0, 0), (0, 9, 5)], [[0, 1, 2]], None, Fill(GREY))),
        made(Mesh([(0, 0, 0), (9, 0, 0), (0, 9, 5)], [[0, 1, 2]], INK)),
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
    again = radcad.read(radcad.write(drawing)[0])
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[1] > 50


def test_nothing_at_all():
    """The program makes up an object when it opens an empty drawing."""
    for drawing in (made(), made(Line([(0, 0), (9, 9)], Pen(colour=WHITE)))):
        with pytest.raises(FormatError, match="empty"):
            radcad.write(drawing)


def test_too_far_away():
    records, notes = written(FRAME, *(Line([(n, 0), (n, 9)], INK) for n in range(50)), Line([(0, 0), (1e9, 0)], INK))
    assert len(records) == 51 and any("too far away" in note for note in notes)


def memory(data):
    records = Document.parse(data).records
    return len(data) + 112 * len(records)


def test_as_much_as_it_has_memory_for():
    """It was full at 360000 bytes, with 112 more for each object than the file has. So what meets is joined."""
    zigzag = [(n % 300, n // 300 * 4 + n % 2) for n in range(6000)]
    lines = [Line([a, b], INK) for a, b in itertools.pairwise(zigzag)]
    data, notes = radcad.write(made(*lines))
    assert memory(data) < 330000
    assert any("memory" in note.text for note in notes)
    records = Document.parse(data).records
    assert sum(len(record.points) - 1 for record in records) == len(lines)
    assert max(len(record.points) for record in records) <= 2000


@pytest.mark.parametrize("count", [9000, 60000])
def test_more_than_it_has_memory_for(count):
    lines = [Line([(n % 90 * 9, n // 90 * 9), (n % 90 * 9 + 7, n // 90 * 9 + 7)], INK) for n in range(count)]
    with pytest.raises(FormatError, match="memory"):
        radcad.write(made(*lines))


@pytest.mark.parametrize("seed", range(20))
def test_odd_numbers(seed):
    chance = random.Random(seed)

    def place():
        return tuple(chance.choice([0, 1, -5.5, 1e-9, 1e6, 1e15, 300]) for _ in range(2))

    shapes = [
        Line([place() for _ in range(chance.randrange(2, 6))], Pen(chance.randrange(9), colour=BLACK), True),
        Ellipse(place(), place(), chance.random(), chance.random(), 6 * chance.random(), INK),
        Area([[place() for _ in range(4)]], Fill(GREY)),
        Text(place(), "x", "", chance.random(), 0),
        Bezier([place() for _ in range(4)], INK),
    ]
    data, _ = radcad.write(made(*chance.sample(shapes, 3)))
    assert Document.parse(data).to_bytes() == data


@pytest.mark.parametrize(
    "name",
    [
        *("macdraft-1/parade-wagon.mdft", "tigercad/funnel-shelf/funnel-shelf.tgc", "multicad-atari/CHECKERS.MDF"),
        *("protocad-3d/chess.dxf", "designcad/light-tower-97.dc", "home-plan-pro/cabin-2000.dxf"),
    ],
)
def test_other_programs_drawings(name):
    """Rad CAD opened these, showed them right, and saved the same bytes."""
    data, _ = radcad.write(oldcad.read(DATA / name))
    assert oldcad.identify(data) == [oldcad.FORMATS["radcad"]] and memory(data) < 330000
    again = radcad.read(data)
    assert radcad.write(again) == (data, [])
    for record in again.source.records:
        left, top, right, bottom = struct.unpack_from("<4h", record.data, 8)
        assert 0 <= left <= right <= 639 and 17 <= top <= bottom <= 455
    assert raster.draw(again, (300, 200))[0].convert("L").getextrema()[1] > 200
