"""X-CAD's objects as general shapes."""

import math
from pathlib import Path

import pytest

from oldcad.errors import FormatError
from oldcad.formats import xcad
from oldcad.model import drawing as model
from oldcad.model import shapes
from oldcad.model.shapes import Colour, Pen
from tests.hatching import hatches
from tests.xcad import build
from tests.xcad.build import entity, pack, points

DATA = Path(__file__).parents[1] / "data" / "xcad"
LINE, ARC, ELLIPSE, POINT, POLYGON, SPLINE = 8, 4, 5, 6, 7, 9
HATCH, TEXT, NODE, DIMENSION, SYMBOL, TERMINAL, NETLINE = range(10, 17)
WHOLE = 0, math.tau


def sample(name):
    return xcad.read((DATA / f"{name}.xdr").read_bytes())


def only(*blocks, kind=LINE, **fields):
    """The one object in a drawing that has nothing else."""
    (item,) = xcad.read(build.plain(entity(1025, kind, *blocks, **fields))).objects
    return item


RED, GREEN, BLUE = Colour(2, (255, 0, 0)), Colour(3, (0, 255, 0)), Colour(4, (0, 0, 255))


def shape(kind, *blocks):
    (found,) = only(*blocks, kind=kind).shapes
    return found


def drawn(*lists, kind=LINE, blocks=(), **fields):
    (item,) = xcad.read(build.drawing(entity(1025, kind, *blocks, lists=lists, **fields))).objects
    return item


def test_drawing():
    drawing = sample("lines")
    assert (drawing.program, drawing.problem) == ("X-CAD", "")
    assert (drawing.front.name, drawing.front.size, drawing.front.unit) == ("SHEET", (297, 210), "mm")
    assert drawing.millimetres == (297, 210)
    assert drawing.paper == (255, 255, 255)
    assert len(drawing.objects) == 36
    assert drawing.source.revision == 100
    item = drawing.objects[0]
    assert (item.id, item.word, item.layer, item.view, item.depth) == (1025, "line", 0, 0, 3)
    assert item.shapes == [shapes.Line([(15, 200), (135, 200)], Pen())]
    assert item.source.index == 1025


@pytest.mark.parametrize(
    ("name", "kinds"),
    [
        ("lines", {}),
        ("curves", {}),
        ("fills", {"cross-hatch"}),
        ("text", {"text", "construction point"}),
        ("symbols", {"symbol", "text"}),
        ("dimensions", {"dimension", "text"}),
        ("edited", {"text"}),
        ("layers", {"text"}),
        ("small", {}),
    ],
)
def test_plain_shapes_are_the_same_as_their_strokes(name, kinds):
    assert {item.word for item in sample(name).objects if not item.exact} == set(kinds)


def test_palettes():
    three, six = ((2, sub, pack("9H", *[value] * 9)) for sub, value in ((3, 0x111), (6, 0x222)))
    layers = 2, 4, bytes(256)
    for blocks, colour in (((six, three), 17), ((six,), 34), ((), 255)):
        drawing = xcad.read(build.drawing(first=entity(1, 0, layers, *blocks)))
        assert drawing.paper == (colour,) * 3
    short = xcad.read(build.drawing(first=build.settings(palette=(0x123, 0x456))))
    assert short.palette[:3] == ((17, 34, 51), (68, 85, 102), (170, 0, 0))
    assert len(short.palette) == 8


def test_older_programs_draw_on_the_first_colour():
    assert xcad.read(build.drawing(revision=3)).paper == (0, 0, 0)
    assert xcad.read(build.drawing(revision=100)).paper == (255, 255, 255)


