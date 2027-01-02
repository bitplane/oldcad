"""Files that we write for EasyCAD. The program opened ones like these, and what it saved from them was the same."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import easycad
from oldcad.formats.easycad import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Fill,
    Line,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import raster
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
RED, BLUE = Colour(2, (255, 0, 0)), Colour(3, (0, 0, 255))
PEN = Pen(colour=RED)
WHOLE = sorted((DATA / "easycad").rglob("*.ECW"))


def new(*shapes, unit="mm", paper=(255, 255, 255), **others):
    objects = [drawing.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {1: drawing.Layer(1, RED, "Plan")}
    return drawing.Drawing("test", objects, unit, layers=layers, paper=paper, **others)


def again(original):
    data, notes = easycad.write(original)
    return oldcad.read(data), [note.text for note in notes]


def picture(one, frame):
    left, bottom, right, top = frame.box
    scale = 400 / max(right - left, top - bottom, 1e-9)
    return raster.render(one, (410, 410), (scale, scale), 1 / scale, frame).convert("L")


@pytest.mark.parametrize("own", [True, False], ids=["changed", "new"])
@pytest.mark.parametrize("path", WHOLE, ids=[path.stem for path in WHOLE])
def test_looks_the_same(path, own, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    original = oldcad.read(path)
    changed = replace(original, objects=[replace(item, name=item.name + "!") for item in original.objects])
    changed.source = original.source if own else None
    after, _ = again(changed)
    assert (after.unit, after.paper, len(after.groups) >= len(original.groups)) == (original.unit, original.paper, True)
    frame = raster.frame(original)
    frame.turn = None
    # A pattern that ends with a dash starts a bit later.
    assert wrong_pixels(picture(original, frame), picture(after, frame), 60) < (
        5 if path.stem in ("LSTV", "LSTY") else 1
    )


def test_unchanged():
    for path in WHOLE:
        assert easycad.write(oldcad.read(path)) == (path.read_bytes(), []), path.name


def test_the_rest_stays_as_it_was():
    original = oldcad.read(DATA / "easycad" / "gasket" / "GASKET.ECW")
    gone = original.objects.pop(1)
    after, notes = again(original)
    assert after.source.entities == [entity for entity in original.source.entities if entity is not gone.source]
    assert not notes and after.source.styles == original.source.styles


def test_new_shapes():
    curve = [(0, 0), (10, 40), (30, 40), (40, 0)]
    after, notes = again(
        new(
            Line([(0, 0), (30, 10)], PEN),
            Arc((5, 5), 4, 0, math.pi, PEN),
            Bezier(curve, PEN),
            BSpline(curve, PEN),
            Area([[(0, 0), (9, 0), (9, 9)], Arc((6, 3), 1, 0, math.tau, PEN)], Fill(RED), PEN),
            Text((3, 4), "One\nTwo", "Arial", 2.5, 1.6, 0.3, pen=PEN, line_spacing=1.7),
            Line([(0, 0), (30, 10)], replace(PEN, width=2)),
            Line([(0, 0), (30, 10)], replace(PEN, weight=3, dashes=(5, 5))),
        )
    )
    assert not notes
    shapes = [item.shapes[0] for item in after.objects]
    assert shapes[0].points == [(0, 0), (30, 10)]
    assert (shapes[1].centre, shapes[1].radius) == ((5, 5), 4) and shapes[1].end == pytest.approx(math.pi)
    assert shapes[2].points == curve
    assert isinstance(shapes[4], Area) and len(shapes[4].boundaries) == 2
    text = shapes[5]
    assert text.text == "One\nTwo" and text.position == pytest.approx((3, 4), abs=1e-5)
    assert text.height == pytest.approx(2.5) and text.line_spacing == pytest.approx(1.7)
    assert shapes[6].pen.width == 2 and shapes[6].pen.filled
    assert shapes[7].pen.weight == 3 and shapes[7].pen.dashes == pytest.approx((5, 5))


def test_an_area_with_lines_and_curves_round_it():
    """The parts of a shape can't be plain lines, so they're paths with two points."""
    edge = [Line([(0, 0), (8, 0)], PEN), Arc((4, 0), 4, 0, math.pi, PEN)]
    after, _ = again(new(Area([oldcad.model.shapes.Outline(edge, PEN, True)], Fill(RED))))
    (entity,) = after.source.entities
    assert [part.head[0] for part in entity.items] == [0, 3]


def test_the_colour_behind_dots():
    """The program only has the paper there, so another colour gets its own area."""
    dots = (0x44,) * 8
    square = [[(0, 0), (9, 0), (9, 9), (0, 9)]]
    paper = Colour(15, (255, 255, 255))
    after, _ = again(new(Area(square, Fill(RED, back=paper, dots=dots)), Area(square, Fill(RED, back=BLUE, dots=dots))))
    fills = [item.shapes[0].fill for item in after.objects]
    assert [(fill.colour.number, fill.back and fill.back.number, fill.dots) for fill in fills] == [
        (2, 15, dots),
        (3, None, ()),
        (2, None, dots),
    ]


def test_symbols_in_the_colours_of_their_copies():
    line = drawing.Object(11, "", 1, shapes=[Line([(0, 0), (1, 1)], Pen(colour=BY_SYMBOL))])
    symbol = drawing.Object(10, "symbol", name="Cross", children=[line])
    copies = [Reference("Cross", Place.at((at, 0)), 10, colour) for at, colour in ((0, RED), (5, BLUE), (9, RED))]
    after, notes = again(new(*copies, symbols=[symbol]))
    assert not notes and [symbol.name for symbol in after.symbols] == ["CROSS", "CROSS2"]
    colours = {symbol.id: symbol.children[0].shapes[0].pen.colour.number for symbol in after.symbols}
    assert [colours[item.shapes[0].target] for item in after.objects] == [2, 3, 2]


def test_groups():
    lines = [Line([(at, 0), (at, 1)], PEN) for at in range(6)]
    groups = [drawing.Group("", members) for members in ([1, 2, 3, 4], [1, 2], [5, 6])]
    after, notes = again(new(*lines, groups=groups))
    places = {item.id: place for place, item in enumerate(after.objects, 1)}
    found = sorted([places[member] for member in group.members] for group in after.groups)
    assert found == [[1, 2], [1, 2, 3, 4], [5, 6]] and not notes
    _, notes = again(new(*lines, groups=[drawing.Group("", [1, 2]), drawing.Group("", [2, 3])]))
    assert any("groups" in note for note in notes)


@pytest.mark.parametrize("count", [1, 61, 62, 63, 200])
def test_the_room_for_groups(count):
    """The program crashes if a file with many groups doesn't say how big their table is."""
    lines = [Line([(at, 0), (at, 1)], PEN) for at in range(count)]
    data, _ = easycad.write(new(*lines, groups=[drawing.Group("", [at + 1]) for at in range(count)]))
    table = raw.Document.parse(data).table(raw.GROUPS)
    room = int.from_bytes(table[4:6], "little")
    assert len(table) == 6 + 4 * count <= room <= len(table) + 256 and room % 256 == 254


