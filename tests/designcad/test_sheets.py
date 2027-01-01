"""The paper of a DesignCAD drawing, against what was typed in for it."""

from pathlib import Path

import pytest

import oldcad
from oldcad.model.shapes import Arc, Line, Text

FINE = Path(__file__).parents[1] / "data" / "designcad" / "fine"
FRAMES = [[((0.8, 0.9), (5, 7.2)), ((5.5, 0.9), (10.1, 7.2))], [((0.5, 0.5), (10.5, 8))]]


def read(name):
    return oldcad.read(FINE / f"{name}.dcd")


@pytest.mark.parametrize("name", ["two-view-layout", "two-view-model"])
def test_sheets_and_their_windows(name):
    drawing = read(name)
    assert [(sheet.name, sheet.size, sheet.unit) for sheet in drawing.sheets] == [
        ("Two views", (11, 8.5), "in"),
        ("Layout1", (11, 8.5), "in"),
    ]
    for sheet, frames in zip(drawing.sheets, FRAMES, strict=True):
        lines = list(drawing.on(sheet).find())
        assert [(line.points[0], line.points[2]) for line in lines] == [
            (pytest.approx(low), pytest.approx(high)) for low, high in frames
        ]


def test_the_drawing_itself_is_the_same():
    plain = read("asymmetric").find()
    found = read("two-view-layout").on(None).find()
    assert list(found) == list(plain)


def test_which_was_open():
    assert read("two-view-layout").front.name == "Two views"
    assert read("two-view-model").front is None


def test_other_programs_get_the_drawing():
    data, notes = oldcad.FORMATS["draftchoice"].write(read("two-view-layout"))
    assert "sheet-lost" in {note.code for note in notes}
    assert list(oldcad.read(data).find(Arc))


def test_it_can_be_saved_with_more():
    drawing = read("two-view-layout")
    drawing.add(Text((1, 1), "Plan", height=1))
    data, notes = oldcad.FORMATS["designcad"].write(drawing)
    assert [text.text for text in oldcad.read(data).find(Text)] == ["Plan"] and list(oldcad.read(data).find(Arc, Line))
    assert "sheet-lost" in {note.code for note in notes}
