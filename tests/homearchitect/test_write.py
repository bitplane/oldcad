"""Drawings that oldcad made or changed, saved for 3D Home Architect."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import homearchitect
from oldcad.formats.homearchitect import document as raw
from oldcad.formats.homearchitect.document import Document
from oldcad.model import drawing as model
from oldcad.model.buildings import Opening, Storey, Swing, Wall
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Pen, Place, Text, named
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "3d-home-architect" / "fine"
WRITTEN = FINE.parent / "written"
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = homearchitect.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["homearchitect"]]
    return Document.parse(data), [note.text for note in notes]


def read(name):
    return oldcad.read(FINE / f"{name}.PL1")


def again(drawing):
    return oldcad.read(homearchitect.write(drawing)[0])


def box_of(drawing):
    return raster.frame(drawing).box


def colours(drawing):
    return {drawing.layers[item.layer].colour.rgb for item in drawing.objects}


def test_walls_are_the_same_records():
    """What was read is written from the walls alone, and compared with what the program saved."""
    for name in ("W", "W2W", "WANGLE", "WVERT", "W12", "WIN", "D", "DHU", "DHD", "WINH48"):
        drawing, before = read(name), Document.parse((FINE / f"{name}.PL1").read_bytes())
        drawing.source = None
        for item in drawing.everything():
            item.source = None
        after, notes = written(drawing)
        assert notes == [], name
        kinds = raw.WALL, raw.DOOR, raw.WINDOW
        ours, theirs = ([record for record in one.records if record.kind in kinds] for one in (after, before))
        assert [record.kind for record in ours] == [record.kind for record in theirs]
        for mine, its in zip(ours, theirs, strict=True):
            assert mine.reals(raw.ALONG) == near(its.reals(raw.ALONG), abs=0.02)
            if mine.kind == raw.WALL:
                assert mine.reals(raw.WAY, 3) == near(its.reals(raw.WAY, 3), abs=1e-6)
                assert mine.signed(raw.LONG + 8) == its.signed(raw.LONG + 8)
                assert mine.whole(raw.W_THICKNESS) == its.whole(raw.W_THICKNESS)
                assert len(mine.corners) == len(its.corners)
                continue
            places = [raw.D_HEIGHT, raw.D_KIND, raw.D_RIGHT] if mine.kind == raw.DOOR else [raw.D_HEIGHT, raw.I_SILL]
            assert [mine.whole(place) for place in places] == [its.whole(place) for place in places]


def test_walls_of_another_program_meet():
    """In FloorPlan Plus walls only touch, and in this one their middles have to meet for there to be a corner."""
    drawing = oldcad.read(DATA / "floorplan-plus" / "fine" / "everything.fp2")
    after, _ = written(drawing)
    corners = [corner for record in after.records if record.kind == raw.WALL for corner in record.corners]
    assert sorted(corners) == [1, 1, 2, 2, 3, 3, 4, 4]
    assert [record.kind for record in after.records].count(raw.DOOR) == 1
    assert [record.kind for record in after.records].count(raw.WINDOW) == 1
    new = oldcad.read(after.to_bytes())
    walls = [item.trade for item in new.objects if isinstance(item.trade, Wall)]
    assert sorted(round(wall.length) for wall in walls) == [198, 198, 342, 342]
    (left, low, right, high), (west, south, east, north) = box_of(drawing), box_of(new)
    assert (west, east, south, north) == near((left, right, low, high), abs=50)  # which is a dot of the picture


def test_a_wall_at_another_angle_is_lines():
    for angle, count in ((30, 1), (37, 0)):
        end = 100 * math.cos(math.radians(angle)), 100 * math.sin(math.radians(angle))
        item = model.Object(1, "wall", 1, shapes=[Line([(0, 0), end], PEN)], trade=Wall((0, 0), end, 4, 96))
        after, _ = written(model.Drawing("test", [item], "in"))
        kinds = [record.kind for record in after.records]
        assert (kinds.count(raw.WALL), kinds.count(raw.OBJECT)) == (count, 1 - count)


def test_a_door_without_anything_to_show_is_a_doorway():
    wall = Wall((0, 0), (200, 0), 4, 90, [Opening("door", 50, 30, 0), Opening("window", 120, 24, 30, 40)])
    item = model.Object(1, "wall", 1, shapes=[Line([(0, 0), (200, 0)], PEN)], trade=wall)
    new = again(model.Drawing("test", [item], "in"))
    (door, window) = new.objects[0].trade.openings
    assert (door.along, door.width, door.height, door.sill) == (50, 30, 80, 0)
    assert (window.along, window.width, window.height, window.sill) == (120, 24, 30, 40)
    assert new.objects[0].trade.height == 90


def test_shapes_stay_where_they_are():
    shapes = [
        Line([(10, 20), (110, 20), (110, 80)], PEN),
        Arc((200, 50), 25, 0, math.tau, PEN),
        Arc((300, 50), 25, 0, math.pi / 2, PEN),
    ]
    before = made(*shapes)
    after = again(before)
    assert len(after.symbols) == 3
    assert box_of(after) == near(box_of(before), abs=0.01)
    kinds = [type(found.shape) for found in after.walk()]
    assert kinds.count(Arc) == 2


def test_texts():
    texts = [Text((0, 30 * place), "Caf\xe9 \xbd", "Arial", 8, 6, align=align) for place, align in enumerate(ALIGNS)]
    after = again(made(*texts))
    found = [shape for item in after.objects for shape in item.shapes]
    assert [text.text for text in found] == ["Caf\xe9 \xbd"] * 3
    assert all(text.height == near(8) for text in found)
    middles = [text.position[0] + text.length / 2 for text in found]
    assert middles == near([texts_length(found) / 2, 0, -texts_length(found) / 2], abs=0.01)
    assert [text.position[1] for text in found] == near([0, 30, 60], abs=0.01)


ALIGNS = "left", "centre", "right"


def texts_length(found):
    return found[0].length


def test_a_white_line_on_black_paper_shows():
    line = Line([(0, 0), (100, 50)], Pen(colour=Colour(rgb=(255, 255, 255))))
    data, _ = homearchitect.write(made(line, paper=(0, 0, 0)))
    picture = raster.draw(oldcad.read(data), (200, 200))[0].convert("L")
    assert picture.getpixel((0, 0)) == 255 and picture.getextrema()[0] < 100


def test_two_colours_of_shapes():
    def line(y, rgb):
        return Line([(0, y), (100, y)], Pen(colour=Colour(rgb=rgb)))

    red, blue, green = (255, 0, 0), (0, 0, 255), (0, 255, 0)
    drawing = made(line(0, red), line(10, blue), line(20, red), line(30, blue))
    data, notes = homearchitect.write(drawing)
    assert colours(oldcad.read(data)) == {red, blue} and notes == []
    data, notes = homearchitect.write(
        made(line(0, red), line(10, blue), line(20, red), line(30, blue), line(40, green))
    )
    assert colours(oldcad.read(data)) == {red, blue}
    assert any("one colour for each kind" in note.text for note in notes)


def test_a_filled_area_is_its_edge():
    area = Area([[(0, 0), (60, 0), (30, 40)]], Fill(colour=Colour(rgb=(255, 0, 0))), None)
    data, notes = homearchitect.write(made(area))
    assert box_of(oldcad.read(data)) and any("became lines" in note.text for note in notes)


def test_changes_keep_the_other_records():
    drawing, before = read("ALL"), Document.parse((FINE / "ALL.PL1").read_bytes())
    sofa = next(item for item in drawing.objects if item.word == "furniture")
    sofa.place = Place((12, -6, 0))
    light = next(item for item in drawing.objects if item.word == "text" and item.layer == 14)
    drawing.objects.remove(light)
    after, notes = written(drawing)
    assert notes == []
    assert after.settings[raw.SHOWN + 2 :] == before.settings[raw.SHOWN + 2 :]
    expected = [record for record in before.records if record != light.source]
    assert len(after.records) == len(expected)
    for mine, its in zip(after.records, expected, strict=True):
        if its == sofa.source:
            assert mine.reals(raw.PLACE) == near((its.reals(raw.PLACE)[0] + 12, its.reals(raw.PLACE)[1] - 6))
        elif not its.is_symbol:
            assert mine == its
    assert after.electrical == before.electrical


def test_what_is_shown():
    drawing = read("ALL")
    by_name = {layer.name: layer for layer in drawing.layers.values()}
    by_name["Furniture"].visible = by_name["Text"].visible = False
    new = again(drawing)
    hidden = {layer.name for layer in new.layers.values() if not layer.visible}
    assert hidden == {layer.name for layer in drawing.layers.values() if not layer.visible} >= {"Furniture", "Text"}
    new.objects.append(model.Object(9999, "", 1, shapes=[Text((0, 0), "X", "Arial", 5, 4)]))
    data, notes = homearchitect.write(new)
    assert {layer.name for layer in oldcad.read(data).layers.values() if not layer.visible} == hidden - {"Text"}
    assert any("Something hidden shows now" in note.text for note in notes)


def test_a_wall_goes_with_what_is_in_it():
    drawing = read("ALL")
    wall = next(item for item in drawing.objects if item.trade and item.trade.openings)
    drawing.objects.remove(wall)
    after, _ = written(drawing)
    kinds = [record.kind for record in after.records]
    assert kinds.count(raw.WALL) == 3
    # The program stops if a dimension is for a wall that isn't there.
    walls = {record.whole(raw.W_NUMBER) + 1 for record in after.records if record.kind == raw.WALL}
    for record in after.records:
        if record.kind == raw.DIMENSION:
            to = {record.whole(raw.M_MARKS + raw.MARK * place + raw.M_TO) for place in (0, 1)}
            assert to <= walls or to == {0}
    sizes = [item for item in again(drawing).objects if item.word == "dimension"]
    shown = {shape.text for item in sizes for shape in item.picture if isinstance(shape, Text)}
    assert "4'10" in shown  # as the dimension is still there, without a wall


def test_something_new_in_a_plan():
    drawing = read("ALL")
    drawing.objects.append(model.Object(9999, "", 1, shapes=[Line([(0, 0), (50, 50)], PEN)]))
    before, after = Document.parse((FINE / "ALL.PL1").read_bytes()), written(drawing)[0]
    assert after.records[: len(before.records)][0] == before.records[0]
    assert len(after.records) == len(before.records) + 2
    numbers = [record.whole(raw.O_NUMBER) for record in after.records if record.kind == raw.OBJECT]
    assert len(set(numbers)) == len(numbers)


def test_other_units():
    metres = made(Line([(0, 0), (1, 0), (1, 2)], PEN), unit="m")
    assert box_of(again(metres)) == near(box_of(metres), abs=0.1)


def test_what_does_not_show():
    line = Line([(0, 0), (100, 50)], Pen(colour=Colour(rgb=(255, 255, 255))))
    after, notes = written(made(line))
    assert after.records == [] and any("left out" in note for note in notes)


def test_the_same_drawing_makes_the_same_file():
    drawing = oldcad.read(DATA / "floorplan-plus" / "fine" / "everything.fp2")
    assert homearchitect.write(drawing)[0] == homearchitect.write(drawing)[0]


def test_an_empty_drawing():
    after, _ = written(made())
    assert after.records == [] and after.settings[raw.HEIGHT : raw.HEIGHT + 2] == b"\0\6"


def test_too_much():
    lines = [Line([(x, 0), (x, 10 + place)], PEN) for place, x in enumerate(range(6000))]
    with pytest.raises(FormatError, match="too much"):
        homearchitect.write(made(*lines))


@pytest.mark.parametrize("name", ["house", "shapes", "overpass", "changed"])
def test_what_the_program_saved_from_ours(name):
    """It keeps everything, in an order of its own, and only adds the rooms that it finds."""
    ours, theirs = (oldcad.read(WRITTEN / f"{name}{more}.PL1") for more in ("", "-saved"))
    found = [
        [item for item in drawing.objects if item.word != "room" and item.layer != 13] for drawing in (ours, theirs)
    ]
    assert sorted(item.word for item in found[0]) == sorted(item.word for item in found[1])
    assert colours(ours) <= colours(theirs)
    places = [[item.trade.start + item.trade.end for item in kinds if item.trade] for kinds in found]
    assert places[0] == places[1]
    for one, other in zip(ours.symbols, theirs.symbols, strict=True):
        assert len(one.shapes) == len(other.shapes)


def test_the_same_changes_make_the_same_file():
    """What's written now is what the program opened."""
    drawing = oldcad.read(DATA / "floorplan-plus" / "fine" / "everything.fp2")
    assert homearchitect.write(drawing)[0] == (WRITTEN / "house.PL1").read_bytes()


