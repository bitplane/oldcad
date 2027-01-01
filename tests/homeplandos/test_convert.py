"""Home Plan 3.1's files as general drawings. The places were typed into the program, and are in the READMEs."""

import math
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import homeplan, homeplandos
from oldcad.formats.homeplandos import document as raw
from oldcad.formats.homeplandos import figures, letters
from oldcad.formats.homeplandos.convert import INK, PAPER
from oldcad.formats.homeplandos.document import Document, Record
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Lines, Reference, Text

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "home-plan-dos"
FILES = sorted(OURS.rglob("*.pln"))
START = 319, -234  # where most drawings start, in inches
near = pytest.approx


def path_of(name):
    return next(folder / f"{name}.pln" for folder in (OURS, OURS / "fine") if (folder / f"{name}.pln").exists())


def read(name):
    return oldcad.read(path_of(name))


def shapes(name):
    return [shape for item in read(name).objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def plan(*records, step=1, metric=False):
    return homeplandos.read(
        Document(Document.new(step, metric).header, list(records), Record.made(raw.END).data).to_bytes()
    )


def words(drawing):
    """Every text that's shown, in order."""
    return [found.shape.text for found in drawing.walk() if isinstance(found.shape, Text)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem, drawing.notes) == ("Home Plan", "", [])
    assert homeplandos.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["homeplandos"]]
    assert not any(item.kind == "unknown" for item in drawing.objects)


def test_the_two_programs_refuse_each_other():
    for path in sorted((DATA / "home-plan-pro").rglob("*.pln")):
        assert not homeplandos.accepts(path.read_bytes())
    for path in FILES:
        assert not homeplan.accepts(path.read_bytes())


def test_lines():
    line = only("linediag")
    assert line.points == [START, (START[0] + 96, START[1] + 72)]
    assert (line.pen.weight, line.pen.dots) == (1, ())
    assert only("line2").pen.weight == 3
    assert only("line3").pen.dots
    drawing = read("line1")
    assert (drawing.unit, drawing.paper, drawing.rgb(line.pen.colour, 1)) == ("in", PAPER, INK)


def test_what_was_erased_is_the_colour_of_the_paper():
    _, erased = shapes("erase")
    assert ([x for x, _ in erased.points], erased.pen.colour.rgb) == ([343, 379], PAPER)
    _, area = shapes("delarea")
    assert (area.boundaries[0][0], area.boundaries[0][2]) == ((343, -222), (379, -246))
    assert area.fill.colour.rgb == PAPER


def test_sizes_of_plan_and_units():
    for name, long in (("size2", 16), ("size13", 24), ("sizemax", 8 * 29)):
        (x, _), (right, _) = only(name).points
        assert right - x == long * 12
    drawing = read("mline")
    (x, _), (right, _) = drawing.objects[0].shapes[0].points
    assert (drawing.unit, right - x) == ("mm", 2400)
    outer, inner = shapes("mrect")
    assert math.dist(*outer.points[:2]) == 2400
    assert math.dist(*outer.points[1:3]) == 1200
    assert math.dist(*inner.points[:2]) == 2400 - 2 * 4 * 25


def test_round_things():
    circle = only("circle")
    assert (type(circle), circle.centre, circle.radius) == (Arc, START, 36)
    assert [curve.radius for curve in shapes("circt8")] == [36, 28]
    oval = only("oval")
    assert (type(oval), oval.radii) == (Ellipse, (48, 24))


@pytest.mark.parametrize(
    ("name", "ends", "rim"),
    [
        ("arcthk", [(319, -234), (415, -234)], (367, -218)),
        ("arcvert", [(319, -270), (319, -198)], None),
        ("arcdeep", [(319, -234), (415, -234)], (367, -158)),
        ("arcneg", [(319, -18), (415, -18)], None),
    ],
)
def test_arcs_end_where_they_were_drawn(name, ends, rim):
    """Which is to within the whole degrees that the program keeps. The tops are from its pictures."""
    arc = only(name)
    x, y = arc.centre

    def at(angle):
        return x + arc.radius * math.cos(angle), y + arc.radius * math.sin(angle)

    found = sorted((at(arc.start), at(arc.end)), key=lambda point: (round(point[0] / 9), point[1]))
    for one, other in zip(found, ends, strict=True):
        assert math.dist(one, other) < 2.5
    if rim:
        assert math.dist(at((arc.start + arc.end) / 2), rim) < 2


def test_framing():
    """Studs are two inches wide, and every 16 or 24 inches."""
    for name, apart in (("frame16", 16), ("frame24", 24)):
        box, studs = shapes(name)
        xs = sorted(line[0][0] - 319 for line in studs.lines)
        expected = {place + side for place in range(0, 96, apart) for side in (0, 2)} | {94}
        assert xs == sorted(expected - {0})
        assert {y for line in studs.lines for _, y in line} == {-234, -282}
        assert box.closed


def test_walls_and_the_doors_in_them():
    walls = [item.trade for item in read("wallbox").objects]
    assert [wall.thickness for wall in walls] == [4] * 4
    assert [round(wall.length) for wall in walls] == [94, 68, 92, 70]
    *walls, bottom, left = [item.trade for item in read("all").objects[:4]]
    (door,) = bottom.openings
    assert (door.kind, door.width) == ("door", 36)
    assert not any(wall.openings for wall in (*walls, left))


