"""Pictures of drawings, whichever program they came from."""

import math

import pytest

from oldcad import facing, raster, solids
from oldcad.drawing import Drawing, Layer, Object, View
from oldcad.shapes import Arc, Area, BSpline, Cell, Colour, Fill, Line, Pen, Place, Reference, Table, Text

RED, GREEN, BLUE = (Colour(rgb=rgb) for rgb in ((255, 0, 0), (0, 255, 0), (0, 0, 255)))
PEN = Pen()


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


def drawing(*shapes, **fields):
    items = [Object(number, "thing", shapes=[shape]) for number, shape in enumerate(shapes)]
    return Drawing("", items, **{"unit": "mm", **fields})


def ink(image):
    """The left, top, right and bottom of what isn't paper."""
    return image.convert("L").point(lambda level: 255 * (level < 250)).getbbox()


def test_it_fits_what_there_is():
    found = raster.frame(drawing(Line([(1000, 1000), (1100, 1050)], PEN)))
    assert found.box == pytest.approx((997, 997, 1103, 1053))
    image, missing = raster.draw(drawing(Line([(1000, 1000), (1100, 1050)], PEN)), size=(400, 400))
    assert (image.size, missing) == ((400, 212), [])


def test_a_stray_does_not_spoil_it():
    shapes = [Line([(x, 0), (x, 100)], PEN) for x in range(5)]
    found = raster.frame(drawing(*shapes, Line([(1e9, 1e9), (1e9, 1e9)], PEN)))
    assert found.strays == 1
    assert found.millimetres[1] < 120
    assert "1 shapes far away from the others" in raster.draw(drawing(*shapes, Line([(1e9, 0), (1e9, 0)], PEN)))[1]
    assert raster.frame(drawing(*shapes, Line([(300, 0), (300, 1)], PEN))).strays == 0


@pytest.mark.parametrize(
    "shapes",
    [
        [],
        [Line([], PEN)],
        [Line([(5, 5)], PEN)],
        [Line([(5, 5), (5, 5)], PEN)],
        [Area([], Fill())],
        [Area([[]], Fill())],
        [Line([(math.nan, 0), (1, math.inf)], PEN)],
        [Line([(0, 0), (1e200, 1e200)], PEN)],
        [Arc((0, 0), 0, 0, 1, PEN)],
        [BSpline([(0, 0)], PEN)],
        [Text((0, 0), "", "", 0, 0)],
        [solids.Mesh([(0, 0, 0)] * 3, [[0, 1, 2]], PEN, Fill())],
    ],
)
def test_nothing_much_to_draw(shapes):
    image, _ = raster.draw(drawing(*shapes))
    assert max(image.size) >= raster.SMALLEST - 1


def test_scales_of_layers_and_objects():
    line = Line([(0, 0), (24, 0)], PEN)
    layers = {1: Layer(1, RED, scale=24), 2: Layer(2, RED)}
    items = [Object(1, "", 1, shapes=[line]), Object(2, "", 2, shapes=[line]), Object(3, "", 1, shapes=[line], scale=2)]
    boxes = []
    for item in items:
        found = raster.frame(Drawing("", [item], "in", layers=layers))
        boxes.append(found.box[2] - found.box[0])
    assert boxes == pytest.approx([25.4 * 1.06, 24 * 25.4 * 1.06, 12 * 25.4 * 1.06])


def test_paper_sizes_stay_the_same_at_any_scale():
    text = Text((0, 0), "HHHH", "", 5, 5, on_paper=True)
    line = Line([(0, 0), (0, 0)], PEN)
    size = []
    for scale in (1, 50):
        layers = {1: Layer(1, RED, scale=scale)}
        found = raster.frame(Drawing("", [Object(1, "", 1, shapes=[text, line])], "m", layers=layers))
        size.append(found.millimetres)
    assert size[0] == pytest.approx(size[1])


