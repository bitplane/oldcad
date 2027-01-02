"""What's read from MegaCAD files, against the numbers that were typed when they were drawn."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import megacad
from oldcad.formats.megacad.document import Document
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Marker, Outline, Text
from tests.hatching import hatches

MINE = Path(__file__).parents[1] / "data" / "megacad"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix in (".PRT", ".MAC"))
near = pytest.approx


def read(name):
    return oldcad.read(MINE / (name if "." in name else f"{name}.PRT"))


def shapes(name, kind=None):
    found = [shape for item in read(name).everything() for shape in item.shapes]
    return [shape for shape in found if kind is None or isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["megacad"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert megacad.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in FILES if path.parent.name != "written"]) == 107


@pytest.mark.parametrize(
    ("name", "unit", "points"),
    [
        ("line-base", "mm", [(20, 20), (80, 50)]),
        ("line-negative", "mm", [(-80, -50), (-20, -10)]),
        ("line-large", "mm", [(0, 0), (1000000, 500000)]),
        ("line-fraction", "mm", [(12.345, 6.789), (87.654, 43.21)]),
        ("units-inch", "in", [(0, 0), (4, 2)]),
        ("units-foot", "ft", [(0, 0), (1, 0.5)]),
        ("units-metre", "m", [(0, 0), (0.1, 0.05)]),
        ("grid-origin", "mm", [(27, 33), (87, 63)]),
    ],
)
def test_one_line_and_its_unit(name, unit, points):
    drawing = read(f"fine/{name}")
    (line,) = (shape for item in drawing.objects for shape in item.shapes)
    assert drawing.unit == unit and line.points == [near(point, rel=1e-6) for point in points]


def test_layers_and_groups():
    drawing = read("LAYERS")
    assert [item.layer for item in drawing.objects] == [0, 1, 2, 1, 2]
    assert [drawing.layers[number].name for number in (1, 2)] == ["Outline", "Centre lines"]
    last, before = drawing.objects[-1].id, drawing.objects[-2].id
    assert {group.name: list(group.members) for group in drawing.groups} == {"Bracket": [before], "Bolts": [last]}
    assert [layer.visible for number, layer in sorted(read("LOFF").layers.items())][:3] == [False, False, True]


def test_colours_and_widths():
    assert [line.pen.colour.number for line in shapes("COLOURS", Line)] == [*range(1, 16)]
    assert shapes("fine/line-colour12")[0].pen.colour.rgb == (255, 0, 0)
    # A line that's 4 wide has 7 dots on its screen.
    assert shapes("fine/line-width4")[0].pen.weight == 7
    assert not shapes("fine/line-base")[0].pen.dots and shapes("fine/line-style3")[0].pen.dots


def test_round_shapes():
    first, second, quarter, half = shapes("CURVES", Arc)
    assert [(one.centre, one.radius, one.end - one.start) for one in (first, second)] == [
        ((50, 30), 10, math.tau), ((90, 20), 10, math.tau)
    ]  # fmt: skip
    assert (quarter.centre, quarter.radius, quarter.start) == ((40, 70), 20, 0) and quarter.end == near(math.pi / 2)
    assert (half.centre, half.radius) == ((90, 70), 10) and half.end == near(math.pi)
    whole, part, turned = shapes("CURVES", Ellipse)
    assert (whole.centre, whole.radii, whole.angle) == ((140, 30), (20, 10), 0)
    assert part.end - part.start == near(math.pi / 2)
    assert turned.radii == near((20, math.sqrt(50)), abs=1e-3) and turned.angle == near(math.pi / 4)
    assert [point for marker in shapes("CURVES", Marker) for point in marker.points] == [(20, 20)]


def test_outlines():
    first, second, last = shapes("OUTLINE", Outline)
    assert first.closed and not second.closed
    (arc,) = (part for part in second.parts if isinstance(part, Arc))
    assert math.dist(arc.centre, (110, 30)) == near(arc.radius, rel=1e-5)
    quarter, rest = (part for part in last.parts if isinstance(part, Arc))
    assert [quarter.radius, rest.radius] == [near(20), near(20)]
    assert [abs(one.end - one.start) for one in (quarter, rest)] == [near(math.pi / 2), near(math.pi * 1.5)]


def test_texts():
    plain, turned, slanted, tall, wide, gap, _, under, *_ = shapes("TEXT", Text)
    assert (plain.text, plain.position, plain.height, plain.width) == ("Plain", (20, 20), 3.5, 2.45)
    assert turned.angle == near(math.radians(30)) and slanted.slant == near(math.radians(15)) and tall.height == 7
    assert wide.width == near(5.25) and gap.letter_spacing > 1 and under.underlined
    arial, italic, bold, block, apart = shapes("BLOCKS", Text)
    assert arial.font == "Arial" and italic.slant and bold.bold
    assert block.text == "One\nTwo lines\nof three" and apart.line_spacing == 2.5
    (polish,) = shapes("fine/text-polish")
    assert polish.text == "Zażółć gęślą jaźń - ĄĆĘŁŃóŚŹŻ"


def test_dimensions():
    wide, high, along = shapes("DIMS", Dimension)
    assert (wide.kind, high.kind) == ("horizontal", "vertical")
    assert [math.dist(*one.places[2:]) for one in (wide, high, along)] == [near(60), near(40), near(math.hypot(60, 40))]
    kinds = [one.kind for one in shapes("DIMS2", Dimension)]
    assert sorted(kinds) == [
        "along",
        "angle",
        "diameter",
        "radius",
        "radius",
    ]  # the first is a diameter with lines to it
    said = [one.text for one in shapes("DIMTOL", Dimension)]
    assert "40 +0.1 -0.2" in said and "40 H7" in said
    assert shapes("TYPED1", Dimension)[0].text == "about 40"
    # It was made twice as large, and the number stayed.
    (scaled,) = shapes("SCALED2", Dimension)
    assert scaled.text == "40" and math.dist(*scaled.places[:2]) == 80


def test_hatching():
    found = hatches(shapes("SAMPLE", Area))
    assert found and found[0].spacing == near(3) and found[0].angle == near(math.pi / 4)
    assert len(found[0].boundaries) == 2
    (scaled,) = hatches(shapes("SCALED2", Area))
    assert scaled.spacing == near(6)


def test_symbols():
    for item in read("M1").objects:
        assert item.name == "BLOCK" and len(item.children) == 5
        assert {name: one.value for name, one in item.attributes.items()} == {"NAZWA": "Block", "TYP": "20x10"}
    (one,) = read("fine/symbol-nested").objects
    assert one.name == "PAIR" and len(one.children) == 6


def test_damaged_files():
    data = (MINE / "SAMPLE.PRT").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-30])
    drawing = megacad.read(data[:-30], tolerant=True)
    assert drawing.problem and drawing.objects
    random.seed(1)
    for name in ("HATCH.PRT", "DIMTOL.PRT", "BLOCKS.PRT", "M1.PRT", "OUTLINE.PRT", "BLOCK.MAC"):
        data = (MINE / name).read_bytes()
        for _ in range(150):
            broken = bytearray(data)
            for _ in range(random.randint(1, 8)):
                broken[random.randrange(len(data))] = random.randrange(256)
            try:
                drawing = megacad.read(bytes(broken), tolerant=True)
            except FormatError:
                continue
            megacad.write(drawing)
