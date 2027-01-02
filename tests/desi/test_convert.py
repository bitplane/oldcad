"""What's read from DESI-III's files, against what was typed in and what the program itself lists."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import desi
from oldcad.formats.desi.document import MAGIC, Document
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Lines, Outline, Reference, Text
from oldcad.shared import lettering
from oldcad.shared.extent import points_of
from oldcad.shared.ruling import pairs

DATA = Path(__file__).parents[1] / "data" / "desi-iii"
FILES = sorted(DATA.rglob("*.DIN"))
SIZE = 180
near = pytest.approx


def objects(name):
    return oldcad.read(DATA / f"{name}.DIN").objects


def shapes(name):
    return [shape for item in objects(name) for shape in item.shapes]


def spots(*points):
    return [near(point, abs=1e-3) for point in points]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    found = oldcad.read(path)
    assert oldcad.identify(path) == [oldcad.FORMATS["desi"]]
    assert found.objects and found.front and not found.problem
    assert found.source.to_bytes() == path.read_bytes()
    for note in found.notes:
        assert "special line" in note.text


def test_lines():
    (line,) = shapes("LINE")
    assert line.points == spots((10, 20), (110, 70))
    assert [item.points for item in shapes("OLD572")] == [spots((50, 50), (110, 50)), spots((110, 50), (110, 90))]


def test_shapes():
    box, triangle, hexagon, circle, arc, sector, segment, ellipse, *parts = shapes("SHAPES")
    assert box.closed and box.points == spots((50, 50), (110, 50), (110, 90), (50, 90))
    assert len(triangle.points) == 3 and triangle.points[0] == near((170, 70))
    assert sum(x for x, _ in triangle.points) / 3 == near(150)
    assert len(hexagon.points) == 6 and hexagon.points[3] == near((190, 70))
    assert (circle.centre, circle.radius, circle.end - circle.start) == (near((80, 150)), 20, near(math.tau))
    assert (arc.centre, arc.start, arc.end) == (near((80, 200)), 0, near(math.pi / 2))
    assert isinstance(sector, Outline) and (80, 250) in sector.parts[1].points
    assert segment.parts[0].end == near(-3 * math.pi / 2) and len(segment.parts[1].points) == 2
    assert (ellipse.centre, ellipse.radii) == (near((200, 150)), near((40, 20)))
    assert [type(part) for part in parts] == [Ellipse, Outline, Outline]


def test_units():
    """These were typed in centimetres."""
    found = oldcad.read(DATA / "UNITS.DIN")
    assert found.unit == "cm" and found.front == drawing.Sheet("A3", (297, 420), "mm")
    assert found.views[1].scale == 2 and found.views[1].origin == near((10, 5))
    lines = [item.shapes[0].points for item in found.objects]
    assert lines == [spots((0, 0), (20, 10)), spots((-4, 0), (0, 0)), spots((0, 0), (0, 10))]
    assert [item.layer for item in found.objects] == [1, 1, 2] and found.layers[2].name == "Walls"
    (line,) = shapes("fine/FEET")
    assert oldcad.read(DATA / "fine/FEET.DIN").unit == "ft" and line.points == spots((1, 1), (1.5, 1))


def test_window():
    """It's in inches from its middle."""
    found = oldcad.read(DATA / "WINDOW.DIN")
    assert found.unit == "in" and found.views[1].scale == 5
    circles = [item.shapes[0] for item in found.objects if item.word == "arc"]
    rings = [shape for shape in circles if isinstance(shape, Arc)]
    assert sorted(ring.radius for ring in rings) == near([8.3, 36]) and len(circles) == 11
    curves = [item for item in found.objects if item.word == "curve"]
    assert len(curves) == 41
    corners = curves[0].shapes[0].boundaries[0].points[::3]
    wanted = [(0, 19), (4.4, 17), (7, 21.5), (4.6, 27), (0, 30), (-4.6, 27), (-7, 21.5), (-4.4, 17), (0, 19)]
    assert corners == [near(point, abs=2e-3) for point in wanted]
    assert found.layers[2].name == "SIZES"
    assert sorted(item.shapes[0].text for item in found.objects if item.word == "dimension") == ["13", "14", "72"]


def test_symbols():
    found = oldcad.read(DATA / "PLACED.DIN")
    (part,) = found.symbols
    assert [child.word for child in part.children] == ["line"] * 4 + ["arc"]
    copies = [item.shapes[0] for item in found.objects]
    assert all(isinstance(copy, Reference) and copy.target == part.id for copy in copies)
    places = {copy.place.origin[:2]: copy.place for copy in copies}
    assert places[100, 50].scale == near((2, 2)) and places[200, 50].angle == near(math.pi / 2)
    assert places[430, 50].scale == near((2.5, 2.5)) and places[430, 50].angle == near(math.pi / 6)
    assert {spot for spot, place in places.items() if place.mirrored} == {(250, 100), (330, 100)}


