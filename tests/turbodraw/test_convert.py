"""Reading TurboDraw's drawings, against what the README.md says was clicked and typed."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import turbodraw
from oldcad.formats.turbodraw.document import Document
from oldcad.model.shapes import Arc, Area, Bezier, Line, Text

DATA = Path(__file__).parents[1] / "data" / "turbodraw"
FILES = sorted(DATA.rglob("*.DRW"))
NEAR = 0.01  # inches, which is less than a dot of the screen


def clicked(x, y, height=8):
    """Where a dot of the screen is in the drawing."""
    return (x - 64) * 5.5625 / 400, height - (y - 1) * 7.140625 / 400


def shapes(name):
    return [shape for item in oldcad.read(DATA / f"{name}.DRW").objects for shape in item.shapes]


def near(points, *dots, height=8):
    wanted = [clicked(*dot, height) for dot in dots]
    assert [value for point in points for value in point] == pytest.approx([v for dot in wanted for v in dot], abs=NEAR)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_reads(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["turbodraw"]]
    drawing = oldcad.read(path)
    assert not drawing.notes and drawing.objects
    assert drawing.source.to_bytes() == data


def test_other_programs_files_are_left_alone():
    for path in DATA.parent.rglob("*"):
        if path.suffix.lower() in (".drw", ".lbr", ".pcx", ".drg", ".pic") and path not in FILES:
            assert not turbodraw.accepts(path.read_bytes()), path


@pytest.mark.parametrize(
    ("name", "size"),
    [
        ("ED_BASE", (11, 8.5)),
        ("SIZE_B", (17, 11)),
        ("SIZE_AP", (8.5, 11)),
        ("SIZE_E", (44, 34)),
        ("fine/SZ_W2", (22, 14)),
        ("fine/SZ_W4P", (14, 44)),
    ],
)
def test_sheets(name, size):
    assert oldcad.read(DATA / f"{name}.DRW").sheet.size == size


def test_the_height_of_each_sheet_is_what_the_file_says():
    for path in FILES:
        drawing = oldcad.read(path)
        height = drawing.sheet.size[1] - 2 * drawing.views[1].corner[1]
        assert height * 100 - drawing.source.header.height in (0, 1, 2), path


def test_a_rectangle():
    (item,) = oldcad.read(DATA / "ED_BASE.DRW").objects
    points = [point for shape in item.shapes for point in shape.points]
    assert len(item.shapes) == 4 and len(points) == 8
    near([tuple(way(values) for values in zip(*points, strict=True)) for way in (min, max)], (200, 150), (300, 100))


@pytest.mark.parametrize("driver", ["CGA", "MGC"])
def test_another_screen_makes_no_difference(driver):
    assert shapes(f"fine/{driver}_BOX") == shapes(f"fine/RS_{driver}")


def test_line_styles():
    pens = [shapes(f"LTYPE{number}")[0].pen for number in range(1, 6)]
    assert [(pen.weight, pen.dots) for pen in pens] == [(1, ()), (2, ()), (3, ()), (1, (2, 3)), (1, (9, 3))]


def test_colours():
    """The plot of the same four lines has pens 5, 1, 2 and 4, which are 1 more than the colours."""
    colours = [shape.pen.colour for shape in shapes("COLR")]
    plot = (DATA / "COLR.PLT").read_text().split("SP")[1:5]
    assert [colour.number + 1 for colour in colours] == [int(pen[0]) for pen in plot] == [5, 1, 2, 4]
    assert [colour.rgb for colour in colours] == [(255, 0, 0), (255, 255, 255), (0, 0, 255), (0, 255, 255)]


@pytest.mark.parametrize(
    ("name", "centre", "start", "turn"),
    [
        ("ARC_90", (250, 150), (300, 150), -90),
        ("ARC_180", (250, 150), (300, 150), -180),
        ("ARC_A30", (350, 180), (450, 180), -30),
        ("ARC_A120", (350, 180), (450, 180), -120),
        ("ARC_A270", (350, 180), (450, 180), -270),
    ],
)
def test_arcs(name, centre, start, turn):
    """The centre isn't in the file. The angle that is has up to 5 degrees less than what was clicked."""
    (arc,) = shapes(f"fine/{name}")
    assert math.dist(arc.centre, clicked(*centre)) < 0.15
    assert arc.radius == pytest.approx(math.dist(clicked(*centre), clicked(*start)), abs=0.15)
    assert math.degrees(arc.end - arc.start) == pytest.approx(turn, abs=5)


def test_half_and_quarter_circles():
    (half,) = shapes("fine/HC_T")
    near([half.centre], (250, 150))
    assert half.end - half.start == pytest.approx(-math.pi, abs=1e-6)
    (quarter,) = shapes("fine/QC_BIG")
    assert quarter.end - quarter.start == pytest.approx(-math.pi / 2, abs=0.005)


