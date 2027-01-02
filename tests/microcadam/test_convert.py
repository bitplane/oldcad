"""What's in the drawings, against the numbers that were typed in and the program's own DXF files."""

import itertools
import math
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import microcadam
from oldcad.formats.microcadam import document as raw
from oldcad.formats.microcadam.build import Builder
from oldcad.formats.microcadam.document import Document
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Conic,
    Dimension,
    Ellipse,
    Line,
    Lines,
    Marker,
    Reference,
    Text,
)
from oldcad.shared.curves import flatten
from oldcad.shared.ruling import pairs
from tests.microcadam.dxf import entities
from tests.microcadam.files import DATA, FILES, FINE, NAMES, fine, label

QUARTER = math.pi / 2


def shapes(name, kind, drawing=None):
    return [shape for item in (drawing or fine(name)).objects for shape in item.shapes if isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=label)
def test_nothing_is_left_out(path):
    assert oldcad.read(path).notes == []


@pytest.mark.parametrize(
    ("name", "ends"),
    [
        ("line", [(-2, -1), (2, 1)]),
        ("line-reversed", [(2, 1), (-2, -1)]),
        ("line-level", [(-2, 1), (2, 1)]),
        ("line-upright", [(1, -1), (1, 1)]),
        ("line-fractions", [(-1.23456, -0.98765), (2.71828, 1.41421)]),
        ("line-huge", [(-9000, -8000), (9000, 8000)]),
        ("line-tiny", [(0, 0), (0.002, 0.001)]),
        ("line-length", [(-1, 1), (0.5, 1)]),
        ("line-dash", [(-2, -1), (2, 1)]),
    ],
)
def test_lines(name, ends):
    (line,) = shapes(name, Line)
    points = line.points if name != "line-reversed" else line.points[::-1] if line.points[0][0] < 0 else line.points
    for point, typed in zip(points, ends, strict=True):
        assert point == pytest.approx(typed, abs=2e-3 if name == "line-huge" else 1e-5)


def test_multiline_is_one_line():
    (line,) = shapes("multiline", Line)
    assert line.points == [(-2, -1), (0, -1), (0, 1), (1, 1)]


@pytest.mark.parametrize(
    ("name", "centre", "radius", "start", "end"),
    [
        ("circle", (0, 0), 1, 0, 4 * QUARTER),
        ("circle-off", (1.5, -0.5), 0.75, 0, 4 * QUARTER),
        ("circle-tiny", (0, 0), 0.001, 0, 4 * QUARTER),
        ("circle-3points", (0, 0), 1, 0, 4 * QUARTER),
        ("arc-quarter", (0, 0), 1, 0, QUARTER),
        ("arc-3points", (0, 0), 1, 0, QUARTER),
        ("arc-reversed", (0, 0), 1, 2 * QUARTER, 5 * QUARTER),
        ("arc-across-0", (0, 0), 1, -QUARTER, 0),
    ],
)
def test_circles(name, centre, radius, start, end):
    (arc,) = shapes(name, Arc)
    assert arc.centre == pytest.approx(centre, abs=1e-6)
    assert (arc.radius, arc.start, arc.end) == pytest.approx((radius, start, end), abs=1e-5)


@pytest.mark.parametrize(("name", "angle"), [("ellipse", 0), ("ellipse-turned", 20), ("ellipse-upright", 90)])
def test_ellipses(name, angle):
    (ellipse,) = shapes(name, Ellipse)
    assert ellipse.centre == pytest.approx((0, 0), abs=1e-5)
    wide, narrow = ellipse.radii
    turned = math.degrees(ellipse.angle)
    if wide < narrow:
        wide, narrow, turned = narrow, wide, turned + 90
    assert (wide, narrow) == pytest.approx((1.5, 0.75), abs=1e-5)
    assert abs(math.remainder(turned - angle, 180)) < 1e-3
    assert abs(ellipse.end - ellipse.start) == pytest.approx(math.tau, abs=1e-5)


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("spline", [(-3, -1), (-2, 1), (-1, -0.5), (0, 1)]),
        ("spline-3points", [(-3, -1), (-2, 1), (-1, -0.5)]),
        ("spline-slope", [(-3, -1), (-2, 1), (-1, -0.5), (0, 1)]),
    ],
)
def test_splines_go_through_their_points(name, points):
    (curve,) = shapes(name, Bezier)
    assert curve.points[::3] == [pytest.approx(point, abs=1e-5) for point in points]
    if name == "spline-slope":
        assert curve.points[1][0] == pytest.approx(-3, abs=1e-5)


