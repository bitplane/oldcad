"""Home Plan Pro's files as general drawings. The numbers were typed into the program, or are in its own exports."""

import collections
import itertools
import math
import random
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import homeplan
from oldcad.formats.homeplan import document as raw
from oldcad.formats.homeplan.convert import zoom_of
from oldcad.formats.homeplan.document import Document
from oldcad.model.buildings import Wall
from oldcad.model.shapes import Arc, Area, Bezier, Ellipse, Line, Lines, Outline, Reference, Text
from oldcad.shared import curves, raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "home-plan-pro"
FINE = OURS / "fine"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix.lower() in oldcad.FORMATS["homeplan"].extensions)
EXPORTS = [path for path in FILES if path.with_name(f"{path.stem}-2000.dxf").exists() and path.suffix == ".pln"]
# The export of the first is empty, and the others only have figures, which are in files that aren't here.
EXPORTS = [path for path in EXPORTS if path.stem not in ("picture", "figures", "pages")]
FIGURES = "Some figures aren't shown, as they're in the program's own library: "
near = pytest.approx


def at(x, y):
    """A place on the program's rulers, in inches."""
    return near((x + 24, -y - 24), abs=0.02)


def read(name):
    return oldcad.read(next(folder / f"{name}.pln" for folder in (OURS, FINE) if (folder / f"{name}.pln").exists()))


def shapes(name):
    return [shape for item in read(name).objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(path)
    assert (drawing.program, drawing.problem) == ("Home Plan Pro", "")
    figures = any(item.word == "figure" for item in drawing.objects)
    assert [note.text.startswith(FIGURES) for note in drawing.notes] == [True] * figures
    assert homeplan.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["homeplan"]]
    assert not any(item.word == "unknown" for item in drawing.objects)


# Against the DXFs that the program made, which are in dots.


def exported(path):
    """The lines, arcs and texts of a DXF, without a reader for it."""
    lines = [line.strip() for line in path.read_text("cp1252").splitlines()]
    found, inside = [], False
    for code, value in zip(lines[::2], lines[1::2], strict=False):
        if (code, value) == ("2", "ENTITIES"):
            inside = True
        elif inside and code == "0":
            found.append({"0": [value]})
        elif inside:
            found[-1].setdefault(code, []).append(value)
    return found


def exported_lines(entities):
    for item in entities:
        kind = item["0"][0]
        if item.get("62") == ["255"]:
            continue  # white, which is what's behind a door
        numbers = {
            code: [float(value) for value in item[code]] for code in item if code.isdigit() and 10 <= int(code) < 60
        }
        if kind == "LINE":
            yield (numbers["10"][0], numbers["20"][0]), (numbers["11"][0], numbers["21"][0])
        elif kind == "ARC":
            x, y, radius, start, end = (numbers[code][0] for code in ("10", "20", "40", "50", "51"))
            end += 360 * (end < start)
            angles = [math.radians(start + (end - start) * step / 24) for step in range(25)]
            yield from itertools.pairwise((x + radius * math.cos(a), y + radius * math.sin(a)) for a in angles)
        elif kind in ("CIRCLE", "ELLIPSE"):
            x, y, size = (numbers[code][0] for code in ("10", "20", "40"))
            long = size if kind == "CIRCLE" else math.hypot(numbers["11"][0], numbers["21"][0])
            angle = 0 if kind == "CIRCLE" else math.atan2(numbers["21"][0], numbers["11"][0])
            high = size if kind == "CIRCLE" else size * long
            yield from lines_of(Ellipse((x, y), (long, high), angle, 0, math.tau, None))
        elif kind == "LWPOLYLINE":
            points = list(zip(numbers["10"], numbers["20"], strict=True))
            yield from itertools.pairwise(points + points[:1])
        elif kind == "SPLINE":
            yield from lines_of(Bezier(list(zip(numbers["10"], numbers["20"], strict=True)), None))


