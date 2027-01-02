"""Reads DeltaCad's files, and compares them with what was typed to make them and with its own DXF exports."""

import itertools
import math
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import deltacad
from oldcad.formats.deltacad import document as raw
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Marker, Reference, Text
from oldcad.shared import curves

TESTS = Path(__file__).parents[1] / "data"
DATA = TESTS / "deltacad"
DRAWINGS = sorted(DATA.rglob("*.DC"))
LIBRARIES = sorted(DATA.rglob("*.SYM"))
near = pytest.approx


def name(path):
    return path.relative_to(DATA).with_suffix("").as_posix()


def shapes(name):
    return [found.shape for found in oldcad.read(DATA / f"{name}.DC").walk()]


def only(name):
    [found] = shapes(name)
    return found


def close(points, others, away=1e-4):
    assert len(points) == len(others)
    for point, other in zip(points, others, strict=True):
        assert point == near(other, abs=away)


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("LINE", [(0, 0), (2, 1)]),
        ("OFFSET", [(1.25, 0.5), (3.25, 1.5)]),
        ("DOWNLINE", [(1.25, -0.5), (5.25, -2.5)]),
        ("RECT", [(1.25, -2.5), (5.25, -2.5), (5.25, -0.5), (1.25, -0.5)]),
        ("TRIANGLE", [(0, 0), (2, 0.25), (2.5, 1.5)]),
        ("POLYGON", [(0, 0), (2, 0), (2.25, 1.75), (-0.25, 1.5)]),
        ("fine/PARALLELOGRAM", [(0, 0), (2, 0), (2.5, 1), (0.5, 1)]),
    ],
)
def test_lines_go_where_they_were_typed(name, points):
    line = only(name)
    assert line.closed == (len(points) > 2)
    close(line.points, points)


def test_a_line_goes_any_way():
    ends = [(2, 0), (2, 0.25), (2, 0.5), (2, 1), (2, 1.5), (2, 2), (1.5, 2), (1, 2), (0.5, 2), (0.25, 2), (0, 2)]
    ends += [(-1, 2), (-2, 2), (-2, 1), (-2, 0.25), (-2, -1), (1, -2)]
    for line, end in zip(shapes("fine/LINES-SLOPES"), ends, strict=True):
        close(sorted(line.points), sorted([(0, 0), end]))


@pytest.mark.parametrize(
    ("name", "at"),
    [
        ("STYLE-ARROW", {(0, 0)}),
        ("STYLE-DOUBLE-ARROW", {(0, 0), (2, 1)}),
        ("ARROW-REVERSED", {(2, 1)}),
        ("ARROW-FALLING", {(0, 1)}),
        ("ARROW-FALLING-REVERSED", {(2, 0)}),
        ("ARROW-UP", {(0, 0)}),
        ("ARROW-DOWN", {(0, 1.5)}),
        ("ARROW-LEFT", {(2, 0)}),
    ],
)
def test_arrows_are_on_the_right_end(name, at):
    [[line]] = [item.shapes for item in oldcad.read(DATA / "fine" / f"{name}.DC").objects]
    assert {point for point, end in zip(line.points, line.ends, strict=True) if end} == at


@pytest.mark.parametrize(
    ("name", "centre", "radius", "ends"),
    [
        ("CIRCLE", (1, -0.5), 0.625, None),
        ("fine/CIRCLE-3POINTS", (0, 0), 1, None),
        ("ARC", (1, -0.5), 0.625, (0, 110)),
        ("fine/ARC", (0, 0), 1, (-90, 0)),
        ("fine/ARC-CLOCKWISE", (0, 0), 1, (90, 360)),
        ("fine/ARC-ACROSS-ZERO", (0, 0), math.sqrt(2), (-45, 45)),
        ("fine/ARC-3POINTS", (0, 0), 1, (0, 180)),
        ("fine/ARC-3POINTS-REVERSED", (0, 0), 1, (0, 180)),
    ],
)
def test_arcs_are_what_was_typed(name, centre, radius, ends):
    arc = only(name)
    assert isinstance(arc, Arc)
    assert arc.centre == near(centre, abs=1e-4) and arc.radius == near(radius, abs=1e-4)
    start, end = sorted(map(math.degrees, (arc.start, arc.end)))
    first, last = ends or (0, 360)
    assert end - start == near(last - first, abs=0.01)
    assert math.cos(math.radians(start - first)) == near(1, abs=1e-6)


