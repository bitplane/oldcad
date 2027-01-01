"""Plans that oldcad made or changed, saved for XTrkCad."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import xtrkcad
from oldcad.formats.xtrkcad import document as raw
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "xtrkcad"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix.lower() in (".xtc", ".xti"))
BLACK, WHITE, RED = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0)))
INK = Pen(colour=BLACK)
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    more.setdefault("layers", {0: model.Layer(0, BLACK)})
    return model.Drawing("test", objects, unit, **more)


def written(*shapes, **more):
    data, notes = xtrkcad.write(made(*shapes, **more))
    return xtrkcad.read(data), [note.text for note in notes]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_unchanged(path):
    data = path.read_bytes()
    drawing = xtrkcad.read(data)
    assert xtrkcad.write(drawing) == (data, [])
    assert drawing.source.to_bytes() == data


def test_new_plan_is_laid_out_like_the_program_does():
    """Line by line the same as its own file, other than the date and the titles."""
    line = Line([(10, 10), (30, 20)], INK)
    ours = xtrkcad.write(made(line))[0].split(b"\r\n")
    theirs = (MINE / "fine" / "line-black.xtc").read_bytes().split(b"\r\n")
    assert ours[1:3] == theirs[1:3]
    assert ours[5:] == theirs[5:]
    (arc,) = written(Arc((20, 20), 10, 0, -math.pi / 2, INK))[0].objects
    (drawn,) = oldcad.read(MINE / "fine" / "arc-quarter.xtc").objects
    assert arc.source.parts[0].values == near(drawn.source.parts[0].values, abs=1e-4)


def test_shapes():
    circle = Arc((20, 20), 5, 0, math.tau, Pen(colour=RED))
    words = Text((10, 30), 'Say "é"', "Arial", 0.716, 0.556, pen=INK)
    wide = Line([(1, 1), (9, 1), (9, 5)], Pen(width=0.25, colour=BLACK), True)
    found, notes = written(circle, words, wide)
    assert not notes
    shapes = [shape for item in found.objects for shape in item.shapes]
    assert shapes[0] == circle
    assert (shapes[1].text, shapes[1].height) == ('Say "é"', near(0.716))
    assert shapes[1].position == near((10, 30))
    assert [shape.points for shape in shapes[2:]] == [[(1, 1), (9, 1)], [(9, 1), (9, 5)], [(9, 5), (1, 1)]]
    assert {shape.pen.width for shape in shapes[2:]} == {0.25}


def test_anything_can_be_written():
    dashed = Line([(0, 0), (0, 10)], Pen(dashes=(1, 1), colour=BLACK))
    area = Area([[(20, 0), (30, 0), (30, 10)]], Fill(RED))
    found, notes = written(dashed, area, Ellipse((40, 30), (10, 5), 0.3, 0, math.tau, INK), Marker("note", [(3, 4)]))
    assert sorted(notes) == ["A curve became short lines", "A filled area is only its edges"]
    assert len(found.objects) == 4
    assert len(found.objects[2].shapes) > 20
    assert found.objects[-1].shapes == [Marker("note", [(3, 4)])]


def test_long_line():
    """It's in several objects, as nobody knows how much the program has room for in one."""
    points = [(number / 20, 5 + number % 2) for number in range(1500)]
    found, notes = written(Line(points, INK))
    assert not notes
    assert [len(item.shapes) for item in found.objects] == [600, 600, 299]
    ends = [shape.points for item in found.objects for shape in item.shapes]
    assert [ends[0][0], *(end for _, end in ends)] == points


@pytest.mark.parametrize("name", ["shapes", "bridge", "overpass"])
def test_the_program_kept_it(name):
    """It opened one of our files and saved it again. `bridge` is the creamery with a track less and a line more."""
    ours, theirs = (oldcad.read(MINE / "written" / f"{stem}.xtc") for stem in (name, f"{name}-saved"))
    assert ours.source.room == theirs.source.room
    assert ours.source.mask == theirs.source.mask
    assert len(ours.objects) == len(theirs.objects)
    for one, other in zip(ours.objects, theirs.objects, strict=True):
        assert (one.word, one.layer, one.name) == (other.word, other.layer, other.name)
        for shape, kept in zip(one.picture, other.picture, strict=True):
            if name == "overpass" and not isinstance(shape, Text):
                # It changes a colour to the nearest one that it has.
                shape.pen.colour = kept.pen.colour
            assert shape == kept


