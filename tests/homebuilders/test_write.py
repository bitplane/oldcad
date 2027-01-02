"""Drawings that oldcad made or changed, saved for Home Builders CAD.

What the program needs was found by opening files like these in it and saving them again.
"""

import itertools
import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import homebuilders
from oldcad.formats.homebuilders import document as raw
from oldcad.formats.homebuilders import tables
from oldcad.formats.homebuilders.document import Document
from oldcad.formats.homebuilders.write import MOST, MOST_CORNERS
from oldcad.model import drawing as model
from oldcad.model.buildings import Opening, Wall
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Pen, Place, Text, named
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "home-builders-cad" / "fine"
INK, ORANGE, GREY, WHITE = (Colour(rgb=rgb) for rgb in (tables.BLACK, tables.ORANGE, tables.GREY, tables.WHITE))
PEN = Pen(colour=INK)
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    files, notes = homebuilders.write_files(drawing)
    assert list(files) == list(raw.ENDINGS)
    data = files[raw.COORDINATES]
    assert oldcad.identify(data) == [oldcad.FORMATS["homebuilders"]]
    return Document.parse(data, beside=files), [note.text for note in notes]


def rows(drawing):
    return [record.numbers for record in written(drawing)[0].records]


def read(name):
    return oldcad.read(FINE / f"{name}.COORDINATES")


def box(x, y, wide, high):
    return [(x, y), (x + wide, y), (x + wide, y - high), (x, y - high)]


# What the program saves for the same things. Those start at a place that was picked, and ours 12 inches from the corner.


@pytest.mark.parametrize(
    ("shape", "name", "columns"),
    [
        (Line([(0, 0), (120, 0)], Pen(width=3.5, colour=INK)), "w35", 1),
        (Line([(0, 0), (0, -120)], Pen(width=3.5, colour=INK)), "w35vert", 1),
        (Line([(120, 0), (0, 0)], Pen(width=3.5, colour=INK)), "w35", 1),
        (Line([(0, 0), (120, -60)], Pen(width=3.5, colour=INK)), "a35b", 1),
        (Line([(0, 0), (120, -60)], PEN), "line2", 1),
        (Area([box(0, 0, 120, 120)], Fill(ORANGE)), "floorrect", 1),
        (Area([box(0, 0, 120, 120)], Fill(INK, cover=0.5)), "pavement", 1),
        (Dimension("aligned", [(0, 0), (120, 0)], pen=PEN), "dim", 2),
    ],
)
def test_rows_are_like_the_ones_that_the_program_saves(shape, name, columns):
    ours = rows(made(shape))
    theirs = [record.numbers for record in read(name).source.records]
    assert len(ours) == columns
    for one, two in zip(ours, theirs, strict=True):
        # The code, the size, what it's part of, and the heights.
        assert (one[0], one[5]) == (two[0], two[5])
        assert one[6] == two[6] and one[8:] == two[8:]
        assert abs(one[7] - two[7]) <= 1
        if name not in ("dim",):
            assert [b - a for a, b in zip(one[1:3], one[3:5], strict=True)] == near(
                [b - a for a, b in zip(two[1:3], two[3:5], strict=True)], abs=250
            )


def test_a_free_shape_is_like_the_one_that_the_program_saves():
    document, _ = written(made(Area([[(0, 0), (120, 0), (60, -96)]], Fill(ORANGE))))
    theirs = read("floorfree").source
    for ours, other in ((document.records, theirs.records), (document.corners, theirs.corners)):
        assert len(ours) == len(other)
        for one, two in zip(ours, other, strict=True):
            assert (one.code, *one.numbers[5:]) == (two.code, *two.numbers[5:])


def test_a_wall_with_openings():
    wall = Wall((0, 0), (120, 0), 3.5, 97.5, [Opening("door", 24, 36, 80, 0), Opening("window", 80, 24, 40, 45.5)])
    drawing = made(Line([(0, 0), (120, 0)], PEN))
    drawing.objects[0].trade = wall
    (item,) = homebuilders.convert(written(drawing)[0]).objects
    assert item.trade.length == 120 and (item.trade.thickness, item.trade.height) == (3.5, 97.5)
    sizes = [(hole.along, hole.width, hole.height, hole.sill) for hole in item.trade.openings]
    assert sizes == [near((24, 36, 80, 0), abs=0.02), near((80, 24, 40, 45.5), abs=0.02)]


@pytest.mark.parametrize("unit", ["mm", "ft", "m"])
def test_walls_in_other_units(unit):
    size = model.UNITS["in"] / model.UNITS[unit]
    drawing = made(Line([(0, 0), (100 * size, -100 * size)], PEN), unit=unit)
    hole = Opening("door", 20 * size, 30 * size, 80 * size, 0)
    drawing.objects[0].trade = Wall((0, 0), (100 * size, -100 * size), 6 * size, 96 * size, [hole])
    (item,) = homebuilders.convert(written(drawing)[0]).objects
    wall = item.trade
    assert (wall.length, wall.thickness, wall.height) == near((100 * math.sqrt(2), 6, 96), abs=0.05)
    assert (wall.openings[0].width, wall.openings[0].height) == near((30, 80), abs=0.05)


