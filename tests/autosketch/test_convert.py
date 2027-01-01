"""AutoSketch 5's files, against the numbers that were typed into the program."""

import math
import random
import time
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import autosketch
from oldcad.formats.autosketch import tables
from oldcad.formats.autosketch.document import INSERT, Document
from oldcad.model.shapes import Arc, Area, Bezier, BSpline, Dimension, Line, Reference, Text
from oldcad.shared import raster

TESTS = Path(__file__).parents[1] / "data"
DATA = TESTS / "autosketch"
FINE = DATA / "fine"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in (".skf", ".skt"))
near = pytest.approx


def read(name):
    return oldcad.read(FINE / f"{name}.skf")


def shapes(name):
    return [shape for item in read(name).objects for shape in item.shapes]


def corners(name):
    return [point for shape in shapes(name) for point in shape.points]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_goes_back_together(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("base", [(1, 1), (5, 1)]),
        ("line-fraction", [(1.2345678, 2.3456789), (6.5, 3.000001)]),
        ("line-negative", [(-3, -2), (5, 1)]),
        ("line-large", [(0, 0), (1000000, 0.000123)]),
        ("line-translated", [(2, 3), (6, 3)]),
        ("line-mirrored", [(1, 3), (5, 3)]),
        ("line-angle45", [(1, 1), (1 + 8**0.5, 1 + 8**0.5)]),
        ("polyline-open", [(1, 1), (3, 3), (5, 1), (7, 3)]),
        ("polygon-irregular", [(1, 1), (5, 1), (4, 4), (2, 3)]),
        ("line-deleted", []),
    ],
)
def test_typed_points(name, points):
    assert [value for point in corners(name) for value in point] == near([value for point in points for value in point])


def test_curves():
    (circle,), (half,), (across,) = (shapes(name) for name in ("circle", "arc3", "arc-across0"))
    assert (circle.centre, circle.radius, circle.end - circle.start) == (near((3, 3)), 1, near(math.tau))
    assert (half.centre, half.radius, half.start, half.end) == (near((3, 3)), near(1), near(0, abs=1e-9), near(math.pi))
    assert across.end - across.start == near(math.pi)
    assert math.cos(across.start) == near(0, abs=1e-9) and math.sin(across.start) == near(-1)
    (fitted,), (spline,) = shapes("curve-fitted"), shapes("curve-spline")
    typed = [(1, 1), (3, 4), (5, 2), (7, 5)]
    assert isinstance(fitted, Bezier) and [near(point) for point in fitted.points[::3]] == typed
    assert isinstance(spline, BSpline) and [near(point) for point in spline.points[1:-1]] == typed


def test_looks():
    red, thick, dash = (shapes(name)[0].pen for name in ("red", "thick", "dash"))
    assert (red.colour.rgb, thick.weight, dash.dots) == ((255, 0, 0), tables.WEIGHTS[2], (8, 4))
    assert shapes("bylayer")[0].pen.colour.by == "layer"
    assert shapes("solid")[0].fill.colour.rgb == (255, 0, 0)
    for name, inches in (("hatch", 0.25), ("hatch-spacing05", 0.5)):
        assert math.hypot(*shapes(name)[0].fill.marks[0].row) == near(inches * 25.4)


def test_layers():
    drawing = read("masked")
    ours = {layer.name: layer.visible for layer in drawing.layers.values()}
    assert ours == {"1": True, "L2": False}
    assert drawing.layers[drawing.objects[0].layer].name == "L2"
    assert "WALLS" in {layer.name for layer in read("layer-renamed").layers.values()}


def test_units_and_scale():
    assert corners("meters") == [near((0.0254, 0.0254)), near((0.127, 0.0254))]
    (view,) = read("scale2").views.values()
    assert view.scale == near(2)
    assert read("base").front.size == near((8.5, 11), abs=0.02)


def test_texts():
    (text,), (tall,), (up,), (centre,), (right,) = (
        shapes(name) for name in ("text", "text-height05", "text-90deg", "text-center", "text-right")
    )
    assert (text.text, text.position, text.height) == ("TEST", near((1, 1)), 0.25)
    assert (tall.height, up.angle) == (0.5, near(math.pi / 2))
    assert (centre.align, centre.position) == ("centre", near((4, 2.875)))
    assert (right.align, right.position) == ("right", near((4, 3)))
    assert shapes("text-lines")[0].text == "FIRST LINE\nSECOND LINE\nTHIRD"
    assert shapes("text-accents")[0].text == "été à côté ünï ß ±° ø €"


