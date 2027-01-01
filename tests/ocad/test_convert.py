"""What's read from OCAD's maps, against the numbers that they were drawn with and the EPS files that it printed."""

import itertools
import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import ocad
from oldcad.formats.ocad import document as raw
from oldcad.formats.ocad import lines
from oldcad.formats.ocad.document import Document
from oldcad.model.shapes import Area, Line, Outline, Reference, Text
from oldcad.shared import curves
from tests.ocad.prints import shapes as printed

DATA = Path(__file__).parents[1] / "data" / "ocad"
FILES = sorted(DATA.rglob("*.ocd"))
near = pytest.approx


def read(name):
    return oldcad.read(DATA / f"{name}.ocd")


def on_paper(drawing, points):
    """Places in millimetres on paper. The drawing is in metres."""
    size = drawing.source.scale / 1000
    return [(x / size, y / size) for x, y in (point[:2] for point in points)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["ocad"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and drawing.unit == "m"
    assert len(drawing.notes) == (path.stem == "template")
    assert ocad.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in FILES if path.parent.name != "written"]) == 92


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("fine/base-line", [(-20, 0), (20, 0)]),
        ("fine/line-moved", [(-20, 10), (20, 10)]),
        ("fine/line-rotated", [(0, -20), (0, 20)]),
        ("fine/bend", [(-20, -10), (0, 10), (20, -10)]),
        ("fine/far-line", [(-384, -256), (384, 256)]),
        ("fine/tiny-line", [(0, 0), (0.1, 0)]),
        ("fine/offset-large", [(-20, 0), (20, 0)]),
    ],
)
def test_lines(name, points):
    drawing = read(name)
    (item,) = drawing.objects
    assert on_paper(drawing, item.shapes[0].points) == [near(point, abs=0.011) for point in points]
    assert item.shapes[0].pen.width == near(0.3) and item.shapes[0].pen.on_paper
    assert drawing.layers[item.layer].scale == 10000


def test_line_styles():
    drawing = read("lines")
    pens = {drawing.layers[item.layer].name.split()[0]: item.shapes[0].pen for item in drawing.objects}
    assert pens["203.0"].dashes == near((2, 0.7)) and pens["203.0"].width == near(0.25)
    assert pens["202.0"].round and drawing.layers[2].name


def test_a_curve_and_a_circle():
    curve, circle = read("fine/curve"), read("fine/circle")
    points = [(-20, 0), (-20, 16), (19.99, 16), (20, 0)]
    (shape,) = curve.objects[0].shapes
    assert on_paper(curve, shape.points) == [near(point, abs=0.011) for point in points]
    ends = on_paper(circle, curves.flatten(circle.objects[0].shapes[0], 0.001))
    assert all(math.hypot(*end) == near(10, abs=0.02) for end in ends)


def test_symbols():
    drawing = read("points")
    size = drawing.source.scale / 1000
    places = {}
    for item in drawing.objects:
        (copy,) = item.shapes
        assert isinstance(copy, Reference)
        (x, y), (a, b) = copy.place.origin[:2], copy.place.x[:2]
        angle = round(math.degrees(math.atan2(b, a)), 1)
        places.setdefault(copy.name, []).append((round(x / size, 1), round(y / size, 1), angle))
    assert places["Dot and ring"] == [(-30, 20, 0), (-20, 20, 0), (0, 0, 0), (30, -24, 0)]
    assert places["Tree"] == [(-30, 10, 0), (-20, 10, 0), (10, -20, -36.9)]
    assert sorted(places["Arrow"]) == [(-30, 0, 0), (-20, 0, -90), (10, 0, 0), (20, -10, 90), (20, 0, 45)]


def test_areas_and_holes():
    (item,) = read("fine/area-hole").objects
    (area,) = (shape for shape in item.shapes if isinstance(shape, Area))
    assert len(area.boundaries) == 2
    assert not any(isinstance(shape, (Line, Outline)) for shape in item.shapes)


