"""A drawing still looks like itself after it's saved in any of the other formats and read again."""

import math

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.model.drawing import ABOUT, LEVELS, Drawing, Layer, Object
from oldcad.model.shapes import (
    Arc,
    Area,
    Cell,
    Colour,
    Dimension,
    Fill,
    Line,
    Marker,
    Pen,
    Place,
    Reference,
    Table,
    Text,
)
from oldcad.shared import raster

SIZE = 300  # pixels, for both pictures
REACH = 9  # pixels round each one that count as the same place
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
# These only have some of what's in a drawing, or add a border or letters of one size.
DIFFERENT = {"homebuilders", "keycad", "landdesigner", "landscape", "quikgrid", "tcady"}
GREY = {"draftchoice"}  # its paper isn't black or white, so a panel of either shows, as it should
WRITERS = [format for format in oldcad.FORMATS.values() if format.reads and format.writes]


def ink(drawing):
    """Where a drawing has anything, stretched to one size."""
    image = raster.draw(drawing, (500, 500))[0].convert("RGB")
    paper = Image.new("RGB", image.size, tuple(drawing.paper))
    marks = ImageChops.difference(image, paper).convert("L").point(lambda value: 255 * (value > 24))
    assert marks.getbbox(), "nothing shows"
    return (
        marks.crop(marks.getbbox()).resize((SIZE, SIZE), Image.Resampling.BOX).point(lambda value: 255 * (value > 20))
    )


def share(one, other):
    """How much of one picture is in the other too."""
    both = ImageChops.multiply(one, other.filter(ImageFilter.MaxFilter(REACH)))
    return sum(both.histogram()[1:]) / one.histogram()[255]


def example(ink, paper):
    """A frame with a circle, a text, a table on a background and a dimension, which has points and arrowheads."""
    pen = Pen(colour=Colour(rgb=ink))
    fill = Fill(pen.colour)
    arrow = Object(1, "symbol", name="ARROW", shapes=[Area([[(0, 0), (-4, 1), (-4, -1)]], fill)])
    parts = [
        Line([(20, 20), (20, 42)], pen),
        Line([(120, 20), (120, 42)], pen),
        Line([(20, 40), (120, 40)], pen),
        Reference("ARROW", Place.at((120, 40)), 1),
        Reference("ARROW", Place.at((20, 40), angle=math.pi), 1),
        Text((60, 42), "100", "Arial", 5, 4, pen=pen),
        Marker("point", [(20, 20), (120, 20), (120, 40)]),
    ]
    picture = Object(
        2, "symbol", name="*D1", children=[Object(10 + n, "part", 1, shapes=[part]) for n, part in enumerate(parts)]
    )
    measure = Dimension("linear", [(20, 20), (120, 20), (70, 40)], pen=pen)
    cells = {(row, column): Cell(f"{row}{column}") for row in range(3) for column in range(2)}
    things = [
        Object(20, "frame", 1, shapes=[Line([(0, 0), (200, 0), (200, 140), (0, 140)], pen, True)]),
        Object(21, "circle", 1, shapes=[Arc((40, 100), 25, 0, math.tau, pen)]),
        Object(22, "text", 1, shapes=[Text((80, 120), "HELLO", "Arial", 10, 8, pen=pen)]),
        Object(
            23, "panel", 1, shapes=[Area([[(100, 60), (180, 60), (180, 105), (100, 105)]], Fill(Colour(rgb=paper)))]
        ),
        Object(24, "table", 1, shapes=[Table((100, 105), [40, 40], [15, 15, 15], cells, pen, 5)]),
        Object(25, "dimension", 1, shapes=[measure], drawn=[Reference("*D1", Place(), 2)]),
    ]
    return Drawing("Example", things, "mm", paper, layers={1: Layer(1, pen.colour, "ONE")}, symbols=[arrow, picture])


@pytest.mark.parametrize("format", WRITERS, ids=lambda format: format.name)
def test_a_unit_is_kept_or_missed(format):
    if format.name == "quikgrid":
        pytest.skip("It only has surfaces")
    data, notes = format.write(example(BLACK, WHITE))
    assert all(note.about in ABOUT and note.level in LEVELS for note in notes)
    said = ("unit", "dot", "size")  # a few say how big a dot of the screen is, or that it was made to fit
    assert format.read(data).unit or any(word in str(note) for note in notes for word in said)


@pytest.mark.parametrize(
    "colours", [(BLACK, WHITE), (WHITE, BLACK), (BLACK, (102, 102, 153))], ids=["light", "dark", "between"]
)
@pytest.mark.parametrize("format", WRITERS, ids=lambda format: format.name)
def test_it_looks_the_same(format, colours):
    if format.name in DIFFERENT:
        pytest.skip("It can't look the same there")
    drawing = example(*colours)
    data, _ = format.write(drawing)
    before, after = ink(drawing), ink(format.read(data))
    kept, new = share(before, after), share(after, before)
    least = 0.6 if format.name in GREY else 0.8
    assert kept > 0.75 and new > least, f"{kept:.2f} of it is there, and {new:.2f} of that was in it"


@pytest.mark.parametrize("name", ["floorplanplus", "magnificad"])
def test_the_edge_of_an_area_can_be_a_line(name):
    edge = Line([(0, 0), (60, 0), (60, 40), (0, 40)], closed=True)
    drawing = Drawing("", [Object(1, "", 1, shapes=[Area([edge], Fill(Colour(1, (255, 0, 0))))])], "mm")
    drawing.layers[1] = Layer(1, Colour(1, (255, 0, 0)))
    found = oldcad.read(oldcad.dumps(drawing, name))
    assert any(isinstance(shape, Area) for item in found.walk() for shape in [item.shape])
