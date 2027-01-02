"""What a drawing is called, who drew it, and what they said about it."""

import pytest

import oldcad
from oldcad import formats
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Colour, Line, Pen

PEN = Pen(colour=Colour(rgb=(0, 0, 0)))
ABOUT = {
    "caddraw": ("title", "author", "comment"),
    "drafix": ("title", "author"),
    "epanet": ("title", "comment"),
    "xtrkcad": ("title", "comment"),
    "cadm": ("comment",),
}


def sheet():
    shapes = [Line([(0, 0), (50, 0), (50, 40)], PEN)]
    layers = {0: Layer(0, PEN.colour, "walls")}
    about = {"title": "GARDEN SHED", "author": "A. DRAUGHTSMAN", "comment": "FOR THE FRONT OF THE HOUSE"}
    return Drawing("", [Object(1, "line", 0, shapes=shapes)], "mm", layers=layers, **about)


def about(drawing):
    return {name: getattr(drawing, name) for name in ("title", "author", "comment") if getattr(drawing, name)}


@pytest.mark.parametrize("name", ABOUT)
def test_it_comes_back(name):
    original, writer = sheet(), getattr(formats, name)
    data, notes = writer.write(original)
    after = oldcad.read(data)
    assert about(after) == {key: text for key, text in about(original).items() if key in ABOUT[name]}
    for key in about(original):
        assert (f"The drawing's {key} was left out" in [note.text for note in notes]) == (key not in ABOUT[name])
    # Another one in the same file, which is all that changes.
    for key in ABOUT[name]:
        setattr(after, key, "SOMETHING ELSE")
    again = oldcad.read(writer.write(after)[0])
    assert set(about(again).values()) == {"SOMETHING ELSE"}
    assert len(again.objects) == len(after.objects)


def test_svg_says_it():
    data, _ = formats.svg.write(sheet())
    assert b"<title>GARDEN SHED</title>" in data and b"<desc>FOR THE FRONT OF THE HOUSE</desc>" in data
