"""Parts that oldcad made or changed, saved for CADKEY. The program opened files like these."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadkey
from oldcad.formats.cadkey import document as raw
from oldcad.formats.cadkey import letters, start, tables
from oldcad.formats.cadkey.document import Document
from oldcad.model.drawing import Drawing, Group, Layer, Object
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Fill, Line, Pen, Place, Text
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "cadkey"
PARTS = sorted(path for path in MINE.rglob("*") if path.suffix.lower() in (".prt", ".ptn"))
WHITE, BLACK, RED = Colour(rgb=(255, 255, 255)), Colour(rgb=(0, 0, 0)), Colour(rgb=(255, 0, 0))
SLOPE = Place((0, 70, 0), (1, 0, 0), (0, 0.6, 0.8), (0, -0.8, 0.6))


def near(value, off=1e-6):
    return pytest.approx(value, abs=off)


def made(*shapes, place=None, **more):
    objects = [Object(number, "", 1, shapes=[shape], place=place) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"paper": (0, 0, 0), "layers": {1: Layer(1, WHITE)}, **more})


def written(drawing):
    data, notes = cadkey.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["cadkey"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing):
    """The shapes that there are after it's written and read."""
    return [shape for item in oldcad.read(written(drawing)[0].to_bytes()).objects for shape in item.shapes]


def about(shape):
    """What a shape is like, without the last figures of its numbers."""
    if isinstance(shape, (list, tuple)):
        return [about(part) for part in shape]
    if isinstance(shape, float):
        return round(shape, 4) + 0.0
    return {name: about(value) for name, value in vars(shape).items()} if hasattr(shape, "__dict__") else shape