def lines_of(shape):
    match shape:
        case Line():
            yield from itertools.pairwise([*shape.points, shape.points[0]] if shape.closed else shape.points)
        case Lines():
            for some in shape.lines:
                yield from itertools.pairwise(some)
        case Arc() | Ellipse() | Bezier():
            yield from itertools.pairwise(curves.flatten(shape, 0.01))
        case Area() if shape.pen:
            for edge in shape.boundaries:
                parts = edge.parts if isinstance(edge, Outline) else ()
                for part in parts:
                    yield from lines_of(part)
                if not parts:
                    yield from lines_of(Line(edge, shape.pen, True) if isinstance(edge, list) else edge)


def dots(lines):
    """Places all along some lines."""
    for (x, y), (right, top) in lines:
        count = max(1, round(math.dist((x, y), (right, top)) / 2))
        for step in range(count + 1):
            yield x + (right - x) * step / count, y + (top - y) * step / count


def corner_moves(ours, theirs):
    """How far the drawing went, from its corners."""
    if not ours or not theirs:
        return
    boxes = []
    for lines in (ours, theirs):
        xs, ys = zip(*itertools.chain(*lines), strict=True)
        boxes.append(((min(xs), max(xs)), (min(ys), max(ys))))
    ways = [[round(b - a) for a, b in zip(*sides, strict=True)] for sides in zip(*boxes, strict=True)]
    yield from itertools.product(*ways)


