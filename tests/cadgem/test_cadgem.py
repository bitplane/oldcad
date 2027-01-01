"""CAD GEM files, against the numbers that were typed, the program's printed lists and its screen."""

import math
import re
from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadgem
from oldcad.formats.cadgem.convert import CYAN
from oldcad.formats.cadgem.document import Document, Point
from oldcad.model.drawing import Object
from oldcad.model.shapes import Line, Pen
from oldcad.shared import raster

MINE = Path(__file__).parents[1] / "data" / "cad-gem-c64"
FILES = sorted(MINE.rglob("*.seq"))
PICTURES = sorted((MINE / "fine" / "pictures").glob("*.png"))
LISTS = sorted(MINE.rglob("*.list.txt"))
near = pytest.approx


def read(name):
    return oldcad.read(MINE / f"{name}.seq")


def lines(drawing):
    """The ends of each line, as they were typed, with y going down and z away from you."""
    found = [child.shapes[0].points for item in drawing.objects for child in item.children]
    return [[(x, -y, *(-z for z in up)) for x, y, *up in points] for points in found]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["cadgem"]]
    drawing = cadgem.read(data)
    assert not drawing.problem and drawing.up == "y"
    assert cadgem.write(drawing) == (data, [])
    for point in drawing.source.points:
        assert Point.made(point.values).texts == point.texts


@pytest.mark.parametrize(
    ("name", "ends"),
    [
        ("fine/line", [[(-60, -20), (60, 20)]]),
        ("fine/line-z", [[(-60, -20, 0), (60, 20, 30)]]),
        ("fine/line-rev", [[(60, 20), (-60, -20)]]),
        ("fine/axes", [[(0, 0, 0), (60, 0, 0)], [(0, 0, 0), (0, 60, 0)], [(0, 0, 0), (0, 0, 60)]]),
        ("box", [[(40, 20), (140, 20)], [(140, 20), (140, 80)], [(140, 80), (40, 80)], [(40, 80), (40, 20)]]),
    ],
)
def test_places(name, ends):
    assert lines(read(name)) == ends


@pytest.mark.parametrize("path", LISTS, ids=lambda path: path.name.split(".")[0])
def test_the_programs_own_lists(path):
    """Its decimals were cut off, and the points that it has lost are at 0."""
    text = path.read_text("latin-1")
    source = read(f"fine/{path.name.split('.')[0]}").source
    rows = [[float(value) for value in re.findall(r"-?\d*\.\d+|-?\d+", row)] for row in text.splitlines()]
    places = [row[-3:] for row in rows if len(row) == 4]
    assert len(places) >= len(source.points)
    for point, wanted in zip(source.points, places, strict=False):
        assert point.values == near(wanted, abs=1.01e-4)


def test_figures():
    drawing = read("fine/three-sep")
    assert [(item.name, len(item.children)) for item in drawing.objects] == [("AA", 1), ("BB", 3), ("CC", 1)]
    assert read("fine/name-long").objects[0].name == "PART2OF10"
    assert [len(item.children) for item in read("fine/two-one").objects] == [4]


def test_what_the_program_lost():
    (note,) = read("fine/edit-del-point").notes
    assert note.count == 2 and len(lines(read("fine/edit-del-point"))) == 2
    (note,) = read("fine/line-extra").notes
    assert note.count == 1


# One of these shows a message, and the other has lines to a point that the program lost.
@pytest.mark.parametrize(
    "path",
    [path for path in PICTURES if path.stem not in ("edit-del-joined", "edit-del-point")],
    ids=lambda path: path.stem,
)
def test_matches_the_screen(path):
    """With a dot of the screen for each pixel, and as much perspective as the program has."""
    with Image.open(path) as picture:
        theirs = picture.convert("RGB").crop((32, 46, 352, 236))
    drawing = read(f"fine/{path.stem}")
    frame = raster.frame(drawing)
    frame.box = -160.5, -100.5, 159.5, 89.5
    ours = raster.render(drawing, theirs.size, (1, 1), 1, frame)
    one, other = (
        picture.convert("L").point(lambda level, most=most: 255 * (level > most))
        for picture, most in ((ours, 110), (theirs, 130))
    )
    assert other.getbbox()
    for a, b in ((one, other), (other, one)):
        assert ImageChops.subtract(a, b.filter(ImageFilter.MaxFilter(3))).histogram()[255] <= 6


def test_damaged():
    data = (MINE / "tote.seq").read_bytes()
    for size in range(60, len(data), 7):
        if not cadgem.accepts(data[:size]):
            continue
        with pytest.raises(FormatError):
            cadgem.read(data[:size])
        found = cadgem.read(data[:size], tolerant=True)
        assert found.problem and cadgem.write(found)[0] == data[:size]
    assert len(found.objects[0].children) >= 13
    with pytest.raises(FormatError):
        cadgem.read(data.replace(b"-80\r", b"-8x\r", 1))


def test_other_files():
    data = (MINE / "box.seq").read_bytes()
    for old, new in ((b" 4 \r", b"4\r"), (b" 1 \r", b" 99999 \r"), (b" 0 \r 3 \r", b" 9 \r 3 \r")):
        assert not cadgem.accepts(data.replace(old, new, 1))
    assert not cadgem.accepts(data[:10])


def test_one_change_leaves_the_rest_alone():
    drawing = read("two")
    for child in drawing.objects[1].children:
        line = child.shapes[0]
        child.shapes = [replace(line, points=[(x, y - 60, z) for x, y, z in line.points])]
    drawing.objects.append(Object(99, "line", 0, 1, [Line([(0, 0, 0), (1 / 3, 0, 0)], Pen())]))
    data, _ = cadgem.write(drawing)
    after = cadgem.read(data)
    assert [item.name for item in after.objects] == ["BOX", "TRI"]
    assert after.objects[0] == drawing.objects[0]
    assert len(after.objects[1].children) == 4
    assert b"\r .3333\r" in data
    assert {point.colour.rgb for point in after.layers.values()} == {CYAN}


@pytest.mark.parametrize(
    ("value", "text"),
    [(0, " 0"), (-0.0, " 0"), (5, " 5"), (-5.25, "-5.25"), (0.5, " .5"), (1e-5, " 0"), (1234.56789123, " 1234.56789")],
)
def test_numbers(value, text):
    assert Point.made([value]).texts == [text.encode()]


def test_what_the_program_saved_again():
    """It opened this file of ours and saved it, and its BASIC only changed some of the last digits."""
    ours, its = (Document.parse((MINE / "written" / f"edited{more}.seq").read_bytes()) for more in ("", "-again"))
    assert ours.figures == its.figures and ours.lines == its.lines
    for one, other in zip(ours.points, its.points, strict=True):
        assert math.dist(one.values, other.values) < 1e-5


def test_as_much_as_was_tried():
    """The program opened this after another file, so it had 445 points and 238 lines."""
    source = read("written/lines").source
    assert len(source.points) == 400 and len(source.lines) == 200
    assert cadgem.write(replace(oldcad.read(MINE / "written" / "lines.seq"), source=None))[0]