def test_houses_from_other_programs():
    original = oldcad.read(DATA / "arcon" / "16-cottage.acp")
    document, _ = written(original)
    back = homebuilders.convert(document)
    shown = [item for item in original.everything() if isinstance(item.trade, Wall)]
    ours = [item.trade for item in back.objects if isinstance(item.trade, Wall) and item.trade.openings]
    assert shown and ours
    sizes = {round(hole.width) for wall in ours for hole in wall.openings}
    inches = model.UNITS[original.unit] / model.UNITS["in"]
    assert sizes <= {
        round(hole.width * inches) + off for item in shown for hole in item.trade.openings for off in (-1, 0, 1)
    }


# Changes.


def test_what_was_not_changed_keeps_its_rows():
    drawing = read("everything")
    before = drawing.source
    drawing.objects.append(model.Object(900, "", 1, shapes=[Line([(300, -300), (400, -340)], PEN)]))
    document, notes = written(drawing)
    assert document.records[:-1] == before.records
    assert document.records[-1].numbers == (1, 18000, 18000, 24000, 20400, 100, -1, 0, 0, 0, 15)
    assert document.labels == before.labels and not notes


def test_moving():
    drawing = read("everything")
    before = [record.numbers for record in drawing.source.records]
    tree = next(item for item in drawing.objects if item.word == "tree")
    tree.place = Place((24, -12, 0))
    changed = [(one, two) for one, two in zip(before, rows(drawing), strict=True) if one != two]
    ((one, two),) = changed
    assert [b - a for a, b in zip(one, two, strict=True)] == [0, 1440, 720, 1440, 720, 0, 0, 0, 0, 0, 0]


def test_moving_a_wall_takes_its_door_along():
    drawing = read("doors2")
    drawing.objects[0].place = Place((10, 0, 0))
    before = drawing.source.records
    after = written(drawing)[0].records
    assert [two.start[0] - one.start[0] for one, two in zip(before, after, strict=True)] == [600] * len(before)


def test_taking_something_away():
    drawing = read("everything")
    drawing.objects = [item for item in drawing.objects if item.word != "text"]
    document, _ = written(drawing)
    assert len(document.records) == len(read("everything").source.records) - 1
    assert document.labels == []


def test_a_turned_part_becomes_lines():
    drawing = read("toilet")
    drawing.objects[0].place = Place.at((0, 0), angle=1)
    document, _ = written(drawing)
    assert {record.code for record in document.records} == {tables.LINE}


# What it has no room for.


def test_labels():
    words = "Caf\u00e9 3/4 \u20ac, and much more than it has room for"
    text = Text((0, 0), words, "Arial", 13.7, 6, length=400)
    document, notes = written(made(text))
    found = [label.words.decode("latin-1") for label in document.labels]
    assert "".join(found).replace(" ", "").replace("?", "\u20ac") == words.replace(" ", "")
    assert max(map(len, found)) <= 20
    assert {label.number for label in document.labels} == {record.number for record in document.records}
    assert any("20 letters" in note for note in notes)


def test_too_many_parts():
    lines = [Line([(x, 0), (x, 50)], PEN) for x in range(MOST)]
    assert len(rows(made(*lines))) == MOST
    with pytest.raises(FormatError, match="451 parts, and it has room for 450"):
        homebuilders.write(made(*lines, lines[0]))


def test_curves_get_coarser_to_fit():
    circles = [Arc((x * 30, 0), 12, 0, 2 * math.pi, PEN) for x in range(30)]
    found = rows(made(*circles))
    assert 30 * 6 < len(found) <= MOST


def test_too_many_corners():
    """The program leaves out what it has no room for, so the last ones are only edges."""
    edge = [(20 * math.cos(turn), 20 * math.sin(turn)) for turn in (math.pi * 2 * step / 30 for step in range(30))]
    areas = [Area([[(x + 50 * number, y) for x, y in edge]], Fill(ORANGE)) for number in range(8)]
    document, notes = written(made(*areas))
    assert len(document.corners) <= MOST_CORNERS
    assert sum(record.code == 201 for record in document.records) == MOST_CORNERS // 30
    assert sum(record.code == tables.LINE for record in document.records) == 30 * 2
    assert any("room for more corners" in note for note in notes)
    keys = [record.turn for record in document.records if record.code == 201]
    assert len(set(keys)) == len(keys)