@pytest.mark.parametrize(
    ("name", "kind", "words"),
    [
        ("dimh", "horizontal", '4.00"'),
        ("dim-vertical", "vertical", '3.00"'),
        ("dim-aligned", "aligned", '4.24"'),
        ("dim-angular", "angular", "45.00°"),
        ("dim-radius", "radius", 'R 1.00"'),
        ("dim-diameter", "diameter", 'ø 2.00"'),
    ],
)
def test_dimensions(name, kind, words):
    (found,) = (item for item in read(name).objects if any(isinstance(shape, Dimension) for shape in item.shapes))
    assert found.shapes[0].kind == kind
    assert [shape.text for shape in found.drawn if isinstance(shape, Text)] == [words]


def test_symbols():
    # The ends of its lines are at the place that it was put, 1 along and 0.5 up from there.
    for name, along, up in (
        ("symbol-once", (5, 4), (4, 4.5)),
        ("symbol-rot90", (4, 5), (3.5, 4)),
        ("symbol-scale2", (6, 4), (4, 5)),
        ("symbol-scale-uneven", (6, 4), (4, 4.5)),
        ("symbol-mirrored-scale", (3, 4), (4, 4.5)),
    ):
        drawing = read(name)
        assert isinstance(drawing.objects[0].shapes[0], Reference)
        ends = [found.place.point(point) for found in drawing.walk() for point in found.shape.points]
        for there in ((4, 4), along, up):
            assert any(math.dist(there, end[:2]) < 1e-9 for end in ends), name


def test_what_is_in_a_symbol_is_on_the_layer_it_was_put_on():
    """The program draws it in the colour of that layer, whatever layer it was drawn on."""
    drawing = read("symbol-once")
    assert all(child.layer is None for symbol in drawing.symbols for child in symbol.children)


def test_everything():
    assert [type(shape) for shape in shapes("everything")].count(Area) == 2
    assert [item.word for item in read("everything").objects].count("dimension") == 1
    assert all(isinstance(shape, Line) for shape in shapes("many-200-lines"))
    assert len(shapes("many-200-lines")) == 200


def test_the_same_as_its_dxf():
    """The program's export has its dimensions as lines and texts, which it worked out itself."""
    for name in ("primitives", "harness-sign/harness-sign"):
        ours, theirs = (
            [shape for item in oldcad.read(DATA / f"{name}{end}").objects for shape in item.picture]
            for end in (".skf", "-r14.dxf")
        )
        arcs, others = ([(*s.centre[:2], s.radius) for s in found if isinstance(s, Arc)] for found in (ours, theirs))
        assert arcs == [near(arc, abs=1e-4) for arc in others]
        texts, others = ([shape for shape in found if isinstance(shape, Text)] for found in (ours, theirs))
        for one, other in zip(texts, others, strict=True):
            assert (one.text, one.align, one.height) == (other.text, other.align, near(other.height))
            # It puts them a bit higher in there.
            assert math.dist(one.position[:2], other.position[:2]) < 0.6 * one.height


def test_other_programs_files_are_left_alone():
    for path in TESTS.rglob("*"):
        if path.is_file() and path not in FILES:
            with path.open("rb") as file:
                assert not autosketch.accepts(file.read(64)), path


def test_damaged_files():
    whole = (FINE / "everything.skf").read_bytes()
    generator = random.Random(5)
    started = time.monotonic()
    for turn in range(400):
        data = bytearray(whole)
        if turn % 2:
            del data[generator.randrange(len(data)) :]
        for _ in range(generator.choice((1, 5, 50))):
            if data:
                data[generator.randrange(len(data))] = generator.choice((0, 255, generator.randrange(256)))
        for tolerant in (False, True):
            try:
                drawing = autosketch.read(bytes(data), tolerant=tolerant)
            except oldcad.FormatError:
                continue
            autosketch.write(drawing)
    assert time.monotonic() - started < 60


def test_a_symbol_in_itself():
    document = Document.parse((FINE / "symbol-once.skf").read_bytes())
    (insert,) = [item for group in document.groups for item in group.items if item.kind == INSERT]
    document.symbols[0].items.append(insert)
    drawing = autosketch.read(document.to_bytes(), tolerant=True)
    raster.draw(drawing, (100, 100))


def test_memory():
    data = max(FILES, key=lambda path: path.stat().st_size).read_bytes()
    tracemalloc.start()
    autosketch.read(data)
    assert tracemalloc.get_traced_memory()[1] < 5e7
    tracemalloc.stop()