@pytest.mark.parametrize(
    ("name", "centre", "radii", "angle"),
    [
        ("ELLIPSE", (1, -0.5), (1.25, 0.5), 0),
        ("ELLROFF", (2.25, 0.75), (1.25, 0.5), 30),
        ("fine/ELLIPSE-90", (0, 0), (1.5, 0.5), 90),
        ("fine/ELLIPSE-135", (0, 0), (1.5, 0.5), 135),
    ],
)
def test_ellipses_are_what_was_typed(name, centre, radii, angle):
    ellipse = only(name)
    assert isinstance(ellipse, Ellipse) and ellipse.centre == near(centre, abs=1e-4)
    size, turn = ellipse.radii, ellipse.angle
    if size[0] < size[1]:
        size, turn = size[::-1], turn + math.pi / 2
    assert size == near(radii, abs=1e-4)
    assert abs(math.cos(turn - math.radians(angle))) == near(1, abs=1e-6)


def test_a_curve_goes_through_its_points():
    curve = only("SPLINE")
    assert isinstance(curve, Bezier)
    close(curve.points[::3], [(0, 0), (1, 1.25), (2.75, 0.75), (3.25, 1.5)])


def test_points_and_fills_and_colours():
    [point] = oldcad.read(DATA / "POINT.DC").objects
    assert isinstance(point.shapes[0], Marker) and point.shapes[0].points == [near((1.25, 0.5))]
    assert point.drawn[0].pen.colour.rgb == (255, 0, 0)
    area = only("RECTFILL")
    assert isinstance(area, Area) and area.fill.colour.rgb == (0, 0, 0)
    assert only("REDLINE").pen.colour.rgb == (255, 0, 0)
    lines = shapes("fine/COLORS-ALL")
    assert [line.pen.colour.number for line in lines] == list(range(16))
    assert [line.points[0][1] for line in lines] == near([2 - 0.25 * number for number in range(16)])
    assert [area.fill.colour.rgb for area in shapes("fine/ZORDER")] == [(255, 0, 0), (0, 0, 255)]
    assert [area.fill.colour.rgb for area in shapes("fine/ZORDER-TOP")] == [(0, 0, 255), (255, 0, 0)]


def test_layers_have_names_and_can_be_off():
    drawing = oldcad.read(DATA / "fine" / "LAYERS-THREE.DC")
    assert [layer.name for layer in drawing.layers.values()] == ["default", "HOLES", "NOTES"]
    assert [item.layer for item in drawing.objects] == [0, 1, 2]
    [layer] = [layer for layer in oldcad.read(DATA / "LAYER15.DC").layers.values() if "CUT" in layer.name]
    assert layer.name == "CUT_REFERENCE_1"
    off = oldcad.read(DATA / "fine" / "LAYER-OFF.DC")
    assert [(layer.name, layer.visible) for layer in off.layers.values()] == [("default", True), ("HOLES", False)]
    assert len(list(off.walk())) == 1


def test_scales_say_what_unit_it_is():
    for name, unit, scale in (("LINE", "in", 1), ("SCALE-2", "in", 2), ("SCALE-MM", "mm", 1)):
        drawing = oldcad.read(DATA / "fine" / f"{name}.DC")
        assert (drawing.unit, drawing.layers[0].scale) == (unit, scale)
    close(only("fine/SCALE-MM").points, [(0, 0), (50.8, 25.4)])


def test_texts():
    text = only("TEXT")
    assert (text.text, text.angle) == ("SLOT A", 0)
    assert text.height == near(12 / 72 * 0.716)
    assert only("fine/TEXT-SIZE-18").height == near(18 / 72 * 0.716)
    assert math.degrees(only("fine/TEXT-ANGLE-45").angle) == near(45)
    assert math.degrees(only("fine/TEXT-ANGLE-NEGATIVE").angle) == near(270)
    assert only("fine/TEXT-ACCENTS").text.startswith("caf\u00e9")
    assert only("fine/TEXT-FONT-SANS-BOLD").font == "DejaVu Sans"
    assert only("fine/TEXT-FONT-SANS-BOLD").bold and not only("fine/TEXT-FONT-SANS-BOOK").bold
    lines = only("fine/TEXT-MULTILINE-CENTER")
    assert lines.text == "FIRST LINE\nSECOND LINE\nTHIRD" and lines.align == "centre"
    assert lines.position[0] == near(1)  # the middle of a box that's 2 across
    assert only("fine/TEXT-WRAPPED").text.split() == ["ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT"]
    spaced, usual = (only(f"fine/TEXT-MULTILINE{more}") for more in ("-SPACING", ""))
    assert (spaced.line_spacing - usual.line_spacing) * usual.height == near(0.2)
    middle = only("fine/TEXT-ANCHOR-MIDDLE-CENTER")
    assert middle.position[0] + middle.length / 2 == near(0, abs=1e-3)


