"""What's in MagnifiCAD's drawings, next to what was typed into it and what it printed."""

import math
import random
import re
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import magnificad
from oldcad.model.shapes import Arc, Area, BSpline, Ellipse, Line, Marker, Reference, Text
from oldcad.shared import curves

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "magnificad"
FINE = OURS / "fine"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix in (".cd2", ".symbol"))
near = pytest.approx


def fine(name):
    """A drawing on its own, without the files of its symbols."""
    return oldcad.read((FINE / f"{name}.cd2").read_bytes())


def shapes(name):
    return [shape for item in fine(name).everything() for shape in item.shapes]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file_is_read_and_comes_back_the_same(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["magnificad"]]
    drawing = magnificad.read(data)
    assert not drawing.problem
    assert drawing.source.to_bytes() == data
    assert magnificad.write(drawing) == (data, [])


def test_simple_things():
    assert fine("empty").objects == []
    (line,) = shapes("base")
    assert line.points == [(100, 100), (300, 100)]
    assert (line.pen.weight, line.pen.dots, line.pen.colour.rgb) == (1, (), (34, 51, 51))
    assert shapes("point") == [Marker("point", [(100, 100)])]
    (rectangle,) = shapes("rect")
    assert rectangle.closed
    assert sorted(rectangle.points) == [(100, 100), (100, 150), (200, 100), (200, 150)]
    assert set(shapes("rect3")[0].points) == {(100, 100), (180, 160), (150, 200), (70, 140)}
    assert [line.closed for name in ("pline", "plinec") for line in shapes(name)] == [False, True]
    (hexagon,) = shapes("pform6")
    assert len(hexagon.points) == 6
    assert hexagon.points[0] == (200, 150)
    assert len(shapes("many")) == 100
    assert len(shapes("circle-exploded")[0].points) == 52


def test_round_things():
    (circle,) = shapes("circle")
    assert (circle.centre, circle.radius, circle.end) == ((150, 150), 50, math.tau)
    for name in ("ellipse", "ellipse2"):
        (ellipse,) = shapes(name)
        assert isinstance(ellipse, Ellipse)
        assert (ellipse.centre, ellipse.radii) == ((150, 150), (60, 30))


@pytest.mark.parametrize(
    ("name", "turn", "start", "end"),
    [
        ("arc", 270, (150, 200), (200, 150)),
        ("arc90", 90, (150, 100), (200, 150)),
        ("carc", 90, (200, 150), (150, 200)),
        ("carc180", 180, (200, 150), (100, 150)),
    ],
)
def test_arcs_go_from_the_right_end(name, turn, start, end):
    (arc,) = shapes(name)
    assert isinstance(arc, Arc)
    assert math.degrees(arc.end - arc.start) == near(turn)
    points = curves.flatten(arc, 0.01)
    assert points[0] == near(start)
    assert points[-1] == near(end)


def test_a_curve_only_goes_through_its_ends():
    (curve,) = shapes("pcurve")
    assert isinstance(curve, BSpline)
    points = curves.flatten(curve, 0.01)
    assert points[0] == near((100, 100))
    assert points[-1] == near((250, 150))
    # It's a sixth of each neighbour and two thirds of a point in the middle.
    assert min(math.dist(point, (150, 100 + 50 * 2 / 3)) for point in points) < 0.1


def test_how_things_look():
    assert [line.pen.colour.number for line in shapes("colors")] == list(range(8, 16))
    assert shapes("color-line")[0].pen.colour.rgb == (51, 51, 255)
    assert [line.pen.weight for line in shapes("lweights")] == [1, 2, 3, 4]
    dots = [line.pen.dots for line in shapes("ltypes")]
    assert dots == [(), (8, 8), (4, 4), (2, 2), (1, 3), (9, 3, 1, 3), (5, 1, 1, 1), (3, 2, 1, 2)]
    empty, *filled = shapes("hatches")
    assert isinstance(empty, Line)
    assert all(isinstance(shape, Area) for shape in filled)
    fills = [shape.fill for shape in filled]
    assert fills[0].cover == 1
    assert not (fills[0].lines or fills[0].marks or fills[0].dots)
    assert len({repr(fill) for fill in fills}) == 15


def test_layers():
    two, hidden = fine("layers-two"), fine("layer-hidden")
    assert [(layer.number, layer.name) for layer in two.layers.values()] == [(0, "Unnamed"), (5, "Walls")]
    assert [item.layer for item in two.objects] == [0, 5]
    assert [len(list(drawing.walk())) for drawing in (two, hidden)] == [2, 1]
    assert fine("layer-renamed").layers[0].name == "Renamed"


def test_units():
    assert [fine(name).unit for name in ("base", "units-cm", "units-m")] == ["mm", "cm", "m"]
    data = (FINE / "base.cd2").read_bytes()
    lines = data.split(b"\n")
    lines[13] = b"1"
    decimetres = magnificad.read(b"\n".join(lines))
    assert decimetres.unit == "cm"
    assert decimetres.objects[0].shapes[0].points == [(1000, 1000), (3000, 1000)]


