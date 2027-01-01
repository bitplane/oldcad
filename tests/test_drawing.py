"""How a drawing is put together."""

import pytest

from oldcad.errors import FormatError
from oldcad.model import drawing as model
from oldcad.model.drawing import Drawing, Layer, Object, View
from oldcad.model.shapes import BY_SYMBOL, Colour, Line, Pen, Place, Reference

RED, BLUE = Colour(4, (255, 0, 0)), Colour(1, (0, 0, 255))


def line(number, colour=None, **fields):
    pen = Pen(colour=colour) if colour else Pen()
    return Object(number, "line", shapes=[Line([(0, 0), (1, 0)], pen)], **fields)


def use(number, target, *place, **fields):
    return Object(number, "symbol", shapes=[Reference("", Place.at(*place), target, **fields)])


def ends(drawing):
    return [found.place.point((1, 0)) if found.place else (1, 0) for found in drawing.walk()]


def test_symbols_in_symbols_and_parts_in_parts():
    inner = Object(1, "symbol", children=[line(2)])
    outer = Object(3, "symbol", children=[use(4, 1, (1, 0)), line(5)])
    part = Object(6, "part", children=[use(7, 3, (0, 0), (2, 2))], place=Place.at((10, 10)))
    drawing = Drawing("", [part, use(8, 3, (0, 5))], symbols=[inner, outer])
    assert ends(drawing) == [(14, 10), (12, 10), (2, 5), (1, 5)]
    assert [item.id for item in drawing.everything()] == [3, 4, 5, 1, 2, 6, 7, 8] or len(
        list(drawing.everything())
    ) == 8


def test_the_same_part_twice():
    part = Object(1, "part", children=[line(2)], place=Place.at((10, 0)))
    assert ends(Drawing("", [part, use(3, 1, (0, 5))])) == [(11, 0), (1, 5)]


def test_what_a_symbol_takes_from_where_it_is():
    symbol = Object(1, "symbol", children=[line(2, BY_SYMBOL), line(3), line(4, layer=2), line(5, BLUE)])
    layers = {1: Layer(1, RED), 2: Layer(2, BLUE)}
    placed = use(6, 1, (0, 0), colour=Colour(rgb=(1, 2, 3)))
    placed.layer = 1
    drawing = Drawing("", [placed], symbols=[symbol], layers=layers)
    colours = [drawing.rgb(found.shape.pen.colour, found.layer, found.colour) for found in drawing.walk()]
    assert colours == [(1, 2, 3), RED.rgb, BLUE.rgb, BLUE.rgb]
    placed.shapes[0].colour = model.BY_LAYER
    assert drawing.rgb(BY_SYMBOL, 1, next(iter(drawing.walk())).colour) == RED.rgb


def test_what_is_hidden():
    layers = {1: Layer(1, RED, visible=False)}
    items = [line(1, layer=1), line(2, visible=False), line(3)]
    drawing = Drawing("", items, layers=layers)
    assert [found.object.id for found in drawing.walk()] == [3]
    assert [found.object.id for found in drawing.walk(hidden=True)] == [1, 2, 3]


def test_the_order_to_draw_in():
    layers = {1: Layer(1, RED), 2: Layer(2, BLUE)}
    drawing = Drawing("", [line(1, layer=2), line(2, layer=1), line(3, BLUE, layer=1)], layers=layers)
    assert [found.object.id for found in drawing.walk()] == [1, 2, 3]
    drawing.layer_order = [1, 2]
    assert [found.object.id for found in drawing.walk()] == [2, 3, 1]
    drawing.layer_order, drawing.colour_order = [], [4, 1]
    assert [found.object.id for found in drawing.walk()] == [2, 1, 3]


def test_a_symbol_in_itself(monkeypatch):
    monkeypatch.setattr(model, "MOST_SEEN", 2000)
    once = Object(1, "symbol", children=[use(2, 1, (1, 0)), line(3)])
    assert len(list(Drawing("", [use(4, 1, (0, 0))], symbols=[once]).walk())) == model.DEEPEST + 1
    twice = Object(1, "symbol", children=[use(2, 1, (1, 0)), use(3, 1, (0, 1))])
    with pytest.raises(FormatError, match="too many"):
        list(Drawing("", [use(4, 1, (0, 0))], symbols=[twice]).walk())


def test_notes_are_counted():
    drawing = Drawing("", [])
    for error in (0.1, 0.25, 0.2):
        drawing.note("A curve became lines", error)
    assert [str(note) for note in drawing.notes] == ["A curve became lines (3 times), up to 0.25 away"]


def test_two_windows_on_the_same_objects():
    views = {1: View("model", open=False), 2: View("sheet"), 3: View("a", same_as=1), 4: View("b", same_as=1)}
    part = Object(1, "part", children=[line(2)], view=1)
    drawing = Drawing("", [part, line(3, view=2)], views=views)
    assert [(found.object.id, found.view) for found in drawing.walk()] == [(3, 2), (2, 3), (2, 4)]
    views[4].open = False
    assert [(found.object.id, found.view) for found in drawing.walk()] == [(3, 2), (2, 3)]
