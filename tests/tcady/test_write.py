"""Drawings that oldcad made or changed, saved for T-CAD-Y. The program opened and saved some of them again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import tcady
from oldcad.formats.tcady.convert import BLACK, EDGE, TALL, WHITE, point_of
from oldcad.formats.tcady.document import SHEET, Polygon, parse
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Pen, Place, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "t-cad-y-atari"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in (".TEX", ".PEX", ".POL", ".MAT"))
INK = Colour(rgb=(0, 0, 0))
PAPER = Colour(rgb=(255, 255, 255))
PEN = Pen(colour=INK)


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing, version=None):
    data, notes = tcady.write(drawing, version)
    assert oldcad.identify(data) == [oldcad.FORMATS["tcady"]]
    return parse(data), [note.text for note in notes]


def box(x, y, width, height):
    return [(x, y), (x + width, y), (x + width, y + height), (x, y + height)]


def ink(picture):
    """The black pixels, without the edge of the sheet."""
    found = {(x, y) for y, row in enumerate(picture.rows) for x in range(picture.width) if row[x] == BLACK}
    return found - EDGE if picture.is_sheet else found


def extent(dots):
    xs, ys = zip(*dots, strict=True)
    return max(xs) - min(xs), max(ys) - min(ys)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_what_has_not_changed_is_the_same(path):
    assert tcady.write(oldcad.read(path)) == (path.read_bytes(), [])


@pytest.mark.parametrize("name", ["fine/EVERY.TEX", "fine/BOXG91.TEX", "fine/FILLWEAV.TEX", "WALL.TEX", "DOOR.PEX"])
def test_drawing_it_again_gives_the_same_pixels(name):
    drawing = oldcad.read(DATA / name)
    for item in drawing.objects:
        item.kind = "changed"
    assert tcady.write(drawing) == ((DATA / name).read_bytes(), [])


def test_moving_something_and_leaving_something_out():
    drawing = oldcad.read(DATA / "fine/COPIED.TEX")
    left, right = sorted(drawing.objects[1:], key=lambda item: item.shapes[0].boundaries[0][0][0])
    drawing.objects.remove(right)
    left.place = Place((200, 0, 0))
    after, notes = written(drawing)
    assert not notes
    assert ink(after) == ink(parse((DATA / "fine/MOVED.TEX").read_bytes()))


def test_a_changed_part_keeps_its_size():
    drawing = oldcad.read(DATA / "fine/PARTBOX.PEX")
    drawing.objects.append(model.Object(50, "", shapes=[Line([(0, 0.5), (140, 0.5)], PEN)]))
    after, _ = written(drawing)
    assert (after.width, after.height) == (141, 50)
    assert set(after.rows[-1][:141]) == {BLACK}


def test_a_polygon():
    drawing = oldcad.read(DATA / "fine/POLY5.POL")
    corners = [(101, 49), (201, 49), (201, 99)]
    drawing.objects[0].shapes[0].points = list(map(point_of, corners))
    data, notes = tcady.write(drawing)
    assert not notes
    # The same as the program saved for these corners, but for where the right button was pressed.
    theirs = parse((DATA / "fine/POLY3.POL").read_bytes())
    ours = parse(data)
    assert isinstance(ours, Polygon)
    assert (ours.number, ours.corners, len(ours.entries)) == (theirs.number, theirs.corners, len(theirs.entries))


def test_a_polygon_with_more_in_it_is_a_sheet():
    drawing = oldcad.read(DATA / "fine/POLY5.POL")
    drawing.objects.append(model.Object(2, "", shapes=[Line([(0, 0), (40, 40)], PEN)]))
    after, _ = written(drawing)
    assert after.is_sheet


def test_a_list_of_materials_becomes_a_sheet():
    drawing = oldcad.read(DATA / "GLASS.MAT")
    del drawing.objects[1]
    after, notes = written(drawing)
    assert after.is_sheet and "A table became lines and text" in notes


def test_the_scale_of_a_grid():
    """Ten feet are 120 columns on the grid that it starts with, and here they go on a finer one."""
    after, notes = written(made(Line(box(0, 0, 120, 30 * TALL), PEN, True)))
    assert extent(ink(after)) == (480, 120)
    assert notes == ["Its sizes are right if GRID is set to 11.0*08.0 before it's loaded"]
    after, notes = written(made(Line(box(0, 0, 3048, 2272), PEN, True), unit="mm"))
    assert extent(ink(after)) == (360, pytest.approx(120, abs=1))
    assert notes == ["Its sizes are right if GRID is set to 4.60*3.30 (after mm) before it's loaded"]


@pytest.mark.parametrize("size", [0.01, 1e5])
def test_what_no_grid_is_for_is_made_to_fit(size):
    after, notes = written(made(Line(box(0, 0, size, size / 2), PEN, True)))
    assert 250 < extent(ink(after))[0] <= 540
    assert any("made to fit" in note for note in notes)


def test_a_part_is_only_as_big_as_what_is_in_it():
    after, _ = written(made(Line(box(0, 0, 120, 30 * TALL), PEN, True)), "part")
    assert (after.width, after.height) == (483, 123)


def test_a_circle_is_as_high_as_it_looks():
    after, _ = written(made(Arc((0, 0), 100, 0, math.tau, PEN)))
    across, up = extent(ink(after))
    assert across / up == pytest.approx(TALL, rel=0.02)


def test_a_white_line_on_black_paper():
    after, _ = written(made(Line([(0, 0), (100, 50)], Pen(colour=PAPER)), paper=(0, 0, 0)))
    assert len(ink(after)) > 200


def test_a_white_area_hides_what_is_behind_it():
    after, _ = written(made(Area([box(0, 0, 200, 200)], Fill(INK)), Area([box(50, 50, 100, 100)], Fill(PAPER))))
    assert after.rows[SHEET[1] // 2][SHEET[0] // 2] == WHITE
    across, up = extent(ink(after))
    assert len(ink(after)) == pytest.approx(0.75 * across * up, rel=0.02)


def test_greys_are_as_dark_as_they_were():
    def share(level):
        after, _ = written(made(Area([box(0, 0, 200, 200)], Fill(Colour(rgb=(level,) * 3)))))
        dots = ink(after)
        across, up = extent(dots)
        return len(dots) / ((across + 1) * (up + 1))

    assert share(0) == 1
    assert share(128) == pytest.approx(0.5, abs=0.02)
    assert share(64) == pytest.approx(0.75, abs=0.02)
    assert share(250) > 0.15


def test_thin_things_do_not_get_lost():
    shapes = Area([box(0, 0, 500, 0.01)], Fill(INK)), Area([[(0, 100), (500, 200), (500, 200.1)]], Fill(INK))
    after, _ = written(made(*shapes))
    assert len({x for x, _ in ink(after)}) >= 249


def test_dashes_widths_and_text():
    shapes = (
        Line([(0, 0), (200, 0)], Pen(colour=INK, dashes=(20, 10))),
        Line([(0, 50), (200, 50)], Pen(colour=INK, width=10)),
        Text((0, 80), "Gate", "", 20, 12, pen=PEN),
    )
    after, _ = written(made(*shapes))
    rows = {}
    for x, y in ink(after):
        rows.setdefault(y, set()).add(x)
    dashed, full = rows[max(rows)], max(map(len, rows.values()))
    assert len(dashed) == pytest.approx(full * 2 / 3, rel=0.05)
    assert sum(len(row) == full for row in rows.values()) == round(10 * 2 / TALL)


def test_nothing():
    after, notes = written(made())
    empty = parse((DATA / "fine/EMPTY.TEX").read_bytes())
    assert [row[:550] for row in after.rows] == [row[:550] for row in empty.rows]
    assert notes == ["There's nothing in it that can be seen"]


@pytest.mark.parametrize("name", ["supercad/hive.zng", "draftchoice/testsheet.dch", "easymodel/box.emd"])
def test_drawings_from_other_programs(name):
    after, _ = written(oldcad.read(DATA.parent / name))
    assert len(ink(after)) > 500


@pytest.mark.parametrize("path", sorted((DATA / "written").glob("Z*.TEX")), ids=lambda path: path.stem)
def test_it_saved_the_same_pixels(path):
    """A Z before the name is for what the program saved after it opened one of ours."""
    ours, theirs = (parse(file.read_bytes()) for file in (path.with_stem(path.stem[1:]), path))
    assert [row[:550] for row in ours.rows] == [row[:550] for row in theirs.rows]


def test_reading_it_back_shows_something():
    data, _ = tcady.write(replace(made(Line([(0, 0), (100, 50)], PEN))))
    image, _ = raster.draw(oldcad.read(data))
    assert image.convert("L").getextrema()[0] < 50