def test_texts():
    drawing = read("fine/text-accents")
    (text,) = drawing.objects[0].shapes
    assert isinstance(text, Text) and text.text == "äöü ß é è ñ ç ø µ ° € ½" and text.font == "Arial"
    assert on_paper(drawing, [text.position]) == [(-20, 0)]
    lines = [text.text for item in read("fine/text-lines").objects for text in item.shapes]
    assert "\n".join(lines).split() == ["one", "two", "three"]
    bold = [text for item in read("texts").objects for text in item.shapes if getattr(text, "text", "") == "Middle"]
    assert bold and all(text.bold and text.slant for text in bold)


def test_colours_come_from_the_table_and_not_the_order_of_the_objects():
    normal, moved = read("farm-water"), read("farm-water-hidden")
    assert normal.colour_order[-1] == moved.colour_order[-1] == 0
    assert normal.colour_order[0] != 10 and moved.colour_order[0] == 10


def test_a_hidden_symbol_is_a_hidden_layer():
    drawing = read("fine/sym-hidden")
    assert not drawing.layers[drawing.objects[0].layer].visible
    assert not list(drawing.walk())


def test_a_deleted_object_has_gone():
    assert read("fine/line-deleted").objects == []


def _along(pieces):
    return [lines.on_curve(piece, step / 20) for piece in pieces for step in range(21)]


def _off(point, line):
    """How far a point is from a line."""
    best = math.inf
    for (ax, ay), (bx, by) in itertools.pairwise(line):
        dx, dy = bx - ax, by - ay
        long = dx * dx + dy * dy
        part = max(0, min(1, ((point[0] - ax) * dx + (point[1] - ay) * dy) / long)) if long else 0
        best = min(best, math.dist(point, (ax + part * dx, ay + part * dy)))
    return best


@pytest.mark.parametrize(
    ("name", "most"),
    [(name, 8) for name in ("lines", "corners", "crossing", "roads", "curves", "cutting")]
    + [("farm-water", 15)],  # where a curve that the scissors left is very short at the end, its edges are this far off
)
def test_every_dash_is_where_ocad_prints_it(name, most):
    """To within a few hundredths of a millimetre, for each piece of a line that's drawn."""
    document = Document.parse((DATA / f"{name}.ocd").read_bytes())
    symbols = {symbol.number: symbol for symbol in document.symbols}
    inks = {colour.number: tuple(float(value) for value in colour.data[4:8]) for colour in document.colours}
    strokes = [shape for shape in printed((DATA / f"{name}.eps").read_bytes(), 0.5) if shape.kind == "line"]
    count = 0
    for item in document.items:
        symbol = symbols.get(item.symbol)
        if not symbol or symbol.kind != raw.LINE or symbol.words_on_line:
            continue
        for stroke in lines.finished(symbol, item.points):
            if not isinstance(stroke, lines.Stroke):
                continue
            points = _along(stroke.pieces)
            same = [
                line.lines[0]
                for line in strokes
                if line.colour == inks[stroke.colour] and abs(line.width - stroke.width) < 1.1
            ]
            ends = [
                line for line in same if math.dist(points[0], line[0]) < most and math.dist(points[-1], line[-1]) < most
            ]
            # It prints a long line in pieces, and the others as they are.
            whole = any(all(_off(point, line) < most for point in points) for line in ends)
            assert whole or all(min(_off(point, line) for line in same) < most for point in points), item.symbol
            count += 1
    assert count > 5


def test_damaged_files():
    """They can't be read, or what's left of them can, but nothing else happens."""
    data = (DATA / "camp-site.ocd").read_bytes()
    for end in [*range(0, 400, 7), *range(400, len(data), 997)]:
        try:
            drawing = oldcad.read(data[:end], format="ocad", tolerant=True)
        except FormatError:
            continue
        assert drawing.problem or end > len(data) - 4000
    dice = random.Random(1)
    for _ in range(60):
        broken = bytearray(data)
        for _ in range(20):
            broken[dice.randrange(len(data))] = dice.randrange(256)
        for tolerant in (False, True):
            try:
                oldcad.read(bytes(broken), format="ocad", tolerant=tolerant)
            except FormatError:
                continue
