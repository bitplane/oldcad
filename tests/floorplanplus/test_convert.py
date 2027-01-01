"""FloorPlan Plus's files as general drawings. The numbers were typed into the program, or are in its own DXF files."""

import itertools
import math
import random
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import floorplanplus
from oldcad.formats.floorplanplus import document as raw
from oldcad.formats.floorplanplus import labels
from oldcad.formats.floorplanplus.document import Document
from oldcad.model.buildings import Opening, Swing, Wall
from oldcad.model.shapes import Area, Dimension, Line, Lines, Reference, Text
from oldcad.shared import curves, raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "floorplan-plus"
FINE = OURS / "fine"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix.lower() == ".fp2")
LEVELS = "Only the first level shows"
near = pytest.approx


def read(name):
    return oldcad.read(FINE / f"{name}.fp2")


def shapes(name):
    return [shape for item in read(name).objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def box(points):
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.unit, drawing.problem) == ("FloorPlan Plus", "in", "")
    assert [note.text.startswith(LEVELS) for note in drawing.notes] == [True] * (len(drawing.layers) > 1)
    assert floorplanplus.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["floorplanplus"]]


# Against the DXFs that the program made. They only have one level, and start at the upper left corner.


def seen(drawing, objects, symbols=True):
    """Everything in some objects, with the copies of symbols where they go."""
    known = {symbol.id: symbol for symbol in drawing.symbols}
    for item in objects:
        for shape in item.picture:
            if isinstance(shape, Reference):
                yield from (curves.moved(part, shape.place, 0) for part in seen(drawing, [known[shape.target]]))
            else:
                yield shape


def lines_of(shape):
    match shape:
        case Line():
            return list(itertools.pairwise([*shape.points, *shape.points[:1]] if shape.closed else shape.points))
        case Lines():
            return [pair for line in shape.lines for pair in itertools.pairwise(line)]
        case Area():
            return [pair for edge in shape.boundaries for pair in itertools.pairwise([*edge, edge[0]])]
    return []


def from_line(point, line):
    (x, y), (right, top) = line
    across, up = right - x, top - y
    size = across * across + up * up
    share = ((point[0] - x) * across + (point[1] - y) * up) / size if size else 0
    share = max(0, min(1, share))
    return math.hypot(point[0] - x - share * across, point[1] - y - share * up)


def furthest(ours, theirs):
    """How far a place on one of our lines is from all of theirs at most."""
    places = [(a[0] + (b[0] - a[0]) * step / 8, a[1] + (b[1] - a[1]) * step / 8) for a, b in ours for step in range(9)]
    return max((min(from_line(place, line) for line in theirs) for place in places), default=0)


@pytest.mark.parametrize(
    "path",
    [path for path in FILES if path.stem != "many-lines" and not path.stem.endswith("-saved")],
    ids=lambda path: path.stem,
)
def test_the_same_as_its_dxf(path):
    drawing = oldcad.read(path)
    other = oldcad.read(
        next(path.with_suffix(ending) for ending in (".dxf", ".DXF") if path.with_suffix(ending).exists())
    )
    size = 1000 / 25.4 if path.stem == "metric-dimension" else 1
    first = min(drawing.layers)
    # Its walls don't have holes, so those are compared by themselves.
    plain = [item for item in drawing.objects if item.layer == first]
    mine, theirs = list(seen(drawing, plain)), list(seen(other, other.objects))
    ours = [line for shape in mine for line in lines_of(shape)]
    others = [tuple((x * size, y * size) for x, y, *_ in line) for shape in theirs for line in lines_of(shape)]
    holes = any(item.word in ("door", "window") for item in plain)
    words = [shape for shape in mine if isinstance(shape, Text)], [shape for shape in theirs if isinstance(shape, Text)]
    # The program exports texts in another order than it draws them, and puts two spaces round lengths.
    words = [sorted(some, key=lambda text: (text.text.strip(), round(text.angle % math.tau, 2))) for some in words]
    if size == 1:
        assert [text.text for text in words[0]] == [text.text.strip() for text in words[1]]
    for one, two in zip(*words, strict=True):
        assert math.remainder(one.angle - two.angle, math.tau) == near(0, abs=1e-4)
    if not ours or not others:
        assert not ours and not others
        return
    (left, _, _, top), (x, _, _, y) = (box([point for line in lines for point in line]) for lines in (ours, others))
    inside = [item for item in plain if item.word != "wall"]  # as walls have ends where their holes are
    ours, rest = (
        [tuple((a + x - left, b + y - top) for a, b in line) for line in lines]
        for lines in (ours, [line for shape in seen(drawing, inside) for line in lines_of(shape)])
    )
    assert furthest(rest if holes else ours, others) < 0.02
    if not holes:
        # The line of a metric dimension has a gap for another text.
        assert furthest(others, ours) < (2 if size != 1 else 0.02)


