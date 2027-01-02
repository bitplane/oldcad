"""What's in CAD/DRAW's own files, against what was typed when they were drawn, which is in their README."""

import itertools
import math
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import caddraw
from oldcad.formats.caddraw import document as raw
from oldcad.formats.caddraw.document import Document
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Line, Lines, Marker, Outline, Reference
from oldcad.shared import curves
from oldcad.shared.ruling import pairs

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "cad-draw"
FILES = sorted([*OURS.rglob("*.mpg"), *OURS.rglob("*.tvl")])
near = pytest.approx


def shapes(name):
    return [shape for item in oldcad.read(OURS / f"{name}.mpg").objects for shape in item.shapes]


def points(name):
    """The points of the only shape in a drawing."""
    (shape,) = shapes(name)
    return [value for point in shape.points for value in point]


def flat(*places):
    return near([value for place in places for value in place], abs=1e-6)


def test_places_are_what_was_typed():
    assert points("line") == flat((20, -30), (120, -70))
    assert points("line_rev") == flat((120, -70), (20, -30))
    assert points("polyline") == flat((30, -40), (80, -55), (70, -90), (40, -75), (60, -60))
    assert points("scale2") == flat((10, -15), (60, -35))
    assert points("scale50") == flat((1000, -1500), (6000, -3500))
    assert points("origin") == flat((20, -30), (120, -70))


@pytest.mark.parametrize(
    ("name", "unit", "sheet", "typed"),
    [
        ("mbase", "mm", (210, 297), ((20, -30), (120, -70))),
        ("msheet", "mm", (420, 297), ((20, -30), (120, -70))),
        ("minch", "in", (210, 297), ((1, -1), (5, -3))),
        ("morigin", "mm", (210, 297), ((-30, 70), (70, 30))),
        ("mscale", "mm", (210, 297), ((10, -15), (60, -35))),
    ],
)
def test_the_settings_beside_a_drawing(name, unit, sheet, typed):
    path = OURS / "fine" / f"{name}.mpg"
    drawing = oldcad.read(path)
    assert (drawing.unit, drawing.front.size) == (unit, sheet)
    assert [value for point in drawing.objects[0].shapes[0].points for value in point] == flat(*typed)
    # Without that file there's no saying what the unit is, and lengths in the file are always in millimetres.
    alone = oldcad.read(path.read_bytes())
    assert (alone.unit, alone.front) == ("mm", None)


def test_where_a_drawing_is_on_its_sheet():
    # The line is from 20,30 to 120,70 from the top left of an A4, whatever the origin and the scale are.
    for name in ("mbase", "morigin", "mscale"):
        drawing = oldcad.read(OURS / "fine" / f"{name}.mpg")
        view = drawing.views[1]
        placed = [
            tuple(value / view.scale + start / view.scale for value, start in zip(point, view.origin, strict=True))
            for point in drawing.objects[0].shapes[0].points
        ]
        assert [value for point in placed for value in point] == flat((20, 267), (120, 227))


def test_layers():
    assert oldcad.read(OURS / "fine" / "mname.mpg").layers[2].name == "Plate"
    assert [item.layer for item in oldcad.read(OURS / "layers.mpg").objects] == [1, 2, 3]
    assert oldcad.read(OURS / "fine" / "lay5.mpg").objects[0].layer == 5


def test_hidden_and_coloured_layers(tmp_path):
    """The third has a colour for all that's on it and the second is hidden, which only the settings say."""
    data = bytearray((OURS / "fine" / "mbase.mpi").read_bytes())
    for number, fields in ((1, (b"Plate", 0, 0, 0, 0, 0, 0)), (2, (b"Bolts", 1, 1, 255, 0, 0, 0))):
        raw.LAYER.pack_into(data, raw.LAYERS + number * raw.LAYER.size, *fields)
    (tmp_path / "LAYERS.MPI").write_bytes(data)
    (tmp_path / "layers.mpg").write_bytes((OURS / "layers.mpg").read_bytes())
    drawing = oldcad.read(tmp_path / "layers.mpg")
    assert [(layer.name, layer.visible) for layer in drawing.layers.values()] == [
        ("", True), ("Plate", False), ("Bolts", True),
    ]  # fmt: skip
    assert [drawing.rgb(found.shape.pen.colour) or found.shape.pen.colour.by for found in drawing.walk()] == [
        (0, 0, 0), "layer",
    ]  # fmt: skip
    assert drawing.layers[3].colour.rgb == (255, 0, 0)


