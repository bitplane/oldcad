"""CAD-M files, against the numbers that were typed when they were drawn."""

import math
from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadm
from oldcad.formats.cadm.document import CUT, Document, Polygon
from oldcad.model.drawing import Object
from oldcad.model.shapes import Colour, Line, Pen
from oldcad.shared import c64, raster
from tests.pictures import wrong_pixels

MINE = Path(__file__).parents[1] / "data" / "cad-m-c64"
FILES = sorted(MINE.rglob("*.seq"))
TRIANGLE = [(-4000, -2000), (4000, -2000), (0, 4000)]
COLOURS = [c64.COLOURS[number] for number in (1, 7, 10)]


def read(name):
    return oldcad.read(MINE / f"{name}.seq")


def corners(name):
    return [item.shapes[0].points for item in read(name).objects]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["cadm"]]
    drawing = cadm.read(data)
    assert not drawing.notes and not drawing.problem and drawing.up == "y"
    assert cadm.write(drawing) == (data, [])


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("tri", TRIANGLE),
        ("tri-z", [(-4000, -2000, 0), (4000, -2000, 0), (0, 4000, 3000)]),
        ("line2", [(-4000, 0), (4000, 0)]),
        ("fine/point", [(2000, 1000, 500)]),
        ("fine/line-z", [(0, 0, -4000), (0, 0, 4000)]),
        ("fine/line-3d", [(-3000, -2000, -1000), (1000, 2000, 3000)]),
        ("fine/odd", [(1234, -5678, 4321), (-8191, 255, -256), (4095, 127, -129)]),
        ("fine/limits", [(-8448, -8448, -8448), (8448, -8448, -8448), (8448, 8448, 8448), (-8448, 8448, 8448)]),
        ("fine/tiny", [(0, 0), (1, 0), (0, 1)]),
        ("fine/range67584", TRIANGLE),
        ("fine/drag", [(6000, -1000, 2000), (2000, 5000, 2000), (-2000, -1000, 2000)]),
    ],
)
def test_places(name, points):
    assert corners(name) == [points]


@pytest.mark.parametrize(
    ("name", "sizes"),
    [
        ("fine/pts17", [16, 1]),
        ("fine/pts33", [16, 16, 1]),
        ("fine/prism", [3, 4, 4, 4, 3]),
        ("fine/cyl", [16, *[4] * 16, 16]),
        ("fine/empty", []),
    ],
)
def test_how_many_corners(name, sizes):
    assert sorted(map(len, corners(name))) == sorted(sizes)


def test_many():
    assert len(read("fine/many").objects) == 144


def test_colours():
    found = [item.shapes[0].pen.colour.rgb for item in read("fine/three-cols").objects]
    assert found == COLOURS
    assert read("fine/newcol-bg").paper == c64.COLOURS[13]
    assert read("tri").paper == c64.COLOURS[0]


def test_backs_are_dotted():
    assert read("tri").objects[0].drawn is None
    assert any(read("abface").objects[0].drawn[0].pen.dots)
    assert read("face2b").objects[0].drawn is None


def test_texts():
    source = read("fine/notes2").source
    first, second = "LINE ONE: 0123456789 .,:;!?()+-*/=<>#%&", "LINE TWO ABCDEFGHIJKLMNOPQRSTUVWXYZ $@"
    assert source.text == f"{first}\n{second}"
    assert read("fine/longname").source.name == "ABCDEFGHIJKLMNOP"


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_arrows(path):
    """The way that a polygon faces, worked out again from its corners. The program doesn't know it for some odd ones."""
    if path.stem in ("bowtie", "tiny", "warped"):
        return
    for polygon in Document.parse(path.read_bytes()).polygons:
        made = Polygon.made(polygon.points, polygon.colour)
        ways = [[a - b for a, b in zip(one.tip, one.base, strict=True)] for one in (polygon, made)]
        assert math.dist(*ways) < 20


