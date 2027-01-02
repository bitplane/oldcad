"""What the writers for programs that only have lines in space make of drawings from elsewhere."""

import itertools
import math
import random
import tracemalloc

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.model.drawing import Drawing, Layer, Object, View
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Marker, Pen, Place, Text
from oldcad.model.solids import Extrusion, Mesh
from oldcad.shared import raster, wires
from oldcad.shared.ruling import ruled

FORMATS = pytest.mark.parametrize(
    "format", [oldcad.FORMATS[name] for name in ("cadm", "cadgem", "gigacad")], ids=lambda format: format.name
)
BLACK, WHITE, RED = (0, 0, 0), (255, 255, 255), (255, 0, 0)
BOX = Mesh(
    [(x, y, z) for z in (0, 30) for x, y in ((0, 0), (100, 0), (100, 50), (0, 50))],
    [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]],
)


def drawing(*shapes, ink=BLACK, paper=WHITE, **others):
    objects = [Object(number, "thing", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("", objects, paper=paper, layers={0: Layer(0, Colour(rgb=ink))}, **others)


def written(format, original):
    data, notes = format.write(original)
    assert oldcad.identify(data) == [format]
    found = format.read(data)
    assert not found.problem
    assert format.write(found) == (data, [])
    return found, [note.text for note in notes]


def points(found):
    return [(*point, 0)[:3] for seen in found.walk() for point in _points(seen.shape)]


def _points(shape):
    return shape.points if hasattr(shape, "points") else [point for line in shape.lines for point in line]


def size(found):
    return [max(values) - min(values) for values in zip(*points(found), strict=True)]


def dots(found):
    picture = raster.draw(found, size=(200, 200))[0]
    return sum(count for count, colour in picture.getcolors(1 << 20) if colour != found.paper)


@FORMATS
@pytest.mark.parametrize(
    "shape",
    [
        Line([(0, 0), (10, 5)], Pen()),
        Line([(0, 0), (10, 5), (10, 0)], Pen(), True),
        Line([(0, 0), (10, 5), (10, 0)], Pen(width=3)),
        Arc((0, 0), 5, 0, math.tau, Pen()),
        Area([[(0, 0), (10, 0), (5, 5)]], Fill()),
        Area([[(0, 0), (10, 0), (5, 5)]], Fill(rules=ruled(((0.5, 2),)))),
        Text((0, 0), "Häß 12", "", 5, 4),
        Marker("point", [(3, 4)]),
        BOX,
        Extrusion(Arc((0, 0), 5, 0, math.tau, Pen()), (0, 0, 20)),
    ],
    ids=lambda shape: type(shape).__name__,
)
@pytest.mark.parametrize(("ink", "paper"), [(BLACK, WHITE), (WHITE, BLACK), (RED, (175, 60, 88)), (RED, BLACK)])
def test_there_is_something_to_see(format, shape, ink, paper):
    found, _ = written(format, drawing(shape, ink=ink, paper=paper))
    assert dots(found) > 0


@FORMATS
def test_what_cannot_be_seen_stays_that_way(format):
    line, other = Line([(0, 0), (10, 5)], Pen(colour=Colour(rgb=WHITE))), Line([(0, 0), (10, -5)], Pen())
    found, notes = written(format, drawing(line, other))
    assert len([seen for seen in found.walk()]) == 1
    assert "Something that's the colour of the paper was left out" in notes


@FORMATS
def test_a_model_stands_up(format):
    """In the program, y is up. In the drawing it's z."""
    found, _ = written(format, drawing(BOX))
    assert found.up == "y"
    wide, high, deep = size(found)
    assert (high / wide, deep / wide) == pytest.approx((0.3, 0.5), abs=0.01)


@FORMATS
def test_a_model_that_stands_already(format):
    wide, high, deep = size(written(format, drawing(BOX, up="y"))[0])
    assert (high / wide, deep / wide) == pytest.approx((0.5, 0.3), abs=0.01)


@FORMATS
def test_a_turned_view_of_a_model(format):
    """What's written is the model itself, and not how it's turned to look at it. Only a plan stays one."""
    half = math.sqrt(0.5)
    for turn, sizes in (
        (Place(x=(half, half, 0), y=(-half, half, 0)), (0.5, 0.3)),
        (Place(y=(0, half, -half), z=(0, half, half)), (0.3, 0.5)),
    ):
        original = drawing(BOX, views={1: View(turn=turn)})
        original.objects[0].view = 1
        wide, high, deep = size(written(format, original)[0])
        assert (high / wide, deep / wide) == pytest.approx(sizes, abs=0.01)


@FORMATS
def test_it_fills_the_screen(format):
    small = size(written(format, drawing(Line([(0, 0), (1e-6, 1e-6)], Pen())))[0])
    big = size(written(format, drawing(Line([(5e12, 5e12), (6e12, 6e12)], Pen())))[0])
    assert small == big == pytest.approx([max(small), max(small), 0])


@FORMATS
@pytest.mark.parametrize("scale", [1e-300, 1e300])
def test_odd_sizes(format, scale):
    try:
        written(format, drawing(Line([(0, 0), (scale, scale)], Pen())))
    except FormatError:
        pass


@FORMATS
def test_numbers_that_are_not(format):
    found, _ = written(format, drawing(Line([(0, 0), (math.nan, 1)], Pen()), Line([(0, 0), (5, 5)], Pen())))
    assert len(list(found.walk())) == 1


@FORMATS
def test_nothing_at_all(format):
    if format.name == "cadm":
        assert not written(format, drawing())[0].objects
        return
    with pytest.raises(FormatError):
        format.write(drawing())


@FORMATS
def test_lines_that_meet_are_one(format):
    corners = [(0, 0), (40, 0), (40, 30), (0, 30), (0, 0)]
    lines = [Line(list(ends), Pen()) for ends in itertools.pairwise(corners)]
    random.Random(1).shuffle(lines)
    found, _ = written(format, drawing(*lines))
    shapes = [seen.shape for seen in found.walk()]
    if format.name == "cadgem":
        assert len(shapes) == 4 and len(found.source.points) == 4
    else:
        assert len(shapes) == 1 and shapes[0].closed and len(shapes[0].points) == 4


@FORMATS
def test_texts_go_if_there_is_too_much(format):
    texts = [Text((0, 10 * row), "MANY LETTERS " * 4, "", 5, 4) for row in range(60)]
    _, notes = written(format, drawing(Line([(0, -20), (100, -20)], Pen()), *texts))
    assert "A text was left out, as there's too much for the program" in notes


@FORMATS
def test_more_than_there_is_room_for(format):
    chance = random.Random(2)
    lines = [Line([(chance.random(), chance.random()) for _ in range(2)], Pen()) for _ in range(5000)]
    tracemalloc.start()
    with pytest.raises(FormatError, match="room"):
        format.write(drawing(*lines))
    assert tracemalloc.get_traced_memory()[1] < 100e6
    tracemalloc.stop()


def test_a_line_goes_there_and_back():
    line = wires.Wire([(0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0)], BLACK)
    assert wires.polygons(line, 16) == [[*line.points, (2, 0, 0), (1, 0, 0)]]
    assert wires.polygons(line, 4) == [[(0, 0, 0), (1, 0, 0), (2, 0, 0), (1, 0, 0)], [(2, 0, 0), (3, 0, 0)]]