def test_doors():
    """Each goes from its hinge to the way that it's named for."""
    ways = {"l": (-1, 0), "r": (1, 0), "u": (0, 1), "d": (0, -1)}
    for name in ("doorlu", "doorld", "doorur", "doorul", "doordr", "doordl"):
        along, away = (ways[letter] for letter in name[-2:])
        item = read(name).objects[0]
        opened, _, shut, *_ = item.shapes
        assert opened.points == [START, (START[0] + 36 * away[0], START[1] + 36 * away[1])]
        assert shut.points == [START, (START[0] + 36 * along[0], START[1] + 36 * along[1])]
        assert words(read(name)) == ["3'"]


def test_dimensions():
    numbers = {"dim": "8'", "dimrev": "8'", "dimodd": "7' 5\"", "dimvert": "6'", "metrdim": "1600"}
    for name, number in numbers.items():
        assert (type(only(name)), words(read(name))) == (Dimension, [number])
    scow = [text for item in read("scow").objects if item.kind == "dimension" for text in item.drawn[1:]]
    assert [text.text for text in scow] == ["39'", "27'", "2'", '6"', "2'", '6"']


def test_labels_at_other_sizes():
    """As the program showed them, for plans that oldcad made."""
    line, door = (20, 40, 120, 40), (60, 400, 60, 364)
    level, upright = Record.made(raw.DIMENSION, line), Record.made(raw.DIMENSION, (20, 40, 20, 73))
    opened = Record.made(raw.DOOR, door, b"5")
    assert words(plan(level, opened)) == ["8' 4\"", "3'"]
    assert words(plan(level, opened, step=2)) == ["16' 8\"", "6'"]
    assert words(plan(level, opened, step=3)) == ["25'"]
    assert words(plan(level, upright, opened, metric=True)) == ["2500", "825", "900"]
    assert words(plan(Record.made(raw.DIMENSION, (20, 40, 50, 40)))) == ["2'6\""]
    short = Record.made(raw.DOOR, (60, 400, 60, 377), b"5")
    assert (words(plan(short)), words(plan(short, step=2))) == ([], ["3'10\""])


def test_texts():
    assert only("textlong").text == "ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789 abcdefghijklmnopqrstuvwxyz +++++"
    assert only("textsym").text == "#1 (A/B) 50% & 'x' = 2+3; @*?! [ok]"
    assert len(shapes("textnone")) == 1
    for path in (path for path in FILES if path.parent.name != "written"):
        # The program puts the length of a text in the file, and that's from its own letters.
        for record in Document.parse(path.read_bytes()).records:
            if record.kind == raw.TEXT:
                x, _, right, _ = record.numbers
                assert abs(right - x) == near(letters.width(record.words.decode()), abs=len(record.words) * 0.12)


def test_figures():
    drawing = read("figall")
    assert [item.name for item in drawing.objects] == list(figures.NAMES)
    assert len(drawing.symbols) == 21
    sizes = {name: only(name).place.scale[0] for name in ("figbig", "figsmall", "sizefig")}
    assert sizes == near({"figbig": 1.5, "figsmall": 0.7, "sizefig": 1.2})
    # A sofa's back is at the top, then on the right, at the bottom and on the left.
    for name, way in (("sofa", (0, 1)), ("sofarot", (1, 0)), ("figturn2", (0, -1)), ("figturn3", (-1, 0))):
        sofa = only(name)
        assert isinstance(sofa, Reference)
        back = sofa.place.point((0, 1))
        assert [round(a - b) for a, b in zip(back, sofa.place.origin, strict=False)] == list(way)


def test_damaged_files():
    data = path_of("scow").read_bytes()
    for size in (*range(0, 300, 7), len(data) - 83, len(data) - 1):
        with pytest.raises(FormatError):
            oldcad.read(data[:size])
    cut = oldcad.read(data[:-100], tolerant=True)
    assert (len(cut.objects), cut.problem) == (25, "The file is cut short")
    drawing = oldcad.read(data[:83] + b"\x20" + data[84:], tolerant=True)
    assert "doesn't know" in drawing.problem
    assert drawing.notes


@pytest.mark.parametrize("name", ["scow", "all", "figall", "wallbox", "doorlu", "frame16", "mrect"])
def test_wrong_bytes(name):
    """Whatever is in the records, it's read and drawn."""
    data = path_of(name).read_bytes()
    for place in range(83, len(data) - 83):
        if data[place] or place % 83 < 12 and not place % 5:
            for value in (0, 127, 255):
                drawing = homeplandos.read(data[:place] + bytes((value,)) + data[place + 1 :], tolerant=True)
                if place % 11 == 0:
                    list(drawing.walk())


def test_much_framing_is_cut_off():
    wide = Record.made(raw.FRAMING, (-32768, 0, 32767, 9), b"16")
    tracemalloc.start()
    drawing = plan(*[wide] * 200)
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert [note.text for note in drawing.notes] == ["Some framing has too many lines to show"]
    assert most < 200_000_000
    assert (
        sum(len(shape.lines) for item in drawing.objects for shape in item.shapes if isinstance(shape, Lines)) <= 200000
    )


def test_plans_without_a_mark():
    """Those from before version 3 have nothing in the header but their size, so the rest has to be right."""
    data = path_of("scow").read_bytes()
    old = data[:9] + bytes(74) + data[83:]
    assert oldcad.identify(old) == [oldcad.FORMATS["homeplandos"]]
    assert len(oldcad.read(old).objects) == 26
    for wrong in (old[:-83], old[:-1], old + b"\0", old[:83] + b"\x20" + old[84:], bytes(166), old[:83]):
        assert not homeplandos.accepts(wrong)


def test_colours_of_what_is_drawn():
    kinds = {type(found.shape) for path in FILES for found in oldcad.read(path).walk()}
    assert kinds == {Line, Lines, Arc, Ellipse, Area, Text}