def test_hatching():
    found = objects("HATCH")
    fills = [item.shapes[0].fill for item in found if isinstance(item.shapes[0], Area)]
    assert [len(pairs(fill)) for fill in fills] == [1, 2, 1, 2, 1, 2, 1, 1, 0, 1]
    assert pairs(fills[6]) == ((0, 3),) and pairs(fills[7])[0] == near((math.pi / 2, 3))
    level = found[6].drawn[0].lines
    assert len(level) == 17 and {round(line[0][1] % 3, 3) for line in level} <= {0, 3}
    assert sorted(line[0][0] % 3 for line in found[7].drawn[0].lines) == near([1.5] * len(found[7].drawn[0].lines))


def test_chains():
    chains = [item for item in objects("CHAIN") if item.word == "chain"]
    assert chains and all(isinstance(item.shapes[0], Outline) for item in chains)
    assert any(item.shapes[0].closed for item in chains) and not all(item.shapes[0].closed for item in chains)


def test_layers():
    found = oldcad.read(DATA / "LAYERS.DIN")
    assert {item.layer for item in found.objects} <= set(found.layers)
    assert not all(layer.visible for layer in found.layers.values())


@pytest.mark.parametrize("name", ["DIMS", "DIMS2", "fine/DIMOBL", "fine/DIMDIA", "TEXTS"])
def test_boxes(name):
    """The program keeps a box for each text and dimension, which only has part of a few of them."""
    for item in objects(name):
        element = item.source[0]
        if item.word not in ("dimension", "text") or element.kind == 15 or element.text in ("45°", "Under_"):
            continue
        points = []
        for shape in item.picture:
            shape = lettering.lines(shape) if isinstance(shape, Text) else shape
            if isinstance(shape, Lines):
                points += [point for line in shape.lines for point in line]
            elif isinstance(shape, Area):
                for edge in shape.boundaries:
                    points += edge if isinstance(edge, list) else points_of(edge)
            elif isinstance(shape, Line):
                points += shape.points
        xs, ys = zip(*points, strict=True)
        assert (min(xs), min(ys), max(xs), max(ys)) == near(element.box, abs=0.1)


def test_dimensions():
    found = [shape for shape in shapes("DIMS2") if isinstance(shape, Dimension)]
    assert [(shape.kind, shape.text) for shape in found] == [
        ("horizontal", "60"),
        ("horizontal", "60"),
        ("radius", "R30"),
        ("diameter", "φ60"),
        ("angle", "45°"),
        ("horizontal", "60"),
    ]


LISTED = re.compile(r"\d\d 'TEXT' +\d+ +(\d+) +(\d+) +([-\d.]+), +([-\d.]+) +(\d+) +(\d) +([-\d.]+) '(.*)'")


def test_texts():
    """They're in the order of the program's list, and where it has them."""
    lines = LISTED.findall((DATA / "TEXTS.ASC").read_text("cp437"))
    found = objects("TEXTS")
    assert len(lines) == len(found) == 33
    for item, (_, size, x, y, zone, font, angle, words) in zip(found, lines, strict=True):
        element, (text,) = item.source[0], item.shapes
        assert element.third == near((float(x), float(y)), abs=1e-3)
        assert (element.zone, element.font, element.text) == (int(zone), int(font), words)
        assert text.underlined == words.endswith("_") and text.text == words.removesuffix("_")
        assert math.degrees(text.angle) == near(float(angle), abs=0.1) and bool(text.slant) == (font == "1")
        height = {1: 1.8, 2: 2.5, 3: 3.5, 4: 5, 5: 7, 6: 10, 7: 14, 8: 20, 9: 25, 10: 30}[int(size)]
        assert text.height == near(height * 0.9)


def test_cut_short():
    data = (DATA / "PLACED.DIN").read_bytes()
    for length in range(len(MAGIC) + 2, len(data), 97):
        with pytest.raises(FormatError):
            desi.read(data[:length])
        assert desi.read(data[:length], tolerant=True).problem


@pytest.mark.parametrize("name", ["DIMS", "HATCH", "CHAIN", "PLACED", "CURVES", "TEXTS"])
def test_damaged(name):
    """Whatever a number is, there's a drawing or an error."""
    data = (DATA / f"{name}.DIN").read_bytes()
    for start in range(SIZE, len(data) - 2 * SIZE, 211):
        for junk in (b"\xff" * 4, b"\0" * 4, b"\x7f\x7f\x80\x7f", b"\0\0\x80\x4b"):
            broken = data[:start] + junk + data[start + 4 :]
            try:
                found = desi.read(broken, tolerant=True)
            except FormatError:
                continue
            assert found.source.to_bytes() == broken


def test_a_symbol_in_itself():
    data = bytearray((DATA / "PLACED.DIN").read_bytes())
    document = Document.parse(bytes(data))
    name = document.sheets[1].header.name.encode()
    for sheet in document.sheets:
        for element in sheet.elements:
            if element.kind == 3:
                place = data.index(element.data) + 42
                data[place : place + 20] = name.ljust(20)
    assert desi.read(bytes(data)).objects
