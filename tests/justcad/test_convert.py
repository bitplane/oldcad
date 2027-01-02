"""JustCad's files as general drawings. The numbers were typed into the program, or are in its own exports."""

import itertools
import math
import random
import struct
import tracemalloc
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import justcad
from oldcad.formats.justcad import labels, tables
from oldcad.formats.justcad.document import LEADER, Document
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Marker, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "justcad"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix.lower() in oldcad.FORMATS["justcad"].extensions)
EXPORTS = sorted(path for path in OURS.rglob("*.dxf") if path.with_suffix(".jcd").exists())
STYLES = "CONTINUOUS", "DASHED", "DOT", "DASHDOT", "PHANTOM"
near = pytest.approx


def sample(name):
    return oldcad.read(next(path for path in FILES if path.relative_to(OURS).as_posix() == name))


def shapes(name):
    return [shape for item in sample(f"fine/{name}.jcd").objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def degrees(*angles):
    return [round(math.degrees(angle) % 360, 2) % 360 for angle in angles]


def exported(path):
    """What's in one of the program's own exports, as (kind, pen, style, numbers, text), without a DXF reader."""
    lines = [line.strip() for line in path.read_bytes().decode("cp1252").splitlines()]
    pairs = list(zip(lines[::2], lines[1::2], strict=False))
    found, inside = [], False
    for code, value in pairs:
        if (code, value) == ("2", "ENTITIES"):
            inside = True
        elif inside and code == "0":
            found.append({"0": value})
        elif inside:
            found[-1][code] = value
    for item in found:
        codes = {"LINE": "10 20 11 21", "CIRCLE": "10 20 40", "ARC": "10 20 40 50 51", "TEXT": "10 20 40 50"}
        if item["0"] in codes:
            numbers = [float(item[code]) for code in codes[item["0"]].split()]
            yield item["0"], int(item["62"]), STYLES.index(item["6"]), numbers, item.get("1", "")


def drawn(drawing):
    """The same from what we read, with every side of a line on its own."""
    for found in drawing.walk():
        shape = found.shape
        pen = shape.pen
        look = pen.colour.number, tables.DASHES.index(pen.dots)
        if isinstance(shape, Text):
            # The export has other sizes for letters: two thirds of the height, and the bottom is all of it down.
            height = shape.height / tables.CAPITAL
            along = {"left": 0, "centre": 0.5, "right": 1}[shape.align] * shape.length
            up, cos, sin = height * (tables.FONT - 1), math.cos(shape.angle), math.sin(shape.angle)
            x, y = shape.position
            place = x - along * cos - up * sin, y - along * sin + up * cos
            yield "TEXT", *look, [*place, height * 2 / 3, math.degrees(shape.angle)], shape.text
        elif isinstance(shape, Arc) and shape.end - shape.start >= math.tau:
            yield "CIRCLE", *look, [*shape.centre, shape.radius], ""
        elif isinstance(shape, Arc):
            yield "ARC", *look, [*shape.centre, shape.radius, *map(math.degrees, (shape.start, shape.end))], ""
        elif isinstance(shape, Line):
            points = [*shape.points, shape.points[0]] if shape.closed else shape.points
            for one, other in itertools.pairwise(points):
                yield "LINE", *look, [*one, *other], ""


def same(ours, theirs):
    if (*ours[:3], ours[4]) != (*theirs[:3], theirs[4]):
        return False
    one, other = list(ours[3]), theirs[3]
    turned = {"ARC": 3, "TEXT": 3}.get(ours[0], len(one))
    size = max(map(abs, other[:turned])) * 2e-6 + 2e-3
    ways = [one, one[2:] + one[:2]] if ours[0] == "LINE" else [one]
    if not any(all(abs(a - b) < size for a, b in zip(way[:turned], other, strict=False)) for way in ways):
        return False
    return all(abs((a - b + 180) % 360 - 180) < 0.01 for a, b in zip(one[turned:], other[turned:], strict=True))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem, drawing.notes) == ("JustCad", "", [])
    assert justcad.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["justcad"]]


# The export of a few doesn't have all of the drawing in it, as only what's picked is exported.
PARTS = {"dim-rotated30": 10}
NAMES = {"mixed": "layerwork"}


@pytest.mark.parametrize("path", [*EXPORTS, OURS / "mixed.dxf"], ids=lambda path: path.stem)
def test_against_the_export(path):
    drawing = oldcad.read(path.with_name(NAMES.get(path.stem, path.stem) + ".jcd"))
    ours, theirs = list(drawn(drawing)), list(exported(path))
    extra = []
    for mine in ours:
        place = next((place for place, other in enumerate(theirs) if same(mine, other)), None)
        if place is None:
            extra.append(mine)
        else:
            theirs.pop(place)
    # It has 36 lines for each ellipse.
    round_ones = sum(isinstance(found.shape, Ellipse) for found in drawing.walk())
    assert len(extra) == PARTS.get(path.stem, 0), (extra, theirs)
    assert len(theirs) == 36 * round_ones, theirs
    assert theirs or ours