def test_conic_touches_its_lines():
    # A ratio of a half is a parabola, which doesn't need weights.
    (curve,) = shapes("conic", Bezier)
    start, leaves, arrives, end = curve.points
    assert start == pytest.approx((-1, -1), abs=1e-5)
    assert end == pytest.approx((1, -1), abs=1e-5)
    # Two thirds of the way to where the lines meet, at (0,1).
    assert leaves == pytest.approx((-1 / 3, 1 / 3), abs=1e-5)
    assert arrives == pytest.approx((1 / 3, 1 / 3), abs=1e-5)


def test_styles_and_colours():
    assert not any(shapes("line", Line)[0].pen.dashes)
    for name in ("line-dash", "line-cl", "line-phan", "line-dash-heavy"):
        assert any(shapes(name, Line)[0].pen.dashes), name
    assert shapes("line-heavy", Line)[0].pen.weight == shapes("line-dash-heavy", Line)[0].pen.weight == 2
    for number in (1, 2, 3, 7, 11):
        assert shapes(f"line-color{number}", Line)[0].pen.colour.number == number


def test_hidden_things():
    for name in ("line-hidden", "circle-hidden", "dim-hidden"):
        drawing = fine(name)
        hidden = [item for item in drawing.objects if not item.visible]
        assert hidden, name
        assert len(hidden) == len([item for item in drawing.objects if item.word == hidden[0].word]), name


@pytest.mark.parametrize(
    ("name", "text", "height", "angle"),
    [
        ("note", "ABC 123", 0.2, 0),
        ("note-size", "ABC 123", 0.4, 0),
        ("note-15deg", "ABC 123", 0.2, 15),
        ("note-90deg", "ABC 123", 0.2, 90),
        ("note-lowercase", "abc xyz", 0.2, 0),
        ("note-edited", "XYZ 123", 0.2, 0),
        ("note-signs", "+-*/=()#%&;:'\".,?°<>", 0.2, 0),
        ("note-long", "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789", 0.1, 0),
    ],
)
def test_notes(name, text, height, angle):
    (note,) = shapes(name, Text)
    assert note.text == text
    assert note.height == pytest.approx(height, abs=1e-6)
    assert math.degrees(note.angle) == pytest.approx(angle, abs=0.05)


def test_more_about_notes():
    assert math.degrees(shapes("note-slant", Text)[0].slant) == pytest.approx(20, abs=0.05)
    assert shapes("note-wide", Text)[0].width == pytest.approx(0.3)
    (note,) = shapes("note-spaced", Text)
    assert note.width * (1 + note.letter_spacing) == pytest.approx(0.4)  # from one letter to the next
    assert shapes("note-red", Text)[0].pen.colour.number == 3
    drawing = oldcad.read(DATA / "MC010042.XXX")
    assert [note.text for note in shapes("", Text, drawing)] == ["0.3,0", "SECOND"]


@pytest.mark.parametrize(
    ("name", "texts"),
    [
        ("dim-hz", ["4.000"]),
        ("dim-hz-2places", ["4.00"]),
        ("dim-vert", ["2.000"]),
        ("dim-aligned", ["2.828"]),
        ("dim-angle", ["45°0'0\""]),
        ("dim-radius", ["1.000 R"]),
        ("dim-diameter", ["2.000 DIA"]),
        ("dim-curve", ["6.283"]),
        ("dim-chain", ["2.000", "1.000"]),
        ("dim-base", ["2.000", "3.000"]),
        ("dim-label", ["4.000 REF"]),
    ],
)
def test_dimensions_say_what_was_measured(name, texts):
    said = [shape.text for shape in shapes(name, Dimension)]
    assert sorted(said) == sorted(texts)


def test_tolerances_are_drawn():
    seen = [found.shape.text for found in fine("dim-toleranced").walk() if isinstance(found.shape, Text)]
    assert "".join(seen).replace(" ", "").replace("\n", "") == "4.0000.050.02"


def test_symbols_are_what_was_typed():
    (arrow,) = shapes("sy-arrow", Line)
    assert arrow.points == [pytest.approx((-1, 0), abs=1e-6), pytest.approx((1, 0), abs=1e-6)]
    (dot,) = shapes("sy-dot", Arc)
    assert (dot.centre, dot.radius) == ((0, 0), 0.25)
    (box,) = shapes("sy-rect", Line)
    assert sorted(box.points) == [(-1, -0.5), (-1, 0.5), (1, -0.5), (1, 0.5)]
    assert not [item for item in fine("sy-rect").walk() if isinstance(item.shape, Area)]
    for name in ("sy-rect-fill", "sy-dot-fill", "sy-tri-fill", "sy-special-fill", "ditto-fill"):
        assert [item for item in fine(name).walk() if isinstance(item.shape, Area) and not pairs(item.shape.fill)], name


