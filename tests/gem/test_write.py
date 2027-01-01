"""Drawings that oldcad made or changed, saved for Easy-Draw. SHAPES and LETTERS were also saved again by it."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import gem
from oldcad.formats.gem import tables
from oldcad.formats.gem.document import EFFECTS, LINE_TYPE, NO_LINE, Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Pen, Text
from oldcad.shared import atari

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "easy-draw-atari"
FINE = OURS / "fine"
EVERY = sorted(OURS.rglob("*.GEM"))
BLACK, WHITE = Colour(1, atari.BLACK), Colour(0, atari.WHITE)
near = pytest.approx
# These write the same figures in another way: no round ends on thin lines, or no settings that change nothing,
# or an open line of two points, or one with all its points in the same place.
OTHERWISE = {"PBASE", "LROUND", "LRNDST", "PIXEL", "PLACED", "POLYCLOS", "POLYFILL", "HAPES", "SHAPES", "LETTERS"}


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = gem.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def drawn(document):
    """The calls that draw something."""
    return [(r.call, r.sub, r.points, r.values) for r in document.records if r.call in (6, 9, 11)]


def test_unchanged():
    for path in [*EVERY, DATA / "dynacadd-atari/ferry-bell/BELL.GEM", DATA / "gfa-draft/RECT.GEM"]:
        data, notes = gem.write(oldcad.read(path))
        assert (data, notes) == (path.read_bytes(), []), path


@pytest.mark.parametrize("path", [p for p in EVERY if p.stem not in OTHERWISE], ids=lambda path: path.stem)
def test_a_new_file_has_the_same_figures(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = drawing.source
    after, notes = written(replace(drawing, source=None))
    assert not notes
    assert after.header[8:14] == before.header[8:14]
    for ours, theirs in zip(drawn(after), drawn(before), strict=True):
        assert ours[0] == theirs[0] and (ours[0] != 11 or ours[1] == theirs[1])
        assert ours[3] == theirs[3]
        for one, other in zip(ours[2], theirs[2], strict=True):
            assert one == near(other, abs=1)
    pages = [next((r.values for r in one.records if r.extra == 158), None) for one in (after, before)]
    if pages[1]:
        # How many figures and texts there are, and which page it is.
        assert pages[0][2:5] == pages[1][2:5]


def test_only_what_changed_is_different():
    drawing = oldcad.read(OURS / "EGGLABEL.GEM")
    before = drawn(drawing.source)
    view = drawing.objects[0].view
    drawing.objects.append(model.Object(999, "line", view=view, shapes=[Line([(1, 1), (3, 1)], Pen())]))
    after, notes = written(drawing)
    assert not notes
    assert drawn(after)[:-1] == before
    assert drawn(after)[-1][2] == ((-2730, 3640), (-910, 3640))


def test_shapes():
    drawing = made(
        Arc((2, 2), 1, 0, math.pi / 2, Pen()),
        Area([[(1, 1), (3, 1), (3, 2), (1, 2)]], Fill(BLACK)),
        sheets=[model.Sheet("", (203.2, 254), "mm")],
    )
    document, notes = written(drawing)
    assert not notes
    arc, box = drawn(document)
    assert arc[1:] == (6, ((-1820, 2730), (910, 910)), (0, 900))
    assert box[0:3] == (11, 1, ((-2730, 3640), (-910, 2730)))


def test_a_line_after_a_shape_without_one():
    """Easy-Draw also leaves out the next line, unless the kind of line is there again."""
    box = [(1, 1), (3, 1), (3, 2), (1, 2)]
    drawing = made(Area([box], Fill(BLACK)), Line(box, Pen(), True))
    document, _ = written(drawing)
    place = next(number for number, record in enumerate(document.records) if record.extra == NO_LINE)
    calls = [record.call for record in document.records[place:]]
    assert LINE_TYPE in calls and calls.index(LINE_TYPE) < calls.index(6)


def test_what_easy_draw_saved_again():
    """It cuts the words that don't fit, so they are all still there if there was room."""
    words = [s.text for item in oldcad.read(FINE / "SHAPES.GEM").objects for s in item.shapes if isinstance(s, Text)]
    assert words == ["Swiss ten point", "Dutch 18 italic", "Under 12", "Twenty four"]
    drawing = oldcad.read(FINE / "SHAPES.GEM")
    first = drawing.objects[0].shapes[0]
    assert min(first.boundaries[0]) == near((0.3, 9.2), abs=2e-3)
    assert first.fill.dots == atari.DOTS[2, 3]
    assert drawing.objects[2].shapes[0].fill.colour.rgb == atari.BLACK
    groups = [item for item in drawing.objects if item.children]
    assert [len(item.children) for item in groups] == [3, 2]


def test_texts():
    drawing = made(
        Text((1, 5), "Title", "Dutch", 24 / 72 * tables.CAPITALS, 0.2, underlined=True, pen=Pen()),
        Text((1, 4), "zażółć", "Helvetica", 0.05, 0.03, pen=Pen()),
        sheets=[model.Sheet("", (203.2, 254), "mm")],
    )
    document, notes = written(drawing)
    assert any("letters" in note for note in notes)
    assert [record.values[0] for record in document.records if record.call == 107] == [12, 24, 7]
    assert next(r.values for r in document.records[20:] if r.call == EFFECTS) == (atari.UNDERLINED,)


def test_pages():
    line = Line([(0, 0), (250, 150)], Pen())
    for size, number in (((210, 297), 7), ((279.4, 215.9), 3), ((420, 284), 11)):
        document, _ = written(made(line, unit="mm", sheets=[model.Sheet("", size, "mm")]))
        assert next(r.values[4] for r in document.records if r.extra == 158) == number
    document, notes = written(made(line, unit="m"))
    assert any("on the page" in note for note in notes)
    left, bottom, right, top = document.header[10:14]
    for _, _, points, _ in drawn(document):
        assert all(left <= x <= right and top <= y <= bottom for x, y in points)


@pytest.mark.parametrize("name", ["drafix-atari/GUARD.DWG", "xcad/other/windpump.dxf", "gfa-draft/RECT.GEM"])
def test_drawings_of_other_programs(name):
    document, _ = written(replace(oldcad.read(DATA / name), source=None))
    assert drawn(document) and oldcad.read(DATA / name).objects


def test_nothing_at_all():
    document, _ = written(made())
    assert not drawn(document)
