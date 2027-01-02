"""What's read from T-Square files, against the numbers that were typed when they were drawn."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import tsquare
from oldcad.formats.tsquare import document as raw
from oldcad.formats.tsquare import tables
from oldcad.formats.tsquare.document import Document
from oldcad.model.shapes import Arc, Area, Dimension, Line, Marker, Outline, Text
from tests.hatching import hatches

MINE = Path(__file__).parents[1] / "data" / "t-square"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix in (".drw", ".seg"))
near = pytest.approx


def read(name):
    return oldcad.read(MINE / (name if name.endswith(".seg") else f"{name}.drw"))


def shapes(name, kind=None):
    found = [shape for item in read(name).objects for shape in item.shapes]
    return [shape for shape in found if kind is None or isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["tsquare"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert tsquare.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in FILES if path.parent.name != "written"]) == 94


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("base-line", [(50, 50), (150, 100)]),
        ("line-reversed", [(150, 100), (50, 50)]),
        ("line-shifted", [(60, 60), (160, 110)]),
        ("line-decimals", [(50.125, 50.375), (150.625, 100.875)]),
        ("line-negative", [(50, 50), (-50, -30)]),
        ("line-far", [(50, 50), (1100, 800)]),
        ("line-scale-1000", [(50000, 50000), (150000, 100000)]),
        ("line-scale-0.1", [(5, 5), (15, 10)]),
        ("line-origin-moved", [(30, 40), (130, 90)]),
        ("line-pen2", [(50, 50), (150, 100)]),
        ("line-type3", [(50, 50), (150, 100)]),
    ],
)
def test_one_line(name, points):
    (line,) = shapes(f"fine/{name}")
    assert line.points == [near(point, rel=1e-6) for point in points]
    assert line.pen.colour.rgb == tables.PENS[1 if name == "line-pen2" else 0]
    assert line.pen.dashes == (tables.DASHES[2] if name == "line-type3" else ())


def test_sheets_scales_and_levels():
    for name, size in {"sheet-a0": (1189, 841), "sheet-a4": (297, 210), "base-line": (420, 297)}.items():
        assert read(f"fine/{name}").front.size == size
    assert read("sheeta1").front.size == (841, 594)
    for name, scale in {"scale50": 50, "fine/line-scale-1000": 1000, "fine/line-scale-0.1": 0.1}.items():
        assert read(name).views[1].scale == near(scale)
    drawing = read("fine/line-origin-moved")
    assert drawing.views[1].origin == (20, 10) and drawing.unit == "mm"
    assert [item.layer for item in read("levels").objects] == [1, 5, 12]
    assert [item.layer for item in read("lines").objects][:8] == [*range(1, 9)]


def test_what_was_erased_is_gone():
    assert not read("fine/line-erased").objects and not read("empty").objects
    assert [line.points[0] for line in shapes("fine/two-lines-one-erased")] == [(50, 100)]


def test_pens_and_types_of_line():
    lines = shapes("pens", Line)
    assert [line.pen.colour.rgb for line in lines[:8]] == [*tables.PENS]
    assert [line.pen.dashes for line in lines[8:16]] == [*tables.DASHES]


def test_round_shapes():
    first, second, arc, lower, left, quarter, rest = shapes("circles", Arc)
    assert (first.centre, first.radius, first.end - first.start) == ((50, 50), 20, math.tau)
    assert (second.centre, second.radius) == ((120, 50), 30)
    assert (arc.centre, arc.radius, arc.start, arc.end) == near_arc((250, 60), 30, 0, 180)
    assert lower.radius == near(50) and lower.centre == (250, 190)
    assert left.radius == near(32.5) and left.centre == (307.5, 90)
    assert (quarter.centre, quarter.radius, quarter.start, quarter.end) == near_arc((60, 150), 30, 0, 90)
    assert (rest.centre, rest.radius, rest.start, rest.end) == near_arc((160, 150), 20, 90, 360)
    (over,) = shapes("fine/part-circle-over-0")
    assert (over.centre, over.radius, over.start, over.end) == near_arc((100, 100), 40, -60, 60)


def near_arc(centre, radius, start, end):
    return centre, near(radius), near(math.radians(start), abs=1e-5), near(math.radians(end), abs=1e-5)


def test_texts():
    plain, second, third, tall, turned, up, slant, back, *_ = shapes("text", Text)
    assert (plain.text, plain.position[0], plain.width, plain.height) == ("Font 1 Abc 123", 20, 4, near(8 * 0.71))
    assert plain.position[1] == near(20 + 8 * 0.21)
    assert [text.font for text in (plain, second, third)] == ["T-Square 1", "T-Square 2", "T-Square 3"]
    assert (tall.height, tall.width) == (near(20 * 0.71), 10)
    assert [math.degrees(text.angle) for text in (turned, up)] == [near(30), near(90)]
    assert [math.degrees(text.slant) for text in (slant, back)] == [near(15), near(-30)]
    assert "THIS LINE HAS SIXTY CHARACTERS IN IT TO SEE HOW LONG IT CAN BE" in [text.text for text in shapes("text")]
    assert shapes("fine/text-base")[0].text == "Test"


def test_dimensions():
    first, second = (80, 20), (80, 30)
    dimension = shapes("dims", Dimension)[0]
    assert dimension.places == [(20, 20), first, (20, 30), second] and not dimension.text
    every = shapes("dims", Dimension)
    assert len(every) == 18
    lengths = [math.dist(*dimension.places[2:]) for dimension in every]
    assert lengths[:9] == [near(60)] * 9 and {30, 33.3333, 80} <= {round(length, 4) for length in lengths}
    assert 84.85 in [round(length, 2) for length in lengths]
    # Nothing that's a part of a dimension is left by itself.
    assert all(isinstance(shape, Dimension) for shape in shapes("dims"))
    big = [math.dist(*dimension.places[2:]) for dimension in shapes("scale50", Dimension)]
    assert big == [near(5000), near(3000)]
    assert [math.dist(*one.places[2:]) for one in shapes("moredims", Dimension)][:3] == [near(30), near(60), near(100)]


def test_arrows_of_dimensions():
    """The same dimension with all nine, and then with a line only at one end."""
    items = read("dims").objects
    heads = [item.drawn[3:-1] for item in items[:12]]
    assert [len(found) for found in heads] == [2] * 9 + [1, 1, 0]
    assert [isinstance(found[0], Area) for found in heads[:9]] == [False] * 6 + [True, True, False]
    assert all(min(math.dist(tip, point) for point in found.points) < 1e-6 for tip, found in zip(
        [(20, 30), (80, 30)], heads[0], strict=True))  # fmt: skip


def test_hatching():
    square, circle, islands, triangle, half = hatches(shapes("hatch", Area))
    assert square.boundaries == [[(20, 20), (80, 20), (80, 60), (20, 60)]]
    assert (square.spacing, math.degrees(square.angle)) == (3, near(45))
    assert isinstance(circle.boundaries[0], Arc) and circle.boundaries[0].radius == 20 and circle.angle == 0
    assert islands.boundaries[1] == [(200, 40), (230, 40), (230, 70), (200, 70)]
    assert islands.boundaries[2].centre == (255, 55) and islands.spacing == 2.5
    assert len(triangle.boundaries[0]) == 3 and triangle.pen.dashes == tables.DASHES[1]
    assert isinstance(half.boundaries[0], Outline) and half.spacing == 0.5
    (scaled,) = hatches(shapes("scale50", Area))
    assert scaled.spacing == near(100) and scaled.boundaries[0].radius == near(2000)


def test_symbols_are_in_files_of_their_own():
    drawing = read("symbols")
    copies = [shape for item in drawing.objects for shape in item.shapes]
    assert len(copies) == 7 and {copy.target for copy in copies} == {drawing.symbols[0].id}
    (symbol,) = drawing.symbols
    assert symbol.name == "GATE" and [child.word for child in symbol.children] == ["line"] * 3 + ["circle"]
    # Places in it are measured from its own origin.
    assert symbol.children[3].shapes[0].centre == (15, 8)
    assert copies[0].place.point((0, 0)) == near((20, 20)) and copies[1].place.point((30, 0)) == near((140, 20))
    assert copies[5].place.point((30, 0)) == near((70, 150)) and copies[6].place.point((15, 25)) == near((165, 125))
    nested = read("nested")
    assert [symbol.name for symbol in nested.symbols] == ["GATE", "PAIR"]


def test_circles_in_a_stretched_symbol_stay_round():
    (item,) = read("fine/symbol-scale2x1").objects
    (circle,) = (shape for shape in item.drawn if isinstance(shape, Arc))
    assert circle.centre == near((130, 108)) and circle.radius == near(10)


def test_a_symbol_that_is_not_there():
    data = (MINE / "symbols.drw").read_bytes()
    drawing = oldcad.read(data)
    assert [note.text for note in drawing.notes] == ["The symbol GATE is in a file of its own, which wasn't found"]
    assert tsquare.write(drawing)[0] == data


def test_nodes_and_labels():
    places = [point for node in shapes("nodes", Marker) for point in node.points]
    assert len(places) == 5 and near((50, 40)) in places and near((232.5, 24.388), abs=1e-3) in places
    arrows = [item for item in read("labels").objects if item.word == "arrow"]
    assert [item.shapes[0].points[0] for item in arrows] == [(20, 20), (200, 20), (20, 100), (200, 100)]


def test_wide_lines():
    """None of our drawings have any, but the program shows them."""
    data = bytearray((MINE / "fine" / "base-line.drw").read_bytes())
    data[raw.HEAD], data[raw.HEAD + 2] = raw.THICK * raw.LEVELS + 1, 20
    data[2 * 4 : 2 * 4 + 4] = bytes(4)
    (item,) = oldcad.read(bytes(data)).objects
    assert item.word == "thick line" and item.shapes[0].pen.width == 2 and item.shapes[0].pen.on_paper


def test_numbers():
    for value in (0, 1, -1, 0.1, 20, 1e-20, 123456, -0.5, 297, 1 / 3):
        assert raw.number(raw.packed(value)) == near(value, rel=1e-7)
    with pytest.raises(FormatError):
        raw.packed(1e40)


def test_damaged_files():
    data = (MINE / "symbols.drw").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-30])
    drawing = tsquare.read(data[:-30], tolerant=True)
    assert drawing.problem and len(drawing.objects) == 6
    random.seed(1)
    for name in ("hatch.drw", "dims.drw", "text.drw", "pair.seg"):
        data = (MINE / name).read_bytes()
        for _ in range(150):
            broken = bytearray(data)
            for _ in range(random.randint(1, 8)):
                broken[random.randrange(len(data))] = random.randrange(256)
            try:
                drawing = tsquare.read(bytes(broken), tolerant=True)
            except FormatError:
                continue
            tsquare.write(drawing)
