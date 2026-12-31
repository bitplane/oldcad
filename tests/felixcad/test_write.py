"""FelixCAD files that we make or change."""

import pytest

import oldcad
from oldcad import felixcad
from oldcad.drawing import Drawing, Layer, Object
from oldcad.felixcad.write import faces
from oldcad.shapes import Colour, Text


def made(*shapes, **fields):
    items = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    data, notes = felixcad.write(Drawing("", items, layers={1: Layer(1, Colour(7), "A")}, **fields))
    return oldcad.read(data), [str(note) for note in notes]


def test_every_font_gets_one_style():
    """A second one once took all the memory there was."""
    fonts = ["TXT", "SIMPLEX", "COMPLEX", "ISO", "SIMPLEX", "Unheard Of"]
    drawing, _ = made(*(Text((0, n), "Test", font, 1, 0.66) for n, font in enumerate(fonts)))
    assert [item.shapes[0].font for item in drawing.objects] == [*fonts[:5], "TXT"]
    assert [style.name for style in drawing.source.styles] == ["STANDARD", "SIMPLEX", "COMPLEX", "ISO"]


def test_a_tangle_does_not_take_all_the_memory(monkeypatch):
    monkeypatch.setitem(faces.__globals__, "MOST_FACES", 1000)
    comb = [(n % 2 * 100 + n / 1000, n * 37 % 211) for n in range(210)]
    with pytest.raises(oldcad.FormatError, match="tangled"):
        faces([comb])