def test_groups_and_symbols():
    (outer,) = fine("grouped-nested").objects
    inner = next(item for item in outer.children if item.children)
    assert [item.word for item in inner.children] == ["line", "circle"]
    (first, second) = shapes("symbol-twice")
    assert isinstance(first, Reference)
    assert first.name == "Standard/flag.symbol"
    assert [shape.place.origin[:2] for shape in (first, second)] == [(200, 150), (300, 200)]
    symbol = oldcad.read(FINE / "Symbols" / "Standard" / "flag.symbol")
    assert symbol.unit == ""
    assert len(symbol.objects) == 2


def test_texts():
    first, second = shapes("text-two")
    assert isinstance(first, Text)
    assert (first.text, first.position, first.font) == ("Second", (100, 100), "newtopaz")
    # It's 41 pixels long on the screen, and there's a gap after the last letter.
    assert first.length == near(41, abs=1.5)
    assert second.position == (100, 200)
    assert shapes("text-accents")[0].text.endswith("dèja")
    (slanted,) = shapes("text-bold-italic")
    assert slanted.slant > 0
    assert shapes("text-height")[0].height == near(3 * slanted.height)
    assert shapes("text-topaz")[0].length == 40


def test_a_place_that_is_not_a_number_shows_nothing():
    drawing = fine("scale-nan")
    assert len(drawing.objects) == 1
    assert list(drawing.walk()) == []


def printed(name):
    """The kinds and numbers of everything in one of the program's prints, in the drawing's units."""
    text = (FINE / "plot" / f"{name}.ps").read_text()
    text = text.split("/drawallelements")[1].split("grestore")[0]
    found = []
    for line in text.splitlines()[3:]:
        *_, word = line.split()
        found.append((word, [float(number) for number in re.findall(r"-?\d+\.\d+(?= mm)", line)]))
    return found


@pytest.mark.parametrize("name", ["base", "hatches", "ltypes", "lweights", "mixed", "pcurve"])
def test_places_are_the_same_as_in_the_prints(name):
    prints, drawn = printed(name), shapes(name)
    assert len(prints) == len(drawn)
    for (word, numbers), shape in zip(prints, drawn, strict=True):
        places = list(zip(numbers[::2], numbers[1::2], strict=False))
        if word == "Circle":
            assert (*shape.centre, shape.radius) == near(tuple(numbers))
        elif word == "Ellipse":
            assert (shape.radii[0], *shape.centre) == near(tuple(numbers))
        elif word == "Arc":
            assert (*shape.centre, shape.radius) == near(tuple(numbers))
        elif word == "Polycurve":
            # The double click that ends one is in the file twice.
            assert list(dict.fromkeys(shape.points[1:-1])) == places
        elif word == "Symbolflag":
            assert shape.place.origin == (0, 0, 0)
        else:
            points = shape.boundaries[0] if isinstance(shape, Area) else shape.points
            assert {tuple(near(value, abs=1e-5) for value in place) == place for place in places} == {True}
            assert all(any(math.dist(point, place) < 1e-5 for place in places) for point in points)
            assert len(places) >= len(points)


@pytest.mark.parametrize("path", FILES[::4], ids=lambda path: path.stem)
def test_damaged_files_give_what_can_be_read(path):
    data, chance = path.read_bytes(), random.Random(1)
    for _ in range(60):
        broken = bytearray(data)
        for _ in range(chance.randrange(1, 6)):
            broken[chance.randrange(len(broken))] = chance.choice(b"0123456789.-\nN \xff")
        broken = bytes(broken[: chance.randrange(1, len(broken) + 1)] if chance.random() < 0.3 else broken)
        for tolerant in (False, True):
            try:
                drawing = magnificad.read(broken, tolerant)
            except oldcad.FormatError:
                continue
            assert magnificad.write(drawing)[0] == broken
            list(drawing.walk())


def test_a_file_that_is_cut_short():
    data = (FINE / "layers-two.cd2").read_bytes()
    with pytest.raises(oldcad.FormatError):
        magnificad.read(data[:-40])
    drawing = magnificad.read(data[:-40], tolerant=True)
    assert drawing.problem
    assert len(drawing.objects) == 1


def test_groups_do_not_go_too_deep():
    data = (FINE / "empty.cd2").read_bytes()
    group = b"12\n0.0\n0.0\n13\n65535\n1\n0\n"
    broken = data.replace(b"EOF", group * 5000 + b"EOF")
    with pytest.raises(oldcad.FormatError):
        magnificad.read(broken)
    assert magnificad.read(broken, tolerant=True).problem


def test_it_does_not_need_much_memory():
    data = (FINE / "many.cd2").read_bytes()
    start, end = data.split(b"Unnamed\n1\n")
    large = start + b"Unnamed\n1\n" + end.removesuffix(b"EOF\n") * 50 + b"EOF\n"
    tracemalloc.start()
    try:
        assert len(magnificad.read(large).objects) == 5000
        assert tracemalloc.get_traced_memory()[1] < 200 * len(large)
    finally:
        tracemalloc.stop()


def test_files_of_other_programs():
    for path in DATA.rglob("*"):
        if path.is_file() and path not in FILES:
            with path.open("rb") as file:
                assert not magnificad.accepts(file.read(8192)), path