def test_curves():
    circle, arc = only("circle"), only("arc270")
    assert (circle.centre, circle.radius, circle.start, circle.end) == ((200, -200), 60, 0, math.tau)
    assert (arc.centre, arc.radius, *degrees(arc.start, arc.end)) == ((200, -200), 60, 0, 270)
    assert degrees(only("arc-3point").start, only("arc-3point").end) == [0, 180]
    # Past 0, from the west round to the north.
    arc = next(item.shapes[0] for item in sample("probe-arc-angle.jcd").objects if item.word == "arc")
    assert (degrees(arc.start, arc.end), arc.end > arc.start) == ([180, 90], True)
    flat, tilted = only("ellipse"), only("ellipse-tilted")
    assert (flat.centre, flat.radii, flat.angle) == ((200, -200), near((100, 50)), 0)
    assert (tilted.radii, degrees(tilted.angle)) == (near((100, 42.4), abs=0.1), [36.87])
    assert only("point").points == [(200, -200)] and isinstance(only("point"), Marker)


def test_pens_and_styles():
    assert [shape.pen.colour.number for shape in shapes("pens8")] == list(range(1, 9))
    assert [shape.pen.dots for shape in shapes("styles5")] == list(tables.DASHES)


def test_texts():
    names = "text-left", "text-centre", "text-right"
    assert [only(name).align for name in names] == ["left", "centre", "right"]
    # They were clicked at the same place, though not all of them start there.
    assert [only(name).position[0] for name in names] == near([200] * 3)
    left = only("text-left")
    assert (left.text, left.font, left.height) == ("ABC", "Tahoma", near(20 * tables.CAPITAL))
    assert left.position[1] == near(-200 - 20 * tables.FONT)
    assert [only(name).underlined for name in ("text-left", "text-underline")] == [False, True]
    turned = only("text-30deg")
    down = 20 * tables.FONT
    assert (degrees(turned.angle), turned.position) == (
        [30],
        near((200 + down / 2, -200 - down * math.cos(math.pi / 6))),
    )
    assert only("text-accents").text == "é ñ ü ø ß £ ° ±"
    assert len(only("text-long").text) == 99


def test_dimensions():
    texts = [
        shape.text
        for name in ("horizontal", "feet2", "inch3", "metric-point", "metric-comma", "angle", "angle-dms", "radius")
        for shape in shapes(f"dim-{name}")
        if isinstance(shape, Dimension)
    ]
    assert texts == ["10'-0\"", "10.00'", '120.000"', "3m 0.231cm", "3m 0,231cm", "90.000°", "90° 0' 0\"", "5'-0\""]
    across = shapes("dim-horizontal")[1]
    assert across.places[:4] == [(100, -200), (220, -200), (100, -160), (220, -160)]
    leader = only("leader")
    assert (leader.kind, leader.text, leader.places[:2]) == ("leader", "REF", [(200, -200), near((260, -140))])


def test_dimensions_it_draws_in_another_way():
    """These were made by changing a file, and the numbers are from what the program exported then."""
    drawing = sample("fine/dim-radius.jcd")
    shape = next(shape for item in drawing.objects for shape in item.shapes if isinstance(shape, Dimension))
    style = replace(shape.style.source.style, size=4, arrow=1)
    centre, elbow, tip = (100, -100), (120, -80), (142.4264, -57.57359)
    inside = replace(shape, points=[centre, elbow, (124, -80), tip, (124.8, -77.5)], style=style)
    lines = [found.points for found in labels.Drawer(inside).draw() if isinstance(found, Line)]
    assert [near((145.2548, -54.74517), abs=1e-3), elbow] in lines
    # A slash is an open arrow on a leader.
    points = [(400, -250), (450, -220), (454, -220), (454.8, -217.5)]
    leader = replace(shape, points=points, style=replace(style, kind=LEADER, arrow=3))
    arrow = labels.Drawer(leader).draw()[2]
    assert arrow.points == [near((402.9155, -247.0845)), (400, -250), near((403.9445, -248.7995))]


def test_layers():
    drawing = sample("layernames.jcd")
    assert {number: layer.name for number, layer in drawing.layers.items()} == {0: "frame", 1: "profile"}
    assert sample("fine/line-layer15.jcd").objects[0].layer == 15


