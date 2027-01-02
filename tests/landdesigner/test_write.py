"""Drawings that oldcad made or changed, saved for LandDesigner."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import landdesigner
from oldcad.formats.landdesigner.document import Document
from oldcad.model.buildings import Opening, Wall
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Pen, Place, Text, named

OURS = Path(__file__).parents[1] / "data" / "sierra-landdesigner"
WRITTEN = OURS / "written"
near = pytest.approx
RED, BLUE = Colour(rgb=(200, 0, 0)), Colour(rgb=(0, 60, 250))


def read(name):
    return oldcad.read(OURS / f"{name}.3dl")


def saved(drawing):
    return oldcad.read(oldcad.dumps(drawing, "landdesigner"))


def made():
    """A yard with one of everything that the writer has."""
    yard = Drawing(unit="ft")
    yard.add(Line([(5, 5), (75, 5), (75, 55), (5, 55)], Pen(colour=RED), closed=True))
    yard.add(Line([(10, 10), (30, 20), (50, 10)], Pen(width=1, colour=BLUE)))
    yard.add(Area([[(10, 30), (30, 30), (30, 45), (10, 45)]], Fill(Colour(rgb=(150, 40, 50)))))
    yard.add(Area([Arc((60, 20), 8)], Fill(BLUE)))
    yard.add(Arc((60, 40), 6))
    yard.add(Text((35, 48), "Près du mur\nsecond line", height=2, bold=True, pen=Pen(colour=RED)))
    yard.add(Text((35, 30), "small", height=1))
    wall = yard.add(Line([(5, 65), (45, 65)], Pen(width=0.5)))
    wall.trade = Wall((5, 65, 0), (45, 65, 0), 0.5, 8, [Opening("door", 10, 3, 7)])
    return yard


def changed():
    """The nursery from the film without its fence, with one of its plants moved and some things added."""
    yard = read("nursery")
    plant = next(item for item in yard.objects if item.word == "plant")
    plant.place = Place((5, -3, 0))
    yard.objects = [item for item in yard.objects if item.word != "fence"]
    yard.add(Text((10, 20), "Added", height=2))
    yard.add(Area([[(5, 5), (15, 5), (10, 12)]], Fill(BLUE)))
    return yard


def things(drawing):
    """What's in a drawing, without the lot and what's always on it."""
    return [item for item in drawing.objects if item.word not in ("lot", "camera", "compass")]


@pytest.mark.parametrize("path", sorted(OURS.rglob("*.3dl")), ids=lambda path: path.stem)
def test_an_unchanged_file_is_the_same(path):
    drawing = oldcad.read(path)
    assert oldcad.dumps(drawing, "landdesigner") == path.read_bytes()


def test_an_empty_lot_is_like_the_programs():
    ours, theirs = oldcad.dumps(Drawing(unit="ft"), "landdesigner"), (OURS / "fine" / "empty.3dl").read_bytes()
    assert len(ours) == len(theirs)
    # The program leaves four bytes of its memory in one place.
    assert {place for place, (a, b) in enumerate(zip(ours, theirs, strict=True)) if a != b} <= set(range(462, 466))


def test_lines():
    lines = [item for item in things(saved(made())) if item.word == "marker line"]
    border, path, circle = lines
    assert border.shapes[0].points == [near(point, abs=1e-4) for point in [(5, 5), (75, 5), (75, 55), (5, 55), (5, 5)]]
    assert (path.name, path.shapes[0].pen.width) == ("Three Quarter Inch", 1)
    assert len(circle.shapes[0].points) == 65
    assert all(math.dist(point, (60, 40)) == near(6, abs=1e-4) for point in circle.shapes[0].points)


def test_areas_have_the_nearest_surface():
    bricks, pool = (item for item in things(saved(made())) if item.word == "surface")
    assert (bricks.name, pool.name) == ("Multi-colored Brick", "Editable Pool")
    assert bricks.shapes[0].boundaries == [[near(point) for point in [(10, 30), (30, 30), (30, 45), (10, 45)]]]


def test_texts():
    big, small = (item.shapes[-1] for item in things(saved(made())) if item.word == "note")
    assert (big.text, big.bold, big.pen.colour) == ("Près du mur\nsecond line", True, RED)
    assert big.position == near((35, 48), abs=0.2)
    assert big.height == near(2, abs=0.1)
    assert (small.text, small.bold) == ("small", False)


def test_walls_have_gaps_for_doors():
    walls = [item for item in things(saved(made())) if item.word == "wall"]
    assert [[x for x, _ in wall.shapes[0].points] for wall in walls] == [near([5, 15]), near([18, 45])]
    assert walls[0].attributes["height"].value == 8
    assert walls[0].shapes[0].pen.width == 0.5


def test_a_changed_file_keeps_the_rest():
    before, after = read("nursery"), saved(changed())
    were = {item.word: [other for other in before.objects if other.word == item.word] for item in before.objects}
    plants = [item for item in after.objects if item.word == "plant"]
    assert len(plants) == len(were["plant"])
    (x, y), (a, b) = (item.shapes[0].boundaries[0].centre for item in (were["plant"][0], plants[0]))
    assert (a - x, b - y) == near((5, -3), abs=1e-4)
    assert plants[1].shapes == were["plant"][1].shapes
    assert not [item for item in after.objects if item.word == "fence"]
    assert len([item for item in after.objects if item.word == "tape measure"]) == 2
    assert [item.name for item in after.objects if item.word == "surface"][-1] == "Editable Pool"


def test_a_group_can_lose_some_plants():
    drawing = read("garden")
    group = next(item for item in drawing.objects if item.word == "group")
    group.children = group.children[:5]
    group.place = Place((20, 10, 0))
    old, new = (
        next(item for item in found.objects if item.word == "group") for found in (read("garden"), saved(drawing))
    )
    assert len(old.children) == 19
    assert len(new.children) == 5
    for was, now in zip(old.children, new.children, strict=False):
        (x, y), (a, b) = (item.shapes[0].boundaries[0].centre for item in (was, now))
        assert (a - x, b - y) == near((20, 10), abs=1e-4)
    assert new.source.items[0][1][-4:] == b"\5\0\0\0"


def test_units_and_the_lot():
    drawing = Drawing(unit="m")
    drawing.add(Line([(-3, 0), (3.096, 3.048)]))
    lot = saved(drawing).objects[0].shapes[0].boundaries[0]
    assert lot[2] == (22, 11)
    assert saved(drawing).extent()[0][0] >= 0
    small = Drawing(unit="mm")
    small.add(Line([(0, 0), (10, 10)]))
    assert saved(small).objects[0].shapes[0].boundaries[0][2] == (5, 5)


def test_a_drawing_without_its_file_keeps_the_lot():
    drawing = read("fine/lot-200x150")
    drawing.source = None
    assert saved(drawing).objects[0].shapes[0].boundaries == drawing.objects[0].shapes[0].boundaries


def test_objects_that_are_forgotten():
    drawing = read("fine/patio-rect")
    drawing.objects = [Object(1, shapes=[Line([(0, 0), (10, 10)])])]
    found = Document.parse(oldcad.dumps(drawing, "landdesigner"))
    assert [item.kind for item in found.items] == ["BTWMarkerLine", "BTWCamera", "BTWCompass"]


@pytest.mark.parametrize(("name", "make"), [("yard", made), ("changed", changed)])
def test_the_program_kept_what_was_written(name, make):
    """It opened these and saved them again, as the files with -kept."""
    assert oldcad.dumps(make(), "landdesigner") == (WRITTEN / f"{name}.3dl").read_bytes()
    ours, kept = read(f"written/{name}"), read(f"written/{name}-kept")
    assert [item.word for item in kept.objects] == [item.word for item in ours.objects]
    assert [item.shapes for item in things(kept)] == [item.shapes for item in things(ours)]


def measured(unit, end, words="", size=0.25):
    """A drawing with one dimension from another program, which starts at 0,0."""
    drawing = Drawing("test", unit=unit, layers={1: Layer(1, Colour(rgb=(0, 0, 0)))})
    (x, y), long = end, math.hypot(*end)
    line = [(-y / long * size * 4, x / long * size * 4), (x - y / long * size * 4, y + x / long * size * 4)]
    middle = tuple((a + b) / 2 for a, b in zip(*line, strict=True))
    roles = "first", "second", "line", "line", "text"
    drawing.add(Dimension("aligned", named(roles, [(0, 0), end, *line, middle]), text=words, pen=Pen()))
    return drawing


def tapes(drawing):
    data, notes = landdesigner.write(drawing)
    items = [item for item in oldcad.read(data).objects if item.word == "tape measure"]
    return [item.shapes[0].text for item in items], [note.text for note in notes]


@pytest.mark.parametrize(
    "unit, end, words",
    [("ft", (11, 0), "11'"), ("ft", (0, 8.5), "8' 6\""), ("ft", (-9.6, 7.2), "12'"), ("in", (35, 0), '35"')],
)
def test_new_dimensions_are_tape_measures(unit, end, words):
    found, notes = tapes(measured(unit, end))
    assert found == [words]
    assert not [text for text in notes if "imension" in text]


@pytest.mark.parametrize(
    "unit, end, words",
    [("mm", (800, 0), ""), ("in", (33.5, 0), ""), ("ft", (11, 0), "about 11"), ("ft", (11, 0), "12")],
)
def test_dimensions_that_would_say_something_else_are_lines(unit, end, words):
    found, notes = tapes(measured(unit, end, words))
    assert not found
    assert "A dimension became lines and text" in notes
