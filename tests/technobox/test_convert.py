"""Technobox CAD4's files as general drawings. The numbers were typed into the program."""

import contextlib
import math
import random
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import technobox
from oldcad.formats.technobox.document import HEAD, Document
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Lines, Marker, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "technobox-cad4-win"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix.lower() in oldcad.FORMATS["technobox"].extensions)
near = pytest.approx


def sample(name):
    return oldcad.read(OURS / f"{name}.TCD")


def shapes(name):
    return [shape for item in sample(name).everything() for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def degrees(*angles):
    return [round(math.degrees(angle), 6) for angle in angles]


def ends(name):
    return [shape.points for shape in shapes(name) if isinstance(shape, Line)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_reads_and_writes_the_same(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.problem, drawing.notes) == ("", [])
    assert Document.parse(data).to_bytes() == data
    assert technobox.write(drawing) == (data, [])


def test_nothing_else_is_one():
    paths = [path for path in sorted(DATA.rglob("*")) if path.is_file() and not path.is_symlink()]
    assert [path for path in paths if technobox.accepts(path.read_bytes())] == FILES
    assert all(oldcad.identify(path.read_bytes()) == [oldcad.FORMATS["technobox"]] for path in FILES)


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("LINE", [(20, 20), (120, 80)]),
        ("fine/NEG", [(-50, -30), (20.125, 33.333)]),
        ("fine/BIG", [(0, 0), (100000, 50000)]),
        ("fine/INCH", [(1, 1), (5, 3)]),
        ("fine/MOVE", [(50, 60), (150, 120)]),
        ("fine/ROT90", [(20, 20), (-40, 120)]),
        ("fine/SC12", [(20, 20), (120, 80)]),
    ],
)
def test_lines(name, points):
    (found,) = ends(name)
    assert found == [near(point) for point in points]


def test_a_curve_is_one_line():
    points = only("CURVE").points
    assert sample("CURVE").objects[0].kind == "curve"
    # The points that were typed only pull at it, but it starts and ends on them.
    assert (len(points), points[0], points[-1]) == (25, near((20, 50)), near((180, 50)))


def test_round_ones():
    circle, arc, ellipse, part = map(only, ("CIRCLE", "ARC", "ELLIPSE", "ELLARC"))
    assert circle == Arc((100, 100), 30, 0, math.tau, circle.pen)
    assert (arc.centre, arc.radius, degrees(arc.start, arc.end)) == ((100, 100), 40, [0, 90])
    assert (ellipse.centre, ellipse.radii, ellipse.angle) == ((100, 100), (60, 30), 0)
    assert (part.radii, degrees(part.start, part.end)) == ((60, 30), [90, 180])
    # It turned the clockwise ones round: this goes from the top left to the right of the middle.
    clockwise = [shape for shape in shapes("ARCCW") if isinstance(shape, (Arc, Ellipse))]
    assert degrees(clockwise[0].start, clockwise[0].end) == [90, 360]
    assert shapes("fine/DEC")[0].radius == near(12.345)
    # The middle of each copy that was turned.
    centres = sorted(math.degrees(math.atan2(y - 100, x - 100)) % 360 for x, y in _centres("fine/POLAR"))
    assert centres == near([0, 60, 120, 180, 240, 300], abs=1e-6)
    assert len(shapes("fine/MANY")) == 300


def _centres(name):
    return [shape.centre for shape in shapes(name)]