def test_layers():
    name = 2, 1, build.name("WALLS", 16) + pack("h", 5)
    choice = 2, 2, build.name("INSIDE", 16) + pack("16H", 0b100001, *[0] * 15)
    drawing = xcad.read(build.drawing(first=build.settings(name, choice, colours=bytes([0x82, 0x03]))))
    assert drawing.layers[0] == model.Layer(0, RED)
    assert drawing.layers[1] == model.Layer(1, GREEN, was_visible=False)
    assert (drawing.layers[5].name, len(drawing.layers)) == ("WALLS", 256)
    assert drawing.layer_lists == {"INSIDE": [0, 5]}


def test_views():
    drawing = sample("viewports")
    assert [(view.name, view.unit, view.ratio) for view in drawing.views.values()][:2] == [
        ("SHEET", "mm", 1),
        ("PLAN", "m", 10),
    ]
    assert [view.scale for view in drawing.views.values()][:2] == [1, pytest.approx(10)]
    moved = entity(3, 1, build.viewport("MOVED", (5, 4), 1, (1, 2), 1000.0, (50, 20)), (18, 0, pack("d", 1)))
    view = xcad.read(build.drawing(moved)).views[1]
    assert (view.size, view.unit, view.scale, view.open) == ((5, 4), "cm", 1, True)
    assert (view.origin, view.corner) == ((1, 2), (50, 20))


@pytest.mark.parametrize("fields", [{"units": 7}, {"size": (0, 5)}, {"scale": -1.0}])
def test_refuses_impossible_views(fields):
    with pytest.raises(FormatError):
        xcad.read(build.drawing(second=build.sheet(**fields)))


def test_lines():
    corners = points(0, 0, 5, 0, 5, 5, 0, 0)
    hidden = 20, 0, pack("4d", 1, 0, 2, 0)
    assert shape(LINE, points(0, 0, 5, 0), hidden).hidden == [((1, 0), (2, 0))]
    assert not shape(LINE, points(0, 0, 0, 0)).closed
    assert shape(3, corners).closed
    assert shape(NETLINE, points(0, 0, 5, 0)) == shapes.Line([(0, 0), (5, 0)], Pen())


def test_curves():
    assert shape(ARC, points(5, 5), (5, 0, pack("3d", 2, 0, 1))) == shapes.Arc((5, 5), 2, 0, 1, Pen())
    ellipse = shape(ELLIPSE, points(5, 5), (6, 0, pack("5d", 2, 1, 0.5, math.pi / 4, math.tau + math.pi / 4)))
    # The file has the direction from the middle, which isn't the same as the angle in the formula.
    assert (ellipse.radii, ellipse.angle) == ((2, 1), 0.5)
    assert ellipse.start == pytest.approx(math.atan2(2, 1))
    assert ellipse.end == pytest.approx(math.tau + math.atan2(2, 1))
    assert shape(SPLINE, points(0, 0, 1, 1, sub=4)) == shapes.Spline([(0, 0), (1, 1)], Pen(), True)
    assert not shape(SPLINE, points(0, 0, 1, 1)).closed


def test_areas():
    boundaries = points(0, 0, 5, 0, 5, 5, sub=2), points(1, 1, 2, 1, 2, 2, sub=3)
    area = shape(POLYGON, *boundaries)
    assert area == shapes.Area([[(0, 0), (5, 0), (5, 5)], [(1, 1), (2, 1), (2, 2)]], shapes.Fill())
    hatch = shape(HATCH, *boundaries, (8, 0, pack("2d", 2, 0.5)))
    (hatch,) = hatches([hatch])
    assert (hatch.boundaries, hatch.spacing, hatch.angle) == (area.boundaries, 2, 0.5)


@pytest.mark.parametrize(
    ("kind", "flags", "fill", "pen"),
    [
        (1, 0x20, shapes.Fill(), None),
        (1, 0x60, shapes.Fill(BLUE), None),
        (1, 0xE8, shapes.Fill(BLUE, shade="half-tone"), Pen()),
        (32, 0x20, shapes.Fill(shade="shadow"), None),
        (8, 0x20, shapes.Fill(pattern="BRICK"), None),
    ],
)
def test_fills(kind, flags, fill, pen):
    font = 4, 4, pack("BxBB", kind, flags, 4) + build.name("BRICK", 12)
    area = shape(POLYGON, font, points(0, 0, 5, 0, 5, 5, sub=2))
    assert (area.fill, area.pen) == (fill, pen)


