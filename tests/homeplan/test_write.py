"""Drawings that oldcad made or changed, saved for Home Plan Pro.

What the program needs was found by opening files like these in it and saving them again.
"""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import homeplan
from oldcad.formats.homeplan import document as raw
from oldcad.formats.homeplan import labels
from oldcad.formats.homeplan.convert import zoom_of
from oldcad.formats.homeplan.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Pen,
    Picture,
    Place,
    Text,
    named,
)

OURS = Path(__file__).parents[1] / "data" / "home-plan-pro"
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = homeplan.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["homeplan"]]
    return Document.parse(data), [note.text for note in notes]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


# What isn't a kind of its own once the file is forgotten: walls, doors and so on are lines, and white is a fill.
ALONE = raw.LINE, raw.ELLIPSE, raw.RECTANGLE, raw.ARC, raw.POLYGON, raw.BEZIER


@pytest.mark.parametrize("name", ["lines", "colours", "shapes", "circles", "curves", "layers"])
def test_a_new_file_has_the_same_objects(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = Document.parse((OURS / f"{name}.pln").read_bytes())
    after, _ = written(forgotten(OURS / f"{name}.pln"))
    theirs = [record for record in before.records if record.kind in ALONE]
    ours = [record for record in after.records if record.kind in ALONE]
    for one, other in zip(ours, theirs, strict=True):
        # A dotted rectangle is a polygon in the file.
        assert one.kind == other.kind or (one.kind, other.kind) == (raw.RECTANGLE, raw.POLYGON)
        assert one.layer == other.layer
        assert one.data[raw.WEIGHT : raw.EXTRA] == other.data[raw.WEIGHT : raw.EXTRA]
        if one.kind in (raw.RECTANGLE, raw.POLYGON):
            assert one.points == other.points
        else:
            assert one.numbers(1, 4) == near(other.numbers(1, 4), abs=1)


def test_metric():
    after, _ = written(made(Line([(10, -10), (5010, -10)], PEN), unit="mm"))
    assert after.metric
    assert after.records[0].ends == ((10, 10), (5010, 10))


def test_changes_keep_the_other_records():
    path = OURS / "cabin.pln"
    drawing = oldcad.read(path)
    before = Document.parse(path.read_bytes())
    wall = next(item for item in drawing.objects if item.word == "wall")
    wall.place = Place((12, -6, 0))
    door = next(place for place, item in enumerate(drawing.objects) if item.word == "door")
    del drawing.objects[door]
    after, _ = written(drawing)
    old, number = [record for place, record in enumerate(before.records) if place != door], drawing.objects.index(wall)
    assert len(after.records) == len(old)
    assert after.header == before.header
    for place, (one, other) in enumerate(zip(after.records, old, strict=True)):
        if place != number:
            assert one == other
    left, top = old[number].ends[0]
    assert after.records[number].ends[0] == (left + 12 * 32, top + 6 * 32)
    assert after.records[number].data[17:] == old[number].data[17:]


def test_a_changed_clip_is_still_one():
    drawing = oldcad.read(OURS / "cabin.clp")
    drawing.objects.pop()
    after, _ = written(drawing)
    assert after.is_clip


def test_shapes():
    red = Pen(colour=Colour(rgb=(255, 0, 0)))
    after, notes = written(
        made(
            Line([(10, -10), (20, -10), (20, -15), (10, -15)], PEN, True),
            Arc((50, -50), 10, 0, math.tau, red),
            Ellipse((90, -50), (20, 10), math.radians(30), 0, math.tau, PEN),
            Bezier([(10, -60), (20, -80), (30, -40), (40, -60)], PEN),
            Area([[(60, -80), (80, -80), (70, -90)]], Fill(Colour(rgb=(0, 128, 0))), PEN),
        )
    )
    assert not notes
    rectangle, circle, ellipse, bezier, area = after.records
    assert [record.kind for record in after.records] == [3, 2, 2, 35, 9]
    assert rectangle.points == [(320, 320), (640, 320), (640, 480), (320, 480)]
    assert circle.numbers(raw.RADII, 2) == (320, 320) and circle.data[raw.COLOUR : raw.COLOUR + 3] == b"\xff\0\0"
    assert (ellipse.numbers(raw.RADII, 2), ellipse.number(raw.TURN)) == ((640, 320), 330)
    assert bezier.points == [(320, 1920), (1280, 1920), (640, 2560), (960, 1280)]
    assert area.data[raw.FILL : raw.FILL + 3] == b"\0\x80\0"


def test_everything_starts_on_the_page():
    """The program opens a drawing that has something before its rulers at a zoom of the last one."""
    after, notes = written(made(Line([(0, 0), (5, 5)], PEN), Line([(-3, 1), (5, 8)], PEN)))
    assert notes == ["Everything was moved to the start of the page"]
    assert min(min(point) for record in after.records for point in record.ends) == 24
    (left, bottom), (right, top) = after.records[0].ends
    assert (right - left, bottom - top) == (160, 160)


def test_lines_too_short_for_the_program():
    after, notes = written(made(Line([(1, -1), (1.001, -1)], PEN), Line([(1, -1), (1.001, -1), (3, -1)], PEN)))
    assert len(after.records) == 1
    assert "A line too short for the program was left out" in notes


def test_letters_are_as_big_as_the_zoom_makes_them():
    """A text is so many dots high, however big a dot is when the program opens the drawing."""
    sizes = []
    for long in (20, 200, 900):
        text = Text((5, -10), "Kitchen", "Arial", 4, 3)
        after, _ = written(made(text, Line([(1, -1), (long, -1)], PEN)))
        zoom = zoom_of(after)
        words = next(record for record in after.records if record.kind == raw.TEXT)
        sizes.append((zoom, abs(words.number(raw.FILL)) * zoom / 32 * 0.716))
    assert [zoom for zoom, _ in sizes] == [1, 8, 32]
    assert [size for _, size in sizes[1:]] == near([4, 4], rel=0.12)


def test_a_figure_of_the_programs_own():
    drawing = oldcad.read(OURS / "figures.pln")
    first = drawing.objects[0]
    copy = first.shapes[0]
    turned = replace(copy, place=Place.at((300, -300), (0.5, 0.5), math.radians(90)))
    drawing.objects.append(model.Object(999, "", first.layer, shapes=[turned]))
    after, _ = written(drawing)
    record = after.records[-1]
    assert record.kind == raw.FIGURE
    assert record.numbers(raw.PAGE, 2) == after.records[0].numbers(raw.PAGE, 2)
    assert record.numbers(raw.SCALES, 3) == (50, 50, 270)


def test_a_picture():
    after, notes = written(made(Picture(Place.at((10, -40), (20, 30)), b"", "C:\\a.bmp")))
    (record,) = after.records
    assert record.kind == raw.PICTURE
    assert record.ends == ((320, 320), (960, 1280))
    assert record.words(raw.WORDS, raw.MOST_WORDS) == b"C:\\a.bmp"
    assert notes == ["The pictures are in files of their own, which the drawing only has the names of"]
    for odd in (Picture(Place.at((10, -40), (20, 30), 0.1), b"", "C:\\a.bmp"), Picture(Place.at((0, 0)), b"", "a.txt")):
        after, notes = written(made(odd))
        assert after.records[0].kind != raw.PICTURE
        assert notes[0] == "A picture became only a frame"


def test_limits():
    with pytest.raises(FormatError):
        homeplan.write(made(Line([(0, 0), (1e7, 0)], PEN)))
    after, _ = written(made(Line([(place, -(place % 2) - 1) for place in range(50)], PEN)))
    assert len(after.records) == 49
    many = made(Line([(place % 100, -(place % 7) - 1) for place in range(raw.MOST_RECORDS + 5)], PEN))
    with pytest.raises(FormatError):
        homeplan.write(many)


def test_a_name_that_other_programs_use():
    with pytest.raises(FormatError):
        oldcad.writer("house.pln")
    assert oldcad.writer("house.pln", "homeplan") is oldcad.FORMATS["homeplan"]


@pytest.mark.parametrize("folder", ["deltacad", "claris-cad", "justcad", "minicad-mac-1"])
def test_drawings_from_other_programs(folder):
    paths = [path for path in sorted((OURS.parent / folder).iterdir()) if path.is_file()]
    done = 0
    for path in paths[:40]:
        if oldcad.identify(path.read_bytes()):
            drawing = oldcad.read(path, tolerant=True)
            if any(drawing.walk()):
                after, _ = written(drawing)
                done += 1
                assert not after.problem and after.records
    assert done


def measured(unit, ends, size, words=""):
    """A drawing with one dimension from another program."""
    drawing = model.Drawing("test", unit=unit, layers={1: model.Layer(1, Colour(rgb=(0, 0, 0)))})
    (ax, ay), (bx, by) = ends
    long = math.dist(*ends)
    away = -(by - ay) / long * size * 3, (bx - ax) / long * size * 3
    line = [(ax + away[0], ay + away[1]), (bx + away[0], by + away[1])]
    middle = tuple((a + b) / 2 for a, b in zip(*line, strict=True))
    points = [*ends, *line, middle]
    drawing.add(Dimension("aligned", named(("first", "second", "line", "line", "text"), points), text=words, pen=PEN))
    return drawing


def own(data):
    return [record for record in Document.parse(data).records if record.kind == raw.DIMENSION]


@pytest.mark.parametrize(
    "unit, end, words",
    [
        ("mm", (800, 0), "800mm"),
        ("mm", (0, 800), "800mm"),
        ("mm", (480, 640), "800mm"),
        ("m", (4.8, 6.4), "8000mm"),
        ("in", (30.5, 0), "2' 6 1/2\""),
        ("ft", (9.6, 7.2), "12' 0\""),
        ("ft", (7.2, -9.6), "12' 0\""),
    ],
)
def test_new_dimensions_are_its_own(unit, end, words):
    data, notes = homeplan.write(measured(unit, [(0, 0), end], math.hypot(*end) / 20))
    assert not [note for note in notes if "imension" in note.text]
    (record,) = own(data)
    assert labels.length_text(math.dist(*record.ends), unit in ("mm", "m")) == words


@pytest.mark.parametrize("end, words", [((800.4, 0), ""), ((800, 0), "about 800"), ((800, 0), "900")])
def test_dimensions_that_would_say_something_else_are_lines(end, words):
    data, notes = homeplan.write(measured("mm", [(0, 0), end], 40, words))
    assert not own(data)
    assert "A dimension became lines and text" in [note.text for note in notes]


def test_lengths_are_to_the_nearest_step():
    assert labels.length_text(800.49, True) == "800mm"
    assert labels.length_text(800.51, True) == "801mm"
    assert labels.length_text(4608.6, False) == "12' 0 1/32\""
