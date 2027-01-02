"""Drawings that oldcad made or changed, saved for Aegis Draw. Draw Plus 2.01 opened files like these, and kept them."""

import math

import pytest

import oldcad
from oldcad.formats import aegisdraw
from oldcad.formats.aegisdraw import document as raw
from oldcad.formats.aegisdraw import tables
from oldcad.formats.aegisdraw.document import Document
from oldcad.model.drawing import Drawing, Layer, Object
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
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import raster
from tests.aegisdraw.test_convert import DATA, DRAWINGS, NEWER, PLUS
from tests.dimension_sheet import found, sheet
from tests.pictures import wrong_pixels

BLACK, GREEN = Colour(rgb=(0, 0, 0)), Colour(rgb=(51, 255, 17))
PEN = Pen(colour=BLACK)


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    objects = [Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"layers": {0: Layer(0, BLACK, scale=1)}, **more})


def written(drawing):
    data, notes = aegisdraw.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["aegisdraw"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing):
    return oldcad.read(aegisdraw.write(drawing)[0])


def one(drawing):
    """The one shape that there is after it's written and read."""
    ((shape,),) = (item.shapes for item in again(drawing).objects)
    return shape


def bare(drawing):
    """Without what it was read from."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: f"{path.relative_to(DATA).parts[0]}-{path.name}")
def test_a_new_file_looks_the_same(path):
    drawing = oldcad.read(path)
    assert aegisdraw.write(drawing) == (path.read_bytes(), [])
    if not drawing.extent() or path.name == "colors-all":  # which has a line in the colour of the grey paper
        return
    drawing = bare(drawing)
    after = again(drawing)
    drawing.paper, after.paper = None, None
    pictures = (raster.draw(each, size=(600, 440))[0].convert("L") for each in (drawing, after))
    assert wrong_pixels(*pictures) < 0.3


@pytest.mark.parametrize("folder", [PLUS, NEWER])
def test_changes_leave_the_rest_alone(folder):
    path = folder / "GROUPED"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.pop(0)
    drawing.add(Line([(1, 2), (3, 4)], Pen(colour=GREEN)), layer=0)
    after, notes = written(drawing)
    assert not notes and after.parts == before.parts and after.sheet == before.sheet and after.scale == before.scale
    assert after.elements[:-1] == before.elements[1:]
    new = after.elements[-1]
    assert (new.numbers, new.colour, new.box) == (((1, 2), (3, 4)), 4, (1, 2, 3, 4))
    assert after.is_2000 == before.is_2000 and new.size == (52 if before.is_2000 else 36)


def test_shapes():
    assert one(made(Line([(0, 0), (30, 40)], PEN))).points == [(0, 0), (30, 40)]
    square = one(made(Line([(5, 5), (9, 5), (9, 9), (5, 9)], PEN, closed=True)))
    assert square.closed and len(square.points) == 4
    circle = one(made(Arc((50, 50), 20, 0, math.tau, PEN)))
    assert (circle.centre, circle.radius) == ((50, 50), 20)
    arc = one(made(Arc((50, 50), 20, 1, 3, PEN)))
    assert (arc.start, arc.end) == (near(1), near(3))
    backwards = one(made(Arc((50, 50), 20, 3, 1, PEN)))
    assert (backwards.start, backwards.end) == (near(1), near(3))
    oval = one(made(Ellipse((50, 50), (20, 10), 0.3, 0, math.tau, PEN)))
    assert (oval.centre, oval.radii, oval.angle) == ((50, 50), (20, 10), near(0.3))


def test_a_part_of_an_ellipse_becomes_short_lines():
    shape = one(made(Ellipse((50, 50), (20, 10), 0.3, 0, 2, PEN)))
    assert isinstance(shape, Line) and len(shape.points) > 5


def test_smooth_lines_stay_smooth():
    for name, number in (("CURVES", 1), ("fine/smooth-polygon", 0), ("fine/smooth-closed", 0)):
        drawing = bare(oldcad.read(PLUS / name))
        before = drawing.objects[number].shapes[0]
        after = again(drawing).objects[number].shapes[0]
        assert isinstance(after, Bezier) and after.points == [near(point) for point in before.points]
    other = Bezier([(0, 0), (10, 40), (50, 40), (60, 0)], PEN)
    assert isinstance(one(made(other)), Line)


def test_pens():
    shape = one(made(Line([(0, 0), (30, 40)], Pen(weight=3, dots=(6, 2), colour=GREEN))))
    assert (shape.pen.weight, shape.pen.dots, shape.pen.colour.rgb) == (3, (6, 2), (51, 255, 17))


def test_fills():
    square = [(0, 0), (40, 0), (40, 40), (0, 40)]
    shape = one(made(Area([square], Fill(GREEN), None)))
    assert isinstance(shape, Area) and shape.fill.colour.rgb == (51, 255, 17) and not shape.fill.dots
    shape = one(made(Area([square], Fill(BLACK, dots=tables.FILLS[6]), None)))
    assert tuple(shape.fill.dots) == tables.FILLS[6]
    hole = [(10, 10), (30, 10), (30, 30), (10, 30)]
    drawing = made(Area([square, hole], Fill(BLACK), None))
    pictures = (raster.draw(each, size=(300, 300))[0].convert("L") for each in (drawing, again(drawing)))
    assert wrong_pixels(*pictures) < 2


@pytest.mark.parametrize("mirrored", [False, True])
def test_texts(mirrored):
    shape = one(made(Text((10, 20), 'Gate "2" \\', "", 5, 4, 0.5, pen=PEN, mirrored=mirrored)))
    assert (shape.text, shape.mirrored) == ('Gate "2" \\', mirrored)
    assert shape.position == (near(10), near(20)) and (shape.height, shape.angle) == (near(5), near(0.5))


def test_letters_that_it_does_not_have():
    drawing = made(Text((50, 50), "é – Ω", "", 5, 4, 0, pen=PEN))
    assert one(drawing).text == "e - ?"
    assert "Some of the letters became the nearest ones that the program has" in written(drawing)[1]


def test_a_long_text_is_cut_up():
    after = again(made(Text((0, 0), "abcdefghij" * 30, "", 5, 4, 0, pen=PEN)))
    texts = [shape for item in after.objects for shape in item.shapes]
    assert len(texts) == 2 and "".join(text.text for text in texts) == "abcdefghij" * 30


def test_layers():
    layers = {1: Layer(1, GREEN, "Walls"), 40: Layer(40, BLACK, "Doors"), 3: Layer(3, BLACK, "Hidden", visible=False)}
    drawing = Drawing("test", [], "mm", layers=layers)
    for number in layers:
        drawing.add(Line([(number, 0), (30, 40)], PEN), layer=number)
    document, notes = written(drawing)
    walls, doors, hidden = (element.layer for element in document.elements)
    assert walls == 1 and doors < raw.SHOWN <= hidden
    assert "The layers have numbers and no names" in notes


def symbol(*shapes):
    return Object(50, "", name="Gate", shapes=list(shapes))


def test_symbols_become_parts():
    gate = symbol(Line([(0, 0), (10, 0)], PEN), Arc((0, 0), 10, 0, 1, PEN))
    place = Place.at((20, 30), (2, -2), 0.5)
    drawing = made(Reference("Gate", place, 50), symbols=[gate])
    document, _ = written(drawing)
    assert [part.name for part in document.parts] == [b"Gate"] and len(document.parts[0].elements) == 2
    (copy,) = again(drawing).objects[0].shapes
    for point in ((0, 0), (10, 0), (0, 10)):
        assert copy.place.point(point)[:2] == near(place.point(point)[:2])


def test_the_program_cannot_have_parts_in_parts():
    inner = Object(50, "", name="Inner", shapes=[Line([(0, 0), (10, 0)], PEN)])
    outer = Object(51, "", name="Outer", shapes=[Reference("Inner", Place.at((5, 5)), 50)])
    document, _ = written(made(Reference("Outer", Place.at((1, 1)), 51), symbols=[inner, outer]))
    assert not any(one.kind == raw.COPY for part in document.parts for one in part.elements)


def test_parts_with_one_name_have_two():
    first, second = symbol(Line([(0, 0), (10, 0)], PEN)), symbol(Line([(0, 0), (0, 10)], PEN))
    second.id = 51
    shapes = [Reference("Gate", Place.at((x, 0)), number) for x, number in ((0, 50), (20, 51))]
    document, _ = written(made(*shapes, symbols=[first, second]))
    assert len({part.name for part in document.parts}) == 2


def test_dimensions():
    """It only has ones along what they measure, with the length as it writes that itself."""
    roles = "first", "second", "line"
    after = again(made(Dimension("aligned", named(roles, [(0, 0), (80, 60), (-18, 24)]), pen=PEN)))
    shape = next(shape for item in after.objects for shape in item.shapes if isinstance(shape, Dimension))
    assert math.dist(*shape.places[:2]) == near(100)
    # Those along something, and nothing that's round, an angle or has other words.
    assert [said for _, said in found(again(sheet()))] == ["100", "80", "100", "85.2925"]


def test_a_scale():
    drawing = made(Line([(0, 0), (30, 40)], PEN), layers={0: Layer(0, BLACK, scale=100)})
    assert again(drawing).layers[0].scale == near(100)
