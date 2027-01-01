"""Giga-CAD files, against the numbers that were typed when they were drawn, and the program's own pictures."""

import math
from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import gigacad
from oldcad.formats.gigacad.document import CUT, DAMAGED, Document
from oldcad.model.drawing import Object
from oldcad.model.shapes import Line, Pen
from oldcad.shared import raster
from tests.pictures import wrong_pixels

MINE = Path(__file__).parents[1] / "data" / "giga-cad"
FILES = sorted(MINE.rglob("*.seq"))
SQUARE = [(-30, 30), (30, 30), (30, -30), (-30, -30)]
near = pytest.approx


def read(name):
    folder, _, name = name.rpartition("/")
    return oldcad.read(MINE / folder / f"{name if name.startswith('ma.') else f'ob.{name}'}.seq")


def corners(name):
    """What's seen of each surface from the front."""
    return [[point[:2] for point in item.shapes[0].points] for item in read(name).objects]


def depths(name):
    return [point[2] if len(point) > 2 else 0 for item in read(name).objects for point in item.shapes[0].points]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["gigacad"]]
    drawing = gigacad.read(data)
    assert not drawing.notes and not drawing.problem and drawing.up == "y"
    assert gigacad.write(drawing) == (data, [])


@pytest.mark.parametrize("path", sorted((MINE.parent / "giga-cad-plus").rglob("*.seq")), ids=lambda path: path.stem)
def test_the_other_giga_cad(path):
    """GIGA-CAD Plus has the same kind of file, with other numbers in it."""
    assert not gigacad.accepts(path.read_bytes())


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("square", SQUARE),
        ("pair1", [(-30, 30), (30, 30), (30, -30)]),
        ("pair2", [(-30, 30), (30, 30), (30, -31)]),
        ("squarey20", [(-30, 50), (30, 50), (30, -10), (-30, -10)]),
        ("fine/move6frac", [(-17.7, 30), (42.3, 30), (42.3, -30), (-17.7, -30)]),
        ("fine/move6big", [(2970, 30), (3030, 30), (3030, -30), (2970, -30)]),
        ("fine/move5neg", [(-30, -2970), (30, -2970), (30, -3030), (-30, -3030)]),
        ("fine/lshape", [(-30, 40), (-10, 40), (-10, -10), (30, -10), (30, -30), (-30, -30)]),
    ],
)
def test_places(name, points):
    (found,) = corners(name)
    assert [value for point in found for value in point] == near([value for point in points for value in point])


@pytest.mark.parametrize(
    ("name", "ends"),
    [("fine/move4", (-40, -40)), ("fine/move4n", (25, 25)), ("cube", (-60, 0)), ("fine/deep7", (-120, 0))],
)
def test_depths(name, ends):
    found = depths(name)
    assert (min(found), max(found)) == ends


@pytest.mark.parametrize(
    ("name", "count"),
    [("cube", 6), ("pyramid", 4), ("fine/rotball", 48), ("fine/rotbig", 288), ("fine/prisml", 8), ("fine/delmac", 1)],
)
def test_how_many_surfaces(name, count):
    assert len(read(name).objects) == count


def test_a_line():
    shape = read("fine/zline").objects[0].shapes[0]
    assert shape.points == [(-6, 0), (24, 0)] and not shape.closed


def test_macros():
    groups = read("fine/mactwo").groups
    assert [(group.name, len(group.members)) for group in groups] == [("AA", 4), ("BB", 3)]
    assert [(group.name, group.members) for group in read("w4").groups] == [("WUERFEL", [1, 2, 3, 4, 5])]
    assert [(group.name, len(group.members)) for group in read("ma.teilfel").groups] == [("TEILFEL", 5)]


def test_rules():
    for name in ("fine/rulemix", "fine/mamix", "fine/ma.mix"):
        assert [surface.rule for surface in read(name).source.surfaces] == [0, 1, 2]


@pytest.mark.parametrize(
    ("name", "picture"), [("w3", "pi.draht"), ("fine/deep7", "fine/pi.deep7")], ids=["draht", "deep7"]
)
def test_matches_its_own_picture(name, picture):
    """A picture that the program saved, which has 8 by 8 dots after each other."""
    data = (MINE / f"{picture}.prg").read_bytes()[2:]
    rows = [data[row // 8 * 320 + row % 8 + column * 8] for row in range(200) for column in range(40)]
    theirs = Image.frombytes("1", (320, 200), bytes(rows)).convert("L")
    theirs = theirs.point(lambda level: 255 - level) if theirs.histogram()[255] < 32000 else theirs
    drawing = read(name)
    frame = raster.frame(drawing)
    frame.box = -160.5, -99.5, 159.5, 100.5
    ours = raster.render(drawing, (320, 200), (1, 1), 1, frame).convert("L")
    assert theirs.histogram()[0] > 200
    assert wrong_pixels(ours.point(lambda level: 255 * (level > 150)), theirs) <= 0.05


def test_damaged():
    data = (MINE / "ob.w4.seq").read_bytes()
    whole = gigacad.read(data)
    for size in range(50, len(data), 11):
        if not gigacad.accepts(data[:size]):
            continue
        with pytest.raises(FormatError):
            gigacad.read(data[:size])
        found = gigacad.read(data[:size], tolerant=True)
        assert found.problem == CUT and gigacad.write(found)[0] == data[:size]
        count = len(found.objects)
        assert [item.shapes for item in found.objects] == [item.shapes for item in whole.objects[:count]]
    assert count == 6


def test_a_damaged_macro():
    data = (MINE / "ma.teilfel.seq").read_bytes()
    found = gigacad.read(data[:100], tolerant=True)
    assert found.problem == CUT and len(found.objects) == 3
    other = bytearray(data)
    other[len(data) - 1 - 26] = 9
    found = gigacad.read(bytes(other), tolerant=True)
    assert found.problem == DAMAGED and len(found.objects) == 4


def test_one_change_leaves_the_rest_alone():
    for name in ("w4", "ma.teilfel"):
        drawing = read(name)
        line = drawing.objects[2].shapes[0]
        drawing.objects[2].shapes = [replace(line, points=[(x + 1, y, z) for x, y, z in line.points])]
        drawing.objects.append(Object(99, "line", 0, 1, [Line([(0, 0, 0), (12.34, 0, 0)], Pen())]))
        data, notes = gigacad.write(drawing)
        assert [note.text for note in notes] == ["Places are at the nearest tenths"]
        after = gigacad.read(data)
        assert after.groups[0].name == drawing.groups[0].name and after.source.number == drawing.source.number
        surfaces = drawing.source.surfaces
        assert [one in after.source.surfaces for one in surfaces] == [place != 2 for place in range(len(surfaces))]
        assert after.objects[-1].shapes[0].points == [(0, 0, 0), (12.3, 0, 0)]


@pytest.mark.parametrize("name", ["tank", "edited"])
def test_what_the_program_saved_again(name):
    """It opened these files of ours and saved them, and nothing changed but some bytes that it doesn't use."""
    ours, its = (Document.parse((MINE / "written" / f"ob.{name}{more}.seq").read_bytes()) for more in ("", "-again"))
    assert ours.surfaces == its.surfaces and ours.names == its.names
    assert all(math.isfinite(value) for surface in ours.surfaces for point in surface.points for value in point)