def test_solids_hide_what_is_behind_them():
    top = View(turn=Place())
    low = solids.Extrusion(Line(box(0, 0, 10, 10), PEN, True), (0, 0, 1), None, Fill(RED))
    high = solids.Extrusion(Line([(*p, 5) for p in box(4, 4, 6, 6)], PEN, True), (0, 0, 1), None, Fill(BLUE))
    behind = solids.Extrusion(Line([(*p, -9) for p in box(3, 3, 7, 7)], PEN, True), (0, 0, 1), None, Fill(GREEN))
    items = [Object(n, "", view=1, shapes=[shape]) for n, shape in enumerate((high, low, behind))]
    image, _ = raster.draw(Drawing("", items, "mm", views={1: top}), size=(106, 106))
    middle, edge = image.getpixel((53, 53)), image.getpixel((20, 20))
    assert middle[2] > 200 and middle[0] == middle[1] == 0
    assert edge[0] > 200 and edge[1] == edge[2] == 0


def test_solids_that_go_through_each_other():
    one = solids.Extrusion(Line(box(0, 4, 10, 6), PEN, True), (0, 0, 2), None, Fill(RED))
    two = solids.Mesh([(4, 0, -5), (6, 0, -5), (6, 10, 9), (4, 10, 9)], [[0, 1, 2, 3]], None, Fill(BLUE))
    items = [Object(n, "", view=1, shapes=[shape]) for n, shape in enumerate((two, one))]
    image, _ = raster.draw(Drawing("", items, "mm", views={1: View(turn=Place())}), size=(106, 106))
    # The slope comes up through the bar's top, which is 2 high, at 5 along.
    assert image.getpixel((53, 50))[2] > 100
    assert image.getpixel((53, 56))[0] > 100


def test_wires_stay_wires():
    cube = solids.Extrusion(Line(box(0, 0, 10, 10), PEN, True), (0, 0, 10))
    turned = raster.frame(drawing(cube))
    assert turned.turn == facing.three_quarter()
    image, _ = raster.draw(drawing(cube), size=(300, 300))
    share = image.convert("L").histogram()[255] / (image.width * image.height)
    assert share > 0.9


def test_flat_things_with_heights_are_a_plan():
    wall = solids.Extrusion(Line(box(0, 0, 10, 1), PEN, True), (0, 0, 3))
    assert raster.frame(drawing(wall, Line([(0, 0), (1, 1)], PEN))).turn == Place()


def test_a_table_and_a_symbol_that_is_missing():
    cells = {(0, 0): Cell("wood"), (1, 1): Cell(2.5), (1, 0): Cell(problem="#ERR")}
    table = Table((0, 20), [30, 20], [10, 10], cells, PEN)
    image, missing = raster.draw(drawing(table, Reference("TREE", Place.at((80, 10)))))
    assert missing == ["symbol TREE"]
    left, _, right, _ = ink(image)
    assert (right - left) / image.width == pytest.approx(1 / 1.06, abs=0.02)


def test_text_along_a_curve():
    curve = Arc((0, 0), 50, math.pi, 0, PEN)
    image, _ = raster.draw(drawing(Text((-50, 0), "ROUND THE TOP OF IT", "", 5, 5, along=curve)))
    assert image.width > image.height


def test_too_much_to_draw(monkeypatch):
    monkeypatch.setattr(raster, "MOST_POINTS", 100)
    busy = drawing(*[Arc((n, 0), 50, 0, 6, PEN) for n in range(20)])
    raster.draw(busy)
    assert "too much" in str(busy.notes[0])


def test_see_through_and_ruled_areas():
    half = Area([box(0, 0, 10, 10)], Fill(BLUE, cover=0.25))
    level = raster.draw(drawing(half), size=(100, 100))[0].getpixel((50, 50))
    assert level == (191, 191, 255)
    ruled = Area([box(0, 0, 10, 10)], Fill(BLUE, lines=((0, 5),)))
    assert raster.draw(drawing(ruled), size=(200, 200))[0].getpixel((100, 60)) == (255, 255, 255)