def test_groups():
    drawing = oldcad.read(OURS / "fine" / "grp2.mpg")
    assert [[drawing.objects[number - 1].word for number in group.members] for group in drawing.groups] == [
        ["triangle", "line"],
        ["circle", "circle"],
    ]
    assert len(oldcad.read(OURS / "group2.mpg").groups[0].members) == 3


def test_corners():
    found = [
        [(20, -20), (60, -25), (30, -50)],
        [(80, -20), (125, -30), (115, -55), (75, -45)],
        [(140, -20), (190, -20), (190, -45), (140, -45)],
    ]
    for shape, corners in zip(shapes("corners"), found, strict=False):
        assert shape.closed
        assert sorted(shape.points) == [near(corner) for corner in sorted(corners)]


def test_polygons():
    for shape, centre, on, corner in zip(
        shapes("polygon"), ((60, -60), None), ((85, -70), (130, -40)), ((80, -90), (175, -70)), strict=True
    ):
        middle = tuple(sum(values) / 5 for values in zip(*shape.points, strict=True))
        radius = math.dist(middle, shape.points[0])
        assert len(shape.points) == 5
        assert not centre or middle == near(centre)
        assert radius == near(math.dist(middle, on))
        # The first corner is towards the point that it was turned to.
        ways = [math.atan2(y - middle[1], x - middle[0]) for x, y in (shape.points[0], corner)]
        assert ways[0] == near(ways[1])


def test_circles():
    first, second, third, *ring = shapes("circles")
    assert (first.centre, first.radius) == (near((40, -40)), near(20))
    for point in (90, -30), (120, -45), (95, -60):
        assert math.dist(second.centre, point) == near(second.radius)
    assert (third.centre, third.radius) == (near((165, -40)), near(math.dist((150, -30), (180, -50)) / 2))
    assert [(edge.centre, edge.radius) for edge in ring] == [(near((50, -110)), near(25)), (near((50, -110)), near(15))]


def test_arcs():
    first, second, sector, part = shapes("arcs")
    assert (first.centre, first.radius) == (near((40, -60)), near(20))
    assert (first.start, first.end) == near((0, math.atan2(30, 5)))
    ends = [
        tuple(at + second.radius * turn(angle) for at, turn in zip(second.centre, (math.cos, math.sin), strict=True))
        for angle in (second.start, second.end)
    ]
    assert sorted(ends) == [near((100, -60)), near((140, -50))]
    assert math.dist(second.centre, (115, -35)) == near(second.radius)
    arc, line = sector.parts
    assert (arc.centre, arc.radius, line.points[1]) == (near((50, -130)), near(25), near((50, -130)))
    assert [edge.radius for edge in part.parts[::2]] == near([25, 15])


def test_ellipses():
    first, second, third = shapes("ellipses")
    assert (first.centre, sorted(first.radii)) == (near((50, -40)), near([15, 30]))
    assert (second.centre, sorted(second.radii)) == (near((140, -45)), near([15, 30]))
    # It goes through the ends of its half axes, which weren't square to each other.
    for x, y in (90, -100), (70, -85):
        across, up = x - third.centre[0], y - third.centre[1]
        cos, sin = math.cos(third.angle), math.sin(third.angle)
        a, b = (across * cos + up * sin) / third.radii[0], (up * cos - across * sin) / third.radii[1]
        assert a * a + b * b == near(1)


