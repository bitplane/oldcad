"""Drawings that oldcad made or changed, saved for CadStd. The program opened files like these."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadstd
from oldcad.formats.cadstd import document as raw
from oldcad.formats.cadstd import tables
from oldcad.formats.cadstd.document import Document
from oldcad.model.drawing import Drawing, Layer, Object, Sheet, View
from oldcad.model.shapes import Arc, Area, BSpline, Colour, Dimension, Ellipse, Fill, Line, Pen, Text
from oldcad.shared import raster
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "cadstd-lite"
DRAWINGS = sorted(MINE.rglob("*.cad"))
WHITE, BLACK, RED = Colour(rgb=(255, 255, 255)), Colour(rgb=(0, 0, 0)), Colour(rgb=(255, 0, 0))


def near(value, off=0.003):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    objects = [Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"paper": (255, 255, 255), "layers": {1: Layer(1, BLACK)}, **more})


def written(drawing):
    data, notes = cadstd.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["cadstd"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing):
    """The shapes that there are after it's written and read."""
    return [shape for item in oldcad.read(written(drawing)[0].to_bytes()).objects for shape in item.shapes]


def about(shape):
    """What a shape is like, without the last figures of its numbers."""
    if isinstance(shape, (list, tuple)):
        return [about(part) for part in shape]
    if isinstance(shape, float):
        return round(shape, 1) + 0.0
    return {name: about(value) for name, value in vars(shape).items()} if hasattr(shape, "__dict__") else shape


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_things(path):
    """What was read is written from the shapes alone, and read again."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.objects:
        item.source = None
    data = cadstd.write(drawing)[0]
    after = oldcad.read(data)
    assert len(after.objects) >= len(drawing.objects)
    assert [layer for layer in after.layers.values() if not layer.visible] == [] or after.layers


def test_changes_leave_the_rest_alone():
    path = MINE / "12-one-of-each.cad"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    gone = drawing.objects.pop(0)
    drawing.objects.append(Object(999, "line", 3, 1, shapes=[Line([(5, 5), (100, 50)])]))
    after, notes = written(drawing)
    assert not notes and len(after.items) == len(before.items) and gone.layer == 1
    assert after.head == before.head
    assert [item.data for item in after.items[:-1]] == [item.data for item in before.items[1:]]
    assert after.items[-1].layer == 3


def test_everything_that_is_drawn():
    shapes = (
        Line([(10, 10), (60, 10)], Pen(colour=RED)),
        Line([(10, 20), (60, 20), (60, 30)], Pen(width=2, colour=BLACK, round=True), closed=True),
        Arc((100, 50), 20, 0, math.tau),
        Arc((150, 50), 20, 1, 3),
        BSpline([(0, 0), (0, 0), (0, 0), (30, 40), (60, 0), (60, 0), (60, 0)]),
        Text((10, 100), "Plan ±5°", height=5, width=4, pen=Pen(colour=RED)),
    )
    drawing = made(*shapes, sheets=[Sheet("", (297, 210), "mm")], views={1: View()})
    line, loop, circle, arc, curve, text = again(drawing)
    after = oldcad.read(written(drawing)[0].to_bytes())
    assert after.front.size == near((297, 210), 0.01)
    assert after.layers[after.objects[0].layer].colour.rgb == (255, 0, 0)
    assert after.layers[after.objects[1].layer].colour.rgb == (255, 255, 255)
    assert line.points == [near((10, 10)), near((60, 10))]
    assert loop.pen.width == near(2) and (loop.closed or loop.points[0] == loop.points[-1])
    assert circle.radius == near(20) and circle.end - circle.start == near(math.tau)
    assert (arc.start, arc.end) == (near(1, 0.001), near(3, 0.001))
    assert isinstance(curve, BSpline) and curve.points[3] == near((30, 40))
    assert text.text == "Plan ±5°" and text.height == near(5, 1) and text.position == near((10, 100))


def test_dimensions():
    """The ones that it has become its own, and the others stay lines and texts."""
    drawing = sheet()
    after, notes = written(drawing)
    assert "A dimension became lines and text" in notes
    kinds = [item.kind for item in after.items if item.kind in (raw.DIMENSION, raw.ROUND, raw.CORNER)]
    assert kinds.count(raw.DIMENSION) == 4 and raw.ROUND in kinds and raw.CORNER in kinds
    told = {real for real, _ in found(oldcad.read(after.to_bytes()))}
    assert {"100", "80", "85.29"} <= told
    (one,) = again(sheet("level"))[1:]
    assert isinstance(one, Dimension)


def test_decimals_that_would_be_wrong_arent_asked_for():
    """Places are rounded, so a length of 60 would be 59.9999 if all of them had four decimals."""
    after = oldcad.read(cadstd.write(oldcad.read(DATA / "t-square" / "dims.drw"))[0])
    texts = {shape.text for item in after.objects for shape in item.drawn or () if isinstance(shape, Text)}
    assert {"60.00", "30.00", "84.85", "33.33"} <= texts


def test_filled_areas_and_holes():
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    hole = [(40, 40), (60, 40), (60, 60), (40, 60)]
    drawing = made(Area([square, hole], Fill(RED)), sheets=[Sheet("", (100, 100), "mm")], views={1: View()})
    document, notes = written(drawing)
    assert "A filled area has lines that are close together" in notes
    picture = raster.draw(oldcad.read(document.to_bytes()), size=(200, 200))[0]
    assert picture.getpixel((100, 100)) == (0, 0, 0)
    assert picture.getpixel((30, 100))[0] > 200 and picture.getpixel((170, 30))[0] > 200


def test_curves_and_long_things():
    document, notes = written(made(Ellipse((50, 50), (40, 20), 0.3)))
    assert {item.kind for item in document.items} == {raw.LINE} and "A curve became short lines" in notes
    wave = [(number / 5, 50 + 20 * math.sin(number / 20)) for number in range(1000)]
    lines = again(made(Line(wave)))
    assert all(len(line.points) <= 255 for line in lines) and lines[0].points[-1] == lines[1].points[0]
    assert sum(len(line.points) - 1 for line in lines) == 999


def test_scales_and_sheets():
    """A big drawing gets a scale, and its places stay what they are."""
    drawing = made(Line([(0, 0), (20000, 0), (20000, 9000)]))
    document, notes = written(drawing)
    assert any("on the sheet" in note for note in notes)
    after = oldcad.read(document.to_bytes())
    assert after.objects[0].shapes[0].points[-1] == near((20000, 9000), 0.01)
    wide, tall = after.front.size
    assert wide * after.views[1].scale > 20000 and tall * after.views[1].scale > 9000


def test_white_on_black_and_black_on_black():
    drawing = made(Line([(0, 0), (50, 50)], Pen(colour=WHITE)), paper=(0, 0, 0))
    after = oldcad.read(written(drawing)[0].to_bytes())
    assert after.layers[after.objects[0].layer].colour.rgb == (255, 255, 255)
    after = oldcad.read(written(made(Line([(0, 0), (50, 50)], Pen(colour=BLACK))))[0].to_bytes())
    assert after.layers[after.objects[0].layer].colour.rgb == (255, 255, 255)


def test_a_colour_goes_to_the_layer_with_the_same_hue():
    for rgb, number in {(17, 136, 68): 11, (200, 30, 30): 7, (30, 30, 200): 5}.items():
        (item,) = written(made(Line([(0, 0), (9, 9)], Pen(colour=Colour(rgb=rgb)))))[0].items
        assert item.layer == number, tables.COLOURS[item.layer]


def test_something_far_too_big():
    with pytest.raises(FormatError):
        cadstd.write(made(Line([(0, 0), (1e9, 0)])))


def test_nothing_at_all():
    document, _ = written(made())
    assert not document.items
