"""CADintosh's files as general drawings. The numbers were typed into the program, or are in its own exports."""

import itertools
import math
import random
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadintosh
from oldcad.formats.cadintosh import document as raw
from oldcad.formats.cadintosh import tables
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Marker, Outline, Reference, Text
from oldcad.shared import raster
from tests.hatching import hatches

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "cadintosh-classic"
FINE = OURS / "fine"
NOT_ALONE = "appledouble"  # has the other half of each file
FILES = sorted(
    path
    for path in OURS.rglob("*")
    if NOT_ALONE not in path.parts and path.is_file() and cadintosh.accepts(path.read_bytes())
)
near = pytest.approx


def shapes(name):
    return [shape for item in oldcad.read(FINE / f"{name}.cad").objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def last(name):
    return shapes(name)[-1]


def degrees(*angles):
    return [near(math.degrees(angle), abs=1e-6) for angle in angles]


def test_the_files_are_there():
    names = {path.name for path in FILES}
    assert names >= {path.name for path in FINE.glob("*.cad")} | {"pin-profile.bib", "areas.cad.BAK", "scorekeeper.cad"}


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.unit, drawing.problem) == ("CADintosh", "mm", "")
    assert len(drawing.notes) == drawing.is_library
    assert cadintosh.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["cadintosh"]]


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("line", [(0, 0), (80, 0)]),
        ("line-negative", [(-80, -40), (-10, -20)]),
        ("line-fraction", [(0.001, 0.3333), (45.6789012, 12.5)]),
        ("line-huge", [(-100000, -50000), (100000, 50000)]),
        ("line-moved", [(10, 20), (50, 20)]),
        ("line-deleted", [(0, 0), (40, 0)]),
        ("scale-1-10", [(0, 0), (800, 0)]),
    ],
)
def test_lines(name, points):
    assert [near(point) for point in points] == only(name).points


def test_many_lines():
    copies = [shape.points for shape in shapes("line-copied")]
    assert sorted(copies) == [[near((0, y)), near((40, y))] for y in (0, 15, 30, 45)]
    heights = sorted(shape.points[0][1] for shape in shapes("lines-201"))
    assert heights == near([-80 + 0.8 * step for step in range(201)], abs=1e-9)


def test_pens():
    base = only("line").pen
    assert (base.width, base.on_paper, base.dots, base.colour.rgb) == (0.25, True, (), (0, 0, 0))
    assert [only(f"line-{name}").pen.width for name in ("pen2", "width-1")] == [0.35, 1]
    assert [only(f"line-{name}").pen.colour.rgb for name in ("red", "blue")] == [(255, 0, 0), (0, 0, 255)]
    assert only("line-dashed").pen.dots == tables.DASHES[2]
    arrow = only("line-end-arrow")
    assert arrow.ends == ("arrow", "")


def test_layers_and_groups():
    drawing = oldcad.read(FINE / "line-layer5.cad")
    assert (list(drawing.layers), drawing.objects[0].layer) == ([5], 5)
    drawing = oldcad.read(FINE / "line-group3.cad")
    assert [(group.name, group.members) for group in drawing.groups] == [("3", [drawing.objects[0].id])]
    assert oldcad.read(FINE / "scale-1-10.cad").layers[1].scale == 10


@pytest.mark.parametrize(
    ("name", "centre", "radius", "start", "end"),
    [
        ("circle", (0, 0), 20, 0, 360),
        ("circle-offset", (35, 30), 12.5, 0, 360),
        ("arc-20-130", (0, 0), 30, 20, 130),
        ("arc-300-60", (0, 0), 30, 300, 420),
        ("arc-60-300", (0, 0), 30, 60, 300),
    ],
)
def test_arcs(name, centre, radius, start, end):
    arc = only(name)
    assert isinstance(arc, Arc)
    assert (arc.centre, arc.radius) == (near(centre), near(radius))
    assert degrees(arc.start, arc.end) == [start, end]


def test_ellipses():
    whole, part = only("ellipse"), only("ellipse-arc")
    assert (whole.centre, whole.radii, degrees(whole.end - whole.start)) == (near((0, 0)), near((30, 15)), [360])
    assert (part.radii, degrees(part.start, part.end)) == (near((30, 15)), [30, 200])


