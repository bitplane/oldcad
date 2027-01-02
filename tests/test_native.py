"""What a program says about its dimensions is for its own writer, and everyone else has a `DimensionStyle`."""

import math
from dataclasses import replace

import pytest

from oldcad.formats import allycad, campus, justcad
from oldcad.formats.justcad.labels import Style
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Dimension, DimensionStyle, Place
from oldcad.shared import curves, native
from oldcad.shared.dimensions import measure_of
from tests.dimension_sheet import sheet

near = pytest.approx


def read(module, *names):
    return module.read(module.write(sheet(*names))[0])


def only(drawing):
    (item,) = (item for item in drawing.objects if any(isinstance(shape, Dimension) for shape in item.shapes))
    return item, item.shapes[0]


def back(drawing, document=justcad.Document):
    return only(native.given_back(drawing, document))[1].style


def test_a_style_says_what_was_drawn():
    _, shape = only(read(justcad, "level"))
    style = shape.style
    assert isinstance(style, DimensionStyle) and isinstance(style.source.style, Style)
    assert (style.arrows, style.text, style.on_paper) == (("arrow", "arrow"), "above", False)
    assert style.height == near(6 / 25.4, rel=0.01)  # as JustCad is in inches
    assert (style.numbers.decimals, style.sides) == (0, (True, True))


def test_the_writer_of_another_program_does_not_get_its_own():
    drawing = read(justcad, "level")
    assert isinstance(back(drawing), Style)
    assert isinstance(back(drawing, allycad.Document), DimensionStyle)


def test_it_goes_along_to_another_drawing():
    drawing = read(justcad, "level")
    item, _ = only(drawing)
    assert isinstance(back(Drawing(unit="in", objects=[item])), Style)


def test_it_is_gone_if_another_look_is_wanted():
    drawing = read(justcad, "level")
    _, shape = only(drawing)
    shape.style = replace(shape.style, height=2 * shape.style.height)
    assert isinstance(back(drawing), DimensionStyle)


def test_it_stays_if_all_of_it_is_bigger():
    drawing = read(justcad, "level")
    item, shape = only(drawing)
    item.shapes = [curves.moved(shape, Place.at((5, 5), (3, 3), 0.5), 1e-6)]
    assert item.shapes[0].style.height == near(3 * shape.style.height)
    assert isinstance(back(drawing), Style)


def test_one_that_only_has_an_angle_gets_a_point_for_its_way():
    drawing = read(allycad, "turned")
    item, shape = only(drawing)
    before = shape.style.source.style["angle"]
    assert measure_of(shape).angle == near(0.3, abs=1e-3)
    item.shapes = [curves.moved(shape, Place.at((0, 0), (1, 1), 0.2), 1e-6)]
    assert measure_of(item.shapes[0]).angle == near(0.5, abs=1e-3)
    _, given = only(native.given_back(drawing, allycad.Document))
    assert math.sin(given.style["angle"] - before - 0.2) == near(0, abs=1e-6) and "way" not in given.points


def test_a_dimension_with_no_picture_has_the_usual_look():
    drawing = sheet("level", drawn=False)
    assert only(drawing)[1].style is None
    style = only(native.in_common(drawing))[1].style
    assert style == DimensionStyle() and style.source.style is None


def test_one_that_cannot_be_made_for_another_program_is_lines():
    """Campus needs to know where the text of a dimension is, and nothing says that here."""
    drawing = sheet("level")
    item, shape = only(drawing)
    shape.style, item.drawn = DimensionStyle(), item.drawn[:1]
    data, notes = campus.write(drawing)
    assert "A dimension became lines and text" in [note.text for note in notes]
    assert not any(isinstance(part, Dimension) for one in campus.read(data).everything() for part in one.shapes)
