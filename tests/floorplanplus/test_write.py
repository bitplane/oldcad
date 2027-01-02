"""Drawings that oldcad made or changed, saved for FloorPlan Plus.

What the program needs was found by opening files like these in it and saving them again.
"""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import floorplanplus
from oldcad.formats.floorplanplus import document as raw
from oldcad.formats.floorplanplus import labels
from oldcad.formats.floorplanplus.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Pen, Place, Reference, Text, named
from oldcad.shared import raster

FINE = Path(__file__).parents[1] / "data" / "floorplan-plus" / "fine"
WRITTEN = FINE.parent / "written"
PEN = Pen()
RED = Colour(rgb=(255, 0, 0))
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = floorplanplus.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["floorplanplus"]]
    return Document.parse(data), [note.text for note in notes]


def records(drawing):
    return written(drawing)[0].levels[0]


def read(name):
    return oldcad.read(FINE / f"{name}.fp2")


def original(name):
    return Document.parse((FINE / f"{name}.fp2").read_bytes())


SAME = [
    "line-styles", "colours-16", "rect-base", "rect-red", "circle-r60", "arc-ccw", "freehand", "fill-styles",
    "order-red-sent-back", "text", "text-45deg", "text-times", "text-accents", "text-bold-italic-underline",
    "dim-horizontal", "dim-aligned", "symbol-own", "symbol-rotated", "symbol-clock-flipped", "two-levels",
]  # fmt: skip