def test_parabolas():
    first, second = shapes("parabola")
    for shape, passes in ((first, [(50, -80), (90, -60)]), (second, [(110, -90), (170, -80), (135, -40)])):
        curve = curves.flatten(shape, 1e-4)
        for point in passes:
            assert min(math.dist(point, other) for other in curve) < 0.3


def test_curves():
    (bezier,) = shapes("bezier")
    assert isinstance(bezier, Outline)
    curve, line = bezier.parts
    assert [value for point in curve.points for value in point] == flat((30, -60), (45, -20), (90, -30), (110, -70))
    assert line.points[-1] == near((150, -50))
    (spline,) = shapes("spline")
    assert isinstance(spline, Bezier)
    assert spline.points[::4] == [near(p) for p in ((30, -60), (45, -20), (90, -30), (110, -70), (150, -50))]
    assert shapes("fine/splbig2")[0].points == [near((10, -200)), near((200, -40))]


def test_outlines():
    (hole,) = shapes("hole")
    assert isinstance(hole, Area)
    assert hole.boundaries == [
        [near(point) for point in ((30, -30), (120, -40), (110, -100), (40, -90))],
        [near(point) for point in ((60, -50), (90, -55), (70, -80))],
    ]
    assert hole.fill.colour == Colour(rgb=(0, 153, 51))
    ((mixed,),) = (shape.boundaries for shape in shapes("mixout"))
    assert [type(part) for part in mixed.parts] == [Line, Bezier, Line]
    assert mixed.parts[1].points == [near(point) for point in ((60, -30), (80, -10), (110, -25), (130, -70))]


def test_looks():
    assert [shape.pen.width for shape in shapes("widths")] == near([0.13, 0.18, 0.25, 0.35, 0.5, 0.7, 1, 2.5, 10])
    styles = [shape.pen.dashes for shape in shapes("styles")]
    assert [len(dashes) for dashes in styles] == [0, 0, 0, 2, 2, 4, 4, 6, 6, 2, 2]
    solid, *ruled = shapes("fills")
    assert solid.fill.colour == Colour(rgb=(255, 255, 153))
    assert {(shape.fill.colour.rgb, shape.fill.back.rgb) for shape in ruled} == {((255, 128, 0), (255, 255, 153))}
    ways = [[round(math.degrees(angle)) for angle, _ in pairs(shape.fill)] for shape in ruled]
    assert ways == [[0], [90], [45], [135], [0, 90], [45, 135]]
    _, filled, outline, both, clear = shapes("modes")
    assert filled.pen is None
    assert isinstance(outline, Line)
    assert both.fill.back is None
    assert both.pen.width == 1
    assert (clear.fill.back, len(pairs(clear.fill))) == (None, 1)


def test_an_open_line_that_is_filled_still_shows():
    assert oldcad.read(OURS / "polyfill.mpg").objects[0].picture


def test_hatching_and_marks():
    (_, hatch), marks = shapes("hatch"), shapes("marks")
    assert isinstance(hatch, Lines)
    for (ax, ay), (bx, by) in hatch.lines:
        assert math.degrees(math.atan2(by - ay, bx - ax)) % 180 == near(45)
    places = sorted((y - x) / math.sqrt(2) for (x, y), _ in hatch.lines)
    assert [b - a for a, b in itertools.pairwise(places)] == near([2] * (len(places) - 1))
    assert marks == [Marker("point", [near(point)]) for point in ((30, -40), (80, -55), (50, -90))]


@pytest.mark.parametrize(
    ("name", "text", "kind"),
    [
        ("dimfont", "92.2", "aligned"),
        ("dimscal", "46.1", "aligned"),
        ("dimscale", "4609.77", "aligned"),
        ("dimtext", "ab92.2cd", "aligned"),
        ("dimrad", "R 30", "radius"),
        ("dimdia", "Ø 50", "diameter"),
        ("dimang", "38.66°", "angle"),
        ("dimarc", "56.41", "arc length"),
        ("fine/dimdig0", "92", "aligned"),
    ],
)
def test_dimensions(name, text, kind):
    (shape,) = shapes(name)
    assert isinstance(shape, Dimension)
    assert (shape.text, shape.kind) == (text, kind)


