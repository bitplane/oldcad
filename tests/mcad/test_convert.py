"""mCAD's files as general drawings. The numbers were clicked in the program, or are in its own plots."""

import itertools
import math
import random
import re
import tracemalloc
from collections import Counter
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import mcad
from oldcad.formats.mcad import document, tables
from oldcad.formats.mcad.document import Document
from oldcad.model.shapes import Line, Marker
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "mcad-amiga"
FINE = OURS / "fine"
PARTS = OURS / "box-and-circle", OURS / "vane" / "strap-holes"
DRAWINGS = sorted(path for path in OURS.rglob("*.cad") if path.stat().st_size)
# The other plot is of a line in the middle of a bigger view.
PLOTTED = [*sorted(FINE.glob("*.plt")), OURS / "vane" / "VANE.plt"]
near = pytest.approx


def close(points):
    return [near(point, abs=0.001) for point in points]


def objects(name):
    return oldcad.read(FINE / f"{name}.cad").objects


def lines(name):
    return [shape for item in objects(name) for shape in item.shapes]


def corners(line):
    """Every point of a line, with the first at the end too if it's closed."""
    return [*line.points, line.points[0]] if line.closed else line.points


def plotted(path):
    """The lines in one of the program's plots, as (pen, style, points)."""
    found, pen, style, start = [], 0, 0, None
    for command in path.read_bytes().decode("latin-1").split(";"):
        name, numbers = command.strip()[:2], [int(value) for value in re.findall(r"\d+", command)]
        if name == "SP" and numbers:
            pen = numbers[0]
        elif name == "LT":
            style = numbers[0] if numbers else 0
        elif name == "PU" and numbers:
            start = tuple(numbers)
        elif name == "PD":
            found.append((pen, style, [start, *zip(numbers[::2], numbers[1::2], strict=True)]))
    return found


@pytest.mark.parametrize("path", PLOTTED, ids=lambda path: path.stem)
def test_everything_is_where_the_program_plots_it(path):
    """A plot is in 10000 steps each way, with the drawing in the middle, and has the pens in turn."""
    drawing = oldcad.read(path.with_suffix(".cad"))
    ours = [found.shape for found in drawing.walk()]
    xs, ys = zip(*(point for line in ours for point in line.points), strict=True)
    wide, tall = max(xs) - min(xs), max(ys) - min(ys)
    across = min(9330 / wide, 7045 / (tall or 1e-9))
    middle, size = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2), (across, across * 1.419)
    theirs = plotted(path)
    ours.sort(key=lambda line: line.pen.colour.number)
    assert len(ours) == len(theirs)
    for line, (pen, style, points) in zip(ours, theirs, strict=True):
        assert (line.pen.colour.number, line.pen.dots) == (pen, tables.STYLES[style])
        places = [
            tuple(5000 + (value - centre) * step for value, centre, step in zip(point, middle, size, strict=True))
            for point in corners(line)
        ]
        # The program leaves out a step that's too short to see.
        places = [
            place for number, place in enumerate(places) if not number or math.dist(place, places[number - 1]) > 1
        ]
        assert len(points) >= len(places)
        for place in places:
            assert min(math.dist(place, point) for point in points) < 6


def test_lines():
    assert [corners(line) for line in lines("LINE")] == [close([(200, 400), (600, 400)])]
    assert [corners(line) for line in lines("LINEREV")] == [close([(600, 400), (200, 400)])]
    assert lines("OPEN")[0].points == close([(200, 300), (400, 500), (600, 300)])
    assert not lines("OPEN")[0].closed
    assert lines("CLOSED")[0] == Line(lines("OPEN")[0].points, lines("OPEN")[0].pen, True)
    assert lines("BOX")[0].points == close([(200, 200), (200, 500), (600, 500), (600, 200)])
    assert lines("NEG")[0].points == close([(-600, -400), (-200, -200), (200, -400)])
    assert lines("THREE")[1].points == close([(600, 400), (800, 400)])