@pytest.mark.parametrize(
    ("name", "kind", "text", "points"),
    [
        ("DIM", "horizontal", "2.00", [(0, 0), (2, 0), (1, 1)]),
        ("DIMVERT", "vertical", "2.00", [(0, 0), (0, 2), (1, 1)]),
        ("DIMSLOPE", "linear", "3.60", [(0, 0), (3, 2), (2, 2.75)]),
        ("DIMOBLQ", "oblique", "3.60", [(0, 0), (3, 2), (2, 2.75)]),
        ("DIMLEAD", "pointer", "EDGE", [(0, 0), (1, 0.75), (1.75, 0.75)]),
        ("fine/DIM-FEET-INCHES", "horizontal", "3'-2 3/8\"", [(0, 0), (38.375, 0)]),
    ],
)
def test_dimensions_keep_what_they_measure(name, kind, text, points):
    [item] = [item for item in oldcad.read(DATA / f"{name}.DC").objects if isinstance(item.shapes[0], Dimension)]
    [shape] = item.shapes
    assert (shape.kind, shape.text) == (kind, text)
    close(shape.places[: len(points)], points)
    assert item.worked_out and any(isinstance(part, Text) and part.text == text for part in item.drawn)


def test_groups_can_be_moved_turned_and_mirrored():
    one, two = (item.shapes[0] for item in oldcad.read(DATA / "GRPXFORM.DC").objects)
    assert isinstance(one, Reference) and one.name == "MOUNTING PLATE A1" and one.target == two.target
    assert one.place.scale == near((1, 1)) and not one.place.mirrored
    assert two.place.scale == near((0.8, 0.8)) and two.place.mirrored


def test_a_library_shows_each_symbol_once():
    drawing = oldcad.read(DATA / "FIXTURE.SYM")
    known = {symbol.id: symbol.name for symbol in drawing.symbols}
    names = {known[shape.target] for item in drawing.objects for shape in item.shapes}
    assert names == {"Assembly: Nested plate", "Construction: Line and box"}
    assert any("side by side" in note.text for note in drawing.notes)
    boxes = []
    for item in oldcad.read(DATA / "fine" / "TAGGED.SYM").objects:
        [shape] = item.shapes
        boxes.append(shape.place.origin)
    assert boxes[0] != boxes[1]


# The export.


def strokes(drawing, tolerance=1e-3):
    """The lines and the texts of a drawing."""
    lines, texts = [], []
    for found in drawing.walk():
        shape = curves.moved(found.shape, found.place, 1e-5) if found.place else found.shape
        if isinstance(shape, Text):
            texts.append(shape)
        elif not isinstance(shape, (Marker, Reference, Dimension)):
            for points in curves.strokes(shape, tolerance):
                # A point has a dot, which isn't in the export.
                lines += [side for side in itertools.pairwise(points) if side[0] != side[1]]
    return lines, texts


def off(point, line):
    """How far a point is from a line."""
    a, b = line
    x, y = b[0] - a[0], b[1] - a[1]
    along = ((point[0] - a[0]) * x + (point[1] - a[1]) * y) / ((x * x + y * y) or 1)
    along = max(0, min(1, along))
    return math.dist(point[:2], (a[0] + along * x, a[1] + along * y))


def furthest(lines, others):
    """How far the ends and the middles of some lines are from any of the others."""
    points = {point for a, b in lines for point in (a[:2], b[:2], ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))}
    return max((min((off(point, line) for line in others), default=99) for point in points), default=0)