@pytest.mark.parametrize(
    ("name", "places"),
    [
        ("ditto", [((1, 0.5), 0, 1)]),
        ("ditto-twice", [((1, 0.5), 0, 1), ((-2, -1), 0, 1)]),
        ("ditto-turned", [((math.cos(math.pi / 6) - 0.25, 0.5 + 0.5 * math.cos(math.pi / 6)), 30, 1)]),
        ("ditto-scaled", [((2, 1), 0, 2)]),
        ("ditto-nested", [((1, 0), 0, 1)]),
    ],
)
def test_dittos(name, places):
    found = shapes(name, Reference)
    assert len(found) == len(places)
    for shape, (origin, angle, scale) in zip(found, places, strict=True):
        assert shape.place.origin[:2] == pytest.approx(origin, abs=1e-5)
        assert math.degrees(shape.place.angle) == pytest.approx(angle, abs=1e-3)
        assert shape.place.scale[:2] == pytest.approx((scale, scale), abs=1e-5)


def test_details_hold_what_was_drawn():
    drawing = fine("detail-unused")
    (detail,) = drawing.symbols
    lines = [shape.points for item in detail.children for shape in item.shapes if isinstance(shape, Line)]
    corners = {tuple(round(value, 5) + 0 for value in point) for line in lines for point in line}
    assert corners == {(0, 0), (1, 0), (0, 0.5)}
    assert not list(drawing.walk()) or not shapes("detail-unused", Reference)
    nested = fine("ditto-nested")
    inner = [shape for item in nested.symbols[1].children for shape in item.shapes if isinstance(shape, Reference)]
    assert [shape.place.origin[:2] for shape in inner] == [(0, 0), (0, 1)]


def test_sets_and_attributes():
    drawing = fine("group-set")
    (group,) = drawing.groups
    assert group.name == "PARTS"
    known = {item.id: item.word for item in drawing.objects}
    assert [known[number] for number in group.members] == ["line", "line"]
    values = [value.value for item in fine("group-attribute").objects for value in item.attributes.values()]
    assert values == ["STEEL"]


@pytest.mark.parametrize(
    ("name", "unit", "radius"),
    [
        ("unit-inch", "in", 1),
        ("unit-feet", "ft", 0.1),
        ("unit-mm", "mm", 25.4),
        ("unit-cm", "cm", 2.54),
        ("unit-meter", "m", 0.0254),
    ],
)
def test_units(name, unit, radius):
    drawing = fine(name)
    assert drawing.unit == unit
    assert shapes(name, Arc)[0].radius == pytest.approx(radius, rel=1e-6)


def test_things_outside_the_window_are_not_hidden():
    """The bit for being on the screen isn't the one for being hidden. The ends of this were too far away to see."""
    drawing = fine("line-huge")
    assert all(item.visible for item in drawing.objects)
    ends = [item for item in drawing.objects if item.word == "point" and not item.source.flags & raw.ON_SCREEN]
    assert len(ends) == 2


def test_lines_that_a_dimension_goes_without():
    for name, lines in (("dim-hz", 2), ("dim-hz-one-ext", 1)):
        (item,) = [item for item in fine(name).objects if item.word == "dimension"]
        upright = [
            s for s in item.picture if isinstance(s, Line) and s.points[0][0] == s.points[-1][0] and len(s.points) == 2
        ]
        assert len(upright) == lines, name


def test_drawing_can_have_its_own_colours():
    document = Document.parse(NAMES["line-color3"].read_bytes())
    settings = document.one(raw.SETTINGS)
    before = microcadam.read(document.to_bytes())
    assert (before.paper, before.palette[3]) == ((0, 0, 0), (255, 0, 0))
    choices = list(settings.words())
    choices[2], choices[15] = 0x20, 0x11
    settings.data = struct.pack(f"<{len(choices)}H", *choices)
    after = microcadam.read(document.to_bytes())
    # The program shows this blue as 0,80,167 and this red as 80,0,0.
    assert (after.paper, after.palette[3]) == ((0, 85, 170), (85, 0, 0))


def test_areas_are_over_lines():
    """It shows them after everything else, whichever was made first."""
    builder = Builder.new(1)
    box = struct.pack("<11f", 4, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0)
    builder.add(raw.SYMBOL, box, sort=6, style=1)
    builder.add(raw.LINE, struct.pack("<5f", 0, 1, 0.5, -1, 2))
    builder.finish()
    drawing = microcadam.read(builder.document.to_bytes())
    assert [item.word for item in drawing.objects] == ["line", "symbol"]