# Against what was typed in, which is in the README.


def test_lines():
    assert only("line-base").points == [(0, 0), (120, 0)]
    assert only("line-diagonal").points == [(0, 0), (120, 60)]
    assert only("line-negative").points == [(-120, -60), (-24, -24)]
    assert only("large-coordinates").points == [(-1236, -696), (1260, 648)]
    assert only("fraction-coordinates").points == [(0.375, -0.75), (13, 5.875)]
    assert only("line-base").pen.colour.rgb == (0, 0, 255)
    assert only("line-red").pen.colour.rgb == (255, 0, 0)
    assert len(shapes("many-lines")) == 256
    colours = shapes("colours-16")
    assert [line.points[0][1] for line in colours] == list(range(180, -1, -12))
    assert [line.pen.colour.number for line in colours] == list(range(16))
    assert len({line.pen.colour.rgb for line in colours}) == 16
    styles = [line.pen.dots for line in shapes("line-styles")]
    assert [bool(dots) for dots in styles] == [False, True, True, True, True, False]
    assert len(set(styles)) == 5


def test_shapes():
    rectangle = only("rect-base")
    assert (box(rectangle.points), rectangle.closed) == ((0, 0, 120, 60), True)
    assert {round(math.dist(point, (0, 0)), 3) for point in only("circle-r72").points} == {72}
    assert box(only("ellipse").points) == near((-120, -48, 120, 48), abs=0.01)
    arc = only("arc-ccw")
    assert (arc.points[0], arc.points[-1], arc.closed) == (near((60, 0)), near((0, 60), abs=1e-4), False)
    assert [len(only(f"polygon-{sides}").points) for sides in (3, 5, 6)] == [3, 5, 6]
    filled = only("filled-triangle")
    assert filled.boundaries == [[(0, 0), (120, 0), (60, 72)]]
    assert filled.fill.colour.rgb == (0, 0, 255) and filled.pen.colour.rgb == (0, 0, 0)
    assert [type(shape) for shape in shapes("fill-styles")] == [Area] * 6 + [Line] + [Area] * 5
    assert [shape.fill.colour.rgb for shape in shapes("order-red-front")] == [(0, 0, 255), (255, 0, 0)]
    assert [shape.fill.colour.rgb for shape in shapes("order-red-sent-back")] == [(255, 0, 0), (0, 0, 255)]


def test_texts():
    plain = only("text")
    # The place in the file is the lower corner of the line, and the letters stand a little above it.
    assert (plain.text, plain.font, plain.angle, plain.position[0]) == ("SAMPLE TEXT", "Arial", 0, 0)
    assert 0 < plain.position[1] < 6 and 14 < plain.height < 16
    assert only("text-size-4ft").height == near(2 * plain.height)
    assert [math.degrees(only(f"text-{angle}deg").angle) for angle in (45, 90)] == near([45, 90])
    assert only("text-times").font == "Times New Roman"
    looks = only("text-bold-italic-underline")
    assert (looks.font, looks.bold, looks.slant > 0, looks.underlined) == ("Arial", True, True, True)
    assert only("text-accents").text == "Café Über 45° ±2"
    assert only("text-long").text == "ABCDEFGHIJ" * 6


