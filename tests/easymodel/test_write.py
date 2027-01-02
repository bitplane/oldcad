"""Models that oldcad made or changed, saved for Easymodel."""

import math
import sys
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import easymodel
from oldcad.formats.easymodel.convert import PAPER
from oldcad.formats.easymodel.document import NO_LIGHT, NORMAL, Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Pen, Place, Text
from oldcad.model.solids import Extrusion, Mesh, Turned
from oldcad.shared import raster, strips
from oldcad.shared.simplify import NO_UNIT

DATA = Path(__file__).parents[1] / "data" / "easymodel"
MODELS = sorted(path for path in DATA.rglob("*") if path.suffix in (".emd", ".obq"))
RED, BLUE = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 0, 255))
near = pytest.approx


def made(*shapes, **more):
    objects = [model.Object(number, "", shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, "mm", **more)


def written(drawing):
    data, notes = easymodel.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["easymodel"]]
    return Document.parse(data), [note.text for note in notes if note.text != NO_UNIT]


def square(x, y, size):
    return [(x, y), (x + size, y), (x + size, y + size), (x, y + size)]


def covered(faces):
    """How much of the front view some faces take up, if none of them overlap."""
    total = 0
    for (ax, ay, _), (bx, by, _), (cx, cy, _) in (face.corners for face in faces):
        total += ((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) / 2
    return total


@pytest.mark.parametrize("path", MODELS, ids=lambda path: path.stem)
def test_what_has_not_changed_is_the_same(path):
    assert easymodel.write(oldcad.read(path)) == (path.read_bytes(), [])


def test_something_that_moves_keeps_its_pictures():
    drawing = oldcad.read(DATA / "fine" / "TWOTEXB.emd")
    before = Document.parse((DATA / "fine" / "TWOTEXB.emd").read_bytes())
    drawing.objects[0].place = Place((10, -20, 5))
    drawing.objects[1].shapes[0].fill = replace(drawing.objects[1].shapes[0].fill, colour=BLUE, shine=0.7)
    after, notes = written(drawing)
    assert not notes
    assert after.pictures == before.pictures
    for old, new in zip(before.faces[:12], after.faces[:12], strict=True):
        moved = [near((x + 10, y + 20, z + 5)) for x, y, z in old.corners]
        assert replace(new, corners=old.corners) == old and new.corners == moved
    for old, new in zip(before.faces[12:], after.faces[12:], strict=True):
        assert new == replace(old, colour=BLUE.rgb, light=NORMAL)
    assert after.records[0].least == near((330, 320, 335))
    assert after.records[1] == before.records[1]


def test_taking_an_object_out():
    """It's what the program does too."""
    drawing = oldcad.read(DATA / "fine" / "OBJ3.emd")
    del drawing.objects[0]
    after, notes = written(drawing)
    theirs = Document.parse((DATA / "fine" / "OBJDEL.emd").read_bytes())
    assert not notes
    assert [replace(face, selected=0) for face in after.faces] == [replace(face, selected=0) for face in theirs.faces]
    assert [(one.first, one.last, one.least) for one in after.records] == [
        (one.first, one.last, one.least) for one in theirs.records
    ]


def test_an_object_saved_by_itself_stays_one():
    drawing = oldcad.read(DATA / "fine" / "TWOOBJ.obq")
    del drawing.objects[1]
    after, _ = written(drawing)
    assert after.alone and len(after.faces) == 12


def test_a_box_is_like_the_programs_own():
    """Its faces look outwards too, whichever way they were."""
    theirs = Document.parse((DATA / "fine" / "BLUEBOX.emd").read_bytes())
    for height in (40, -40):
        outline = Line([(0, 0), (160, 0), (160, 60), (0, 60)], Pen(), True)
        box = Extrusion(outline, (0, 0, height), None, Fill(BLUE))
        after, notes = written(made(box))
        assert notes == ["A solid became a mesh"]
        (record,) = after.records
        assert (record.first, record.last, record.words[:18]) == (0, 11, theirs.records[0].words[:18])
        assert [b - a for a, b in zip(record.least, record.most, strict=True)] == near([160, 60, 40])
        assert covered([face for face in after.faces if {corner[2] for corner in face.corners} == {390}]) == near(9600)
        assert after.faces[0].colour == (0, 0, 255)


@pytest.mark.parametrize("other", range(6))
@pytest.mark.parametrize("way", [1, -1])
def test_a_side_in_another_colour_looks_outwards(way, other):
    corners = [(x, y, z) for z in (0, 10) for y in (0, 10) for x in (0, 10)]
    sides = [[0, 2, 3, 1], [4, 5, 7, 6], [0, 1, 5, 4], [2, 6, 7, 3], [0, 4, 6, 2], [1, 3, 7, 5]]
    sides = [side[::way] for side in sides]
    rest = [side for number, side in enumerate(sides) if number != other]
    drawing = made()
    drawing.objects = [
        model.Object(
            1, "", shapes=[Mesh(corners, rest, fill=Fill(RED)), Mesh(corners, [sides[other]], fill=Fill(BLUE))]
        )
    ]
    (plain, _), (after, _) = written(made(Mesh(corners, sides, fill=Fill(RED)))), written(drawing)
    found = [strips.volume([face.corners for face in document.faces]) for document in (plain, after)]
    assert len({face.colour for face in after.faces}) == 2 and found[0] and found[1] == near(found[0])


def test_flat_things():
    """Each is nearer than what it covers, and the light doesn't change their colours."""
    hole = Area([square(0, 0, 100), square(20, 20, 30)], Fill(BLUE))
    disc = Area([Arc((120, 50), 40, 0, math.tau, Pen())], Fill(RED))
    after, notes = written(made(hole, disc, Line([(0, 120), (200, 120)], Pen(colour=BLUE, width=6))))
    groups = [after.faces[one.first : one.last + 1] for one in after.records]
    assert [covered(group) for group in groups] == near([10000 - 900, math.pi * 1600, 1200], rel=2e-3)
    heights = [{corner[2] for face in group for corner in face.corners} for group in groups]
    assert heights == [{370}, {371}, {370}]
    assert {face.light for face in after.faces} == {NO_LIGHT}
    assert notes == ["A curve became short lines", "A line became a thin strip"]


def test_an_area_that_crosses_itself():
    """The middle of a star is a hole, as its edge has gone round that twice."""
    turns = [4 * math.pi * turn / 5 for turn in range(5)]
    after, _ = written(
        made(Area([[(50 + 50 * math.sin(turn), 50 + 50 * math.cos(turn)) for turn in turns]], Fill(RED)))
    )
    # Each of its points is a triangle on one side of the middle, which is a small pentagon.
    short = 50 * math.cos(math.radians(72))
    side = 2 * short * math.tan(math.radians(36))
    assert covered(after.faces) == near(5 * side * (50 - short) / 2 * 1, rel=0.01)


def test_lines():
    dashed = Line([(0, 0), (120, 0)], Pen(dashes=(20, 10), colour=RED))
    assert covered(written(made(dashed))[0].faces) == near(80)
    closed = Line(square(0, 0, 100), Pen(3), True)
    assert covered(written(made(closed))[0].faces) == near(4 * 100 * 3)
    dot = Line([(5, 5), (5, 5)], Pen())
    assert written(made(dot, closed))[0].records[0].last == 1


def test_wires_in_space():
    """They can be seen from every side."""
    cube = Extrusion(Line(square(0, 0, 100), Pen(), True), (0, 0, 100), Pen(colour=RED))
    after, notes = written(made(cube))
    assert len(after.faces) == 12 * 6
    assert notes == ["A solid became a mesh", "A line became a thin rod"]
    upright = after.faces[-6:]
    assert all(
        max(values) - min(values) >= 0.7 for values in zip(*(c for f in upright for c in f.corners), strict=True)
    )


@pytest.mark.parametrize(("size", "note"), [(4, "60 times bigger"), (270, ""), (100, ""), (70000, "300 times smaller")])
def test_it_fits_in_the_views(size, note):
    after, notes = written(made(Area([square(1e5, 1e5, size)], Fill(RED))))
    (record,) = after.records
    assert record.middle == near((450, 370, 370), abs=0.01)
    assert 60 <= record.most[0] - record.least[0] <= 300
    assert note in " ".join(notes) and bool(note) == bool(notes)


def test_a_white_line_on_black_paper():
    line = Line([(0, 0), (100, 50)], Pen(3, colour=Colour(rgb=(255, 255, 255))))
    data, _ = easymodel.write(made(line, paper=(0, 0, 0)))
    picture, _ = raster.draw(easymodel.read(data), size=(200, 200))
    assert picture.getpixel((0, 0)) == PAPER
    assert picture.getpixel((picture.width // 2, picture.height // 2)) == (255, 255, 255)


def test_text():
    after, notes = written(made(Text((0, 0), "HÉ", "", 70, 40, pen=Pen(colour=RED))))
    assert notes == [
        "Some of the letters became the nearest ones that there are lines for",
        "A text became thin strips in the shape of its letters",
        "A line became a thin strip",
    ]
    assert after.records[0].most[1] - after.records[0].least[1] == near(70, abs=1.5)


def test_a_group_is_one_object():
    parts = [model.Object(number, "", shapes=[Area([square(number * 50, 0, 20)], Fill(RED))]) for number in (2, 3)]
    after, _ = written(model.Drawing("test", [model.Object(1, "group", children=parts)], "mm"))
    assert [(one.first, one.last) for one in after.records] == [(0, 3)]


def test_faces_with_many_corners():
    ring = Turned(Arc((180, 0), 15, 0, math.tau, Pen()), (100, 0), (0, 1, 0), pen=None, fill=Fill(RED))
    after, _ = written(made(ring))
    assert all(len(face.corners) == 3 for face in after.faces)
    bent = [(0, 0, 0), (100, 0, 0), (100, 100, 0), (50, 20, 0), (0, 100, 0)]
    after, _ = written(made(Mesh([(x, y, x) for x, y, _ in bent], [[0, 1, 2, 3, 4]], None, Fill(RED))))
    assert len(after.faces) == 3 and abs(covered(after.faces)) == near(10000 - 4000)


def test_too_much(monkeypatch):
    monkeypatch.setattr(sys.modules["oldcad.formats.easymodel.write"], "MOST_FACES", 3)
    areas = [Area([square(number * 50, 0, 20)], Fill(RED)) for number in range(2)]
    with pytest.raises(FormatError, match="tried with 3 triangles"):
        easymodel.write(made(*areas))


def test_an_empty_drawing():
    data, notes = easymodel.write(made())
    assert Document.parse(data).faces == []
    assert [note.text for note in notes] == ["There's nothing in it that can be seen"]


@pytest.mark.parametrize("name", ["xcad/windpump.xdr", "draftchoice/wagon.dch", "designcad/solids.dxf"])
def test_drawings_from_other_programs(name):
    data, _ = easymodel.write(oldcad.read(DATA.parent / name))
    picture, _ = raster.draw(easymodel.read(data), size=(300, 200))
    assert len(picture.getcolors(1 << 16)) > 3
