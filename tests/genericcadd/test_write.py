"""Drawings that oldcad made or changed, saved for Generic CADD. The program opened files like these, showed everything
in them, and saved them again with the same contents.
"""

import math
from dataclasses import replace

import pytest

import oldcad
from oldcad.formats import genericcadd
from oldcad.formats.genericcadd import document as raw
from oldcad.formats.genericcadd.document import Document
from oldcad.model.drawing import Drawing, Layer, Object, SavedView
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import curves, raster
from tests.dimension_sheet import SHEET, found, sheet
from tests.genericcadd.test_convert import DATA, FILES, LANDSCAPE
from tests.hatching import hatched, hatches

WHITE, RED = Pen(colour=Colour(rgb=(255, 255, 255))), Pen(3, colour=Colour(rgb=(170, 0, 0)))
SQUARE, HOLE = [(0, 0), (100, 0), (100, 100), (0, 100)], [(40, 40), (60, 40), (60, 60)]
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, unit, **{"paper": (0, 0, 0), "layers": {1: Layer(1, WHITE.colour)}, **more})


def written(drawing):
    data, notes = genericcadd.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["genericcadd"]]
    document = Document.parse(data)
    assert document.setting(raw.COUNT, "I") == sum(len(one.rows) + 1 for one in document.records) + 1
    return document, [note.text for note in notes]


def again(drawing):
    """The shapes that there are after it's written and read."""
    return [shape for item in oldcad.read(written(drawing)[0].to_bytes()).objects for shape in item.shapes]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_things(path):
    """What was read is written from the shapes alone, and read again."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after = oldcad.read(written(drawing)[0].to_bytes())
    assert after.unit == drawing.unit and not after.notes
    box = raster.frame(drawing).box
    size = math.hypot(box[2] - box[0], box[3] - box[1])
    # The letters are others, and a hatch that isn't only lines comes apart.
    assert raster.frame(after).box == near(box, abs=0.06 * size + 1e-6)
    kinds = Dimension, Arc, Ellipse, Reference, *((Area,) * all(item.word != "leader" for item in drawing.objects))
    for kind in kinds:
        before, now = (
            sum(isinstance(shape, kind) and not _pattern(shape) for one in found.everything() for shape in one.shapes)
            for found in (drawing, after)
        )
        assert before == now, kind


def _pattern(shape):
    return isinstance(shape, Area) and bool(shape.fill.pattern)


@pytest.mark.parametrize("name", ["SUNDECK", "SYM02", "TEXT01", "DIM01"])
def test_changes_leave_the_rest_alone(name):
    drawing = oldcad.read(LANDSCAPE / f"{name}.GCD")
    before = Document.parse((LANDSCAPE / f"{name}.GCD").read_bytes()).records
    line = Line([(0, 0), (100, 50)], WHITE)
    drawing.add(line, layer=0)
    after, notes = written(drawing)
    assert not notes

    def loose(records):
        """What's outside any definition, as their order doesn't matter."""
        deep, found = 0, []
        for one in records:
            deep += one.kind in raw.STARTS
            if not deep:
                found.append((one.kind, one.rows))
            deep -= one.kind in raw.STARTS.values()
        return found

    assert loose(after.records)[:-1] == loose(before)
    changed = oldcad.read(after.to_bytes())
    drawing.objects.pop()
    wanted, (ours, _) = raster.draw(drawing, (300, 300))[0], raster.draw(replace(changed, objects=changed.objects[:-1]), (300, 300))  # fmt: skip
    assert wanted.tobytes() == ours.tobytes()


def test_lines_and_curves():
    shapes = again(
        made(
            Line([(0, 0), (50, 0)], RED),
            Line(SQUARE, WHITE, True),
            Arc((20, 20), 10, 0.3, 4, WHITE),
            Arc((20, 20), 10, pen=WHITE),
            Ellipse((60, 30), (20, 8), 0.5, pen=WHITE),
            Bezier([(0, 0), (30, 40), (60, -30), (100, 0)], WHITE),
            Marker("point", [(5, 6)]),
        )
    )
    assert shapes[0].points == [(0, 0), (50, 0)] and shapes[0].pen.weight == 3 and shapes[0].pen.colour.number == 4
    assert [shape.points[0] for shape in shapes[1:5]] == [near(corner) for corner in SQUARE]
    arc, circle, ellipse, bezier, point = shapes[5:]
    assert (arc.centre, arc.radius, arc.start, arc.end) == (near((20, 20)), near(10), near(0.3), near(4))
    assert circle.radius == near(10) and math.isclose(circle.end - circle.start, math.tau)
    assert (ellipse.centre, ellipse.radii, ellipse.angle) == (near((60, 30)), near((20, 8)), near(0.5))
    assert bezier.points[1] == near((30, 40)) and point.points == [near((5, 6))]


def test_other_curves_go_through_their_points():
    spline = BSpline([(0, 0), (20, 50), (60, -40), (90, 20), (120, 0)], pen=WHITE)
    part = Ellipse((0, 0), (50, 20), 0.4, 0.5, 4, WHITE)
    arcs, pieces = (oldcad.read(written(made(shape))[0].to_bytes()).objects for shape in (part, spline))
    wanted = curves.flatten(spline, 0.001)
    drawn = [point for item in pieces for shape in item.picture for point in shape.points]
    assert all(min(math.dist(a, b) for b in wanted) < 0.5 for a in drawn)
    ends = curves.flatten(part, 0.001)
    assert arcs[0].shapes[0].points[0] == near(ends[0], rel=1e-5)
    assert arcs[-1].shapes[0].points[-1] == near(ends[-1], rel=1e-5)


def test_how_far_the_drawing_goes():
    """The program shows all of it from these, without looking at the drawing."""
    drawing = oldcad.read(DATA / "PULLJIG.GCD")
    wanted = [drawing.source.setting(raw.BOX + 4 * number) for number in range(4)]
    drawing.source = None
    document, _ = written(drawing)
    assert [document.setting(raw.BOX + 4 * number) for number in range(4)] == near(
        wanted, abs=0.4
    )  # as it has other letters
    document, _ = written(made(Arc((0, 0), 254, 0, 0.1, WHITE)))
    assert document.setting(raw.BOX) > 9.9


def test_line_types():
    """Each is one of the program's patterns, as long as the line scale times 1 to 25."""
    pens = [Pen(colour=WHITE.colour, dashes=dashes) for dashes in ((5, 5), (30, 30), (12, 4, 0, 4))]
    document, _ = written(made(*(Line([(0, 0), (200, 0)], pen) for pen in pens)))
    assert [one.style for one in document.records] == [13, 63, 25]
    assert document.setting(raw.LINE_SCALE) == near(10 / 25.4)


