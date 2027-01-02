"""Plans that oldcad made or changed. Home Plan opened the ones in `written`, and saved them again just the same."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import homeplandos
from oldcad.formats.homeplandos import document as raw
from oldcad.formats.homeplandos import labels
from oldcad.formats.homeplandos.document import Document
from oldcad.formats.homeplandos.write import MOST
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Fill, Line, Pen, Place, Text, named
from oldcad.shared import dimensions
from oldcad.shared.ruling import ruled

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "home-plan-dos"
WRITTEN = OURS / "written"
BLACK, WHITE, RED, YELLOW = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0), (255, 255, 0)))
PEN, WHOLE = Pen(), (0, math.tau)
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, layers={1: model.Layer(1, BLACK)}, **more)


def box(x, y, wide, high):
    return [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)]


def text(x, y, words, height=6, **more):
    return Text((x, y), words, "x", height, height * 0.7, **more)


def written(drawing):
    data, notes = homeplandos.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["homeplandos"]]
    assert homeplandos.write(oldcad.read(data)) == (data, [])
    return Document.parse(data), [note.text for note in notes]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.objects:
        item.source = None
    return drawing


def many_shapes():
    return made(
        Area([box(0, 0, 100, 60)], Fill(RED), PEN),
        Area([box(20, 20, 30, 20)], Fill(WHITE)),
        Area([Arc((160, 30), 30, *WHOLE, PEN)], Fill(BLACK)),
        Area([Arc((160, 30), 15, *WHOLE, PEN)], Fill(WHITE)),
        Area([box(210, 0, 60, 60), box(225, 15, 30, 30)], Fill(BLACK, cover=0.5), PEN),
        Area([box(290, 0, 60, 60)], Fill(BLACK, rules=ruled(((math.pi / 4, 3),))), PEN),
        Arc((30, 120), 25, 0, math.pi / 2, Pen(3)),
        Arc((90, 120), 25, math.pi, 0.3, PEN),
        Ellipse((150, 120), (30, 15), 0, *WHOLE, PEN),
        Ellipse((220, 120), (30, 15), math.pi / 2, *WHOLE, PEN),
        Ellipse((290, 120), (30, 15), 0.5, *WHOLE, Pen(dots=(3, 3))),
        Bezier([(0, 170), (50, 230), (100, 110), (150, 170)], PEN),
        Line([(170, 170), (250, 190), (330, 170)], Pen(dots=(9, 6))),
        Line([(170, 200), (330, 200)], Pen(width=8)),
        Line([(170, 215), (330, 215)], Pen(width=2.6)),
        *(text(0, 230, "Same size"), text(100, 230, "Bigger", 18), text(200, 230, "Turned", 8, angle=math.pi / 2)),
        *(text(230, 230, "Slanting", 10, angle=0.5), text(0, 260, "tiny words", 2)),
        text(330, 260, "right", align="right"),
        Dimension("aligned", [(0, -20), (100, -20)], pen=PEN),
        Dimension("aligned", [(-20, 0), (-20, 60)], pen=PEN),
        Line(box(-40, -40, 420, 330), PEN, True),
    )


def on_black():
    return made(
        Line([(0, 0), (100, 50)], Pen(colour=WHITE)),
        Area([box(20, 0, 30, 30)], Fill(YELLOW)),
        Line([(0, 50), (100, 0)], Pen(colour=BLACK)),
        Area([box(60, 20, 30, 30)], Fill(BLACK), Pen(colour=WHITE)),
        paper=(0, 0, 0),
    )


def moved():
    drawing = oldcad.read(OURS / "scow.pln")
    drawing.objects = [replace(item, place=Place((20, 30, 0))) for item in drawing.objects]
    return drawing


def part():
    hole = Arc((20, 12), 5, *WHOLE, PEN)
    return made(Line(box(0, 0, 40, 25), PEN, True), hole, text(2, 2, "PART", 3), unit="mm")


def site():
    return made(
        Line(box(0, 0, 1200, 700), PEN, True), Arc((600, 300), 200, 0, 3, PEN), text(50, 50, "SITE", 60), unit="m"
    )


@pytest.mark.parametrize(
    ("name", "make"),
    [
        ("shapes", many_shapes),
        ("black", on_black),
        ("moved", moved),
        ("part", part),
        ("site", site),
        ("cabin", lambda: oldcad.read(DATA / "home-plan-pro" / "cabin.pln")),
    ],
)
def test_the_same_as_what_the_program_opened(name, make, monkeypatch):
    # It was saved when dimensions like these were only plain lines.
    monkeypatch.setattr(dimensions, "measure_of", lambda shape: None)
    assert homeplandos.write(make())[0] == (WRITTEN / f"{name}.pln").read_bytes()


def test_a_forgotten_plan_has_the_same_elements():
    """Walls and the door are lines in it, and everything is moved to the middle."""
    before = Document.parse((OURS / "fine" / "all.pln").read_bytes()).records
    after, _ = written(forgotten(OURS / "fine" / "all.pln"))
    assert (after.step, after.metric) == (1, False)
    alone = raw.RECTANGLE, raw.ELLIPSE, raw.DIMENSION, raw.ARC, *range(raw.FIGURES, raw.LAST_FIGURE)
    theirs = [record for record in before if record.kind in alone]
    # The first arc is the door's.
    ours = [record for record in after.records if record.kind in alone][1:]
    assert [record.kind for record in ours] == [record.kind for record in theirs]
    (x, y, *_), (left, top, *_) = ours[0].numbers, theirs[0].numbers
    for one, other in zip(ours, theirs, strict=True):
        assert [a - b for a, b in zip(one.numbers[:2], other.numbers[:2], strict=True)] == [x - left, y - top]
        if one.kind in (raw.ELLIPSE, raw.ARC):
            assert (one.numbers[2:], one.words) == (other.numbers[2:], other.words)


def test_changing_a_plan():
    drawing = oldcad.read(OURS / "room.pln")
    drawing.objects[1].place = Place((-48, 0, 0))
    drawing.objects.append(model.Object(99, "", 1, shapes=[Line([(0, 0), (24, -12)], PEN)]))
    del drawing.objects[2]
    before, (after, notes) = Document.parse((OURS / "room.pln").read_bytes()), written(drawing)
    assert notes == []
    assert after.records[0] == before.records[0]
    door, moved_one = before.records[1], after.records[1]
    assert moved_one.numbers == (door.numbers[0] - 48, door.numbers[1], door.numbers[2] - 48, door.numbers[3])
    assert after.records[2:4] == before.records[3:5]
    assert (after.records[4].kind, after.records[4].numbers) == (raw.LINE, (0, 0, 24, 12))


def test_moved_walls_have_their_corners_moved():
    drawing = oldcad.read(OURS / "walls.pln")
    for item in drawing.objects:
        item.place = Place((10, -5, 0))
    after, _ = written(drawing)
    assert after.records[0].words == b" 329239 425239 329243 421243"


def test_white_on_black_shows():
    after, _ = written(made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)))
    assert [record.kind for record in after.records] == [raw.LINE]


def test_deleted_areas_have_their_corners_in_order():
    """The program clears the whole screen for one that doesn't, or that goes off the edge."""
    edges = [box(0, 0, 50, 40)[::way] for way in (1, -1)] + [[(50, 40), (0, 40), (0, 0), (50, 0)]]
    frame = Line(box(-100, -100, 300, 300), PEN, True)
    for edge in edges:
        after, _ = written(made(frame, Area([edge], Fill(WHITE))))
        x, y, right, bottom = after.records[1].numbers
        assert (after.records[1].kind, right - x, bottom - y) == (raw.BLANK, 50, 40)
    drawing = oldcad.read(OURS / "line1.pln")
    drawing.objects.append(model.Object(9, "", 1, shapes=[Area([box(-30, -50, 60, 90)], Fill(Colour(rgb=(243,) * 3)))]))
    assert written(drawing)[0].records[1].numbers == (0, 0, 30, 50)


