"""Lines with a symbol that goes along them."""

import math
from dataclasses import replace

import pytest

import oldcad
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Arc, Line, Pen, Reference, Repeat
from oldcad.shared import raster, repeats


def near(value, **more):
    return pytest.approx(value, **{"abs": 1e-6} | more)


def fence(alone=False, step=10, start=5):
    """A line with a corner, and a stroke across it every so often."""
    drawing = Drawing("test", unit="m")
    layer = drawing.layer("Fence", (0, 0, 0), scale=100)
    post = drawing.symbol("Post", Line([(0, -1), (0, 1)]))
    pen = Pen(repeat=Repeat(post.id, step, start, alone=alone))
    drawing.add(Line([(0, 0), (30, 0), (30, 20)], pen), layer=layer)
    return drawing


def test_copies_go_round_corners():
    found = repeats.shown(fence()).objects[0].drawn
    line, *posts = found
    assert isinstance(line, Line) and not line.pen.repeat
    assert [post.place.origin[:2] for post in posts] == [
        near(at) for at in ((5, 0), (15, 0), (25, 0), (30, 5), (30, 15))
    ]
    assert posts[-1].place.angle == near(math.pi / 2)


def test_only_the_symbols():
    assert all(isinstance(shape, Reference) for shape in repeats.shown(fence(alone=True)).objects[0].drawn)


def test_what_a_file_shows_stays():
    drawing = fence()
    drawing.objects[0].drawn = [Line([(0, 0), (1, 1)])]
    assert repeats.shown(drawing) is drawing


def test_too_many_copies():
    drawing = fence(step=1e-4)
    shown = repeats.shown(drawing)
    assert len(shown.objects[0].drawn) == 1
    assert [note.code for note in shown.notes] == ["line-changed"] and not drawing.notes


def test_along_a_circle():
    places = repeats.along([[(math.cos(n / 50), math.sin(n / 50)) for n in range(315)]], Repeat(1, math.pi / 2))
    assert [place.origin[:2] for place in places[:3]] == [near(at, abs=1e-3) for at in ((1, 0), (0, 1), (-1, 0))]


def test_pictures_have_them():
    plain = fence()
    plain.objects[0].shapes = [replace(plain.objects[0].shapes[0], pen=Pen())]
    dark = [raster.draw(drawing, (200, 200))[0].convert("L").histogram()[0] for drawing in (plain, fence())]
    assert dark[1] > dark[0]


@pytest.mark.parametrize("alone", [False, True])
def test_maps_keep_them(alone):
    again = oldcad.read(oldcad.dumps(fence(alone), "ocad"))
    (item,) = again.objects
    repeat = item.shapes[0].pen.repeat
    assert (repeat.step, repeat.start, repeat.alone) == (near(10, abs=0.01), near(5, abs=0.01), alone)
    (symbol,) = (symbol for symbol in again.symbols if symbol.id == repeat.target)
    assert symbol.shapes[0].points == [near((0, -1), abs=0.01), near((0, 1), abs=0.01)]
    assert len(item.drawn) == (5 if alone else 6)


@pytest.mark.parametrize("name", ["dxf", "svg"])
def test_others_have_the_copies(name):
    drawing = fence()
    data = oldcad.dumps(drawing, name)
    assert data and drawing == fence()
    if name == "dxf":
        assert len(list(oldcad.read(data).find(Line))) >= 6


def test_symbols_for_lines_arent_loose_ones():
    """A file that has neither doesn't get a symbol that nothing uses."""
    found = oldcad.read(oldcad.dumps(fence(), "ocad"))
    dxf = oldcad.read(oldcad.dumps(found, "dxf"))
    assert not dxf.symbols


def test_moving_one():
    from oldcad.model.shapes import Place
    from oldcad.shared import curves

    moved = curves.moved(Arc((0, 0), 1, 0, 1, Pen(repeat=Repeat(1, 3, 1))), Place.at((0, 0), (2, 2)), 1e-3)
    assert moved.pen.repeat == Repeat(1, 6, 2, 2)