def far_ones(some, others, most=1.6):
    """The places that have none of the others near them."""
    boxes = collections.defaultdict(list)
    for x, y in others:
        boxes[int(x // 2), int(y // 2)].append((x, y))
    around = list(itertools.product((-1, 0, 1), repeat=2))
    return [
        place
        for place in some
        if not any(
            math.dist(place, other) <= most
            for a, b in around
            for other in boxes.get((int(place[0] // 2) + a, int(place[1] // 2) + b), ())
        )
    ]


# How many places on our lines aren't in the export. It leaves out the bricks in a polygon and lines under a hidden area,
# has the white line of `colours` as if it was behind a door, and the other three have lines round some posts and tiles.
EXTRA = {"autodraw": 4, "cabin": 544, "colours": 76, "flat": 273, "hide": 198, "patterns": 2593, "walls": 216}
REACH = 50  # dots, that a figure in these can be from its middle to a corner
MISSING = {"walls": 132}  # the loops of insulation, which are a dot or two away


@pytest.mark.parametrize("path", EXPORTS, ids=lambda path: path.stem)
def test_against_the_export(path):
    drawing = oldcad.read(path)
    scale = (1 / 25 if drawing.unit == "mm" else 1) * 32 / zoom_of(drawing.source)  # dots in a unit
    entities = exported(path.with_name(f"{path.stem}-2000.dxf"))
    theirs, ours, figures = list(exported_lines(entities)), [], []
    for found in drawing.walk():
        if isinstance(found.shape, Reference):
            figures.append(tuple(value * scale for value in found.shape.place.origin[:2]))
            continue
        shape = curves.moved(found.shape, found.place, 0) if found.place else found.shape
        ours += [tuple((x * scale, y * scale) for x, y, *_ in line) for line in lines_of(shape)]
    # The program moved it all to the start of its rulers. How far is what the most lines of the same length agree on.
    moves = collections.Counter(
        (round(c[0] - a[0]), round(c[1] - a[1]))
        for a, b in ours
        for c, d in theirs[:: max(1, len(theirs) // 100)]
        if math.dist((b[0] - a[0], b[1] - a[1]), (d[0] - c[0], d[1] - c[1])) < 1.1
    )
    places, fits = list(dots(theirs)), []
    for across, up in [*(move for move, _ in moves.most_common(20)), *corner_moves(ours, theirs)]:
        moved = [(x + across, y + up) for x, y in dots(ours)]
        lost = far_ones(places, moved), far_ones(moved, places)
        # What's near a figure can be a part of it.
        lost = [[(x - across, y - up) for x, y in some] for some in lost]
        fits.append([sum(all(math.dist(place, at) > REACH for at in figures) for place in some) for some in lost])
    missing, extra = min(fits, key=sum, default=(0, 0))
    assert missing <= MISSING.get(path.stem, 0)
    assert extra <= EXTRA.get(path.stem, 0)
    assert fits or not theirs
    texts = [item["1"][0].partition(";")[2].rpartition("}")[0] for item in entities if item["0"] == ["MTEXT"]]
    mine = [found.shape.text for found in drawing.walk() if isinstance(found.shape, Text)]
    if path.stem == "cabin":
        mine.remove("Washroom")  # which the program left out
    assert sorted(text.strip() for text in mine) == sorted(
        text.removeprefix("\\L").replace("\\P", " ").strip() for text in texts
    )


# Against what was typed in, which is in the README.


def test_lines():
    lines = shapes("lines")
    assert [line.points[0] for line in lines[:7]] == [at(100, 50 + 30 * row) for row in range(7)]
    assert [(line.pen.weight, bool(line.pen.dots)) for line in lines[:7]] == [
        (1, False), (3, False), (5, False), (1, True), (1, True), (1, True), (1, True),
    ]  # fmt: skip
    assert len({line.pen.dots for line in lines}) == 5
    assert lines[7].points == [at(100, 350), at(300, 450)]
    names = [line.pen.colour.rgb for line in shapes("colours")]
    assert names[:4] == [(0, 0, 0), (128, 0, 0), (0, 128, 0), (128, 128, 0)]
    assert names[9] == (255, 0, 0) and names[-1] == (255, 255, 255)


def test_shapes():
    found = shapes("shapes")
    assert found[0].points == [at(50, 20), at(150, 20), at(150, 80), at(50, 80)]
    assert (found[0].closed, found[3].pen.weight, bool(found[7].pen.dots)) == (True, 5, True)
    assert found[4].points == [at(450, 300), at(550, 300), at(550, 380)]
    star = found[-1]
    assert len(star.points) == 32
    assert {round(math.dist(point, (424, -444))) for point in star.points} == {40, 60}


def test_curves():
    ellipse, circle, thick, *arcs = shapes("circles")
    assert (ellipse.centre, ellipse.radii) == (at(100, 80), near((50, 30)))
    assert (circle.centre, circle.radius, thick.pen.weight) == (at(300, 80), 50, 5)
    # From one end to the other, through a third place.
    ends = [((50, 250), (150, 250), (100, 200)), ((250, 250), (350, 250), (300, 300))]
    ends += [((400, 250), (400, 350), (500, 310)), ((50, 350), (150, 400), (60, 400))]
    for arc, (start, end, between) in zip(arcs, ends, strict=True):
        points = curves.flatten(arc, 0.001)
        assert [points[0][:2], points[-1][:2]] == [at(*start), at(*end)]
        near_by = min(math.dist(point[:2], (between[0] + 24, -between[1] - 24)) for point in points)
        assert near_by < 2
    bezier = shapes("curves")[0]
    assert bezier.points == [at(50, 100), at(100, 20), at(230, 180), at(250, 100)]
    turned = shapes("edits")[0]
    assert (turned.radii, round(math.degrees(turned.angle))) == (near((50, 30)), -30)


def test_texts():
    found = [shape for shape in shapes("text") if isinstance(shape, Text)]
    texts = {text.text: text for text in found}
    assert (texts["Bold big"].slant > 0, texts["Under"].underlined, texts["Red"].pen.colour.rgb) == (
        True, True, (255, 0, 0),
    )  # fmt: skip
    turns = [round(math.degrees(texts[word].angle)) % 360 for word in ("Right", "Up", "Upside", "Down")]
    assert turns == [0, 90, 180, 270]
    assert texts["Right"].font == "Arial"
    assert {name for name, text in texts.items() if text.bold} == {"Bold", "Bold big"}
    assert texts["Bold big"].height / texts["Right"].height == near(40 / 24, rel=0.03)


def test_walls_with_openings():
    walls = [item for item in read("walls").objects if item.word == "wall"]
    assert len(walls) == 14 and all(isinstance(item.trade, Wall) for item in walls)
    first = walls[0].trade
    # It was drawn along one side.
    assert (first.thickness, first.length, first.start) == (6, 200, at(50, 53))
    assert walls[10].trade.thickness == walls[11].trade.thickness == 12.5
    cabin = read("cabin")
    doors, windows = (sum(item.word == kind for item in cabin.objects) for kind in ("door", "window"))
    holes = [hole for item in cabin.objects if item.trade for hole in item.trade.openings]
    assert (doors, windows) == (3, 6)
    assert sorted(hole.width for hole in holes if hole.kind == "door") == near([30, 30, 36])


def test_figures():
    drawing = read("figures")
    copies = [shape for item in drawing.objects for shape in item.shapes if isinstance(shape, Reference)]
    assert [copy.place.origin[:2] for copy in copies[:4]] == [at(100, 100), at(250, 100), at(400, 100), at(550, 100)]
    assert [round(math.degrees(abs(copy.place.angle))) for copy in copies[:4]] == [0, 0, 45, 90]
    assert copies[5].place.scale == near((1.21, 1.21))
    assert copies[0].name == copies[2].name == "Furniture.fg/0" != copies[1].name
    assert not any(copy.target for copy in copies)
    (note,) = drawing.notes
    assert note.text.startswith(FIGURES + "Furniture.fg, ")
    names = [copy.name for item in read("pages").objects for copy in item.shapes]
    assert len(names) == 29 and all(name.endswith(".fg/0") for name in names)


def test_layers_and_units():
    layers = read("layers")
    assert {layer.name for layer in layers.layers.values()} == {"Base Layer", "Second", "TenLetters"}
    metric = read("metric")
    assert metric.unit == "mm"
    assert metric.objects[0].shapes[0].points == [near((3100, -1850)), near((8100, -1850))]
    assert "5000mm" in [shape.text for shape in metric.objects[1].drawn if isinstance(shape, Text)]
    (item,) = read("picture").objects
    (picture,) = item.shapes
    assert picture.name == item.name == "C:\\plans\\test.bmp"
    assert picture.data == (OURS / "test.bmp").read_bytes()
    assert picture.place.scale == (64, 48)


# Damage.


def small(*records, metric=False):
    header = raw.Record(Path(OURS / "lines.pln").read_bytes()[: raw.SIZE])
    return Document(header.changed((raw.METRIC, int(metric))), list(records)).to_bytes()


def test_a_cut_file():
    data = (OURS / "cabin.pln").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-100])
    drawing = oldcad.read(data[:-100], tolerant=True)
    assert (len(drawing.objects), drawing.problem) == (65, "The file is cut short")
    for size in range(raw.SIZE):
        homeplan.accepts(data[:size])


def test_an_unknown_kind():
    record = raw.Record(bytes([raw.OTHER, *bytes(raw.SIZE - 1)]))
    assert "doesn't know" in oldcad.read(small(record)).notes[0].text
    with pytest.raises(FormatError):
        oldcad.read(small(raw.Record(bytes([200, *bytes(raw.SIZE - 1)]))))


def test_only_its_own_files():
    data = (OURS / "lines.pln").read_bytes()
    assert homeplan.accepts(data)
    for place in (0, 1, 6, 38):
        assert not homeplan.accepts(data[:place] + bytes((data[place] ^ 1,)) + data[place + 1 :])
    others = [path for path in DATA.rglob("*.pln") if OURS not in path.parents]
    assert len(others) > 20
    assert not any(homeplan.accepts(path.read_bytes()) for path in others)


@pytest.mark.parametrize("name", ["cabin", "walls", "patterns", "figures", "text", "circles"])
def test_random_damage(name):
    data = (OURS / f"{name}.pln").read_bytes()
    chance = random.Random(name)
    for _ in range(40):
        broken = bytearray(data)
        for _ in range(chance.choice((1, 5, 50))):
            broken[chance.randrange(raw.SIZE, len(data))] = chance.choice((0, 1, 127, 128, 255, chance.randrange(256)))
        try:
            drawing = oldcad.read(broken, tolerant=True)
            raster.draw(drawing, (200, 200))
            homeplan.write(drawing)
        except FormatError:
            pass


def test_huge_patterns_stay_small():
    wall = next(record for record in Document.parse((FINE / "wall6.pln").read_bytes()).records)
    long = wall.changed((9, 2**30), (raw.SPACING, 1), (raw.THICKNESS, 1))
    tracemalloc.start()
    try:
        drawing = oldcad.read(small(*[long] * 2000))
        assert tracemalloc.get_traced_memory()[1] < 200e6
    finally:
        tracemalloc.stop()
    assert "too many lines" in drawing.notes[0].text