@pytest.mark.parametrize(("unit", "size"), [("mm", 5), ("mm", 3000), ("m", 900), ("in", 1e6)])
def test_the_room_fits(unit, size):
    line = Line([(-size, -size), (size, size)], INK)
    found, _ = written(line, unit=unit)
    points = [point for item in found.objects for shape in item.shapes for point in shape.points]
    wide, high = found.source.room
    assert all(0 <= x <= wide and 0 <= y <= high for x, y in points)
    assert wide <= 1300


def test_small_texts_get_bigger():
    found, notes = written(Text((0, 0), "M3", "Arial", 1, 0.8, pen=INK), Line([(0, 0), (20, 0)], INK), unit="mm")
    assert any("times bigger" in note for note in notes)
    assert found.objects[0].source["size"] >= 6


def test_white_on_black():
    """The program's paper is white."""
    found, _ = written(Line([(5, 5), (40, 40)], Pen(colour=WHITE)), paper=(0, 0, 0), layers={0: model.Layer(0, WHITE)})
    assert found.objects[0].shapes[0].pen.colour.rgb == (0, 0, 0)
    assert raster.draw(found, (200, 200))[0].convert("L").getextrema()[0] < 100


def test_layers():
    line = Line([(0, 0), (9, 9)], INK)
    layers = {number: model.Layer(number, BLACK, visible=number > 0) for number in range(3)}
    drawing = made(line, line, layers=layers)
    drawing.objects[1].layer = 2
    found = xtrkcad.read(xtrkcad.write(drawing)[0])
    assert [item.layer for item in found.objects] == [0, 2]
    assert [found.layers[number].visible for number in (0, 1)] == [False, True]
    assert found.source.current == 1  # as the program shows the one that it draws on


def test_changed_plan():
    """Tracks that haven't changed stay tracks, and their ends are free where a neighbour has gone."""
    drawing = oldcad.read(MINE / "CREAMERY.XTC")
    before = {item.id: item.source for item in drawing.objects}
    gone = drawing.objects.pop(4)
    drawing.objects[0].layer = 1
    drawing.objects.append(model.Object(99, "line", 1, shapes=[Line([(1, 1), (9, 1)], INK)]))
    data, notes = xtrkcad.write(drawing)
    assert not notes
    found = {item.id: item for item in xtrkcad.read(data).objects}
    assert gone.id not in {item for item in found if found[item].word != "line"}
    assert found[1].layer == 1 and found[1].source.parts == before[1].parts
    assert found[6].source.lines == before[6].lines
    ends = [part.kind for part in found[3].source.parts[:3]]
    assert ends == [raw.JOINED, raw.END, raw.JOINED]
    assert found[3].source.ends == before[3].ends


def test_changed_track_is_lines():
    drawing = oldcad.read(MINE / "SPLIT.xtc")
    drawing.objects[0].shapes[0].points[0] = (1, 1)
    data, notes = xtrkcad.write(drawing)
    assert "A track that was changed is only lines now" in [note.text for note in notes]
    (track,) = (item for item in xtrkcad.read(data).objects if item.word == "track")
    assert track.source.of(raw.JOINED) == []


def test_export_stays_one():
    drawing = oldcad.read(MINE / "SIDING.xti")
    drawing.objects.append(model.Object(99, "line", 0, shapes=[Line([(1, 1), (9, 1)], INK)]))
    data, _ = xtrkcad.write(drawing)
    assert b"ROOMSIZE" not in data
    assert len(xtrkcad.read(data).objects) == len(drawing.objects)


@pytest.mark.parametrize("name", ["winrail/OVERPASS.RAL", "xcad/lines.xdr", "epanet-2"])
def test_from_other_programs(name):
    path = DATA / name
    if path.is_dir():
        path = next(one for one in sorted(path.rglob("*.net")))
    drawing = oldcad.read(path)
    found = xtrkcad.read(xtrkcad.write(drawing)[0])
    assert found.objects
    assert raster.draw(found, (300, 300))[0].convert("L").getextrema()[0] < 200


def test_a_library_becomes_a_plan():
    drawing = oldcad.read(MINE / "CUSTOM.xtp")
    data, _ = xtrkcad.write(drawing)
    again = xtrkcad.read(data)
    assert data.startswith(b"#XTrkCad Version")
    assert not again.source.library
    assert len(again.objects) >= 3