def test_a_curve_through_three_points():
    first, second = shapes("fine/CV_UP")
    ends = [
        [(arc.centre[0] + arc.radius * math.cos(way), arc.centre[1] + arc.radius * math.sin(way)) for way in ways]
        for arc, ways in ((first, (first.start, first.end)), (second, (second.start, second.end)))
    ]
    near([*ends[0], *ends[1]], (200, 200), (250, 120), (250, 120), (300, 200))


def test_an_arc_in_a_symbol_goes_through_its_points():
    drawing = oldcad.read(DATA / "fine/LIB_ALL.DRW")
    pairs = [
        (element.points, shape)
        for item in drawing.objects
        for element, shape in zip(item.source, item.shapes, strict=True)
        if element.type == 3
    ]
    assert len(pairs) == 8
    for points, arc in pairs:
        places = [(x / 400, 8 - y / 400) for x, y in points]
        assert [math.dist(place, arc.centre) for place in places] == pytest.approx([arc.radius] * 3)
        ways = [math.atan2(y - arc.centre[1], x - arc.centre[0]) for x, y in places]
        after = [(way - arc.start) * math.copysign(1, arc.end - arc.start) % math.tau for way in ways[1:]]
        assert after[0] < after[1] == pytest.approx(abs(arc.end - arc.start))


def test_other_curves():
    (curve,) = shapes("fine/TANG")
    assert isinstance(curve, Bezier)
    near(curve.points, (200, 200), (200, 120), (350, 120), (350, 200))
    circle, *cross = shapes("fine/CGA_CIRC")
    assert circle.radii == pytest.approx((64 * 5.5625 / 400,) * 2, abs=0.02)
    assert len(cross) == 2


def test_ends_of_lines():
    found = shapes("LINES")
    dots = [shape for shape in found if isinstance(shape, Area)]
    rings = [shape for shape in found if isinstance(shape, Arc) and shape.end - shape.start == math.tau]
    assert len(dots) == 3 and len(rings) == 1
    lines = [shape for shape in found if isinstance(shape, Line)]
    assert rings[0].centre in [line.points[1] for line in lines]


def test_texts():
    (text,) = shapes("TEXT")
    assert text.text == "REGULAR TEXT ABC abc 0123\nsecond line"
    for count in (7, 8, 9, 20):
        (text,) = shapes(f"fine/TXT{count}")
        assert text.text.upper() == "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:count]
    fonts = [shapes(f"FONT_{name}")[0] for name in ("SMA", "REG", "LAR")]
    assert {text.text for text in fonts} == {"Sample 123"}
    assert [text.font for text in fonts] == ["TurboDraw small", "TurboDraw regular", "TurboDraw large"]
    assert shapes("EDTEXT")[0].text == "OLDER TEXT"
    sizes = {shape.text.strip() for shape in shapes("SLED") if isinstance(shape, Text)}
    assert {"7-1/2", "2.00", "HAND SLED - ONE SIDE", "CUT TWO.  SCALE 1:4", "ROPE HOLE"} == sizes


def test_what_a_dimension_says_is_how_long_it_is():
    found = shapes("DIMS")
    (text,) = [shape for shape in found if isinstance(shape, Text)]
    upright = [
        shape.points[0] for shape in found if isinstance(shape, Line) and shape.points[0][0] == shape.points[1][0]
    ]
    assert text.text.strip() == f"{abs(upright[-1][0] - upright[-2][0]):.2f}" == "1.94"


def test_names():
    drawing = oldcad.read(DATA / "OBJNAME.DRW")
    assert [item.name for item in drawing.objects if item.name] == ["PARTA"]


def test_damaged_files():
    data = (DATA / "SLED.DRW").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        oldcad.read(data[:-40])
    drawing = oldcad.read(data[:-40], tolerant=True)
    assert drawing.problem and len(drawing.objects) == 24
    chance = random.Random(1)
    for _ in range(300):
        broken = bytearray(data[: chance.randrange(16, len(data))])
        for _ in range(chance.randrange(6)):
            broken[chance.randrange(16, len(broken) + 1) - 1] = chance.randrange(256)
        for tolerant in (False, True):
            try:
                found = turbodraw.read(bytes(broken), tolerant)
            except oldcad.FormatError:
                continue
            list(found.walk())


def test_a_curve_without_its_second_half():
    data = bytearray((DATA / "fine/TANG.DRW").read_bytes()[:32])
    data[16:20] = bytes([0, 0, 4, 0x80])
    with pytest.raises(oldcad.FormatError, match="all its points"):
        oldcad.read(bytes(data))
    assert not oldcad.read(bytes(data), tolerant=True).objects


def test_what_nobody_knows_gets_a_note():
    document = Document()
    document.elements = [turbodraw.document.Element.new(12, (1, 2, 3, 4))]
    drawing = turbodraw.read(document.to_bytes())
    assert len(drawing.notes) == 1 and turbodraw.write(drawing)[0] == document.to_bytes()
