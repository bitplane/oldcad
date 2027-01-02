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
        lines = [
            item.shapes[0]
            for item in drawing.objects
            if item.view and drawing.views[item.view].sheet == drawing.sheets.index(sheet)
        ]
        assert len([view for view in drawing.views.values() if view.of_drawing and view.open]) == 3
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
    # There are two windows on the sheet, and both show it.
    assert [text.text for text in oldcad.read(data).find(Text)] == ["Plan"] * 2 and list(
        oldcad.read(data).find(Arc, Line)
    )
    assert "sheet-lost" in {note.code for note in notes}


# Made with the sizes and scales that the README beside them says, in millimetres.
MIDDLE = (22, 22)  # of what there is in the drawing
LARGE, HALF, SECOND = (12.7, 12.7, 284.3, 197.3), (80.6, 58.85, 216.4, 151.15), (222, 20, 282, 80)
SEEN = 1.18  # what perspective does to the scale
WINDOWS = {
    "ps-scale-2": [(LARGE, 2, SEEN, (148.5, 105))],
    "ps-scale-10": [(LARGE, 10, SEEN, (148.5, 105))],
    "ps-scale-10-moved": [(LARGE, 10, SEEN, (198.5, 135))],
    "ps-scale-10-front": [(LARGE, 10, 1, (198.5, 135))],
    "ps-frame-half": [(HALF, 10, SEEN, (173.5, 120))],
    "ps-two-frames": [(HALF, 10, SEEN, (173.5, 120)), (SECOND, 2, 1, (252, 50))],
}


def paper(name):
    drawing = oldcad.read(FINE.parent / "paper" / f"{name}.dcd")
    return drawing, [view for view in drawing.views.values() if view.of_drawing]


def where(view, point):
    """Where a point of the drawing is on the paper."""
    return [(at + start) / view.scale + edge for at, start, edge in zip(point, view.origin, view.corner, strict=True)]


@pytest.mark.parametrize("name", WINDOWS)
def test_what_windows_show(name):
    drawing, views = paper(name)
    (sheet,) = drawing.sheets
    assert sheet.unit == "mm" and sheet.size == pytest.approx((297, 210))
    assert not {"view-lost", "view-changed"} & {note.code for note in drawing.notes}
    for view, (box, ratio, bigger, middle) in zip(views, WINDOWS[name], strict=True):
        assert view.open and view.unit == "mm"
        assert (*view.corner, *(a + b / view.scale for a, b in zip(view.corner, view.size))) == pytest.approx(box)
        assert (view.ratio, view.scale) == pytest.approx((ratio, ratio / bigger))
        assert where(view, MIDDLE) == pytest.approx(middle)


def test_a_window_that_fits_the_drawing():
    _, (view,) = paper("ps-fit")
    assert where(view, (22, 7))[1] == pytest.approx(12.7) and where(view, (22, 37))[1] == pytest.approx(197.3)


def test_a_window_from_a_corner():
    """Its long side goes down to the right, as the picture shows."""
    _, (view,) = paper("ps-scale-10-iso")
    left, right = (where(view, view.turn.point((x, 7, 0))[:2]) for x in (4, 35))
    assert right[0] - left[0] == pytest.approx(3.1 * 0.7071, abs=1e-3)
    assert left[1] - right[1] == pytest.approx(3.1 * 0.7071 * 0.57735, abs=1e-3)


def test_what_is_on_the_paper_itself():
    drawing, _ = paper("ps-no-outline")
    (words,) = drawing.find(Text)
    assert words.text == "PAPER SHEET 7" and words.position[:2] == pytest.approx((140, 170))
    lines = [shape for item in drawing.objects if item.view for shape in item.shapes if isinstance(shape, Line)]
    frame, line = sorted(lines, key=lambda line: not line.closed)
    assert [point[:2] for point in line.points] == [pytest.approx((30, 170)), pytest.approx((110, 185))]
    assert frame.points[0][:2] == pytest.approx(HALF[:2])