# What the export doesn't have, or has another way.
CURVES = {"SPLINE", "SPLCLOSE", "fine/SPLINE-OPEN", "fine/SPLINE-CLOSED", "fine/EVERYTHING"}  # only go to each point
PARTS = "DIMLEAD", "fine/STYLE-BREAK", "fine/ARROW", "fine/STYLE-ARROW", "fine/STYLE-DOUBLE"  # no arrowhead or break
TRIANGLES = {"fine/TEMPLATE-SIZE-A-LANDSCAPE", "fine/TEMPLATE-SIZE-D", "fine/POLYGON-FILLED"}


@pytest.mark.parametrize("path", DRAWINGS, ids=name)
def test_it_has_what_the_export_has(path):
    ours, texts = strokes(oldcad.read(path))
    theirs, others = strokes(oldcad.read(path.with_suffix(".DXF")))
    if name(path) not in CURVES:
        # It has 3 or 4 places in its numbers, and its arcs are lines from one point to the next here.
        assert name(path).startswith(PARTS) or furthest(ours, theirs) < 0.012
        assert name(path) in TRIANGLES or furthest(theirs, ours) < 0.012
    assert sum(len(text.text.split("\n")) for text in texts) == len(others)
    # Fonts from Wine have lines that are too close in the export, but not on the screen.
    # Its blocks turn the labels of dimensions, and the program doesn't.
    for one, other in zip(texts, others, strict=False):
        if len(texts) == len(others) and name(path) != "GRPXFORM":
            assert one.angle % math.tau == near(other.angle % math.tau, abs=1e-3)
            side = {"left": 0, "centre": 0.5, "right": 1}[one.align] * one.length
            start = one.position[0] - side * math.cos(one.angle), one.position[1] - side * math.sin(one.angle)
            assert math.dist(start, other.position[:2]) < 0.8 * one.height


# The file.


@pytest.mark.parametrize("path", [*DRAWINGS, *LIBRARIES], ids=lambda path: path.stem + path.suffix)
def test_the_parts_go_back_together(path):
    data = path.read_bytes()
    assert raw.parse(data).to_bytes() == data


def test_no_other_file_is_taken_for_one():
    for path in TESTS.rglob("*"):
        if path.is_file():
            with path.open("rb") as file:
                ours = deltacad.accepts(file.read(4096))
            assert ours == (path in DRAWINGS or path in LIBRARIES), path


@pytest.mark.parametrize("path", [*DRAWINGS[:3], *LIBRARIES], ids=lambda path: path.stem + path.suffix)
def test_no_other_format_takes_it(path):
    assert oldcad.identify(path) == [oldcad.FORMATS["deltacad"]]


@pytest.mark.parametrize("name", ["GRPNEST.DC", "FIXTURE.SYM", "DIMPOLAR.DC", "fine/EVERYTHING.DC"])
def test_a_file_that_is_cut_short(name):
    data = (DATA / name).read_bytes()
    for size in range(0, len(data), 7):
        part = data[:size]
        if deltacad.accepts(part):
            drawing = deltacad.read(part, tolerant=True)
            assert len(drawing.objects) <= len(deltacad.read(data).objects)
            try:
                deltacad.read(part)
            except oldcad.FormatError:
                assert drawing.problem
        else:
            with pytest.raises(oldcad.FormatError):
                oldcad.read(part)


@pytest.mark.parametrize("name", ["GRPNEST.DC", "FIXTURE.SYM", "DIMPOLAR.DC", "fine/EVERYTHING.DC"])
def test_a_file_with_wrong_bytes(name):
    data = (DATA / name).read_bytes()
    for place in range(0, len(data), 3):
        for value in (0, 0x7F, 0xFF):
            bad = data[:place] + bytes([value]) + data[place + 1 :]
            if not deltacad.accepts(bad):
                continue
            list(deltacad.read(bad, tolerant=True).walk())
            try:
                list(deltacad.read(bad).walk())
            except oldcad.FormatError:
                pass


def test_a_count_that_is_far_too_big_takes_no_memory():
    data = bytearray((DATA / "fine" / "POLYGON.DC").read_bytes())
    place = len(data) - 5 * 8 - 4
    assert struct.unpack_from("<I", data, place) == (5,)
    struct.pack_into("<I", data, place, 0xFFFFFFFF)
    tracemalloc.start()
    drawing = deltacad.read(bytes(data), tolerant=True)
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert drawing.problem and not drawing.objects and most < 1e6
