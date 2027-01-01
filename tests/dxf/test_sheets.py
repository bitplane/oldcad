"""Paper in DXF files: FelixCAD's own against its drawings, and ours read back."""

from pathlib import Path

import pytest

import oldcad
from oldcad.model.drawing import UNITS, Drawing
from oldcad.model.shapes import Arc, Dimension, Line, Pen, Text
from oldcad.model.solids import Mesh
from oldcad.shared.facing import from_direction

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "felixcad-31b" / "fine"
RED = (255, 0, 0)


def on_paper(drawing):
    """What shows, where it is on the sheet in millimetres."""
    drawing = drawing if drawing.front else drawing.on(0)
    found = []
    for seen in drawing.walk():
        shape = seen.shape
        points = shape.points if isinstance(shape, Line) else [getattr(shape, "centre", None) or shape.position]
        view = drawing.views[seen.view]
        size = UNITS[view.unit or drawing.unit or drawing.front.unit] / view.scale
        paper = UNITS[drawing.front.unit]
        for point in points:
            point = seen.place.point(point) if seen.place else point
            point = view.turn.point((*point, 0)[:3]) if view.turn else point
            found.append(
                (
                    type(shape).__name__,
                    *(
                        (at + start) * size + corner * paper
                        for at, start, corner in zip(point, view.origin, view.corner, strict=False)
                    ),
                )
            )
    return sorted(found, key=lambda row: [row[0], *(round(value, 2) for value in row[1:])])


def same(ours, theirs, near):
    assert [name for name, *_ in ours] == [name for name, *_ in theirs]
    for (_, *a), (_, *b) in zip(ours, theirs, strict=True):
        assert a == pytest.approx(b, abs=near)


@pytest.mark.parametrize("name", ["viewport", "viewports-two", "paper-space-line"])
def test_the_program_shows_the_same(name):
    drawing = oldcad.read(FINE / f"{name}.dxf")
    (sheet,) = drawing.sheets
    assert (sheet.size, sheet.unit) == ((12, 9), "in") and drawing.front is sheet and not drawing.notes
    same(on_paper(drawing), on_paper(oldcad.read(FINE / f"{name}.flx")), 1e-3)


def test_the_drawing_itself_was_open():
    drawing = oldcad.read(FINE / "viewport-model.dxf")
    assert drawing.front is None and len(drawing.sheets) == 1
    assert {type(found) for found in drawing.find()} == {Line, Arc}


def test_settings_after_the_style_of_dimensions():
    """That one has a code that sections have too."""
    assert oldcad.read(FINE / "viewport.dxf").source.setting("$TILEMODE").strip() == "0"


def house(unit="m"):
    drawing = Drawing(unit=unit)
    walls = drawing.layer("Walls", RED)
    size = 1000 / UNITS[unit]
    drawing.add(Line([(0, 0), (8 * size, 0), (8 * size, 5 * size)], Pen()), layer=walls)
    drawing.add(Arc((2 * size, 2 * size), size, pen=Pen()), layer=walls)
    plan = drawing.add_sheet("Plan", (297, 210))
    drawing.add_view(plan, scale=50, corner=(20, 20))
    drawing.add(Text((10, 190), "Plan", height=5), sheet=plan)
    detail = drawing.add_sheet("Detail", (11, 8.5), "in")
    drawing.add_view(detail, scale=10, corner=(1, 1), size=(size, size / 2), origin=(-size, -size))
    drawing.add(Line([(0, 0), (11, 8.5)], Pen()), sheet=detail)
    return drawing


@pytest.mark.parametrize("version", ["r12", "2007"])
@pytest.mark.parametrize("unit", ["m", "mm", "in"])
def test_sheets_come_back(version, unit):
    drawing = house(unit)
    data, notes = oldcad.FORMATS["dxf"].write(drawing, version=version)
    after = oldcad.read(data)
    lost = [note.count for note in notes if note.code == "sheet-lost"]
    if version == "r12":
        assert lost == [1] and len(after.sheets) == 1
    else:
        assert not lost and [sheet.name for sheet in after.sheets] == ["Plan", "Detail"]
        assert [sheet.unit for sheet in after.sheets] == ["mm", "in"]
        same(on_paper(after.on(1)), on_paper(drawing.on(1)), 0.01)
    assert after.in_front == 0
    assert after.front.size == pytest.approx([mm / UNITS[after.front.unit] for mm in (297, 210)])
    same(on_paper(after), on_paper(drawing), 0.01)
    assert {layer.name.upper() for layer in after.layers.values()} >= {"WALLS"}
    real = [value * UNITS[after.unit] for point in after.on(None).extent() for value in point[:2]]
    assert real == pytest.approx([0, 0, 8000, 5000], abs=0.01)