def test_an_area_with_a_hole():
    area = Area([box(0, 0, 100, 100), box(30, -30, 40, 40)], Fill(ORANGE), rule="even-odd")
    drawing = homebuilders.convert(written(made(area))[0])
    picture = raster.render(
        drawing, (100, 100), (1 / 25.4, 1 / 25.4), 25.4, raster.Frame((304.8, -2844.8, 2844.8, -304.8), paper=1)
    )
    assert picture.convert("RGB").getpixel((50, 50)) == tables.WHITE
    assert picture.convert("RGB").getpixel((10, 50)) == tables.ORANGE


def test_a_white_line_on_black_paper_can_be_seen():
    drawing = made(Line([(0, 0), (100, 0)], Pen(colour=Colour(rgb=(255, 255, 255)))), paper=(0, 0, 0))
    ((code, *_),) = rows(drawing)
    assert code == tables.LINE


def test_a_white_box_hides_what_is_behind_it():
    found = rows(made(Area([box(0, 0, 100, 100)], Fill(ORANGE)), Area([box(20, -20, 30, 10)], Fill(WHITE))))
    assert [row[0] for row in found] == [200, tables.CUT]
    assert found[1][5] == 600  # units down from its top


def test_a_bar_at_an_angle_is_a_wall():
    turn = math.radians(30)
    way, out = (math.cos(turn), math.sin(turn)), (-math.sin(turn), math.cos(turn))
    edge = [(way[0] * a + out[0] * b, way[1] * a + out[1] * b) for a, b in ((0, 0), (100, 0), (100, 8), (0, 8))]
    (item,) = homebuilders.convert(written(made(Area([edge], Fill(INK))))[0]).objects
    assert (item.trade.length, item.trade.thickness) == near((100, 8), abs=0.05)
    ours = item.shapes[0].boundaries[0]
    across = min(x for x, _ in ours) - min(x for x, _ in edge), min(y for _, y in ours) - min(y for _, y in edge)
    for x, y in edge:
        assert min(math.dist((x + across[0], y + across[1]), point) for point in ours) < 0.05


def test_dimensions():
    """It has whole inches, so the others stay text."""
    shown = [Dimension("aligned", [(0, 0), (long, 0)], pen=PEN) for long in (120, 100.5)]
    (first, *_), (second, *_) = (homebuilders.convert(written(made(shape))[0]).objects for shape in shown)
    assert isinstance(first.shapes[0], Dimension) and math.dist(*first.shapes[0].places) == 120
    assert not any(isinstance(shape, Dimension) for shape in second.shapes)


def test_an_empty_drawing():
    files, _ = homebuilders.write_files(model.Drawing("test", [], "mm"))
    assert files == {ending: (FINE / f"empty{ending.upper()}").read_bytes() for ending in raw.ENDINGS}


# The files.


@pytest.mark.parametrize(("name", "others"), [("plan.coordinates", str.lower), ("PLAN.COORDINATES", str.upper)])
def test_saving_all_the_files(tmp_path, name, others):
    path = tmp_path / name
    drawing = read("everything")
    assert not oldcad.write(drawing, path)
    assert sorted(found.suffix for found in tmp_path.iterdir()) == sorted(map(others, raw.ENDINGS))
    assert oldcad.read(path) == drawing


def test_only_the_main_file_says_what_is_missing():
    drawing = replace(read("text"), source=None)
    _, notes = homebuilders.write(drawing)
    assert any(".text" in note.text for note in notes)


def test_numbers_go_up():
    numbers = [row[-1] for row in rows(read("many"))]
    assert all(a < b for a, b in itertools.pairwise(numbers))


def test_what_was_not_there_to_read_is_still_missing():
    for name, ending in (("text", ".text"), ("floorfree", ".custom")):
        drawing = oldcad.read((FINE / f"{name}.COORDINATES").read_bytes())
        files, notes = homebuilders.write_files(drawing)
        assert files[ending] == b""
        assert [note.text for note in notes] == [f"The {ending} file is empty, as that wasn't there when this was read"]
    assert not homebuilders.write_files(read("text"))[1]


def test_dimensions_with_words_and_lines_to_what_they_measure():
    """The words have to say the same as the program, which doesn't have those lines, so they're loose ones."""
    for unit, size, words, count in (
        ("in", 120, "10'", 1), ("ft", 10, "", 1), ("in", 120, "about 10'", 0), ("mm", 3048, "", 0), ("in", 120, "9'", 0),
    ):  # fmt: skip
        ends = [(0, 0), (size, 0), (0, size / 5), (size / 2, size / 5)]
        roles = "first", "second", "line", "text"
        new = made(Dimension("aligned", named(roles, ends), text=words, pen=PEN), unit=unit)
        found = homebuilders.convert(written(new)[0])
        sizes = [shape for item in found.objects for shape in item.shapes if isinstance(shape, Dimension)]
        assert len(sizes) == count
        assert not count or math.dist(*sizes[0].places) == near(120)
        assert len([item for item in found.objects if item.word == "line"]) >= 2