def test_pens():
    ends = points(0, 0, 5, 0)
    assert shape(LINE, ends, (4, 1, b"\3\3")).pen == Pen(3, (4, 4, 4, 4))
    assert shape(LINE, ends, (4, 1, b"\0\0")).pen == Pen(1)
    assert shape(LINE, ends, (4, 1, b"\1\x14")).pen.dots == (8, 8)  # only 16 styles
    assert shape(LINE, ends, (4, 2, build.name("FENCE", 16) + pack("f", 1))).pen == Pen(name="FENCE")
    assert shape(LINE, ends, build.soft_font(1, 2)).pen == Pen(width=2, filled=False)
    assert shape(LINE, ends, build.soft_font(0x61, 2, colour=2)).pen == Pen(width=2, colour=RED)
    assert shape(LINE, ends, build.soft_font(32, 2, (4, -1))).pen == Pen(dashes=(4, 1))


def test_text():
    style = build.text_style(10, 6, 1, 0.25, 0.5, 1, 5, 2)
    assert shape(TEXT, points(5, 6), style, build.text("Two\nlines")) == shapes.Text(
        (5, 6), "Two\nlines", "STANDARD", 10, 6, 1, 0.5, "right", 0.25, 2, False, True
    )
    found = shape(TEXT, points(5, 6), build.text_style(align=9))
    assert (found.text, found.align, found.proportional, found.mirrored) == ("", "right", True, False)


def test_symbols_and_marks():
    place = 16, 0, pack("3dH", 2, 3, 0.5, 65)
    assert shape(SYMBOL, points(5, 6), build.text("TREE"), place) == shapes.Reference(
        "TREE", shapes.Place.at((5, 6), (2, 3), 0.5, True)
    )
    assert shape(POINT, points(5, 6)) == shapes.Marker("construction point", [(5, 6)])
    assert shape(NODE, points(5, 6)).kind == "text node"
    assert shape(TERMINAL, points(5, 6)).kind == "terminal"


def test_dimensions():
    found = sample("dimensions")
    kinds = {item.shapes[0].kind for item in found.objects if item.word == "dimension"}
    assert kinds == {"horizontal", "vertical", "linear", "diametric", "radial"}
    details = 19, 0, pack("BB11dBB", 77, 1, *range(10), 4, 0, 3)
    dimension = shape(DIMENSION, details, build.text("About a mile"), build.text_style())
    assert (dimension.kind, dimension.text, dimension.radius) == ("unknown", "About a mile", 4)
    assert dimension.places == [(0, 1), (2, 3), (4, 5)]
    assert (dimension.style.source.style, dimension.text_style.height) == (None, 10)


@pytest.mark.parametrize("kind", [LINE, ARC, ELLIPSE, POLYGON, HATCH, TEXT, SYMBOL, DIMENSION, 20])
def test_nothing_is_made_up_for_missing_data(kind):
    assert only(kind=kind).shapes == []
    if kind not in (LINE, POLYGON):
        assert only(points(1, 1), kind=kind).shapes == []


def test_attributes_and_relations():
    oak = 22, 4, pack("H", 34) + b"Oak\0"
    count = 22, 2, pack("Hi", 35, 6)
    data = build.plain(entity(34, 2, build.text("WOOD")), entity(1025, LINE, oak, count, (13, 100, pack("H", 1026))))
    (item,) = xcad.read(data).objects
    assert item.attributes == {"WOOD": "Oak", "35": [6]}
    assert item.relations == [model.Relation("children", 100, [1026])]