def test_a_group_that_loses_something():
    original = oldcad.read(DATA / "easycad" / "native" / "PRTI450.ECW")
    original.objects.pop(0)
    after, notes = again(original)
    assert [len(group.members) for group in after.groups] == [2, 3] and not notes


def test_long_lines():
    points = [(at, at % 7) for at in range(5000)]
    after, notes = again(new(Line(points, PEN), Line(points, replace(PEN, width=0.5))))
    assert any("cut up" in note for note in notes)
    assert max(len(entity.to_bytes()) for entity in after.source.entities) <= raw.SIZE
    assert {point for item in after.objects for point in item.shapes[0].points} == set(points)


def test_white_on_black():
    white = Pen(colour=Colour(rgb=(255, 255, 255)))
    after, notes = again(new(Line([(0, 0), (9, 5)], white), paper=(0, 0, 0)))
    assert after.paper == (0, 0, 0) and after.objects[0].shapes[0].pen.colour.rgb == (255, 255, 255) and not notes
    assert raster.draw(after, size=(100, 100))[0].convert("L").getextrema()[1] > 150


def test_what_is_lost_is_said():
    dimension = sheet("only words")
    assert "A dimension became lines and text" in again(dimension)[1]
    square = [[(0, 0), (9, 0), (9, 9)]]
    assert "Hatching became lines" in again(new(hatched(square, 2, 0.5, PEN)))[1]
    assert "A text has another font" in again(new(Text((0, 0), "Abc", "Palatino", 3, 2, pen=PEN)))[1]
    assert "A wide curve became short lines" in again(new(Arc((5, 5), 4, 0, 1, replace(PEN, width=1))))[1]
    dashed = replace(PEN, width=1, dashes=(2, 2))
    assert "A wide line lost its dashes" in again(new(Line([(0, 0), (9, 0)], dashed)))[1]
    assert "The paper has the nearest colour there is" in again(new(paper=(250, 250, 240)))[1]