def test_dimensions():
    for name, words in (("dim-horizontal", "10'"), ("dim-vertical", "8'"), ("dim-aligned", "10'")):
        (item,) = read(name).objects
        assert isinstance(item.shapes[0], Dimension)
        assert [shape.text for shape in item.drawn if isinstance(shape, Text)] == [words]
    assert read("dim-aligned").objects[0].shapes[0].points == [(0, 0), (96, 72)]


@pytest.mark.parametrize(
    ("inches", "words"),
    [
        (0, "0'"), (0.5, '1/2"'), (1, '1"'), (3.5, '3 1/2"'), (5.657, '5 11/16"'), (11.99, "1'"),
        (14.0625, "1'2 1/16\""), (24.5, "2'1/2\""), (49.25, "4'1 1/4\""), (71.98, "6'"), (100.3, "8'4 5/16\""),
        (118.11, "9'10 1/8\""), (120.96875, "10'1\""), (150.03, "12'6\""),
    ],
)  # fmt: skip
def test_lengths_as_the_program_writes_them(inches, words):
    """All of these are out of DXF files that the program made of dimensions this long."""
    assert labels.length_text(inches) == words


def test_walls():
    (wall,) = read("wall").objects
    assert (wall.word, wall.name) == ("wall", 'Exterior, 6" thick, 16" centers')
    assert wall.trade == Wall((-120, 3), (120, 3), 6, 96, [])
    (below,) = read("wall-flipped").objects
    assert (below.trade.start, below.trade.end) == ((-120, -3), (120, -3))
    wall, door = read("wall-door").objects
    swing = Swing(False, (False,))
    assert door.word == "door" and wall.trade.openings == [Opening("door", 104, 32, 84, 0, "hinged", swing)]
    wall, window = read("wall-window").objects
    assert window.word == "window" and wall.trade.openings == [Opening("window", 90, 60, 48, 36)]
    wall = read("wall-door-window").objects[0]
    assert [hole.along for hole in wall.trade.openings] == [44, 150]
    # There's nothing of the wall where they are.
    pieces = [box(shape.boundaries[0]) for shape in wall.shapes]
    assert [(left, right) for left, _, right, _ in pieces] == [(-120, -76), (-44, 30), (90, 120)]
    room = [item for item in read("wall-room").objects if item.word == "wall"]
    assert [item.trade.length for item in room] == near([240, 144, 240, 144], abs=0.001)


def test_doors_stand_in_their_wall():
    _, door = read("wall-door").objects
    leaf, swing = door.shapes
    left, _, _, top = box(leaf.boundaries[0])
    assert (left, top) == near((-16, 33), abs=0.1)
    assert box(swing.points)[2] == near(16, abs=0.1)
    _, window = read("wall-window").objects
    assert box([point for shape in window.shapes for point in shape.points]) == near((-30, 0, 30, 6), abs=0.01)


def test_other_parts_of_a_house():
    (floor,), (area,) = read("floor").objects, read("area").objects
    assert (floor.word, floor.name, box(floor.shapes[0].boundaries[0])) == ("floor", "Cement slab", (0, 0, 120, 96))
    assert (area.word, area.name, area.shapes[0].boundaries) == ("area", "Carpeting", [[(0, 0), (120, 0), (60, 72)]])
    (wire,), (railing,) = read("wire").objects, read("railing").objects
    assert (wire.name.strip(), railing.name) == ("PVC Pipe", "Standard Railing")
    assert wire.shapes[0].points == railing.shapes[0].points == [(0, 0), (120, 0)]
    outline, lines = shapes("stairs-straight")
    assert box(outline.points) == (0, 0, 168, 36)
    assert len(lines.lines) == 2 + 9  # for 10 steps
    outline = shapes("stairs-straight-moved")[0]
    assert box(outline.points) == near((12, -96, 48, 72), abs=0.01)
    outline, pole, _ = shapes("stairs-spiral-moved")
    assert box(outline.points) == near((-192, -24, -48, 120))
    assert box(pole.points) == near((-123, 45, -117, 51))


