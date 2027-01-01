"""Layouts that are written for FelixCAD, which has one."""

from pathlib import Path

import pytest

import oldcad
from oldcad.formats.felixcad import document as raw
from oldcad.model.shapes import Line, Pen
from tests.dxf.test_sheets import house, on_paper, same

FINE = Path(__file__).parents[1] / "data" / "felixcad-31b" / "fine"


def again(drawing):
    data, notes = oldcad.FORMATS["felixcad"].write(drawing)
    after = oldcad.read(data)
    assert oldcad.FORMATS["felixcad"].write(after) == (data, [])
    return after, [note.code for note in notes]


@pytest.mark.parametrize("unit", ["m", "mm", "in"])
@pytest.mark.parametrize("front", [0, 1])
def test_a_new_layout(unit, front):
    drawing = house(unit).on(front)
    after, notes = again(drawing)
    assert "sheet-lost" in notes and len(after.sheets) == 1 and after.front
    same(on_paper(after), on_paper(drawing), 0.01)


def test_the_drawing_itself_is_open():
    after, _ = again(house().on(None))
    assert after.sheets and after.front is None


def test_a_window_is_like_the_programs_own():
    before = oldcad.read(FINE / "viewports-two.flx")
    drawing = oldcad.read(FINE / "viewports-two.dxf")
    after, _ = again(drawing)
    theirs, ours = ([e for e in one.source.entities if e.kind == raw.VIEWPORT][1:] for one in (before, after))
    assert len(ours) == len(theirs) == 2
    for a, b in zip(ours, theirs, strict=True):
        for name in ("centre", "width", "height", "view height", "view centre", "direction of view", "unknown 2"):
            assert a[name] == pytest.approx(b[name], abs=1e-6), name


@pytest.mark.parametrize("name", ["viewports-two", "viewport-model"])
def test_changes(name):
    drawing = oldcad.read(FINE / f"{name}.flx")
    drawing.add(Line([(0, 0), (1, 1)], Pen()))
    drawing.add(Line([(0, 0), (2, 1)], Pen()), sheet=0)
    after, notes = again(drawing)
    assert notes == [] and after.in_front == drawing.in_front
    same(on_paper(after), on_paper(drawing), 1e-3)
    after, notes = again(drawing.on(None if drawing.front else 0))
    assert after.in_front != drawing.in_front
    same(on_paper(after), on_paper(drawing), 1e-3)