def test_curves():
    opened, closed = only("polyline-open"), only("polyline-closed")
    assert opened.points == closed.points == [(0, 0), (40, 30), (80, 0)]
    assert (opened.closed, closed.closed) == (False, True)
    markers = only("markers")
    assert isinstance(markers, Marker) and markers.points == opened.points
    bezier, spline = only("bezier"), only("spline")
    assert bezier.points == [(0, 0), (20, 40), (60, 40), (80, 0)]
    # The program's kind of one is an even B-spline, that starts and ends at the first and last points.
    assert (bezier.degree, isinstance(spline, Bezier)) == (2, True)
    assert [near(point) for point in spline.points[::3]] == [(0, 0), (20, 40), (60, -20), (80, 30)]
    hexagon = only("hexagon")
    turns = [math.radians(60 * corner) for corner in range(6)]
    assert hexagon.closed and len(hexagon.points) == 6
    for turn in turns:
        corner = 25 * math.cos(turn), 25 * math.sin(turn)
        assert min(math.dist(corner, point) for point in hexagon.points) < 1e-6


def test_a_rounded_rectangle():
    outline = only("roundrect")
    corners = [part for part in outline.parts if isinstance(part, Ellipse)]
    assert isinstance(outline, Outline)
    assert sorted(corner.centre for corner in corners) == [(8, 8), (8, 32), (52, 8), (52, 32)]
    assert {corner.radii for corner in corners} == {(8, 8)}


def test_texts():
    text = only("text")
    assert (text.text, text.position, text.align, text.font) == ("HELLO", (0, 0), "left", "Chicago")
    assert degrees(only("text-45").angle, only("text-slant15").slant) == [45, 15]
    capitals = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    long = only("text-long")
    assert (long.text, long.position) == (f"{capitals} {capitals.lower()} 0123456789 {capitals}", (-100, 0))
    assert only("text-accents").text == "cafnaïve"
    assert only("text-h10").height / text.height == near(10 / 3.5)
    centred = only("text-center")
    assert (centred.align, centred.position[1]) == ("centre", near(-3.5 / 2, abs=1e-3))
    assert only("text-courier").font.startswith("Courier")
    assert only("text-box").text == "first line\nsecond line"


def test_what_is_around_a_text():
    frame, note, item = shapes("text-frame"), shapes("note"), shapes("item-number")
    assert [type(shape) for shape in frame] == [Text, Line] and frame[1].closed
    assert (note[0].text, note[0].position, note[-1].points[0]) == ("NOTE1", (30, 30), (0, 0))
    assert item[0].text == "7" and any(isinstance(shape, Arc) for shape in item)


def test_a_text_that_shows_the_scale():
    """The program shows 1:1 for this, and the file has a code. One inside other words stays as it is."""
    texts = [found.shape for found in oldcad.read(OURS / "fields.cad").walk() if isinstance(found.shape, Text)]
    assert {text.text for text in texts} == {"1:1", "^52"}
    texts = [found.shape for found in oldcad.read(OURS / "annotation.cad").walk() if isinstance(found.shape, Text)]
    assert "scale ^07" in {text.text for text in texts}


@pytest.mark.parametrize(
    ("name", "kind", "text", "points"),
    [
        ("horizontal", "horizontal", "60.0", [(0, 0), (60, 0)]),
        ("vertical", "vertical", "40.0", [(0, 0), (0, 40)]),
        ("parallel", "along", "50.0", [(0, 0), (40, 30)]),
        ("diameter", "diameter", "Ø40.0", None),
        ("radius", "radius", "R20.0", None),
        ("angle", "angle", "45.0°", None),
    ],
)
def test_dimensions(name, kind, text, points):
    dimension = last(f"dim-{name}")
    assert isinstance(dimension, Dimension)
    assert (dimension.kind, dimension.text) == (kind, text)
    if points:
        assert dimension.places[:2] == points


def test_round_dimensions():
    across, out = last("dim-diameter").places, last("dim-radius").places
    assert math.dist(*across[:2]) == near(40)
    assert math.dist(*out[:2]) == near(20) and out[1] == near((0, 0))
    first, second, middle = last("dim-angle").places[:3]
    assert (middle, first[1], second[0]) == (near((0, 0)), near(0), near(second[1]))


def test_several_dimensions():
    chain = [shape.text for shape in shapes("dim-chain") if isinstance(shape, Dimension)]
    assert sorted(chain) == ["30.0", "40.0"]
    for name in ("multiple-parallel", "reference"):
        assert [shape.text for shape in shapes(f"dim-{name}")[1:]] == ["60.0"] * 3


def test_hatches():
    for name, distance, angle in (("45", 5, 45), ("30-d2", 2, 30)):
        (hatch,) = hatches([last(f"hatch-{name}")])
        assert (hatch.spacing, degrees(hatch.angle)) == (near(distance), [angle])
    assert [edge.radii[0] for edge in last("hatch-hole").boundaries] == [30, 12]