def test_strokes():
    item = drawn(
        build.strokes(1, 0x203, (0, 0, 10, 0)),
        build.strokes(2, 0x134, (0, 0, 10, 0, 0, 5)),
        build.strokes(3, 0x240, (0, 0, 10, 0, 0, 5), pattern="BRICK"),
        build.mark(1, 5, 5),
        build.mark(9, 5, 5),
        (9, b"\0\0"),
        layer=250,
        layer_offset=8,
    )
    lines, area, wide, triangle, dot = item.drawn
    assert lines == shapes.Lines([[(0, 0), (10, 0)]], Pen(2, (4, 4, 4, 4)), layer=2)
    assert (area.fill, area.pen) == (shapes.Fill(BLUE, shade="half-tone"), Pen())
    assert (wide.fill, wide.pen) == (shapes.Fill(pattern="BRICK", shade="shadow"), None)
    assert (triangle.kind, dot.kind) == ("triangle", "dot")
    assert item.picture is item.drawn


def test_what_to_draw():
    ends, same = points(10, 10, 20, 10), build.strokes(1, 0x100, (10, 10, 20, 10))
    assert only(ends).drawn is None
    assert only(ends).picture == only(ends).shapes
    assert drawn(same, blocks=[ends]).picture == only(ends).shapes
    # X-CAD shows nothing for these.
    item = drawn(blocks=[ends])
    assert (item.drawn, item.picture) == ([], [])


@pytest.mark.parametrize(
    ("blocks", "lists", "fields"),
    [
        ([], [build.strokes(1, 0x100, (10, 10, 20, 11))], {}),  # somewhere else
        ([], [build.strokes(1, 0x100, (10, 10, 15, 10, 20, 10))], {}),  # another point
        ([], [build.strokes(1, 0x200, (10, 10, 20, 10))], {}),  # another weight
        ([], [build.strokes(1, 0x100, (10, 10, 20, 10))], {"layer_offset": 1}),
        ([], [build.strokes(1, 0x100, (10, 10, 20, 10), (30, 10, 40, 10))], {}),
        ([], [build.strokes(1, 0x100, (10, 10, 20, 10))] * 2, {}),
        ([], [build.mark(0, 10, 10)], {}),
        ([(20, 0, pack("4d", 12, 10, 13, 10))], [build.strokes(1, 0x100, (10, 10, 20, 10))], {}),
        ([], [build.strokes(1, 0x100, (10, 10, 20, 10))], {"view": 5}),  # there's no such view
    ],
)
def test_strokes_win_when_they_differ(blocks, lists, fields):
    assert not drawn(*lists, blocks=[points(10, 10, 20, 10), *blocks], **fields).exact


def test_curves_that_differ_from_their_strokes():
    size = 5, 0, pack("3d", 10, 0, math.pi / 2)
    corner = [
        value
        for step in range(10)
        for value in (50 + 10 * math.cos(step * math.pi / 18), 50 + 10 * math.sin(step * math.pi / 18))
    ]
    for numbers, exact in ((corner, True), (corner[:-2], False), ([60, 50, 50, 50, 50, 60], False)):
        assert drawn(build.strokes(1, 0x100, numbers), kind=ARC, blocks=[points(50, 50), size]).exact is exact


def test_letters_always_come_from_strokes():
    blocks = points(10, 10), build.text_style(), build.text("I")
    assert not drawn(build.strokes(1, 0x100, (10, 10, 10, 20)), kind=TEXT, blocks=blocks).exact


def test_areas_that_differ_from_their_strokes():
    boundary = points(0, 0, 9, 0, 9, 9, sub=2)
    for style, exact in ((0, True), (0x12, False)):
        assert drawn(build.strokes(2, style, (0, 0, 9, 0, 9, 9)), kind=POLYGON, blocks=[boundary]).exact is exact


def test_damage_is_passed_on():
    data = build.drawing(entity(1025, LINE, points(0, 0, 1, 1)))
    assert xcad.read(data[:-3], tolerant=True).problem == "The X-CAD drawing is cut short"