@pytest.mark.parametrize("name", ["deltacad/SHUTTLE.DC", "felixcad/annotated.flx", "turbocad-4/tree-bench.tcw"])
def test_from_other_programs(name):
    original = oldcad.read(DATA / name)
    after, _ = again(original)
    assert len(list(after.walk())) >= len(after.objects) > 4


def test_white_lines_on_grey_still_show():
    line = Line([(0, 0), (100, 50)], Pen(colour=Colour(rgb=(255, 255, 255))))
    plan = drawing.Drawing("test", [drawing.Object(1, "line", 0, shapes=[line])], "mm", paper=(220, 220, 220))
    plan.layers[0] = drawing.Layer(0, Colour(rgb=(0, 0, 0)))
    data, notes = oldcad.FORMATS["easycad"].write(plan)
    found = oldcad.read(data)
    (seen,) = found.walk()
    assert found.paper == (255, 255, 255)
    assert found.rgb(seen.shape.pen.colour, seen.layer) == (0, 0, 0)
    assert notes


OWN = sorted((DATA / "easycad" / "fine").glob("D*.ECW"))


@pytest.mark.parametrize("path", [path for path in OWN if path.stem != "DAN2"], ids=lambda path: path.stem)
def test_dimensions_are_drawn_again_as_they_were(path):
    original = oldcad.read(path)
    dimensions = [item for item in original.objects if item.word == "dimension"]
    after, _ = again(replace(original, source=None))
    made = [item for item in after.objects if item.word == "dimension"]
    assert len(made) == len(dimensions)
    for new, old in zip(made, dimensions, strict=True):
        (new,), (old,) = ([shape for shape in item.drawn if isinstance(shape, Text)] for item in (new, old))
        assert (new.text, new.align) == (old.text, old.align)
        assert new.position == pytest.approx(old.position, abs=0.01)


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    after, notes = again(sheet(drawn=drawn))
    assert [text for _, text in found(after)] == ["100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100"]
    assert "A dimension became lines and text" in notes  # as there's always a number


def test_dimensions_that_look_the_same_share_a_style():
    after, _ = again(sheet(drawn=False))
    styles = after.source.dimension_styles
    assert [(style.places, style.before) for style in styles] == [(0, ""), (4, ""), (0, ""), (4, ""), (0, "about ")]


def test_a_number_that_is_not_what_it_measures_stays_a_text():
    drawing = sheet("level", drawn=False)
    drawing.objects[1].shapes[0].text = "99"
    assert "A dimension became lines and text" in again(drawing)[1]