def test_walls_and_doors_in_storeys():
    """Other programs have them inside the storeys of a building, and here there's only one floor."""
    new = again(oldcad.read(DATA / "arcon" / "12-buildings.acp"))
    assert [item.word for item in new.objects].count("wall") == 8  # of a house and a garage that's a bit higher
    texts = [shape.text for item in new.objects for shape in item.picture if isinstance(shape, Text)]
    assert texts == ["Room 1", "Room 1"]
    new = again(oldcad.read(DATA / "arcon" / "bakery.acp"))
    walls = [item.trade for item in new.objects if isinstance(item.trade, Wall)]
    assert len(walls) == 7  # all those of the storey that shows, where three are off by 0.007 degrees
    assert sum(hole.kind == "door" and hole.opens == "hinged" for wall in walls for hole in wall.openings) == 3


def test_a_storey_that_was_moved():
    wall = model.Object(2, "wall", None, shapes=[Line([(0, 0), (100, 0)], PEN)], trade=Wall((0, 0), (100, 0), 4, 90))
    door = model.Object(3, "door", None, shapes=[Line([(20, 0), (20, 30)], PEN)])
    wall.trade.openings = [Opening("door", 20, 30, 80, opens="hinged", swing=Swing(False, (False,)))]
    wall.children = [door]
    upright = Place((7, 8, 0), (0, 1, 0), (-1, 0, 0))
    upstairs = model.Object(5, "wall", None, shapes=[Line([(0, 9), (50, 9)], PEN)], trade=Wall((0, 9), (50, 9), 4, 90))
    storeys = [
        model.Object(1, "storey", 1, children=[wall], trade=Storey("Ground", 0, 96), place=upright),
        model.Object(4, "storey", 1, children=[upstairs], trade=Storey("Above", 100, 96)),
    ]
    new = again(model.Drawing("test", storeys, "in", layers={1: model.Layer(1, Colour(1, (0, 0, 0)))}))
    [found] = [item.trade for item in new.objects if isinstance(item.trade, Wall)]
    assert (*found.start[:2], *found.end[:2]) == near((7, 8, 7, 108))
    assert [(hole.along, hole.swing.right) for hole in found.openings] == [(20, False)]
    assert [item.word for item in new.objects if item.word == "furniture"] == ["furniture"]  # the one upstairs


