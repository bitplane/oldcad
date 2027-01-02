"""Drawings that oldcad made or changed, saved for MaxonCAD. The program opened files like these, and kept what's in them."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import maxoncad
from oldcad.formats.maxoncad import document as raw
from oldcad.formats.maxoncad.document import Document
from oldcad.model.drawing import Drawing, Group, Layer, Object, SavedView
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import raster
from tests.dimension_sheet import found, sheet
from tests.pictures import wrong_pixels

MINE = Path(__file__).parents[1] / "data" / "maxoncad-full"
DRAWINGS = sorted([*MINE.glob("*.mcdraw"), *MINE.glob("fine/*.mcdraw"), *MINE.glob("*.v1"), *MINE.glob("*lib")])
BLACK, GREEN = Colour(rgb=(0, 0, 0)), Colour(rgb=(0, 136, 0))


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    objects = [Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"layers": {1: Layer(1, BLACK, "Plan", scale=1)}, **more})


def written(drawing):
    data, notes = maxoncad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["maxoncad"]]
    document = Document.parse(data)
    assert document.to_bytes() == data
    return document, [note.text for note in notes]


def again(drawing):
    return oldcad.read(written(drawing)[0].to_bytes())


def one(drawing):
    """The one shape that there is after it's written and read."""
    ((shape,),) = (item.shapes for item in again(drawing).objects)
    return shape