@pytest.mark.parametrize(
    ("name", "centre", "radius", "sweep"),
    [
        ("CIRCSML", (400, 400), 41, 360),
        ("CIRCBIG", (500, 400), 303, 360),
        ("ARC90", (400, 400), 201, 90),
        ("ARC90CW", (400, 400), 201, -90),
        ("ARC180", (400, 400), 201, 180),
        ("ARC270", (400, 400), 201, 270),
    ],
)
def test_circles_are_short_lines(name, centre, radius, sweep):
    """The clicks for these weren't on the grid, so they're a bit away."""
    points = corners(lines(name)[0])
    middle = tuple(sum(values) / 36 for values in zip(*points[:36], strict=True)) if sweep == 360 else (399.06, 399.26)
    assert middle == near(centre, abs=3)
    assert all(math.dist(point, middle) == near(radius, abs=1.5) for point in points)
    angles = [math.degrees(math.atan2(y - middle[1], x - middle[0])) for x, y in points]
    turned = sum((after - before + 180) % 360 - 180 for before, after in itertools.pairwise(angles))
    assert turned == near(sweep, abs=1)


def test_pens_and_styles():
    pens = [line.pen.colour for line in lines("PENS")]
    assert [pen.number for pen in pens] == list(range(16))
    assert [pen.rgb for pen in pens] == list(tables.PENS)
    assert pens[0].rgb == oldcad.read(FINE / "PENS.cad").paper  # so it can't be seen
    assert [line.pen.dots for line in lines("LTYPES")] == list(tables.STYLES)
    assert (lines("PEN3")[0].pen.colour.number, lines("LINE")[0].pen.colour.number) == (3, 4)


def test_groups():
    (group,) = objects("GRPSTYLE")
    assert (group.word, [child.shapes[0].pen.dots for child in group.children]) == ("group", [(4, 4)] * 2)
    assert [item.word for item in objects("UNGROUP")] == ["line", "line"]
    group, alone = objects("GRP13")
    assert [child.shapes[0].points[0] for child in group.children] == close([(200, 200), (200, 600)])
    assert alone.shapes[0].points[0] == near((600, 400), abs=0.001)


def test_the_vane():
    drawing = oldcad.read(OURS / "vane" / "VANE.cad")
    kinds = Counter((found.shape.pen.colour.number, found.shape.closed) for found in drawing.walk())
    assert (kinds[4, True], sum(count for (pen, _), count in kinds.items() if pen == 5)) == (5, 93)
    xs, ys = zip(*next(drawing.walk()).shape.points, strict=True)
    assert (min(xs), min(ys), max(xs), max(ys)) == near((140, 220, 740, 540), abs=0.001)


@pytest.mark.parametrize("path", [*DRAWINGS, *PARTS], ids=lambda path: path.name)
def test_all_of_its_files_are_known(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["mcad"]]
    drawing = oldcad.read(path)
    assert (drawing.unit, drawing.problem, drawing.notes) == ("", "", [])
    assert mcad.write(drawing) == (data, [])


def test_other_files_are_not():
    """The text that IntroCAD's own converter makes is in this format, and mCAD opens it."""
    taken = []
    for path in DATA.rglob("*"):
        if path.is_file() and not path.is_relative_to(OURS):
            with path.open("rb") as file:
                if mcad.accepts(file.read(50000)):
                    taken.append(path.relative_to(DATA))
    assert {(path.parts[0], path.suffix) for path in taken} <= {("introcad", ".txt"), ("introcad", ".in")}


@pytest.mark.parametrize(
    "data",
    [
        b"",
        b"\n\n",
        b"1 2\n3 4\n",
        b"1 2\n3 4\n\n*C 4\n",
        b"1,2\n3,4\n*C 4\n",
        b"1 2 3\n*L 1\n\n",
        b"*C 4\n1 2\n",
        b"1 2\n*C\n",
        b"1 2\n*C 4\n*C 5\n",
        b"1 2\n*C 4x\n",
        b"POINTS\n1 2\n*C 4\n",
        b"1 2" + b" " * 9999 + b"\n*C 4\n",
        b"0" * 99999,
    ],
)
def test_text_that_is_something_else(data):
    assert not mcad.accepts(data)


