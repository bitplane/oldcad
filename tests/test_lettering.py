"""Letters that are made of lines."""

import math

import pytest

from oldcad import lettering, raster
from oldcad.drawing import Drawing, Object
from oldcad.shapes import Pen, Text

near = pytest.approx


@pytest.fixture(autouse=True)
def font(monkeypatch):
    letters = {"X": lettering.strokes("0,0 4,8/0,8 4,0"), "I": lettering.strokes("2,0 2,8")}
    monkeypatch.setitem(lettering.KNOWN, "Sticks", lettering.Lettering(letters, 8, 4, 6, 1, 1))


def test_letters_are_put_side_by_side():
    text = Text((10, 20), "XI?", "Sticks", 8, 4)
    assert lettering.lines(text).lines == [[(10, 20), (14, 28)], [(10, 28), (14, 20)], [(18, 20), (18, 28)]]


def test_turned_slanted_and_underlined():
    text = Text((0, 0), "I", "Sticks", 8, 4, math.pi / 2, math.atan(0.5), underlined=True, pen=Pen())
    stem, under = lettering.lines(text).lines
    assert stem == [near((0, 2)), near((-8, 6))]
    assert under == [near((1, 0)), near((1, 5))]


def test_ends_and_rows_and_mirrors():
    right = Text((0, 0), "I\nI", "Sticks", 8, 4, align="right", line_spacing=2)
    assert lettering.lines(right).lines == [[(-2, 0), (-2, 8)], [(-2, -16), (-2, -8)]]
    fitted = Text((0, 0), "I", "Sticks", 8, 4, length=8, mirrored=True)
    assert lettering.lines(fitted).lines == [[(4, 0), (4, -8)]]


def test_the_picture_has_them_and_misses_nothing():
    drawing = Drawing("", [Object(1, "text", shapes=[Text((0, 0), "XXX", "Sticks", 8, 4)])], "mm")
    picture, missing = raster.draw(drawing, size=(200, 200))
    assert not missing
    assert picture.convert("L").getextrema()[0] < 128