def test_an_associate():
    drawing = sample("fine/flag.jca")
    assert [item.shapes[0].points for item in drawing.objects] == [[(0, 0), (100, 0)], [(0, 0), (0, 60)]]
    kinds = ["line", "line", "circle", "arc", "ellipse", "text", "point", "text"]
    assert [item.word for item in sample("mixedshape.jca").objects] == kinds


def test_a_hatch():
    (hatch,) = sample("fine/arctile.jch").objects
    assert (hatch.name, [value.value for value in hatch.attributes.values()]) == ("ARCTILE", [near(160), near(160)])
    line, arc = (child.shapes[0] for child in hatch.children)
    assert line.points == [(40, -80), (120, -80)]
    assert (arc.centre, arc.radius, degrees(arc.start, arc.end)) == ((80, -80), 60, [90, 0])


def test_multiple_lines():
    (lines,) = sample("fine/double.jcm").objects
    # Drawn to the right, the one at -20 is above the other.
    assert (lines.name, [child.attributes["offset"].value for child in lines.children]) == ("DOUBLE", [20, 0])
    pens = [child.drawn[0].pen for child in sample("twopens.jcm").objects[0].children]
    assert [(pen.colour.number, pen.dots) for pen in pens] == [(3, (18, 6)), (4, (3, 3))]


OTHERS = sorted(path for path in DATA.rglob("*") if path.is_file() and OURS not in path.parents)[::3]


def test_nothing_else_is_taken_for_one():
    """Only a lot of small signs tell these files, as they don't say what they are."""
    assert len(OTHERS) > 1000
    assert [path.name for path in OTHERS if justcad.accepts(path.read_bytes())] == []


@pytest.mark.parametrize("size", [0, 1, 26, 28, 70, 90, 103, 500, 5000])
def test_blank_and_random_data(size):
    chance = random.Random(size)
    assert not justcad.accepts(bytes(size))
    assert not any(justcad.accepts(chance.randbytes(size)) for _ in range(200))


def test_cut_short():
    data = (OURS / "fine" / "everything.jcd").read_bytes()
    whole = len(oldcad.read(data).objects)
    with pytest.raises(FormatError, match="cut short"):
        oldcad.read(data[:-1])
    counts = [len(oldcad.read(data[:size], tolerant=True).objects) for size in range(103, len(data), 13)]
    assert counts == sorted(counts) and (counts[0], counts[-1]) == (0, whole - 1)
    assert oldcad.read(data[:-1], tolerant=True).problem == "The file is cut short"
    for size in range(103):
        with pytest.raises(FormatError):
            oldcad.read(data[:size], tolerant=True)


@pytest.mark.parametrize("name", ["everything.jcd", "flag.jca", "arctile.jch", "double.jcm", "dim-angle.jcd"])
def test_damaged_files(name):
    """Anything can be wrong in one, but it's a drawing or an error, and doesn't take long."""
    data = (OURS / "fine" / name).read_bytes()
    chance = random.Random(4)
    tracemalloc.start()
    read = 0
    for _ in range(300):
        broken = bytearray(data)
        for _ in range(chance.randrange(1, 4)):
            broken[chance.randrange(len(data))] = chance.choice((0, 1, 127, 128, 255, chance.randrange(256)))
        try:
            drawing = justcad.read(bytes(broken), tolerant=True)
        except FormatError:
            continue
        read += 1
        list(drawing.walk())
        justcad.write(drawing)
        if read % 10 == 0:
            raster.draw(drawing, (60, 60))
    assert tracemalloc.get_traced_memory()[1] < 100e6
    tracemalloc.stop()
    assert read > 10


def test_numbers_that_cannot_be_right():
    data = bytearray((OURS / "fine" / "line-base.jcd").read_bytes())
    for value in (math.nan, math.inf, 1e30):
        struct.pack_into("<f", data, 103, value)
        with pytest.raises(FormatError, match="can't be right"):
            oldcad.read(bytes(data))


def test_what_is_left_from_before_is_not_read():
    """The unused numbers of a record can be anything, even ones that aren't numbers."""
    data = bytearray((OURS / "fine" / "line-base.jcd").read_bytes())
    struct.pack_into("<6f", data, 103 + 24, *[math.nan] * 6)
    drawing = oldcad.read(bytes(data))
    assert drawing.objects[0].shapes == shapes("line-base")
    assert justcad.write(drawing) == (bytes(data), [])


def test_a_file_that_says_how_it_was_set_up():
    settings = Document.parse((OURS / "fine" / "dim-inch3.jcd").read_bytes()).settings
    assert (settings.display, settings.font, settings.layer) == (b"3i", b"Tahoma", 1)
