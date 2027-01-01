"""Letters that are made of lines."""

import math
from dataclasses import replace

import pytest

from oldcad.model.drawing import Drawing, Object
from oldcad.model.shapes import Pen, Text
from oldcad.shared import lettering, raster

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


def test_space_between_letters():
    wide = Text((0, 0), "XI", "Sticks", 8, 6, letter_spacing=0.5)
    close = [x for line in lettering.lines(replace(wide, letter_spacing=0)).lines for x, _ in line]
    far = [x for line in lettering.lines(wide).lines for x, _ in line]
    assert far[:4] == close[:4] and far[4] - close[4] == pytest.approx(3)
    # The letters stay as wide as they are when it has to fill a length, and only the space grows.
    filled = [x for line in lettering.lines(replace(wide, length=40)).lines for x, _ in line]
    assert filled[:4] == close[:4] and filled[4] > far[4]


def test_the_picture_has_them_and_misses_nothing():
    drawing = Drawing("", [Object(1, "text", shapes=[Text((0, 0), "XXX", "Sticks", 8, 4)])], "mm")
    picture, missing = raster.draw(drawing, size=(200, 200))
    assert not missing
    assert picture.convert("L").getextrema()[0] < 128


def test_letters_with_their_own_steps(monkeypatch):
    letters = {"X": lettering.strokes("0,0 4,8/0,8 4,0"), "I": lettering.strokes("0,0 0,8")}
    steps = {"X": 6, "I": 2, " ": 3}
    monkeypatch.setitem(lettering.KNOWN, "Uneven", lettering.Lettering(letters, 8, 4, 6, 1, 1, steps))
    found = lettering.lines(Text((10, 0), "I XI?", "Uneven", 8, 4)).lines
    assert [stroke[0] for stroke in found] == [(10, 0), (15, 0), (15, 8), (21, 0)]
    # A length is to the last line that's drawn.
    fitted = lettering.lines(Text((0, 0), "IX", "Uneven", 8, 4, length=12)).lines
    assert max(x for stroke in fitted for x, _ in stroke) == near(12)


def test_strokes_from_dots():
    # A 7 with a hole in its leg, and a dot by itself.
    rows = [0b11110, 0b00010, 0b00100, 0b00000, 0b01001]
    found = lettering.strokes_of_dots(rows, 5)
    assert sorted(sorted(line) for line in found) == [
        [(0, 4), (3, 4)],
        [(1, 0), (1, 0)],
        [(2, 2), (3, 3)],
        [(3, 3), (3, 4)],
        [(4, 0), (4, 0)],
    ]


def test_a_thick_letter_is_an_outline():
    """It'd look like a ladder with a line between every two dots."""
    assert sorted(lettering.strokes_of_dots([0b11] * 4, 2)) == [
        [(0, 0), (0, 3)],
        [(0, 0), (1, 0)],
        [(0, 3), (1, 3)],
        [(1, 0), (1, 3)],
    ]
    # Every dot is still there.
    assert [(1, 1), (1, 1)] in lettering.strokes_of_dots([0b111] * 3, 3)