@pytest.mark.parametrize(
    ("name", "width", "dashes", "rgb"),
    [
        ("L0", 0.5, (), (0, 0, 0)),
        ("PEN1", 0.18, (), (255, 0, 0)),
        ("PEN2", 0.25, (), (0, 0, 255)),
        ("PEN3", 0.35, (), (0, 255, 0)),
        ("PEN5", 0.7, (), (255, 255, 0)),
        ("PEN6", 1, (), (255, 0, 255)),
        ("PEN7", 1.4, (), (0, 255, 255)),
        ("PEN8", 2, (), (128, 128, 128)),
        ("LT2", 0.5, (6, 1.6), (0, 0, 0)),
        ("LT3", 0.5, (0.8, 1.6), (0, 0, 0)),
        ("LT4", 0.5, (6, 1.6, 0.8, 1.6), (0, 0, 0)),
        ("LT5", 0.5, (3, 1.6), (0, 0, 0)),
        ("LT6", 0.5, (8, 1.6, 0.8, 1.6, 0.8, 1.6), (0, 0, 0)),
        ("PENTAB", 0.8, (5, 2, 1, 2), (0, 0, 0)),
    ],
)
def test_pens(name, width, dashes, rgb):
    pen = only(f"fine/{name}").pen
    assert (pen.width, pen.dashes, pen.colour.rgb, pen.on_paper) == (width, dashes, rgb, True)


def test_texts():
    plain = only("fine/TX0")
    assert (plain.position, plain.text, plain.font, plain.align) == ((30, 100), "ABC", "Arial", "left")
    assert (plain.angle, plain.slant, plain.underlined) == (0, 0, False)
    assert only("fine/TXH10").height == 2 * plain.height
    assert degrees(only("fine/TXW30").angle) == [30]
    assert [only(f"fine/{name}").align for name in ("TXMID", "TXRE")] == ["centre", "right"]
    assert degrees(only("fine/TXKUR").slant) == [15]
    assert [only(f"fine/{name}").font for name in ("TXFETT", "TXFONT")] == ["Arial", "AvantGarde"]
    assert only("fine/TXFETT").bold and not plain.bold
    assert only("fine/TXUNT").underlined
    assert [only(f"fine/{name}").text for name in ("TX2Z", "TXUML")] == ["ABC\nDEF", "ÄÖÜäöüßé°±"]


def test_layers():
    drawing = sample("fine/LAYHID")
    assert [(layer.name, layer.visible) for layer in drawing.layers.values()] == [("Grundebene", True), ("ZWEI", False)]
    assert [item.layer for item in drawing.objects] == [0, 1]
    assert sample("fine/LAYLOCK").layers[1].visible
    # The program keeps the places of the ones that were deleted.
    assert list(sample("fine/ALL").layers) == [0]


@pytest.mark.parametrize(
    ("name", "count", "across"),
    [("H45", 14, 5), ("HA0", 8, 5), ("HD10", 7, 10), ("HKREUZ", 28, 5)],
)
def test_hatching(name, count, across):
    (hatch,) = (shape for shape in shapes(f"fine/{name}") if isinstance(shape, Lines))
    assert len(hatch.lines) == count
    (a, b), (c, _) = hatch.lines[:2]
    apart = abs((c[0] - a[0]) * (b[1] - a[1]) - (c[1] - a[1]) * (b[0] - a[0])) / math.dist(a, b)
    assert apart == near(across)


def measured(name):
    return [shape for shape in shapes(name) if isinstance(shape, Dimension)]


def test_dimensions():
    linear, sideways = (measured(f"fine/{name}")[0] for name in ("DIM0", "DIMHOR"))
    assert (linear.kind, linear.points[:2], linear.text) == ("linear", [near((20, 20)), near((120, 80))], "116.62")
    assert (sideways.points[:2], sideways.text) == ([near((20, 20)), near((120, 80))], "100")
    kinds = [(shape.kind, shape.text) for shape in measured("DIMS")]
    assert [kind for kind, _ in kinds].count("angle") == 2
    assert {("radius", "R20"), ("leader", "NOTIZ"), ("linear", "40")} <= set(kinds)
    assert [shape.radius for shape in measured("DIMS") if shape.kind == "radius"] == near([20, 20])
    assert [shape.radius for shape in measured("DIMCIRC")] == near([30])
    # What it looks like is what the program drew.
    (item,) = (item for item in sample("fine/DIM0").objects if item.drawn)
    assert {type(shape) for shape in item.drawn} == {Line, Text}