def measured(unit, end, words="", size=0.25, away=4):
    """A dimension from another program, which starts at 0,0."""
    (x, y), long = end, math.hypot(*end)
    line = [(-y / long * size * away, x / long * size * away)]
    line.append((x + line[0][0], y + line[0][1]))
    middle = tuple((a + b) / 2 for a, b in zip(*line, strict=True))
    roles = "first", "second", "line", "line", "text"
    drawing = made(unit=unit)
    drawing.add(Dimension("aligned", named(roles, [(0, 0), end, *line, middle]), text=words, pen=PEN))
    return drawing


def sizes_of(document):
    return [record for record in document.records if record.kind == raw.DIMENSION]


@pytest.mark.parametrize(
    "unit, end, words",
    [
        ("ft", (11, 0), "11'"),
        ("ft", (0, -8.5), "8'6"),
        ("in", (50, 50 * math.sqrt(3)), "8'4"),
        ("in", (-33.125, 0), "2'9 1/8"),
    ],
)
def test_new_dimensions_are_its_own(unit, end, words):
    document, notes = written(measured(unit, end))
    assert not [text for text in notes if "imension" in text]
    (record,) = sizes_of(document)
    assert [record.whole(raw.M_MARKS + raw.MARK * place + raw.M_TO) for place in (0, 1)] == [0, 0]
    (found,) = (item for item in oldcad.read(document.to_bytes()).objects if item.word == "dimension")
    assert [shape.text for shape in found.drawn if isinstance(shape, Text)] == [words]
    size = 12 if unit == "ft" else 1
    assert found.shapes[0].places[3] == near(
        tuple(a + b for a, b in zip(found.shapes[0].places[2], (end[0] * size, end[1] * size), strict=True)), abs=0.01
    )