def test_sizes_of_plan():
    for feet, step in ((20, 1), (60, 2), (1400, 28)):
        after, notes = written(made(Line([(0, 0), (feet * 12, 0)], PEN)))
        x, _, right, _ = after.records[0].numbers
        assert (after.step, (right - x) * step) == (step, near(feet * 12, abs=step))
        assert not any("bigger" in note or "smaller" in note for note in notes)
    with pytest.raises(FormatError, match="too big"):
        homeplandos.write(made(Line([(0, 0), (1e15, 0)], PEN)))


def uprights(number):
    """Lines that are all at places of their own on a plan of the smallest size."""
    return [Line([(at % 600, 300 * (at // 600)), (at % 600, 300 * (at // 600) + 50)], PEN) for at in range(number)]


def test_too_much_is_refused():
    assert len(written(made(*uprights(MOST)))[0].records) == MOST
    with pytest.raises(FormatError, match="too much"):
        homeplandos.write(made(*uprights(MOST + 1)))


def test_areas_give_way_when_there_is_no_room():
    areas = [Area([box(0, 60 * number, 400, 50)], Fill(BLACK), PEN) for number in range(7)]
    after, notes = written(made(*areas, *uprights(900)))
    assert 900 < len(after.records) <= MOST
    assert any("only room for so many" in note for note in notes)


def test_nothing_comes_out_empty():
    """Everything that had something in it still does."""
    for folder in ("home-plan-pro", "draftchoice", "floorplan-plus"):
        for path in sorted((DATA / folder).iterdir()):
            if not path.is_file() or path.stat().st_size > 50_000 or not oldcad.identify(path):
                continue
            drawing = oldcad.read(path)
            try:
                data, _ = homeplandos.write(drawing)
            except FormatError as error:
                assert "too much" in str(error)
                continue
            shown = [found.shape for found in drawing.walk()]
            if any(isinstance(shape, (Line, Arc, Area)) for shape in shown):
                assert list(oldcad.read(data).walk())


def measured(unit, end, size, words=""):
    """A drawing with one dimension from another program, which starts at 0,0."""
    drawing = made(unit=unit)
    (x, y), long = end, math.hypot(*end)
    away = -y / long * size * 3, x / long * size * 3
    line = [away, (x + away[0], y + away[1])]
    middle = tuple((a + b) / 2 for a, b in zip(*line, strict=True))
    roles = "first", "second", "line", "line", "text"
    drawing.add(Dimension("aligned", named(roles, [(0, 0), end, *line, middle]), text=words, pen=PEN))
    return drawing


@pytest.mark.parametrize(
    "unit, end, words",
    [
        ("mm", (2500, 0), "2500"),
        ("m", (0, 5), "5000"),
        ("in", (100, 0), "8' 4\""),
        ("ft", (0, 11), "11'"),
        ("ft", (100, 0), "100'"),  # where a dot is two inches
    ],
)
def test_new_dimensions_are_its_own(unit, end, words):
    after, notes = written(measured(unit, end, math.hypot(*end) / 20))
    assert not [text for text in notes if "imension" in text]
    (record,) = (record for record in after.records if record.kind == raw.DIMENSION)
    x, y, right, bottom = record.numbers[:4]
    assert min(abs(right - x), abs(bottom - y)) == 0
    assert labels.length_text(max(abs(right - x), abs(bottom - y)), after.step, after.metric) == words


@pytest.mark.parametrize(
    "unit, end, words",
    [
        ("mm", (2510, 0), ""),
        ("in", (60, 80), ""),
        ("in", (100, 0), "about 100"),
        ("in", (100, 0), "90"),
        ("ft", (100.25, 0), ""),
    ],
)
def test_dimensions_that_would_say_something_else_are_lines(unit, end, words):
    after, notes = written(measured(unit, end, math.hypot(*end) / 20, words))
    assert raw.DIMENSION not in [record.kind for record in after.records]
    assert "A dimension became lines and text" in notes
