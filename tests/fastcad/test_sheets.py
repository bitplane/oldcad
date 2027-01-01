"""The sheets for printing of FastCAD, against the numbers and the pictures of its own window for them."""

from pathlib import Path

import pytest

import oldcad
from oldcad.formats.fastcad import document as raw
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Arc, Line, Pen, Text
from oldcad.shared.sheets import one

FINE = Path(__file__).parents[1] / "data" / "fastcad-32" / "fine"
NEAR = 0.7  # millimetres, which is a pixel of the pictures
BOXES = [(20.13, 117.13, 181.196, 230.913), (22.817, 15.394, 165.761, 105.082)]
# From the pictures: where the lower line starts and ends, in millimetres from the left and bottom of the window.
LINES = [((6, 0), (155.5, 21)), ((23.6, 12), (107.2, 24))]


def on_paper(drawing):
    """Where each straight line in a window is."""
    for found in drawing.walk():
        view = drawing.views[found.view]
        if view.size and isinstance(found.shape, Line):
            yield (
                found.view,
                [
                    tuple(
                        (at + start) * 25.4 / view.scale + edge for at, start, edge in zip(p, view.origin, view.corner)
                    )
                    for p in found.shape.points
                ],
            )


@pytest.mark.parametrize("name, count", [("paper1", 1), ("paper2", 2)])
def test_a_sheet(name, count):
    drawing = oldcad.read(FINE / f"{name}.fcw")
    (sheet,) = drawing.sheets
    assert (sheet.name, sheet.size, sheet.unit) == ("Sheet", (215.9, 279.4), "mm")
    assert drawing.front is None and not drawing.notes
    shown = drawing.on(sheet)
    (frames,) = [item for item in drawing.objects if item.word == "frame"]
    for frame, box in zip(frames.shapes, BOXES, strict=False):
        assert (*frame.points[0], *frame.points[2]) == pytest.approx(box, abs=1e-3)
    assert len(frames.shapes) == count
    lines = {}
    for view, points in on_paper(shown):
        lines.setdefault(view, points)
    for points, box, wanted in zip(lines.values(), BOXES, LINES, strict=False):
        for point, there in zip(points, wanted, strict=True):
            assert (point[0] - box[0], point[1] - box[1]) == pytest.approx(there, abs=NEAR)
    assert len(lines) == count


def test_without_the_file_that_it_shows():
    drawing = oldcad.read((FINE / "paper1.fcw").read_bytes())
    assert [note.code for note in drawing.notes] == ["view-lost"]
    assert [type(found) for found in drawing.on(0).find()] == [Line]
    assert list(drawing.find(Arc))


def test_another_file_is_shown_as_it_is():
    """The same sheet with something else in the file."""
    other = Drawing(unit="in")
    other.add(Line([(0, 0), (4, 2)], Pen()), layer=other.layer("Mine", (255, 0, 0)))
    bolt = other.symbol("Bolt", Line([(0, 0), (1, 1)], Pen()))
    other.copy(bolt, (2, 0))
    data = oldcad.dumps(other, "fastcad")
    drawing = oldcad.read(
        (FINE / "paper1.fcw").read_bytes(), beside=lambda name: data if name == "EXPORT.FCW" else None
    )
    shown = one(drawing.on(0))
    assert len(list(shown.find(Line))) == 3 and not list(shown.find(Text))
    assert "Mine" in {layer.name for layer in drawing.layers.values()}
    assert len(list(drawing.find(Text))) == 1


@pytest.mark.parametrize("name", ["paper1", "paper2"])
def test_writing(name):
    drawing = oldcad.read(FINE / f"{name}.fcw")
    writer = oldcad.FORMATS["fastcad"]
    data = (FINE / f"{name}.fcw").read_bytes()
    assert writer.write(drawing) == (data, [])
    drawing.add(Line([(0, 0), (9, 9)], Pen()))
    after, notes = writer.write(drawing)
    assert "sheet-lost" not in {note.code for note in notes}
    kept = [[item for item in raw.Document.parse(one).entities if item.kind == raw.ASSEMBLY] for one in (data, after)]
    assert kept[0][0].body == kept[1][0].body
    drawing.sheets[0].size = (100, 100)
    _, notes = writer.write(drawing)
    assert "sheet-lost" in {note.code for note in notes}


def test_sheets_from_elsewhere():
    drawing = Drawing(unit="mm")
    drawing.add(Line([(0, 0), (90, 90)], Pen()))
    drawing.add_view(drawing.add_sheet("A4", (297, 210)), scale=2)
    after = oldcad.read(oldcad.dumps(drawing.on(None), "fastcad"))
    assert not after.sheets and after.extent()[1] == pytest.approx((90, 90))