@pytest.mark.parametrize(
    "unit, end, words",
    [
        ("mm", (800, 0), ""),
        ("in", (33.03, 0), ""),
        ("in", (30, 40), ""),  # which isn't an angle that it has
        ("ft", (11, 0), "about 11"),
        ("ft", (11, 0), "12"),
    ],
)
def test_dimensions_that_would_say_something_else_are_lines(unit, end, words):
    document, notes = written(measured(unit, end, words))
    assert not sizes_of(document)
    assert "A dimension became lines and text" in notes


def test_what_a_new_dimension_measures():
    """It has lines to that if it's whole inches away, and otherwise they're loose ones."""
    for end in ((120, 0), (0, 120), (-120, 0)):
        document, _ = written(measured("in", end, away=80))
        (found,) = (item for item in oldcad.read(document.to_bytes()).objects if item.word == "dimension")
        assert found.shapes[0].places[:2] == [near((0, 0), abs=1e-6), near(end, abs=1e-6)]
        assert [record.kind for record in document.records] == [raw.DIMENSION]
    document, _ = written(measured("in", (120, 0), away=81))
    assert raw.OBJECT in [record.kind for record in document.records]


def test_the_numbers_have_the_height_of_most():
    drawing = measured("in", (120, 0))
    for letters in (6, 6, 40):
        line, text = Line([(0, 24), (120, 24)], PEN), Text((50, 21), "10'", "x", letters, 4, pen=PEN)
        drawing.add(Dimension("aligned", named(("first", "second", "line"), [(0, 0), (120, 0), (0, 24)]), pen=PEN))
        drawing.objects[-1].drawn = [line, text]
    del drawing.objects[0]
    document, _ = written(drawing)
    assert document.number(raw.NUMBER_HEIGHT) == 6
    assert len(sizes_of(document)) == 3
