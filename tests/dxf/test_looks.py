"""What a DXF says about how things look: patterns, the styles of dimensions, and layers."""

import math
from dataclasses import replace

import pytest

from oldcad.formats import dxf
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Area, Dimension, DimensionStyle, Fill, Line, Numbers, Pen, Rule
from oldcad.shared import ruling

SQUARE = [(10, 20), (110, 20), (110, 90), (10, 90)]


def again(drawing, version="2007"):
    data, notes = dxf.write(drawing, version)
    return dxf.read(data), notes


def test_a_pattern_keeps_its_dashes_and_where_they_start():
    rules = (
        Rule(0.3, 5, Pen(), (4, 1), 2, (12, 21)),
        Rule(math.pi / 2, 8, Pen(), (), 0, (15, 20)),
    )
    drawing = Drawing(unit="mm")
    drawing.add(Area([SQUARE], Fill(rules=rules)), layer=drawing.layer("walls"))
    new, notes = again(drawing)
    (area,) = new.objects[0].shapes
    for old, found in zip(rules, area.fill.rules, strict=True):
        assert (found.angle, found.spacing, found.shift) == pytest.approx((old.angle, old.spacing, old.shift))
        assert found.dashes == pytest.approx(old.dashes) and found.origin == pytest.approx(old.origin)
        lines = [ruling.lines([SQUARE], rule, 1) for rule in (old, found)]
        assert len(lines[0]) == len(lines[1]) > 5
        assert sum(math.dist(*line) for line in lines[0]) == pytest.approx(sum(math.dist(*line) for line in lines[1]))
    assert not [note for note in notes if note.about == "fill"]


def test_a_pattern_is_lines_in_an_old_file():
    drawing = Drawing(unit="mm")
    drawing.add(Area([SQUARE], Fill(rules=(Rule(0, 10, Pen(), (4, 1)),))), layer=drawing.layer("walls"))
    new, _ = again(drawing, "r12")
    lines = list(new.find(Line))
    assert len(lines) > 80
    assert all(math.dist(*line.points) <= 4.001 for line in lines)


def test_the_style_of_a_dimension():
    numbers = Numbers(decimals=1, zeros=True, point=",", before="about ", after=" mm", more=0.2, less=0.1)
    style = DimensionStyle("plans", ("slash", "slash"), 3, height=4, gap=0.5, offset=2, past=1.5, on_paper=False)
    style = replace(style, sides=(True, False), numbers=numbers)
    drawing = Drawing(unit="mm")
    points = {"first": (0, 0), "second": (90, 30), "line": (0, 40), "line end": (10, 40)}
    drawing.add(Dimension("linear", points, style=style), layer=drawing.layer("sizes"))
    new, _ = again(drawing)
    (found,) = new.objects[0].shapes
    assert found.style.name == "plans" and found.style == new.dimension_styles["plans"]
    for name in ("arrows", "sides", "numbers", "text", "level"):
        assert getattr(found.style, name) == getattr(style, name)
    assert found.points["first"] == (0, 0) and found.points["second"] == (90, 30)


def test_layers():
    drawing = Drawing(unit="mm")
    dashed = Pen(3, dashes=(5, 2))
    layer = drawing.layer("grid", locked=True, printed=False, pen=dashed)
    other = drawing.layer("walls")
    drawing.add(Line([(0, 0), (50, 0)], replace(dashed, by_layer=True)), layer=layer)
    drawing.add(Line([(0, 9), (50, 9)], Pen()), layer=layer)
    drawing.add(Line([(0, 5), (50, 5)]), layer=other)
    new, _ = again(drawing)
    grid, walls = (next(one for one in new.layers.values() if one.name == name) for name in ("grid", "walls"))
    assert (grid.locked, grid.printed, grid.pen.dashes) == (True, False, (5, 2)) and grid.pen.weight > 1
    assert (walls.locked, walls.printed, walls.pen) == (False, True, None)
    pens = [item.shapes[0].pen for item in new.objects]
    assert [(pen.by_layer, pen.dashes) for pen in pens] == [(True, (5, 2)), (False, ()), (False, ())]