def test_symbols():
    drawing = read("symbol-twice")
    (symbol,) = drawing.symbols
    assert (symbol.name, len(symbol.shapes)) == ("Test table", 2)
    assert drawing.objects[0].attributes["part number"].value == "T-1"
    first, second = (item.shapes[0].place for item in drawing.objects)
    assert second.origin[0] - first.origin[0] == 144
    turned = only("symbol-rotated").place
    assert (math.degrees(turned.angle), turned.mirrored) == (near(90), False)
    assert only("symbol-clock-flipped").place.mirrored
    assert len(read("symbol-clock-radio").symbols[0].shapes) == 25


def test_levels():
    drawing = read("two-levels")
    assert [(layer.name, layer.visible) for layer in drawing.layers.values()] == [("Level 1", True), ("Level 2", False)]
    assert [(item.layer, item.shapes[0].points[0]) for item in drawing.objects] == [(1, (0, 0)), (2, (0, 48))]


# Damage.


def small(*records):
    levels = [list(records), *[[] for _ in range(raw.LEVELS - 1)]]
    return Document((FINE / "empty.fp2").read_bytes()[: raw.START], levels).to_bytes()


def record_of(name, place=0):
    return Document.parse((FINE / f"{name}.fp2").read_bytes()).levels[0][place]


def test_a_cut_file():
    data = (FINE / "everything.fp2").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-100])
    drawing = oldcad.read(data[:-100], tolerant=True)
    assert (len(drawing.objects), drawing.problem) == (13, "The file is cut short")
    for size in (0, 10, 31, 40, 1000, raw.START, raw.START + 1, raw.START + 300):
        if len(data[:size]) >= len(raw.MAGIC):
            assert oldcad.read(data[:size], tolerant=True).problem
        assert floorplanplus.accepts(data[:size]) == (size >= len(raw.MAGIC))


def test_impossible_numbers_are_noted():
    wall, line = record_of("wall"), record_of("line-base")
    for value in (math.nan, math.inf, 1e30):
        broken = line.changed((raw.S_POINTS, value))
        drawing = oldcad.read(small(wall, broken, line))
        assert len(drawing.objects) == 2
        assert "impossible" in drawing.notes[0].text
        assert floorplanplus.write(drawing)[0] == small(wall, broken, line)


def test_a_door_without_its_wall():
    drawing = oldcad.read(small(record_of("wall-door", 1)))
    assert not drawing.objects and "impossible" in drawing.notes[0].text


def test_only_its_own_files():
    others = [path for path in DATA.rglob("*") if path.is_file() and OURS not in path.parents]
    assert len(others) > 1000
    for path in others:
        with path.open("rb") as file:
            assert not floorplanplus.accepts(file.read(64)), path


@pytest.mark.parametrize("name", ["everything", "symbol-clock-radio", "wall-door-window", "stairs-spiral", "text"])
def test_random_damage(name):
    data = (FINE / f"{name}.fp2").read_bytes()
    chance = random.Random(name)
    for _ in range(40):
        broken = bytearray(data)
        for _ in range(chance.choice((1, 5, 50))):
            value = chance.choice((0, 1, 127, 128, 255, chance.randrange(256)))
            broken[chance.randrange(raw.START, len(data))] = value
        try:
            drawing = oldcad.read(broken, tolerant=True)
            raster.draw(drawing, (200, 200))
            floorplanplus.write(drawing)
        except FormatError:
            pass


def test_huge_files_stay_small():
    line = record_of("line-base").to_bytes()
    settings = (FINE / "empty.fp2").read_bytes()[: raw.START]
    data = settings + line * (raw.MOST_RECORDS + 1) + bytes(raw.LEVELS - 1) + b"\xff"
    with pytest.raises(FormatError, match="too much"):
        oldcad.read(data)
    symbol = record_of("symbol-own")
    many = small(*[symbol] * 3000)
    tracemalloc.start()
    try:
        drawing = oldcad.read(many)
        assert tracemalloc.get_traced_memory()[1] < 200e6
    finally:
        tracemalloc.stop()
    assert len(drawing.symbols) == 1