def test_symbols():
    one, two = sample("fine/SYM2").objects
    marks = [shape for item in (one, two) for shape in _shapes(item) if isinstance(shape, Marker)]
    assert (one.name, two.name) == ("DREIECK", "DREIECK")
    assert marks[0].points == [near((20, 20)), near((80, 20))]
    assert marks[1].points == [near((150, 60)), near((150, 180))]
    # Turned by 90 degrees and twice as large.
    corners = {tuple(round(value, 6) for value in point) for points in _lines(two) for point in points}
    assert corners == {(150, 60), (150, 180), (70, 120)}
    library = oldcad.read(OURS / "fine" / "T2.TCB")
    assert [item.name for item in library.objects] == ["DREIECK", "KREIS"]


def _shapes(item):
    return [shape for child in item.children for shape in child.shapes]


def _lines(item):
    return [shape.points for shape in _shapes(item) if isinstance(shape, Line)]


def test_the_sheet():
    assert sample("fine/SHA3").sheet.size == (297, 420)
    half = sample("fine/SC12")
    assert (half.sheet.size, half.layers[0].scale) == (near((297, 210)), 2)
    assert sample("bell-crank/BELLCRNK").sheet.size == near((279.4, 215.9))


def test_a_sheet_that_was_moved():
    """It's drawn where the sheet is. None of our files has one, but some of the program's own do."""
    data = bytearray((OURS / "fine/L0.TCD").read_bytes())
    plain = raster.draw(oldcad.read(bytes(data)), (297, 210))[0].convert("L")
    struct.pack_into("<2d", data, 22, 10, 20)
    moved = raster.draw(oldcad.read(bytes(data)), (297, 210))[0].convert("L")
    assert moved.crop((0, 20, 280, 210)).tobytes() == plain.crop((10, 0, 290, 190)).tobytes()
    drawing = oldcad.read(bytes(data))
    drawing.objects.append(drawing.objects[0])
    assert Document.parse(technobox.write(drawing)[0]).head == bytes(data[:HEAD])


def test_what_has_no_pen_is_not_shown():
    data = bytearray((OURS / "fine/L0.TCD").read_bytes())
    place = struct.unpack_from("<I", data, 4)[0] + 4
    assert data[place] == 4 * 8 + 1
    for look in 0, 1, 4 * 8:
        data[place] = look
        assert not raster.draw(oldcad.read(bytes(data)), (99, 99))[0].convert("L").getextrema()[0] < 255


def test_damaged_files():
    """Any of them gives what could be read, or a FormatError."""
    chance = random.Random(4)
    for name in "fine/ALL", "DIMS", "fine/SYM2":
        data = (OURS / f"{name}.TCD").read_bytes()
        records = struct.unpack_from("<I", data, 4)[0]
        for size in chance.sample(range(HEAD, len(data)), 40):
            _try(data[:size])
        for _ in range(150):
            broken = bytearray(data)
            for _ in range(chance.choice((1, 4, 30))):
                area = (0, HEAD) if chance.random() < 0.3 else (records, len(data))
                broken[chance.randrange(*area)] = chance.randrange(256)
            _try(bytes(broken))
    cut = oldcad.read(data[:-30], tolerant=True)
    assert cut.problem and [item.name for item in cut.objects] == ["DREIECK"] * len(cut.objects)


def _try(data):
    with contextlib.suppress(FormatError):
        technobox.read(data)
    try:
        drawing = technobox.read(data, tolerant=True)
        raster.draw(drawing, (60, 60))
        technobox.write(drawing)
    except FormatError:
        pass


def test_memory():
    data = (OURS / "fine/MANY.TCD").read_bytes()
    size = struct.unpack_from("<I", data, 4)[0]
    tracemalloc.start()
    drawing = oldcad.read(data[:size] + data[size:] * 40)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert len(drawing.objects) == 12000
    assert peak < 60e6