def bare(drawing):
    """Without what it was read from."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.name)
def test_a_new_file_looks_the_same(path):
    drawing = bare(oldcad.read(path))
    if not drawing.extent():
        return
    if path.stem == "bunkhouse":
        drawing.objects = [item for item in drawing.objects if item.word != "symbol"]  # as some of those aren't there
    after = again(drawing)
    pictures = (raster.draw(one, size=(600, 440))[0].convert("L") for one in (drawing, after))
    assert wrong_pixels(*pictures) < 0.3
    assert len(after.objects) == len(drawing.objects)


def test_changes_leave_the_rest_alone():
    path = MINE / "bunkhouse.mcdraw"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    gone = drawing.objects.pop(3)
    drawing.objects.append(Object(999, "line", 1, shapes=[Line([(0, 0), (1000, 500)], Pen(colour=GREEN))]))
    after, notes = written(drawing)
    assert not notes and after.libraries == before.libraries and after.layers == before.layers
    assert after.packed_settings() == before.packed_settings()
    assert after.elements[0].numbers == (0, 0, 1000000, 500000) and after.elements[0].pen == (0, 0, 2)
    assert list(after.elements[1:]) == [one for one in before.elements if one != gone.source]


def test_changes_to_version_1_make_version_2():
    drawing = oldcad.read(MINE / "annotation.v1")
    drawing.objects.pop()
    after, _ = written(drawing)
    assert not after.is_old and after.fonts == {1: raw.USUAL_FONT}


def test_shapes():
    assert one(made(Line([(0, 0), (30, 40)]))).points == [(0, 0), (30, 40)]
    shape = one(made(Line([(0, 0), (30, 0), (30, 40), (0, 40)], closed=True)))
    assert shape.closed and len(shape.points) == 4
    arc = one(made(Arc((10, 20), 5, 2, 7)))
    assert (arc.centre, arc.radius, arc.start, arc.end) == ((10, 20), 5, near(2), near(7))
    backwards = one(made(Arc((10, 20), 5, 2, 1)))
    assert (backwards.start, backwards.end) == (near(1), near(2))
    ellipse = one(made(Ellipse((10, 20), (30, 5), 0.5, 1, 2)))
    assert (ellipse.radii, ellipse.angle, ellipse.start, ellipse.end) == ((30, 5), near(0.5), near(1), near(2))
    assert one(made(Marker("cross", [(3, 4)]))).kind == "cross"
    lines = one(made(Lines([[(0, 0), (9, 0)], [(0, 2), (9, 2)]])))
    assert len(lines.lines) == 2


def test_arrows():
    shape = one(made(Line([(0, 0), (30, 40)], ends=("", "arrow"), end_sizes=(0, 3))))
    assert shape.ends == ("", "arrow") and shape.end_sizes == (0, 3)
    shape = one(made(Arc((0, 0), 30, 2, 1, ends=("arrow", "bullet"), end_sizes=(3, 0))))
    assert shape.ends == ("bullet", "arrow") and shape.start == near(1)
    after, _ = written(made(Line([(0, 0), (30, 40), (60, 40)], ends=("arrow", ""))))
    assert [one.tag for one in after.elements[0].members] == ["MLIN", "MLIN"]


@pytest.mark.parametrize("align", ["left", "centre", "right"])
@pytest.mark.parametrize("font", ["MaxonCAD Standard", "MaxonCAD Complex", "Arial"])
def test_a_text_stays_where_it_was(align, font):
    text = Text((10, 20), "Abc 1⁵", font, 3, 2, 0.5, 0.2, align, length=12, proportional=True, underlined=True)
    shape = one(made(text))
    assert shape.position == (near(10, 0.01), near(20, 0.01)) and shape.text == "Abc 1⁵"
    assert shape.height == near(3) and shape.slant == near(0.2) and shape.underlined


def test_letters_that_it_does_not_have():
    _, notes = written(made(Text((0, 0), "Ω 1<2!", height=3, width=2)))
    assert notes == ["MaxonCAD doesn't have some of the letters"]
    assert one(made(Text((0, 0), "1<2!", height=3, width=2))).text == "1<2!"


def test_pens():
    pen = Pen(width=0.68, dashes=(2.1, 1), on_paper=True, colour=Colour(rgb=(10, 130, 5)))
    shape = one(made(Line([(0, 0), (30, 40)], pen)))
    assert (shape.pen.width, shape.pen.dashes, shape.pen.colour.rgb) == (0.7, (2, 1), (0, 136, 0))
    wide = Pen(width=70, colour=BLACK)
    shape = one(made(Line([(0, 0), (30, 40)], wide), layers={1: Layer(1, BLACK, scale=100)}))
    assert shape.pen.width == 0.7  # as it's that wide on paper


def test_layers():
    layers = {1: Layer(1, GREEN, "Walls", scale=50), 2: Layer(2, BLACK, "Hidden", visible=False, scale=50)}
    drawing = Drawing("test", unit="m", layers=layers, layer_order=[2, 1])
    drawing.add(Line([(0, 0), (3, 4)], Pen(colour=BY_LAYER)), layer=1)
    drawing.add(Line([(0, 0), (3, 4)], Pen(colour=GREEN)), layer=2)
    after = again(drawing)
    assert after.unit == "mm" and after.layer_order == [2, 1] and after.extent() == ((0, 0), (3000, 4000))
    assert [(layer.name, layer.visible, layer.scale) for _, layer in sorted(after.layers.items())] == [
        ("Walls", True, near(50)),
        ("Hidden", False, near(50)),
    ]
    assert [item.shapes[0].pen.colour for item in after.objects] == [Colour(2, (0, 136, 0)), BY_LAYER]


def test_groups_and_symbols():
    lines = [Line([(0, y), (9, y)]) for y in range(4)]
    drawing = made(*lines, groups=[Group("two", [2, 4])])
    after = again(drawing)
    assert [(len(item.shapes), len(item.children)) for item in after.objects] == [(1, 0), (1, 0), (0, 2)]
    symbol = Object(50, name="two", children=[Object(51, shapes=[lines[0]]), Object(52, shapes=[lines[1]])])
    drawing = made(Reference("two", Place.at((5, 5), (2, 2)), 50), symbols=[symbol])
    (item,) = again(drawing).objects
    assert [child.shapes[0].points for child in item.children] == [[(5, 5), (23, 5)], [(5, 7), (23, 7)]]


def test_an_area_is_close_lines():
    (group,) = written(made(Area([[(0, 0), (20, 0), (20, 10)]], Fill(BLACK))))[0].elements
    assert sum(one.tag == "LINE" for one in group.members) > 20


def test_saved_views():
    views = [SavedView("4", (0, 0, 101.6, 50)), SavedView("roof", (0, 0, 10, 161.9))]
    after = again(made(Line([(0, 0), (30, 40)]), saved_views=views))
    assert [view.name for view in after.saved_views] == ["4", "1"]
    assert after.saved_views[0].box == (0, 0, near(101.6, 0.01), near(80.95, 0.01))


@pytest.mark.parametrize("drawn", [True, False])
def test_dimensions_become_its_own(drawn):
    drawing = sheet(drawn=drawn)
    after, notes = written(drawing)
    assert notes == ["A colour became the nearest one there is"]
    both = zip(found(oldcad.read(after.to_bytes())), found(sheet()), strict=True)
    assert all(ours == (value, text.replace("Ø", "ø")) for ours, (value, text) in both)
    groups = [one for one in after.elements if one.measure]
    assert len(groups) == 9
    for group in groups:
        line, *lines, text = group.members
        assert line.tag in ("MLIN", "MARC") and text.tag == "TEXT" and all(one.tag == "LINE" for one in lines)
    # The program works out the ones that it can write, and the others are typed.
    numbers = {one.members[-1].text: bytes(one.members[-1].looks) for one in groups}
    assert numbers[b"R50"] == b"\1  " and numbers[b"80"] == b"  " and numbers[b"see note"] == b"\1" * 8


def test_a_dimension_in_inches():
    drawing = replace(sheet("level"), unit="in")
    (group,) = (one for one in written(drawing)[0].elements if one.measure)
    assert group.measure.factor == near(1 / 25.4, 1e-9) and group.members[-1].looks == b"   "
    assert group.measure.second == (2540000, 508000)


def test_a_number_in_its_line_goes_above_it():
    drawing = sheet("level")
    item = next(item for item in drawing.objects if isinstance(item.shapes[0], Dimension))
    item.drawn = [
        replace(one, position=(50, 47), align="centre") if isinstance(one, Text) else one for one in item.drawn
    ]
    after, notes = written(drawing)
    assert "A number that was in its line is above it" in notes
    (group,) = (one for one in after.elements if one.measure)
    assert group.members[-1].numbers[1] > 50000


def test_a_diameter_beside_its_circle_stays_one():
    drawing = bare(oldcad.read(MINE / "fine" / "dim-diameter.mcdraw"))
    (group,) = (one for one in written(drawing)[0].elements if one.measure)
    assert group.kind == raw.DIAMETER and group.measure.first == (43538, -41186)


def test_a_mark_that_is_far_away():
    after, _ = written(made(Line([(0, 0), (1e8, 1)])))
    assert math.isclose(after.elements[0].numbers[2], 1e11, rel_tol=1e-6)