def test_fills():
    """How much is black was counted in the program's pictures. Its 20% has less than that."""
    for percent, black in ((20, 6), (50, 32)):
        area = last(f"hatch-gray{percent}")
        assert isinstance(area, Area)
        assert sum(row.bit_count() for row in area.fill.dots) == black
    for name, table in (("material", tables.MATERIALS), ("pattern", tables.PATTERNS)):
        assert bytes(last(f"hatch-{name}").fill.dots).hex() == table[1][1]  # the first in each list


def test_symbols():
    drawing = oldcad.read(FINE / "sym-once.cad")
    (symbol,) = drawing.symbols
    assert symbol.name == "sym1"
    inside = [shape for item in symbol.children for shape in item.shapes]
    assert sorted(shape.points for shape in inside if isinstance(shape, Line)) == [[(0, 0), (0, 10)], [(0, 0), (20, 0)]]
    (circle,) = (shape for shape in inside if isinstance(shape, Arc))
    assert (circle.centre, circle.radius) == (near((20, 10)), near(5))


@pytest.mark.parametrize(
    ("name", "x", "y"),
    [
        ("twice", (1, 0), (0, 1)),
        ("rot90", (0, 1), (-1, 0)),
        ("scaled", (2, 0), (0, 0.5)),
        ("mirrored", (-1, 0), (0, 1)),
    ],
)
def test_copies_of_symbols(name, x, y):
    places = [shape.place for shape in shapes(f"sym-{name}") if isinstance(shape, Reference)]
    (other,) = (place for place in places if near(place.origin[:2]) != (0, 0))
    assert (other.origin[:2], other.x[:2], other.y[:2]) == (near((40, -30)), near(x), near(y))


def test_a_library():
    drawing = oldcad.read(OURS / "pin-profile.bib")
    (symbol,) = drawing.symbols
    inside = {type(shape): shape for item in symbol.children for shape in item.shapes}
    assert (symbol.name, inside[Line].points) == ("pin-profile", [near((0, 0)), near((100, 0))])
    assert (inside[Arc].centre, inside[Arc].radius) == (near((35, 30)), near(10))


def exported(name):
    """The lines and circles in one of the program's own DXF files, without a DXF reader."""
    text = (FINE / f"{name}.dxf").read_bytes().decode("mac_roman")
    lines = [line.strip() for line in text.splitlines()]
    found, inside = [], False
    for code, value in zip(lines[::2], lines[1::2], strict=False):
        if (code, value) == ("2", "ENTITIES"):
            inside = True
        elif inside and code == "0":
            found.append({"0": value})
        elif inside:
            found[-1].setdefault(code, value)
    return found


def test_against_the_export():
    """Everything that's a line, a circle or an arc in the program's DXF is where we have it."""
    drawing = oldcad.read(FINE / "everything.cad")
    loose = [shape for item in drawing.objects for shape in item.shapes]
    loose += [part for shape in loose if isinstance(shape, Outline) for part in shape.parts]
    lines = [shape.points for shape in loose if isinstance(shape, Line) and len(shape.points) == 2]
    # The corners of a rounded rectangle are ellipses here.
    arcs = [
        (shape, shape.radius if isinstance(shape, Arc) else shape.radii[0])
        for shape in loose
        if isinstance(shape, Arc | Ellipse)
    ]
    seen = {"LINE": 0, "CIRCLE": 0, "ARC": 0}
    for item in exported("everything"):
        kind = item["0"]
        if kind not in seen:
            continue
        seen[kind] += 1
        if kind == "LINE":
            ends = [tuple(float(item[code]) for code in pair) for pair in (("10", "20"), ("11", "21"))]
            assert any(
                all(math.dist(a, b) < 1e-3 for a, b in zip(ends, way, strict=True))
                for points in lines
                for way in (points, points[::-1])
            )
        else:
            centre, radius = (float(item["10"]), float(item["20"])), float(item["40"])
            same = [arc for arc, size in arcs if math.dist(arc.centre, centre) < 1e-3 and abs(size - radius) < 1e-3]
            assert same
            if kind == "ARC":
                turns = float(item["50"]), float(item["51"])
                assert any(
                    abs((math.degrees(mine) - other + 180) % 360 - 180) < 1e-3
                    for mine, other in zip((same[0].start, same[0].end), turns, strict=True)
                )
    assert all(seen.values()), seen