@pytest.mark.parametrize("version", ["r12", "2007"])
@pytest.mark.parametrize("front", [None, 1])
def test_which_is_in_front(version, front):
    after = oldcad.read(oldcad.FORMATS["dxf"].write(house().on(front), version=version)[0])
    if version == "r12":
        assert after.in_front == (None if front is None else 0)
        assert max(after.sheets[0].size) * UNITS[after.sheets[0].unit] == pytest.approx(297 if front is None else 279.4)
    else:
        assert after.in_front == front


@pytest.mark.parametrize("version", ["r12", "2007"])
def test_writing_again_doesnt_add_frames(version):
    drawing = oldcad.read(FINE / "viewports-two.dxf")
    drawing.add(Line([(0, 0), (1, 1)], Pen()))
    after = oldcad.read(oldcad.FORMATS["dxf"].write(drawing, version=version)[0])
    same(on_paper(after), on_paper(drawing), 1e-3)
    assert [item.word for item in after.objects].count("viewport") == 2


@pytest.mark.parametrize("twist", [0, 0.5])
@pytest.mark.parametrize("version", ["r12", "2007"])
def test_a_solid_seen_from_a_side(version, twist):
    drawing = Drawing(unit="mm")
    points = [(x, y, z) for x in (0, 40) for y in (0, 30) for z in (0, 20)]
    faces = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
    drawing.add(Mesh(points, faces))
    sheet = drawing.add_sheet("A4", (297, 210))
    turn = from_direction((-1, -2, 1.5), twist, (3, 4, 5))
    drawing.add_view(sheet, turn=turn, size=(100, 80), origin=(50, 40), corner=(20, 30))
    after = oldcad.read(oldcad.FORMATS["dxf"].write(drawing, version=version)[0])
    (view,) = [view for view in after.views.values() if view.of_drawing]
    for point in points:
        wanted, found = (
            [at + start + edge for at, start, edge in zip(v.turn.point(point), v.origin, v.corner, strict=False)]
            for v in (drawing.views[max(drawing.views)], view)
        )
        assert found == pytest.approx(wanted, abs=1e-3)


@pytest.mark.parametrize("version", ["r12", "2007"])
def test_a_symbol_and_a_dimension_on_the_paper(version):
    drawing = house()
    mark = drawing.symbol("North", Line([(0, 0), (0, 10)], Pen()))
    drawing.copy(mark, (1, 1))
    item = drawing.copy(mark, (100, 100))
    item.view = next(number for number, view in drawing.views.items() if view.sheet == 0 and not view.of_drawing)
    drawing.add(Dimension("line", [(10, 10), (50, 10), (10, 15)], pen=Pen()), sheet=0)
    data, _ = oldcad.FORMATS["dxf"].write(drawing, version=version)
    after = oldcad.read(data)
    lines = [(name, *at) for name, *at in on_paper(after) if name == "Line"]
    for end in ((100, 100), (100, 110)):
        assert any(at == pytest.approx(end, abs=1e-3) for _, *at in lines)


def test_an_unchanged_file_stays_the_same():
    data = oldcad.FORMATS["dxf"].write(house(), version="2007")[0]
    assert oldcad.FORMATS["dxf"].write(oldcad.read(data)) == (data, [])


def test_a_twist_is_in_radians_in_r12():
    """FelixCAD takes it so: it turned 360 into 20626."""
    drawing = house()
    view = next(view for view in drawing.views.values() if view.of_drawing)
    view.turn = from_direction((0, 0, 1), 1)
    view.size = (8, 5)
    text = oldcad.FORMATS["dxf"].write(drawing, version="r12")[0].decode().split("MVIEW")[2].split()
    assert float(text[text.index("1040") + 1]) == pytest.approx(1)