def test_areas():
    round_end = Outline([Arc((50, 100), 50, 0, math.pi), Line([(0, 100), (0, 0), (100, 0), (100, 100)])], closed=True)
    green = Fill(Colour(rgb=(0, 170, 0)))
    holed, rounded, hatch = again(
        made(Area([SQUARE, HOLE], green), Area([round_end], green), hatched([SQUARE], 5, 0.5, WHITE))
    )
    assert [len(edge) for edge in holed.boundaries] == [4, 3] and holed.fill.colour.number == 2
    assert isinstance(rounded.boundaries[0], Outline) and isinstance(rounded.boundaries[0].parts[0], Arc)
    (hatch,) = hatches([hatch])
    assert (hatch.spacing, hatch.angle) == (near(5, rel=1e-4), near(0.5, rel=1e-4))


def test_texts_have_their_letters_in_the_file():
    text = Text((10, 20), "Größe Ø20 ±1°, and more", "Arial", 6, 5, 0.3, 0.2, pen=WHITE, length=100)
    document, notes = written(made(text))
    item = oldcad.read(document.to_bytes()).objects[0]
    (shape,) = item.shapes
    assert shape.text == "Größe φ20 ±1°, and more" and shape.length == near(100)
    assert (shape.height, shape.angle, shape.slant) == (near(6), near(0.3), near(0.2))
    assert len([one for one in document.records if one.kind == raw.LETTER]) == len(set(shape.text))
    assert any("font of oldcad's" in note for note in notes)
    (one,) = (one for one in document.records if one.kind == raw.TEXT)
    assert int.from_bytes(one.rows[2][:2], "little") == 3  # how many rows the words take up
    xs = [x for part in item.drawn for points in part.lines for x, _ in points]
    assert min(xs) == near(10, abs=1.5) and max(xs) == near(10 + 100 * math.cos(0.3), abs=1.5)


