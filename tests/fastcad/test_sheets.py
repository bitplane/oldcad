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


SHEETS = FINE.parent / "sheets"
LETTER = 215.9, 279.4


def window(name, sheet=0):
    drawing = oldcad.read(SHEETS / f"{name}.fcw")
    assert not {"view-lost", "sheet-lost"} & {note.code for note in drawing.notes}
    (view,) = [view for view in drawing.views.values() if view.size and view.sheet == sheet]
    return drawing, view


def shown(view):
    """The left, bottom, right and top of what a window shows, in the drawing."""
    return tuple(way * size - start for way in (0, 1) for size, start in zip(view.size, view.origin, strict=True))


@pytest.mark.parametrize("name, ratio", [("scale-1to2", 2), ("scale-1to4", 4), ("scale-3to4", 4 / 3)])
def test_a_scale_that_was_typed(name, ratio):
    drawing, view = window(name)
    assert view.open and (view.scale, view.ratio) == pytest.approx((ratio, ratio))
    (left, low), (right, high) = drawing.on(None).extent()
    box = shown(view)
    assert (box[0] + box[2], box[1] + box[3]) == pytest.approx((left + right, low + high))
    assert (view.size[0] * 25.4 / ratio, view.size[1] * 25.4 / ratio) == pytest.approx((161.066, 113.783), abs=0.01)


# What was typed to zoom to, which just fits in the window.
@pytest.mark.parametrize("name, box", [("views-named", (5.5, 2, 8.5, 4.2)), ("views-window", (1.75, 2.75, 4.25, 5.25))])
def test_a_part_of_the_drawing(name, box):
    _, view = window(name)
    found = shown(view)
    assert (found[0] + found[2], found[1] + found[3]) == pytest.approx((box[0] + box[2], box[1] + box[3]))
    spare = [view.size[axis] - (box[axis + 2] - box[axis]) for axis in (0, 1)]
    assert min(spare) == pytest.approx(0, abs=1e-5) and max(spare) > 0


@pytest.mark.parametrize(
    "name, size, box",
    [
        ("paper-landscape", LETTER[::-1], (25.21, 93.52, 226.94, 184.37)),
        ("paper-a4", (209.9, 297), (19.53, 125, 175.81, 246.43)),
        ("views-all", LETTER, (20.13, 117.13, 181.2, 230.91)),
        ("current-dwg", LETTER, (20.13, 117.13, 181.2, 230.91)),
    ],
)
def test_sizes_of_paper(name, size, box):
    drawing, view = window(name)
    assert drawing.sheets[0].size == pytest.approx(size) and view.open
    (frame,) = [item.shapes[0] for item in drawing.objects if item.word == "frame"]
    assert (*frame.points[0], *frame.points[2]) == pytest.approx(box, abs=0.01)


def test_two_sheets():
    drawing = oldcad.read(SHEETS / "two-names.fcw")
    assert [sheet.name for sheet in drawing.sheets] == ["Sheet", "Second"]
    _, second = window("two-names", 1)
    assert second.corner == pytest.approx((20, 20)) and second.open