def test_damaged():
    data = (MINE / "tank.seq").read_bytes()
    whole = cadm.read(data)
    for size in range(107, len(data), 97):
        with pytest.raises(FormatError):
            cadm.read(data[:size])
        found = cadm.read(data[:size], tolerant=True)
        assert found.problem == CUT
        assert [item.shapes for item in found.objects] == [item.shapes for item in whole.objects[: len(found.objects)]]
        assert cadm.write(found)[0] == data[:size]
    assert len(found.objects) > 45


def test_other_files():
    data = bytearray((MINE / "tri.seq").read_bytes())
    for place, value in ((0, 4), (20, 0x20), (97, 16), (101, 7), (102, 4), (103, 0), (106, 2)):
        other = bytearray(data)
        other[place] = value
        assert not cadm.accepts(bytes(other))
    assert not cadm.accepts(bytes(data[:100]))


def test_one_change_leaves_the_rest_alone():
    drawing = read("tank")
    before = [item.source for item in drawing.objects]
    line = drawing.objects[3].shapes[0]
    drawing.objects[3].shapes = [replace(line, points=[(x + 100, y, z) for x, y, z in line.points])]
    drawing.objects.append(
        Object(99, "new", 0, 1, [Line([(0, 0, 0), (500, 0, 9)], Pen(colour=Colour(rgb=COLOURS[1])))])
    )
    data, _ = cadm.write(drawing)
    after = cadm.read(data)
    assert after.source.header[:106] == drawing.source.header[:106]
    kept = [polygon for polygon in after.source.polygons if polygon in before]
    assert len(kept) == len(before) - 1 and len(after.objects) == len(before) + 1
    new = next(item for item in after.objects if item.shapes[0].points == [(0, 0, 0), (500, 0, 9)])
    assert new.shapes[0].pen.colour.rgb == COLOURS[1]


def test_the_colours_of_a_new_file():
    colours = [c64.COLOURS[number] for number in (5, 5, 5, 14, 14, 2, 8)]
    lines = [Line([(0, 10 * row), (99, 10 * row)], Pen(colour=Colour(rgb=rgb))) for row, rgb in enumerate(colours)]
    drawing = read("tri")
    drawing.source, drawing.program = None, ""
    drawing.objects = [Object(number, "line", 0, None, [line]) for number, line in enumerate(lines, 1)]
    data, notes = cadm.write(drawing)
    found = {item.shapes[0].pen.colour.rgb for item in cadm.read(data).objects}
    assert found == {c64.COLOURS[number] for number in (5, 14, 2)}
    assert any("only 3 colours" in note.text for note in notes)


@pytest.mark.parametrize("name", ["polys", "groups", "edited"])
def test_what_the_program_saved_again(name):
    """It opened these files of ours and saved them under another name, and nothing else changed."""
    ours, its = (Document.parse((MINE / "written" / f"{name}{more}.seq").read_bytes()) for more in ("", "-again"))
    assert ours.polygons == its.polygons and ours.header[17:] == its.header[17:]


@pytest.mark.parametrize("name", ["polys", "groups", "edited"])
def test_matches_the_screen(name, monkeypatch):
    """Its dots are higher than they're wide, as they were on a television."""
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    size, scale, (x, y) = (320, 175), (0.0096, 0.0068), (158.5, 88.5)
    with Image.open(MINE / "written" / "screen" / f"{name}.png") as picture:
        theirs = picture.convert("RGB").crop((32, 35, 352, 210))
    drawing = read(f"written/{name}")
    frame = raster.frame(drawing)
    frame.box = -x / scale[0], (y - size[1]) / scale[1], (size[0] - x) / scale[0], y / scale[1]
    ours = raster.render(drawing, size, scale, 1 / scale[1], frame)
    lines = [
        ImageChops.difference(picture, Image.new("RGB", size, drawing.paper))
        .convert("L")
        .point(lambda light: 255 * (light > 50))
        for picture in (ours, theirs)
    ]
    assert lines[1].getbbox() and wrong_pixels(*lines) <= 1.5