@pytest.mark.parametrize("name", SAME)
def test_a_new_file_has_the_same_records(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing, before = read(name), original(name)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after, notes = written(drawing)
    assert not [note for note in notes if "Things written about" not in note]
    for ours, theirs in zip(after.levels, before.levels, strict=True):
        for one, other in zip(ours, theirs, strict=True):
            assert (one.kind, one.name, len(one.parts)) == (other.kind, other.name, len(other.parts))
            for mine, its in zip((one, *one.parts), (other, *other.parts), strict=True):
                for (x, y), (right, top) in zip(mine.places(), its.places(), strict=True):
                    assert (x, y) == near((right, top), abs=0.01)
                if mine.kind == raw.SHAPE:
                    # Style 5 is another solid one.
                    looks = its.data[raw.S_COLOUR : raw.S_LINE], its.data[raw.S_LINE] % 5
                    assert (mine.data[raw.S_COLOUR : raw.S_LINE], mine.data[raw.S_LINE]) == looks
                    assert mine.data[raw.S_CLOSED] == its.data[raw.S_CLOSED]
                if mine.kind == raw.TEXT:
                    assert mine.words(raw.T_WORDS, 255) == its.words(raw.T_WORDS, 255)
                    assert mine.words(raw.T_FONT, 32) == its.words(raw.T_FONT, 32)
                    assert mine.data[raw.T_COLOUR : raw.T_HEIGHT] == its.data[raw.T_COLOUR : raw.T_HEIGHT]
                    assert mine.real(raw.T_HEIGHT) == near(its.real(raw.T_HEIGHT))
                    assert mine.real(raw.T_ANGLE) == near(its.real(raw.T_ANGLE))
                if mine.kind == raw.DIMENSION:
                    assert mine.data[raw.M_COLOUR :] == its.data[raw.M_COLOUR :]


def test_a_white_line_on_black_paper_shows():
    line = Line([(0, 0), (100, 50)], Pen(colour=Colour(rgb=(255, 255, 255))))
    data, _ = floorplanplus.write(made(line, paper=(0, 0, 0)))
    picture = raster.draw(oldcad.read(data), (200, 200))[0].convert("L")
    assert picture.getpixel((0, 0)) == 255 and picture.getextrema()[0] < 100


def test_layers_go_on_the_level_that_shows():
    drawing = made(Line([(0, 0), (1, 1)], PEN), Line([(0, 1), (1, 0)], PEN), Line([(0, 2), (1, 2)], PEN))
    drawing.layers = {
        1: model.Layer(1, RED, "One"),
        2: model.Layer(2, Colour(rgb=(0, 0, 255)), "Two"),
        3: model.Layer(3, RED, "Three", visible=False),
    }
    for number, item in enumerate(drawing.objects, 1):
        item.layer = number
    after, notes = written(drawing)
    assert [record.data[raw.S_COLOUR] for record in after.levels[0]] == [12, 9]
    assert not any(after.levels[1:])
    assert any("one level" in note for note in notes) and "Something hidden was left out" in notes


def test_changes_keep_the_other_records():
    drawing, before = read("everything"), original("everything").levels[0]
    wall = next(item for item in drawing.objects if item.trade and item.trade.openings)
    hung = [item for item in drawing.objects if item.word in ("door", "window")]
    for item in (wall, *hung):
        item.place = Place((12, -6, 0))
    line = next(item for item in drawing.objects if item.word == "shape")
    drawing.objects.remove(line)
    after, _ = written(drawing)
    assert after.settings == original("everything").settings
    kept = {record.number: record for record in after.levels[0]}
    for record in before:
        if record == line.source:
            assert len(kept) == len(before) - 1
        elif record == wall.source:
            (x, y), (left, bottom) = kept[record.number].places()[0], record.places()[0]
            assert (x - left, y - bottom) == (12, -6)
        else:
            assert record == kept[record.number]
    again = convert_kinds(after)
    assert again.count("door") == again.count("window") == 1


def convert_kinds(document):
    return [item.word for item in oldcad.read(document.to_bytes()).objects]


def test_a_door_without_its_wall_is_only_shapes():
    drawing = read("wall-door")
    drawing.objects = [item for item in drawing.objects if item.word == "door"]
    after = records(drawing)
    assert after and all(record.kind == raw.SHAPE for record in after)
    drawing = read("wall-door")
    drawing.objects[1].place = Place((12, 0, 0))
    assert raw.DOOR not in {record.kind for record in records(drawing)}


def test_a_wall_on_another_level_takes_its_doors():
    drawing = read("two-levels")
    house = read("wall-door")
    assert len(records(house)) == 2
    for item in house.objects:
        item.layer = 2
    house.layers[2] = replace(drawing.layers[2], name="Upstairs")
    after, _ = written(house)
    assert [record.kind for record in after.levels[1]] == [raw.WALL, raw.DOOR]
    assert after.level_name(1) == "Upstairs"
    assert after.levels[1][1].whole(raw.IN_WALL) == after.levels[1][0].number


def test_an_area_has_a_black_line_round_it():
    """The program doesn't have any other for an area, so one of another colour is a shape of its own."""
    square = [[(0, 0), (10, 0), (10, 10), (0, 10)]]
    black, red, none = (
        records(made(Area(square, Fill(Colour(rgb=(0, 255, 0))), pen))) for pen in (PEN, Pen(colour=RED), None)
    )
    assert [record.data[5:9] for record in black] == [bytes((10, 11, 0, 1))]
    assert [record.data[5:9] for record in red] == [bytes((10, 11, 5, 1)), bytes((12, 6, 0, 1))]
    assert [record.data[5:9] for record in none] == [bytes((10, 11, 5, 1))]


def test_long_lines_are_cut_up():
    """A shape with 100 points crashes the program."""
    points = [(number, math.sin(number)) for number in range(500)]
    after = records(made(Line(points, PEN), Area([[*points, (250, 90)]], Fill(RED)), Arc((0, 0), 900, 0, 6, PEN)))
    assert len(after) > 10
    assert all(len(record.corners) <= raw.MOST_POINTS for record in after)


def test_symbols_are_turned_and_mirrored():
    drawing = made(
        *(
            Reference("flag", Place.at(origin, (size, size), angle, mirrored), 50)
            for origin, size, angle, mirrored in (((0, 0), 1, 0, False), ((50, 0), 2, math.pi / 2, True))
        )
    )
    shapes = [Line([(0, 0), (0, 10), (5, 8), (0, 6)], PEN), Text((1, 2), "A", "Arial", 3, 2)]
    drawing.symbols = [model.Object(50, "symbol", name="flag", shapes=shapes)]
    first, second = records(drawing)
    assert (first.kind, first.name, [part.kind for part in first.parts]) == (raw.SYMBOL, "flag", [raw.SHAPE, raw.TEXT])
    assert first.parts[0].corners == [(0, 0), (0, 10), (5, 8), (0, 6)]
    place = drawing.objects[1].shapes[0].place
    assert second.parts[0].corners == [near(place.point((x, y))[:2], abs=1e-4) for x, y in first.parts[0].corners]
    back = oldcad.read(floorplanplus.write(drawing)[0])
    assert [item.shapes[0].place.mirrored for item in back.objects] == [False, True]


def test_big_drawings_get_a_bigger_sheet():
    """The program has a greatest size for each drawing."""
    sizes = []
    for far in (100, 3000, 30000):
        after, _ = written(made(Line([(0, 0), (far, 5)], PEN)))
        sizes.append(struct.unpack_from("<f", after.settings, raw.LARGEST)[0])
    assert sizes == [3900, 7800, 62400]
    with pytest.raises(FormatError):
        written(made(Line([(0, 0), (1e7, 5)], PEN)))


def test_units_and_dimensions():
    after = records(made(Line([(0, 0), (254, 0)], PEN), unit="mm"))
    assert after[0].corners == [(0, 0), near((10, 0))]
    dimension = Dimension("aligned", [(0, 0), (40, 30)], "50", PEN)
    drawing = made(Line([(0, 0), (40, 30)], PEN))
    drawing.objects.append(model.Object(9, "dimension", shapes=[dimension], drawn=[Line([(0, 1), (40, 31)], PEN)]))
    assert [record.kind for record in records(drawing)] == [raw.SHAPE, raw.SHAPE]


def test_a_narrow_text_gets_smaller():
    wide, narrow = (made(Text((0, 0), "WIDE", "Arial", 10, 8, length=length)) for length in (50, 10))
    assert records(wide)[0].real(raw.T_HEIGHT) == near(10 / 0.716 * 1.149)
    assert records(narrow)[0].real(raw.T_HEIGHT) < 6


def test_an_empty_drawing():
    after, _ = written(made())
    assert not any(after.levels) and len(after.levels) == raw.LEVELS


@pytest.mark.parametrize("name", ["made", "changed"])
def test_the_program_saved_our_file_again(name):
    """It only gave things other numbers, and worked the corners of the walls out again."""
    ours, theirs = (Document.parse((WRITTEN / f"{name}{more}.fp2").read_bytes()) for more in ("", "-saved"))
    assert ours.settings == theirs.settings
    for one, other in zip(ours.levels[0], theirs.levels[0], strict=True):
        assert (one.kind, one.name, len(one.parts)) == (other.kind, other.name, len(other.parts))
        for mine, its in zip((one, *one.parts), (other, *other.parts), strict=True):
            for point, place in zip(mine.places(), its.places(), strict=True):
                assert point == near(place, abs=0.001)
            if mine.kind == raw.SHAPE:
                assert mine.data[raw.S_COLOUR : raw.S_COUNT + 2] == its.data[raw.S_COLOUR : raw.S_COUNT + 2]
            elif mine.kind in (raw.SYMBOL, raw.TEXT):
                assert mine.data[raw.T_WORDS :] == its.data[raw.T_WORDS :]


def test_the_same_changes_make_the_same_file():
    """This is how the file was made that the program opened."""
    drawing = read("everything")
    for item in drawing.objects:
        if item.word in ("wall", "door", "window"):
            item.place = Place((24, 12, 0))
    drawing.objects = [item for item in drawing.objects if item.word != "text"]
    drawing.objects += [
        model.Object(500, "", 1, shapes=[Line([(-60, -60), (400, -60)], Pen(colour=RED))]),
        model.Object(501, "", 1, shapes=[Text((0, -50), "CHANGED", "Arial", 12, 10)]),
    ]
    assert floorplanplus.write(drawing) == ((WRITTEN / "changed.fp2").read_bytes(), [])


def measured(unit, end, words="", size=0.25):
    """A drawing with one dimension from another program, which starts at 0,0."""
    drawing = made(unit=unit)
    (x, y), long = end, math.hypot(*end)
    line = [(-y / long * size * 4, x / long * size * 4), (x - y / long * size * 4, y + x / long * size * 4)]
    middle = tuple((a + b) / 2 for a, b in zip(*line, strict=True))
    roles = "first", "second", "line", "line", "text"
    drawing.add(Dimension("aligned", named(roles, [(0, 0), end, *line, middle]), text=words, pen=PEN))
    return drawing


@pytest.mark.parametrize(
    "unit, end, words",
    [
        ("ft", (11, 0), "11'"),
        ("ft", (0, 8.5), "8'6\""),
        ("ft", (-9.6, 7.2), "12'"),
        ("in", (33.0625, 0), "2'9 1/16\""),
    ],
)
def test_new_dimensions_are_its_own(unit, end, words):
    document, notes = written(measured(unit, end))
    assert not [text for text in notes if "imension" in text]
    (record,) = (record for record in document.levels[0] if record.kind == raw.DIMENSION)
    assert labels.length_text(math.dist(*record.points(raw.M_POINTS, 2))) == words


@pytest.mark.parametrize(
    "unit, end, words",
    [("mm", (800, 0), ""), ("in", (33.03, 0), ""), ("ft", (11, 0), "about 11"), ("ft", (11, 0), "12")],
)
def test_dimensions_that_would_say_something_else_are_lines(unit, end, words):
    document, notes = written(measured(unit, end, words))
    assert raw.DIMENSION not in [record.kind for record in document.levels[0]]
    assert "A dimension became lines and text" in notes


def test_the_letters_of_a_new_dimension_keep_their_size():
    look = [Line([(0, 24), (120, 24)], PEN), Text((50, 21), "10'", "x", 6, 4, pen=PEN)]
    drawing = measured("in", (120, 0), size=6)
    drawing.objects[0].drawn = look
    (found,) = (item for item in oldcad.read(floorplanplus.write(drawing)[0]).objects if item.word == "dimension")
    assert [shape.height for shape in found.drawn if isinstance(shape, Text)] == [near(6, rel=1e-4)]