def test_details():
    document = oldcad.read(OURS / "details.mpg").source
    said = {name: document.details[name] for name in ("title", "topic", "comment")}
    assert said == {"title": "Title words", "topic": "Topic words", "comment": "Comment words"}


def test_a_library():
    drawing = oldcad.read(OURS / "fine" / "shapes.tvl")
    (symbol,), (copy,) = drawing.symbols, drawing.objects
    assert symbol.name == "Ring"
    (ring,) = symbol.children[0].shapes
    # It's held by its lowest point.
    assert (ring.centre, ring.radius) == (near((0, 15)), near(15))
    assert isinstance(copy.shapes[0], Reference)
    assert len(list(drawing.walk())) == 1


# What is one of its files, and what isn't.


def test_no_other_program_has_files_like_these():
    others = [path for path in DATA.rglob("*") if path.is_file() and path.suffix != ".md" and path not in FILES]
    assert len(others) > 1000
    for path in others:
        with path.open("rb") as file:
            assert not caddraw.accepts(file.read(1024)), path


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_nothing_else_takes_these(path):
    assert oldcad.identify(path.read_bytes()) == [oldcad.FORMATS["caddraw"]]


def test_films_are_something_else():
    whole = (OURS / "line.mpg").read_bytes()
    film = b"\0\0\1\xba" + whole[4:], b"\0\0\1\xb3" + bytes(2000), b"TommySoftware MPI 1.00".ljust(2000, b"\0")
    for data in (*film, whole[:0x2E0], raw.DRAWING.ljust(2000, b"\0"), b"", b"TommySoftware TVG 4.00;"):
        assert not caddraw.accepts(data)


# Files that are damaged.


def test_a_file_that_is_cut_short():
    data = (OURS / "group.mpg").read_bytes()
    for size in range(raw.HEAD, len(data), 7):
        with pytest.raises(FormatError):
            oldcad.read(data[:size])
        drawing = oldcad.read(data[:size], tolerant=True)
        assert drawing.problem
        assert len(drawing.objects) == len(Document.parse(data[:size], True).records)
    assert len(oldcad.read(data[:-1], tolerant=True).objects) == 2


@pytest.mark.parametrize(
    "name", ["corners", "arcs", "circles", "ellarcs", "polygon", "zigzag", "spline", "mixout", "dimang", "fine/arrow2"]
)
def test_wrong_bytes_never_break_it(name):
    data = (OURS / f"{name}.mpg").read_bytes()
    for place in range(0x2E0, len(data), 3):
        for value in (0, 0x7F, 0xFF):
            wrong = bytearray(data)
            wrong[place : place + 2] = bytes((value, value))
            try:
                drawing = oldcad.read(bytes(wrong), tolerant=True)
            except FormatError:
                continue
            for item in drawing.objects:
                assert all(curves.strokes(shape, 1) is not None for shape in item.picture if not hasattr(shape, "text"))


def test_a_huge_number_of_corners_or_teeth():
    data = bytearray((OURS / "polygon.mpg").read_bytes())
    place = data.index(struct.pack("<I", 5), raw.HEAD + raw.RECORD.size)
    struct.pack_into("<I", data, place, 0xFFFFFFFF)
    assert len(oldcad.read(bytes(data)).objects[0].shapes[0].points) <= 10000


def test_something_unknown_gets_a_note_and_stays():
    data = bytearray((OURS / "line.mpg").read_bytes())
    struct.pack_into("<H", data, raw.HEAD + 60, 77)
    drawing = oldcad.read(bytes(data))
    assert [note.text for note in drawing.notes] == ["There's something that oldcad doesn't know"]
    assert caddraw.write(drawing) == (bytes(data), [])


def test_kinds_that_are_only_shapes():
    kinds = {type(shape) for name in ("arcs", "ellarcs") for shape in shapes(name)}
    assert kinds == {Arc, Ellipse, Outline}