def test_an_empty_drawing():
    """It's a file with nothing in it, which nobody can tell from any other."""
    data = (FINE / "EMPTY.cad").read_bytes()
    assert (data, mcad.read(data).objects) == (b"", [])
    with pytest.raises(FormatError):
        oldcad.read(data)


def test_a_file_written_by_hand():
    """This is how the program's manual says to do it, and the rest is what it made of a file with odd things in it."""
    data = b"""\
100 100     This is a box..
100 200
200 200
200 100
100 100
*>          The object above this mark is in a group with the object below it.
*C 4        The object above is in color 4
*L 2        The object above is to be rendered in line type 2

125 150     This is a line..
175 150
*C 5

Words are passed over
-.5 9.00000e2
200 -50.
*C 20
0 -90
*D 3
*C 6
words end it too
0 0
5 0
"""
    drawing = oldcad.read(data)
    group, odd, plain = drawing.objects
    box, line = (child.shapes[0] for child in group.children)
    assert (box.points, box.closed) == ([(100, 100), (100, 200), (200, 200), (200, 100)], True)
    assert (box.pen.dots, box.pen.colour.number) == ((4, 4), 4)
    assert (line.points, line.pen.colour.number) == ([(125, 150), (175, 150)], 5)
    # Points go on until something ends them, and the last of the settings counts.
    assert (odd.shapes[0].points, odd.shapes[0].pen.colour.number) == ([(-0.5, 900), (200, -50), (0, -90)], 6)
    assert (plain.shapes[0].points, plain.shapes[0].pen.colour.number) == ([(0, 0), (5, 0)], 4)
    assert mcad.write(drawing) == (data, [])


def test_what_the_program_does_with_odd_numbers():
    drawing = mcad.read(b"0 0\n1 1\n*L 9\n*C 20\n\n5 5\n*C 3\n\n0 0\n1 0\n*>\n*C 1\n\n")
    first, point, last = drawing.objects
    assert (first.shapes[0].pen.colour.number, first.shapes[0].pen.dots) == (4, ())
    assert point.shapes == [Marker("point", [(5, 5)])]  # which it doesn't show
    assert last.word == "line"
    assert [note.text for note in drawing.notes] == ["A line has a style that mCAD doesn't have"]


def test_damaged_files():
    whole = (FINE / "THREE.cad").read_bytes()
    for data, count in ((whole[:-20], 3), (whole.replace(b"*C 4", b"\0\xff", 1), 3), (whole + b"9e99 1\n", 3)):
        with pytest.raises(FormatError):
            mcad.read(data)
        drawing = mcad.read(data, tolerant=True)
        assert drawing.problem and len(drawing.objects) == count


def test_files_that_have_been_through_a_lot():
    chance = random.Random("mcad")
    whole = (OURS / "vane" / "VANE.cad").read_bytes()
    drawn = 0
    for _ in range(60):
        copy = bytearray(whole[: chance.randrange(len(whole))] or b"1")
        for _ in range(chance.choice((0, 5, 50))):
            copy[chance.randrange(len(copy))] = chance.choice((10, 32, 42, chance.randrange(256)))
        drawing = mcad.read(bytes(copy), tolerant=True)
        raster.draw(drawing, size=(64, 64))
        mcad.write(drawing)
        drawn += bool(drawing.objects)
    assert drawn > 50


def test_big_files(monkeypatch):
    monkeypatch.setattr(document, "MOST_DATA", 1000)
    with pytest.raises(FormatError, match="too many"):
        mcad.read(b"1 2\n" * 1001 + b"*C 4\n")
    tracemalloc.start()
    data = b"1 2\n*C 4\n" + b"\n" * 1000000 + b"0 0\n"
    assert len(Document.parse(data).records) == 2
    assert tracemalloc.get_traced_memory()[1] < 1e7
    tracemalloc.stop()