def test_hatching_is_as_far_apart_as_on_the_screen():
    def spacing(name):
        return next(pairs(s.fill)[0][1] for item in fine(name).walk() for s in [item.shape] if isinstance(s, Area))

    assert spacing("ditto-hatch-45") == pytest.approx(0.16 * 25.4)


def test_views():
    drawing = fine("view-aux")
    assert len(drawing.views) == 2
    (circle,) = [item for item in drawing.objects if any(isinstance(shape, Arc) for shape in item.shapes)]
    assert circle.view != next(item.view for item in drawing.objects if item.word == "line")


def test_points():
    (mark,) = [shape for shape in shapes("point-negative", Marker) if shape.points[0][:2] != (0, 0)]
    assert mark.points[0][:2] == (-1.5, -0.75)
    assert len(shapes("point-space", Marker)) >= 6


def near(point, line):
    """How far a point is from a line with corners."""
    least = math.inf
    for (x, y), (x1, y1) in itertools.pairwise(line):
        long = (x1 - x) ** 2 + (y1 - y) ** 2
        along = max(0, min(1, ((point[0] - x) * (x1 - x) + (point[1] - y) * (y1 - y)) / long)) if long else 0
        least = min(least, math.dist(point, (x + along * (x1 - x), y + along * (y1 - y))))
    return least


# In a DXF file arrowheads are 0.118 long and those of a drawing are 0.125, as the screen says too.
ARROW = 0.1245
# It has lines that the screen doesn't, and the slashes are inside the ends of a longer line.
MORE = {"dim-hz-one-ext", "dim-chain", "dim-iso-slash"}
DXF = [name for name in NAMES if (FINE / "dxf" / f"{name}.dxf").exists() and name not in MORE]


@pytest.mark.parametrize("name", DXF)
def test_has_what_the_programs_own_dxf_has(name):
    drawing = fine(name)
    ours = [s for item in drawing.everything() if item.visible for s in (*item.shapes, *item.picture)]
    lines = [
        [point[:2] for point in (*s.points, *(s.points[:1] if s.closed else ()))] for s in ours if isinstance(s, Line)
    ]
    lines += [[point[:2] for point in line] for s in ours if isinstance(s, Lines) for line in s.lines]
    flat = [flatten(s, 1e-3) for s in ours if isinstance(s, (Conic, Bezier, BSpline, Ellipse, Arc))]
    size = max([1, *(abs(value) for line in lines for point in line for value in point)])
    close = 4e-3 * max(1, size / 100)
    checked = 0
    for kind, place, *rest in entities(FINE / "dxf" / f"{name}.dxf"):
        if kind == "line":
            end = rest[0]
            if math.dist(place, end) < ARROW and name.startswith(("dim", "mixed", "sy-arrow", "sy-balloon")):
                continue
            assert any(near(place, line) < close and near(end, line) < close for line in lines), (kind, place, end)
        elif kind == "circle":
            assert any(
                isinstance(s, Arc) and math.dist(s.centre[:2], place) < 2e-3 and abs(s.radius - rest[0]) < 2e-3
                for s in ours
            )
        elif kind == "arc":
            ends = [math.radians(angle) for angle in rest[1:]]
            assert any(
                isinstance(s, Arc)
                and math.dist(s.centre[:2], place) < 2e-3
                and abs(s.radius - rest[0]) < 2e-3
                and all(
                    abs(math.remainder(a - b, math.tau)) < 1e-3 for a, b in zip((s.start, s.end), ends, strict=True)
                )
                for s in ours
            )
        elif kind == "text":
            height, angle, text = rest
            if name.startswith("sy-balloon") or height < 0.09 and name == "dim-toleranced":
                continue  # which it puts in other places than the screen does
            first = text.replace(" ", "")
            found = [s for s in ours if isinstance(s, Text) and first in s.text.replace(" ", "").replace("\n", "")]
            assert found, text
            assert any(abs(s.height - height) < 2e-3 and abs(math.degrees(s.angle) - angle) < 0.1 for s in found)
        elif kind == "poly" and len(place) > 5:
            # Its curves are a few straight lines, up to 0.04 from the curve.
            assert any(near(point, line) < 0.05 for line in flat + lines for point in place[:1])
            best = min(max(near(point, line) for point in place) for line in flat + lines)
            assert best < (0.15 if name == "line-brk" else 0.05)
        elif kind == "insert" and place != (0, 0):
            assert any(isinstance(s, Reference) and math.dist(s.place.origin[:2], place) < 2e-3 for s in ours)
        checked += 1
    print(name, checked, "checked")


def test_drawings_from_the_film_are_whole():
    for path in (DATA / "film-gingerbread").glob("MC*.XXX"):
        drawing = oldcad.read(Path(path))
        assert len(list(drawing.walk())) > 20
