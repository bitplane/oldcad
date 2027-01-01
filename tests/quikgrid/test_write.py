"""Grids that are written, which the program itself has opened too."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import quikgrid
from oldcad.formats.quikgrid.document import Document
from oldcad.model.drawing import Drawing, Object
from oldcad.model.shapes import Area, Fill, Line, Pen, Place
from oldcad.model.solids import Extrusion, Mesh, Turned

DATA = Path(__file__).parents[1] / "data" / "quikgrid"
NATIVE = sorted(path for path in DATA.rglob("*") if path.suffix.lower() == ".qg")
near = pytest.approx


def drawing(*shapes, unit=""):
    return Drawing("Test", [Object(number, "solid", shapes=[shape]) for number, shape in enumerate(shapes, 1)], unit)


def written(original):
    data, notes = quikgrid.write(original)
    return oldcad.read(data).source, [note.text for note in notes]


@pytest.mark.parametrize("path", NATIVE, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert quikgrid.write(oldcad.read(data)) == (data, [])


@pytest.mark.parametrize("path", sorted((DATA / "fine").glob("*.qg")), ids=lambda path: path.stem)
def test_the_same_numbers_written_new(path):
    """The program's own bytes come back from what was read, apart from how it writes a few of the numbers."""
    data = path.read_bytes()
    again = Document.parse(data).to_bytes()
    assert [len(line.split()) for line in again.splitlines()] == [len(line.split()) for line in data.splitlines()]
    if path.stem in ("base", "hole-one", "z-negative", "axes-uneven", "latlon-west"):
        assert again == data


def test_a_moved_surface():
    original = oldcad.read(DATA / "fine" / "hole-one.qg")
    for item in original.objects:
        item.shapes = [replace(one, points=[(x + 5, y, z * 2 - 9) for x, y, z in one.points]) for one in item.shapes]
    found, notes = written(original)
    assert notes == []
    assert found.across == [5, 15, 25, 35, 45]
    assert found.columns[2] == [31, None, 35, 37]


def test_a_surface_from_a_drawing_with_a_place():
    points = [(x, y, x * y) for x in range(4) for y in range(3)]
    faces = [[3 * x + y, 3 * x + y + 3, 3 * x + y + 4, 3 * x + y + 1] for x in range(3) for y in range(2)]
    original = drawing(Mesh(points, faces), unit="m")
    original.objects[0].place = Place((100, 0, 50))
    found, notes = written(original)
    assert (found.across, found.up) == ([100, 101, 102, 103], [0, 1, 2])
    assert found.columns == [[50, 50, 50], [50, 51, 52], [50, 52, 54], [50, 53, 56]]
    assert notes == ["The file doesn't say what unit its numbers are in"]


def test_seen_from_above():
    """A box on a bigger one, so each place has the height of what's on top."""
    low, high = (
        Extrusion(Line([(a, a), (b, a), (b, b), (a, b)], Pen(), True), (0, 0, tall), fill=Fill())
        for a, b, tall in ((0, 10, 2), (2.55, 7.45, 5))
    )
    found, notes = written(drawing(low, high))
    assert len(found.across) == len(found.up) == 101
    assert {found.columns[0][0], found.columns[25][50], found.columns[100][100]} == {2}
    assert {found.columns[26][26], found.columns[50][50], found.columns[74][50]} == {5}
    assert "only has what can be seen from above" in notes[0]


def test_a_ball():
    half = Line([
        (math.cos(turn), 0, math.sin(turn)) for turn in (math.pi * (part / 24 - 0.5) for part in range(25))
    ], Pen())  # fmt: skip
    found, _ = written(drawing(Turned(half, (0, 0, 0), (0, 0, 1), fill=Fill())))
    assert found.columns[50][50] == near(1, abs=0.01)
    assert found.columns[80][50] == near(0.8, abs=0.02)
    assert found.columns[0][0] is None


def test_a_sloping_roof_of_areas():
    sides = [[(0, 0, 0), (10, 0, 0), (10, 3, 4), (0, 3, 4)], [(0, 6, 0), (10, 6, 0), (10, 3, 4), (0, 3, 4)]]
    found, _ = written(drawing(*(Area([side], Fill()) for side in sides)))
    assert max(max(filter(None, column)) for column in found.columns) == near(4)


def test_no_surface():
    flat = Area([[(0, 0), (5, 0), (5, 5)]], Fill())
    wall = Mesh([(0, 0, 0), (5, 0, 0), (5, 0, 5), (0, 0, 5)], [[0, 1, 2, 3]])
    for shape in (flat, wall, Line([(0, 0, 0), (5, 5, 5)], Pen())):
        with pytest.raises(FormatError):
            quikgrid.write(drawing(shape))


def test_a_height_on_its_own_stays():
    original = oldcad.read(DATA / "5.4" / "rise.qg")
    before = original.source.columns
    original.objects[0].shapes[0].pen = None
    found, notes = written(original)
    assert notes == []
    assert found.columns == [near(column) if None not in column else column for column in before]

    original.objects[1].shapes[0].points[0] = (17.3, 30, 5)
    assert written(original)[1] == ["A point that isn't part of a surface was left out"]


def test_a_hole_is_noted():
    sides = [[(0, 0, 0), (9, 0, 0), (9, 9, 5), (0, 9, 5)], [(3, 3, 5 / 3), (6, 3, 5 / 3), (6, 6, 10 / 3)]]
    assert "A hole in an area was filled in" in written(drawing(Area(sides, Fill())))[1]
