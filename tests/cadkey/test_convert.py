"""What's read from CADKEY parts, against the numbers that were typed when they were drawn."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadkey
from oldcad.formats.cadkey.convert import axes
from oldcad.formats.cadkey.document import Document
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Text

MINE = Path(__file__).parents[1] / "data" / "cadkey"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix.lower() in (".prt", ".ptn"))


def near(value, off=1e-6):
    return pytest.approx(value, abs=off)


def read(name):
    return oldcad.read(next(path for path in FILES if path.stem == name and path.parent.name != "written"))


def shapes(name, kind=None):
    found = [shape for item in read(name).objects for shape in item.shapes]
    return [shape for shape in found if kind is None or isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["cadkey"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert cadkey.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in FILES if path.parent.name != "written"]) == 101


def test_lines_and_how_they_look():
    lines = shapes("LINES")
    assert [line.points[0][1] for line in lines[:4]] == [near(150), near(140), near(130), near(120)]
    assert not lines[0].pen.dots and all(line.pen.dots for line in lines[1:4])
    assert [line.pen.weight for line in lines[4:12]] == [1, 3, 5, 7, 9, 11, 13, 15]
    drawing = read("COLOURS")
    colours = [drawing.rgb(shape.pen.colour, item.layer) for item in drawing.objects for shape in item.shapes]
    assert len(colours) == 16 and colours[:5] == [(0, 0, 0), (0, 255, 0), (255, 0, 0), (160, 96, 0), (255, 255, 0)]


def test_circles_arcs_and_ellipses():
    arcs = shapes("CURVES", Arc)
    assert (arcs[0].centre[:2], arcs[0].radius, arcs[0].end - arcs[0].start) == (near((30, 30)), 20, near(math.tau))
    assert (arcs[2].start, arcs[2].end) == (near(0), near(math.pi / 2))
    whole, part, turned = shapes("CURVES", Ellipse)
    assert whole.centre[:2] == near((130, 80)) and sorted(whole.radii) == near([10, 20])
    assert part.angle % math.pi == near(math.radians(30)) or sorted(part.radii) == near([10, 20])
    assert sorted(turned.radii) == near([5, 15])


def test_curves_go_through_their_points():
    flat, deep, *_ = shapes("SPLINES", Bezier)
    assert [point[:2] for point in flat.points[::3]] == [
        near(point) for point in ((10, 20), (30, 50), (50, 20), (70, 50))
    ]
    assert [*deep.points[3]] == near([110, 50, 10])


def test_lines_with_corners():
    (line,) = shapes("CORNERS")
    expected = [(10 + 7 * number, 40 + number + 30 * (number % 2)) for number in range(25)]
    assert [point[:2] for point in line.points] == [near(point) for point in expected]
    closed = [line for line in shapes("SHAPES", Line) if line.closed]
    assert max(len(line.points) for line in closed) == 6


def test_areas():
    areas = shapes("SHAPES", Area)
    drawing = read("SHAPES")
    assert next(drawing.rgb(area.fill.colour) for area in areas) == (255, 255, 0)
    assert [*areas[1].boundaries[0][1]] == near([180, 50, 5])


def test_texts():
    texts = shapes("TEXTS", Text)
    assert {8, 5} <= {round(text.height, 6) for text in texts}
    assert any(text.bold for text in texts) and any(text.underlined for text in texts)
    assert any("\n" in text.text for text in texts)
    assert any(text.angle == near(math.radians(30)) for text in texts)
    for text in shapes("SLANT", Text):
        assert abs(text.slant) == near(math.radians(15))


def test_dimensions():
    found = shapes("DIMS", Dimension)
    assert [item.kind for item in found] == ["horizontal", "vertical", "aligned", "radius", "diameter", "angle"]
    first = read("DIMS").objects[1]
    assert [shape.text for shape in first.drawn if isinstance(shape, Text)] == ["80.000"]
    assert found[3].radius == near(15) and found[4].radius == near(20)
    # One that says it in inches still measures 80 millimetres.
    inches = [item for item in shapes("TOLS", Dimension) if item.text == "3.150"]
    first, _, line, end = inches[0].points
    assert math.dist(line, end) == near(80)


def test_units_levels_and_groups():
    assert read("INCH").unit == "in" and [read(f"unit-{unit}").unit for unit in ("cm", "ft", "yd", "m")] == [
        "cm", "ft", "yd", "m",
    ]  # fmt: skip
    drawing = read("LEVELS")
    assert {1, 2, 5, 200} <= {item.layer for item in drawing.objects}
    (group,) = drawing.groups
    assert group.name == "WHEEL" and len(group.members) == 3


def test_views_in_space():
    drawing = read("VIEWS")
    found = [(item, shape) for item in drawing.objects for shape in item.shapes if isinstance(shape, Arc)]
    for item, arc in found:
        number = item.source.view
        centre = item.place.point(arc.centre) if item.place else arc.centre
        rows = axes(next(view for view in drawing.source.records if view.kind == (5, 129) and view.word(12) == number))
        depth = 10 * number
        expected = [row[0] * 40 + row[1] * 30 + row[2] * depth for row in rows]
        assert [*centre, 0][:3] == near(expected, 1e-4)


def test_damaged_files():
    """They're read as far as it goes, or refused, and never anything else."""
    random.seed(7)
    for name in ("STAND", "TEXTS", "PLANAR", "SPLINES", "DIMS", "HATCH"):
        data = (MINE / f"{name}.PRT").read_bytes()
        for _ in range(60):
            broken = bytearray(data)
            for _ in range(random.randrange(1, 6)):
                broken[random.randrange(542, len(broken))] = random.choice((0, 1, 255, random.randrange(256)))
            for piece in (bytes(broken), data[: random.randrange(len(data))]):
                try:
                    drawing = cadkey.read(piece, tolerant=True)
                    list(drawing.walk())
                    cadkey.write(drawing)
                except FormatError:
                    pass