@pytest.mark.parametrize("path", PARTS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_things(path):
    """What was read is written from the shapes alone, and read again."""
    drawing = oldcad.read(path)
    fresh = replace(drawing, source=None, objects=[replace(item, source=None) for item in drawing.objects])
    after = oldcad.read(cadkey.write(fresh)[0])
    assert len(after.objects) >= len(drawing.objects) and after.unit == (drawing.unit or "mm")
    assert [group.name for group in after.groups] == [group.name for group in drawing.groups]
    plain = Line, Arc, Ellipse, Text, Bezier
    if len(after.objects) == len(drawing.objects) and path.parent.name != "written":
        for one, other in zip(drawing.objects, after.objects, strict=True):
            assert one.layer == other.layer or one.layer == raw.LEVELS
            if all(isinstance(shape, plain) for shape in one.shapes) and not one.drawn:
                ours = [point for shape in one.shapes for point in getattr(shape, "points", ())]
                theirs = [point for shape in other.shapes for point in getattr(shape, "points", ())]
                assert about(ours) == about(theirs)


def test_the_start_of_a_new_part_is_the_programs_own():
    empty = Document.parse((MINE / "EMPTY.PRT").read_bytes())
    ours = start.new_part(1)
    assert start.HEAD == empty.head and [record.kind for record in ours] == [record.kind for record in empty.records]
    assert [len(record.data) for record in ours] == [len(record.data) for record in empty.records]
    for number, unit in enumerate(tables.UNITS):
        theirs = Document.parse((MINE / "fine" / f"unit-{unit}.prt").read_bytes()).records[0]
        # The level that's active and the ones that show are for the drawing to say.
        settings = start.new_part(number)[0]
        assert settings.body[42:] == theirs.body[42:] and settings.body[6] == theirs.body[6]


def test_changes_leave_the_rest_alone():
    path = MINE / "STAND3D.PRT"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.pop(0)
    drawing.objects.append(Object(999, "line", 3, 1, shapes=[Line([(5, 5), (100, 50)], Pen(colour=RED))]))
    after, notes = written(drawing)
    assert not notes and len(after.objects) == len(before.objects) and after.head == before.head
    assert [record.data for record in after.objects[:-1]] == [record.data for record in before.objects[1:]]
    assert after.objects[-1].colour == 2


def test_everything_that_is_drawn():
    shapes = (
        Line([(10, 10), (60, 10)], Pen(colour=RED)),
        Line([(10, 20), (60, 20, 5), (60, 30)], Pen(3), closed=True),
        Arc((100, 50), 20, 0, math.tau),
        Arc((150, 50, 7), 20, 1, 3),
        Bezier([(0, 0), (10, 40), (40, 40), (50, 0)]),
        Ellipse((50, 50), (40, 20), 0.3, 0.5, 4),
        Text((10, 100), "Plan ±5°\nmore", height=5, width=4, pen=Pen(colour=RED), slant=0.2, underlined=True),
    )
    line, loop, circle, arc, curve, ellipse, text = again(made(*shapes))
    assert [point[:2] for point in line.points] == [near((10, 10)), near((60, 10))]
    assert loop.closed and loop.points[1] == near((60, 20, 5)) and loop.pen.weight == 3
    assert circle.radius == near(20) and circle.end - circle.start == near(math.tau)
    assert (arc.start, arc.end, arc.centre) == (near(1), near(3), near((150, 50, 7)))
    assert curve.points == [near(point) for point in shapes[4].points]
    assert ellipse.centre == near((50, 50)) and sorted(ellipse.radii) == near([20, 40])
    assert text.text == "Plan ±5°\nmore" and text.height == near(5) and text.position == near((10, 100))
    assert text.slant == near(0.2, 0.01) and text.underlined


@pytest.mark.parametrize("count", [2, 3, 9, 10, 11, 19, 20, 28, 29, 1500])
def test_lines_with_any_number_of_corners(count):
    points = [(float(number), float(number % 2)) for number in range(count)]
    lines = again(made(Line(points)))
    assert [point[:2] for point in lines[0].points[:1001]] == points[:1001]
    assert sum(len(line.points) - 1 for line in lines) == count - 1
    document, _ = written(made(Line(points)))
    assert all((len(record.body) - 80) % 240 == 0 for record in document.of(raw.POLYLINE))


def test_what_slopes_is_in_a_view_of_its_own():
    document, notes = written(made(Arc((60, 30), 12, 0, 4), Text((0, 0), "Roof", height=5), place=SLOPE))
    assert {record.view for record in document.objects} == {9} and not notes
    views = document.of(raw.VIEW)
    assert len(views) == 9 and document.of(raw.WINDOW)[0].word(4) == 9
    after = oldcad.read(document.to_bytes())
    arc, text = after.objects
    assert arc.place.point(arc.shapes[0].centre) == near(SLOPE.point((60, 30)))
    assert text.place.point(text.shapes[0].position) == near(SLOPE.point((0, 0)))


def test_text_that_faces_two_ways_gets_a_note():
    drawing = made(Text((0, 0), "Roof", height=5), place=SLOPE)
    drawing.objects.append(Object(2, "", 1, shapes=[Text((0, 0), "Floor", height=5)]))
    assert written(drawing)[1] == ["CADKEY only shows a text to somebody who looks straight at it"]


def test_dimensions():
    """The ones that it has become its own, and the others stay lines and texts."""
    after, _ = written(sheet())
    kinds = {record.kind for record in after.objects}
    assert {raw.LENGTH, raw.RADIUS, raw.DIAMETER, raw.ANGLE} <= kinds
    told = {real for real, _ in found(oldcad.read(after.to_bytes()))}
    assert {"100", "80", "85.29"} <= told
    (one,) = again(sheet("level"))[1:]
    assert isinstance(one, Dimension)


def test_each_arrow_has_a_line_to_be_with():
    """The program drops lines without a length when it saves, with their arrows."""
    after, _ = written(oldcad.read(DATA / "designcad" / "dimensions.dc3"))
    for record in after.objects:
        if record.kind in (raw.RADIUS, raw.DIAMETER):
            place = record.words[1] + raw.AFTER
            for number in range(record.read(place + 6, "I")[0]):
                x, y, a, b = record.numbers(place + 58 + raw.STROKE * number, 4)
                assert math.dist((x, y), (a, b)) > 0.01


def test_areas_have_few_corners():
    """As the program only has room for 8 in a polygon."""
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    hole = [(40, 40), (60, 40), (60, 60), (40, 60)]
    wheel = [(200 + 50 * math.cos(turn / 10), 50 * math.sin(turn / 10)) for turn in range(62)]
    fill = Fill(Colour(rgb=(200, 120, 41)))
    document, notes = written(made(Area([square, hole], fill), Area([wheel], fill), Area([square], fill)))
    pieces = document.of(raw.POLYGON)
    assert not notes and len(pieces) > 9 and all(len(record.body) <= 70 + 8 * 24 for record in pieces)
    assert len(pieces[-1].body) == 70 + 4 * 24
    after = oldcad.read(document.to_bytes())
    assert {after.rgb(shape.fill.colour) for item in after.objects for shape in item.shapes} == {(200, 120, 41)}


def test_hatching():
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    document, _ = written(made(hatched([square], 5, 0.5, Pen(colour=RED))))
    (record,) = document.objects
    assert record.kind == raw.HATCH and record.colour == 2


def test_colours():
    """Lines have 16 colours that are always the same. A dark one keeps its hue, and black on white becomes white."""
    for rgb, number in {
        (0, 128, 0): 1,
        (200, 30, 30): 2,
        (17, 136, 68): 1,
        (150, 150, 150): 14,
        (255, 255, 255): 15,
    }.items():
        document, _ = written(made(Line([(0, 0), (9, 9)], Pen(colour=Colour(rgb=rgb)))))
        assert document.objects[0].colour == number
    drawing = made(Line([(0, 0), (9, 9)], Pen(colour=BLACK)), paper=(255, 255, 255), layers={1: Layer(1, BLACK)})
    assert written(drawing)[0].objects[0].colour == 15


def test_units():
    for unit, name, size in (("in", "in", 1), ("km", "m", 1000), ("mi", "yd", 1760)):
        drawing = replace(made(Line([(0, 0), (2, 0)])), unit=unit)
        after = oldcad.read(written(drawing)[0].to_bytes())
        assert after.unit == name and after.objects[0].shapes[0].points[1][0] == near(2 * size, 1e-3)


def test_groups_and_levels():
    drawing = made(
        Line([(0, 0), (9, 0)]),
        Line([(0, 0), (0, 9)]),
        layers={1: Layer(1, WHITE, name="Walls"), 2: Layer(2, WHITE, visible=False)},
    )
    drawing.objects[1].layer = 2
    drawing.groups = [Group("PAIR", [1, 2])]
    after = oldcad.read(written(drawing)[0].to_bytes())
    assert [(group.name, len(group.members)) for group in after.groups] == [("PAIR", 2)]
    assert after.layers[1].name == "Walls" and not after.layers[2].visible


def test_letters_that_there_are():
    _, notes = written(made(Text((0, 0), "木 ok", height=5)))
    assert any("letters" in note for note in notes)
    (text,) = again(made(Text((0, 0), "Ø12 ±0.5", letters.BOLD, 5, 4, bold=True)))
    assert (text.text, text.font, text.bold) == ("Ø12 ±0.5", letters.BOLD, True)


def test_a_place_that_isnt_a_number():
    with pytest.raises(FormatError):
        cadkey.write(made(Line([(0, 0), (math.inf, 0)])))


def test_nothing_at_all():
    document, _ = written(made())
    assert not document.objects