def test_a_text_that_moved_has_the_same_letters():
    drawing = oldcad.read(DATA / "TEXT.GCD")
    (item,) = drawing.objects
    item.shapes[0] = replace(item.shapes[0], position=(5, 5))
    item.drawn = None
    (after,) = oldcad.read(written(drawing)[0].to_bytes()).objects
    assert after.shapes[0].font == "MAIN" and after.shapes[0].position == (5, 5) and after.drawn


def chairs(count, *places):
    lines = [Object(1000 + number, "", 1, shapes=[Line([(0, 0), (20, 10)], WHITE)]) for number in range(count)]
    drawing = made(*(Reference(f"A chair {n}", place, 2000 + n) for n in range(count) for place in places or [Place()]))
    drawing.symbols = [
        Object(2000 + number, "symbol", name=f"A chair {number}", children=[line]) for number, line in enumerate(lines)
    ]
    return drawing


def test_components():
    place = Place.at((30, 40), (2, 0.5), 0.3)
    drawing = oldcad.read(written(chairs(2, place))[0].to_bytes())
    assert [symbol.name for symbol in drawing.symbols] == ["A_CHAIR_", "A_CHAIR2"]
    (one, _) = (item.shapes[0] for item in drawing.objects)
    assert one.place.origin[:2] == near((30, 40)) and one.place.scale[:2] == near((2, 0.5))
    assert one.place.angle == near(0.3)


def test_no_more_components_than_there_is_room_for():
    assert len(oldcad.read(written(chairs(255))[0].to_bytes()).symbols) == 255
    document, notes = written(chairs(256))
    assert not oldcad.read(document.to_bytes()).symbols and "A copy of a symbol became loose shapes" in notes


def test_a_stretched_copy_with_a_turned_one_in_it_comes_apart():
    """The program would only add up the angles."""
    drawing = chairs(1)
    drawing.symbols.append(
        Object(3000, "symbol", name="ROOM", children=[
            Object(3001, "", 1, shapes=[Reference("A chair 0", Place.at((0, 0), (1, 1), 0.5), 2000)])
        ])
    )  # fmt: skip
    for number, scale in enumerate(((1, 1), (2, 1), (-1, 1)), 10):
        drawing.objects.append(Object(number, "", 1, shapes=[Reference("ROOM", Place.at((0, 0), scale, 0), 3000)]))
    after = oldcad.read(written(drawing)[0].to_bytes())
    assert isinstance(after.objects[0].shapes[0], Reference)
    boxes = [raster.frame(one).box for one in (drawing, after)]
    assert boxes[0] == near(boxes[1], rel=1e-4)


@pytest.mark.parametrize("unit", ["mm", "cm", "m", "in", "ft"])
def test_units(unit):
    after = oldcad.read(written(made(Line([(0, 0), (12, 0)], WHITE), unit=unit))[0].to_bytes())
    assert after.unit == unit and after.objects[0].shapes[0].points == [(0, 0), (12, 0)]


def test_layers_and_views():
    views = [SavedView("The front door", (0, 0, 40, 30))]
    layers = {1: Layer(1, WHITE.colour, "Walls"), 2: Layer(2, WHITE.colour, "Hidden", visible=False)}
    drawing = made(Line(SQUARE, WHITE), layers=layers, saved_views=views)
    drawing.add(Line([(0, 0), (500, 0)], WHITE), layer=2)
    document, notes = written(drawing)
    after = oldcad.read(document.to_bytes())
    assert after.layers[1].name == "Walls" and len(after.objects) == 3
    assert after.saved_views == [SavedView("The fron", near((0, 0, 40, 30)))]
    assert "Something hidden was left out" in notes


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    """All of them say what they did, but for the sign for a diameter, which the program doesn't have."""
    drawing = sheet(drawn=drawn)
    after = oldcad.read(written(drawing)[0].to_bytes())
    wanted = [(value, said.replace("Ø", "")) for value, said in found(drawing)] if drawn else found(after)
    assert len(found(after)) == len(SHEET) and found(after) == wanted


def test_a_dimension_that_is_moved_goes_along():
    drawing = oldcad.read(DATA / "objects" / "RADIAL.GCD")
    (item,) = (item for item in drawing.objects if isinstance(item.shapes[0], Dimension))
    place = Place.at((10, 0), (2, 2), 0)
    item.shapes = [curves.moved(item.shapes[0], place, 1e-6)]
    item.drawn = [curves.moved(shape, place, 1e-6) for shape in item.drawn]
    (after,) = (one for one in found(oldcad.read(written(drawing)[0].to_bytes())))
    assert after == ("R6", '6.000"')