def test_an_ellipse_against_the_export():
    """The program makes short lines of it, and each of their ends is on ours."""
    ellipse = only("ellipse-arc")
    text = (FINE / "ellipse-arc.dxf").read_bytes().decode("mac_roman")
    lines = [line.strip() for line in text.splitlines()]
    pairs = list(zip(lines[::2], lines[1::2], strict=False))
    starts = [place for place, pair in enumerate(pairs) if pair == ("0", "VERTEX")]
    points = [tuple(float(dict(pairs[start + 1 : start + 9])[code]) for code in ("10", "20")) for start in starts]
    assert len(points) == 341
    across, up = ellipse.radii
    assert all(math.hypot(x / across, y / up) == near(1, abs=1e-4) for x, y in points)
    turns = [math.degrees(math.atan2(y / up, x / across)) % 360 for x, y in (points[0], points[-1])]
    assert sorted(turns) == near([30, 200], abs=0.01)


OTHERS = sorted(path for path in DATA.rglob("*") if path.is_file() and OURS not in path.parents)[::3]


def test_nothing_else_is_taken_for_one():
    assert len(OTHERS) > 1000
    assert [path.name for path in OTHERS if cadintosh.accepts(path.read_bytes())] == []


@pytest.mark.parametrize("path", sorted(DATA.rglob("*.[cC][aA][dD]")), ids=lambda path: path.name)
def test_other_programs_that_use_the_same_ending(path):
    assert cadintosh.accepts(path.read_bytes()) == (OURS in path.parents and NOT_ALONE not in path.parts)


@pytest.mark.parametrize("size", [0, 1, 4, 100, 5000, 30000])
def test_blank_and_random_data(size):
    chance = random.Random(size)
    assert not cadintosh.accepts(bytes(size))
    assert not any(cadintosh.accepts(chance.randbytes(size)) for _ in range(50))


def test_cut_short():
    data = (FINE / "everything.cad").read_bytes()
    whole = sum(1 for item in oldcad.read(data).everything() if item.shapes)
    with pytest.raises(FormatError):
        oldcad.read(data[:-8])  # the last of it isn't part of anything
    counts = []
    for size in itertools.chain(range(0, len(data) - 8, 97), [len(data) - 8]):
        try:
            drawing = cadintosh.read(data[:size], tolerant=True)
        except FormatError:
            assert not counts  # once there's enough to read something, more is never worse
            continue
        assert drawing.problem
        # The names of symbols are last, so until then what's in them is loose.
        counts.append(sum(1 for item in drawing.everything() if item.shapes))
    assert counts == sorted(counts) and (counts[0], counts[-1]) == (0, whole)


@pytest.mark.parametrize("name", ["everything", "dim-angle", "text-box", "sym-scaled", "hatch-hole", "spline"])
def test_damaged_files(name):
    """Anything can be wrong in one, but it's a drawing or an error, and doesn't take long."""
    data = (FINE / f"{name}.cad").read_bytes()
    size = len(raw.Document.parse(data).to_bytes())
    records = size - len(b"".join(record.data for record in raw.Document.parse(data).records))
    chance = random.Random(4)
    tracemalloc.start()
    read = 0
    for turn in range(100):
        broken = bytearray(data)
        for _ in range(chance.randrange(1, 4)):
            # Half of them are in the objects, as the settings are most of a file.
            place = chance.randrange(records if turn % 2 else 0, size)
            broken[place] = chance.choice((0, 1, 127, 128, 255, chance.randrange(256)))
        try:
            drawing = cadintosh.read(bytes(broken), tolerant=True)
        except FormatError:
            continue
        read += 1
        list(drawing.walk())
        try:
            cadintosh.write(drawing)
        except FormatError:
            pass
        if read % 10 == 0:
            raster.draw(drawing, (60, 60))
    assert tracemalloc.get_traced_memory()[1] < 100e6
    tracemalloc.stop()
    assert read > 10


def test_numbers_that_cannot_be_right():
    data = (FINE / "line-fraction.cad").read_bytes()
    place = data.index(struct.pack(">d", 45.6789012))
    for value in (math.nan, math.inf, 1e200):
        broken = data[:place] + struct.pack(">d", value) + data[place + 8 :]
        with pytest.raises(FormatError):
            oldcad.read(broken)


def test_a_few_bytes_that_start_the_same():
    """One of Cyber Sculpt's files does, and has 14."""
    assert not cadintosh.accepts((DATA / "cyber-sculpt-atari/fine/TLINE.TMP").read_bytes())
