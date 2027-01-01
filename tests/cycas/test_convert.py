"""CYCAS drawings that we drew, beside the plans and models that the program exported from them."""

import itertools
import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import cycas
from oldcad.formats.cycas.document import Document
from oldcad.formats.cycas.labels import figure
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Hatch, Line, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, lettering, raster

OURS = Path(__file__).parents[1] / "data" / "cycas"
FILES = sorted(path for path in OURS.iterdir() if path.is_file() and not path.suffix)
FILES += sorted((OURS / "written").iterdir())
POINT = 25.4 / 72  # millimetres
near = pytest.approx


def read(name):
    return oldcad.read(OURS / name)


def shapes(new, kind=object):
    return [shape for item in new.objects for shape in item.shapes if isinstance(shape, kind)]


def words(name):
    return [item.word for item in read(name).objects]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_the_same_drawing_has_the_same_bytes(path):
    new = oldcad.read(path)
    raster.draw(new, (120, 90))
    data, notes = cycas.write(new)
    assert data == path.read_bytes() == Document.parse(data).to_bytes() and not notes


def exported(path):
    """The straight strokes in an EPS and some points on its arcs, in millimetres."""
    lines, points, stack, at = [], [], [], None
    for word in path.read_text("latin-1").split("newpath", 1)[1].split("showpage")[0].split():
        if re.fullmatch(r"-?\d+(\.\d*)?", word):
            stack.append(float(word) * POINT)
            continue
        if word == "m":
            at = stack[-2:]
        elif word == "l":
            lines.append((at, stack[-2:]))
            at = stack[-2:]
        elif word == "c":
            at = stack[-2:]
        elif word == "a":
            x, y, radius = stack[-5:-2]
            angles = [math.radians(value / POINT) for value in stack[-2:]]
            points += [(x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in angles]
        stack = []
    return lines, points


def drawn(new):
    """The strokes of everything that has lines, in millimetres at 1:100."""
    found = []
    for shape in new.find():
        if isinstance(shape, Text):
            shape = lettering.lines(shape)
        if isinstance(shape, Area) and not shape.pen:
            continue
        for stroke in curves.strokes(shape, 0.0005):
            stroke = [(point[0] * 10, point[1] * 10) for point in stroke]
            if getattr(shape, "closed", False) or isinstance(shape, Area):
                stroke.append(stroke[0])
            found += itertools.pairwise(stroke)
    return found


def away(point, line):
    (x, y), (ax, ay), (bx, by) = point, *line
    size = math.dist(*line) ** 2
    part = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / size)) if size else 0
    return math.dist(point, (ax + part * (bx - ax), ay + part * (by - ay)))


PLANS = [
    "02-line",
    "05-pens-styles",
    "19-corner-joined",
    "20-corner-connected",
    "22-tee-connected",
    "24-cross",
    "35-door-window",
    "44-door-leaves",
    "45-stops",
    "61-room-corner",
    "70-dims",
    "90-pattern-1-line",
    "100-solids",
    "104-stair",
    "121-symbol-turned",
    "148-wall-tools",
    "300-workshop",
    "porch-roof",
]


@pytest.mark.parametrize("name", PLANS)
def test_the_plan_is_the_one_that_the_program_exports(name):
    """All of its strokes are on ours, once the longest one is on one of the same size."""
    lines, points = exported(OURS / f"{name}.eps")
    ours = drawn(read(name))
    longest = max(lines, key=lambda line: math.dist(*line))
    places = {tuple(end) for line in lines for end in line} | set(points)
    found = []
    for line in [way for one in ours for way in (one, one[::-1])]:
        x, y = (line[0][axis] - longest[0][axis] for axis in (0, 1))
        if math.dist(line[1], (longest[1][0] + x, longest[1][1] + y)) < 0.05:
            found.append((round(x, 2), round(y, 2)))
    for x, y in dict.fromkeys(found):
        if all(min(away((px + x, py + y), line) for line in ours) < 0.05 for px, py in places):
            return
    raise AssertionError(f"Some of it isn't where it should be, from {len(found)} places")


MODELS = sorted(path.stem for path in OURS.glob("*.pov"))


@pytest.mark.parametrize("name", MODELS)
def test_the_model_is_the_one_that_the_program_exports(name):
    text = (OURS / f"{name}.pov").read_text("latin-1")
    theirs, number = [], r"(-?[\d.]+)"
    for polygon in re.findall(r"polygon \{(.*?)texture", text, re.DOTALL):
        theirs += [(x, y, z) for x, z, y in re.findall(f"<{number},{number},{number}>", polygon)]
    text = re.sub(
        r"(difference \{\s*prism.*?\n\}).*?\n\}\n\}", r"\1", text, flags=re.DOTALL
    )  # without the doors and windows
    prisms = rf"prism \{{ linear_sweep linear_spline {number}, {number}, \d+,(.*?)texture"
    for low, high, base in re.findall(prisms, text, re.DOTALL):
        theirs += [(x, y, z) for x, y in re.findall(f"<{number},{number}>", base) for z in (low, high)]
    theirs = {tuple(float(value) for value in point) for point in theirs}
    solids = [shape for shape in shapes(read(name)) if isinstance(shape, Mesh)]
    ours = {tuple(point) for solid in solids for point in solid.points}

    def lonely(some, others):
        return [point for point in some if min(math.dist(point, other) for other in others) > 0.001]

    assert theirs or "intersection" in text  # as a gable is made of planes
    assert ours and not lonely(theirs, ours)
    assert "prism" in text or "intersection" in text or not lonely(ours, theirs)


def test_lines_circles_and_curves():
    assert shapes(read("02-line"))[0].points == [(0, 0), (5, 3)]
    new = read("06-circles")
    found = [(*arc.centre, arc.radius) for arc in shapes(new, Arc)]
    assert found[:2] == [(-8, 5, 2.5), (-2, 5, 1)] and found[2][:2] == near((4, 3.833), abs=1e-3)
    assert found[3] == (-8, -3, 3) and found[4][:2] == near((0.1, -2.1), abs=0.01)
    assert shapes(new, Arc)[3].end == near(math.pi / 2)
    assert [(*one.centre, *one.radii) for one in shapes(new, Ellipse)] == [(6, -2, 3, 1), (-7.5, -8.5, 2.5, 1.5)]
    assert shapes(new, Bezier)[0].points == [(0, -9), (2, -5), (6, -11), (8, -9)]
    (turned,) = shapes(read("131-ellipse-arc-turned"), Ellipse)
    assert turned.angle % math.pi == near(math.radians(30)) and turned.radii == near((2, 1))


def test_pens_and_dashes():
    lines = shapes(read("05-pens-styles"), Line)
    assert [line.pen.width for line in lines[::2]] == near([0.13, 0.18, 0.25, 0.35, 0.5, 0.7, 1, 1.4])
    assert not lines[1].pen.dashes and lines[3].pen.dashes == (2.5, 1.5)
    assert all(line.pen.dashes and line.pen.on_paper for line in lines[3::2])


def test_walls_with_doors_and_windows():
    (wall,) = [item.trade for item in read("35-door-window").objects]
    assert (wall.start, wall.end) == ((0, 0), (5, 0)) and (wall.thickness, wall.height) == near((0.3, 2.5))
    found = [(hole.kind, hole.along, hole.width, hole.height, hole.sill) for hole in wall.openings]
    assert [hole[0] for hole in found] == ["door", "window"]
    assert found[0][1:] == near((1, 1.01, 2.01, 0)) and found[1][1:] == near((3, 1.01, 1.26, 1))
    assert read("17-wall-angle").objects[0].trade.end == near((5 * math.cos(math.pi / 6), 2.5))


def test_rooms():
    (room,) = [item.trade for item in read("60-room").objects]
    assert room.outline == [(-10, 5), (-6, 5), (-6, 8), (-10, 8)]
    assert [text.text for text in shapes(read("60-room"), Text)] == ["12.00 QM"]
    assert "Hall" in [item.trade.name for item in read("62-room-inscribed").objects if item.trade]
    assert "Barn" in [item.trade.name for item in read("66-room-altered").objects if item.trade]
    assert "84.00" in " ".join(text.text for text in shapes(read("66-room-altered"), Text))


def test_dimensions():
    def figures(name):
        return [shape.text for item in read(name).objects for shape in item.drawn or () if isinstance(shape, Text)]

    assert figures("70-dims") == ["3.50", "2.50", "30"]
    assert {"*3.55", "2.10"} <= set(figures("76-dims-altered")) and "3.50" not in figures("76-dims-altered")
    assert {"3.50"} <= set(figures("83-dim-original"))
    assert "63.43" in figures("82-dim-angles")
    kinds = [shape.kind for shape in shapes(read("73-dims-round"), Dimension)]
    assert {"radius", "diameter", "angle"} <= set(kinds)


@pytest.mark.parametrize(
    "length, said",
    [  # as the program shows them
        (2, ["2.0", "200.0", "2000.0", "78.7402", "6.5617"]),
        (1.6124515, ["1.6125", "161.2451", "1612.4515", "63.4823", "5.2902"]),
        (1.0004, ["1.0004", "100.04", "1000.4", "39.3858", "3.2822"]),
        (0.0123456, ["0.0123", "1.2346", "12.3456", "0.486", "0.0405"]),
        (0.127, ["0.127", "12.7", "127.0", "5.0", "0.4167"]),
        (0.9144, ["0.9144", "91.44", "914.4", "36.0", "3.0"]),
    ],
)
def test_figures(length, said):
    assert [figure(length, style)[0] for style in range(1, 6)] == said


def test_texts():
    found = {text.text: text for text in shapes(read("50-text"), Text)}
    assert (found["Right"].align, found["Middle"].align) == ("right", "centre")
    assert found["Up"].angle == near(math.pi / 2) and found["Slope 30"].angle == near(math.radians(30))
    assert found["Big"].height == near(11) and found["wide words"].length == near(80, rel=0.01)
    assert found["Broad"].width == near(2 * found["Oak door"].width)


def test_patterns():
    (hatch,) = shapes(read("90-pattern-1-line"), Hatch)
    assert hatch.spacing == 0.25 and hatch.angle == near(math.radians(30))
    new = read("92-pattern-holes")
    assert [len(one.boundaries) for one in shapes(new, Hatch)] == [1, 1, 2]
    dots, colour = shapes(new, Area)
    assert dots.fill.pattern == "points" and colour.fill.colour.rgb == (204, 102, 26)


def test_groups_cameras_and_lamps():
    assert [len(group.members) for group in read("121-symbol-turned").groups] == [7, 7]
    assert [len(group.members) for group in read("122-ungrouped").groups] == [7, 6]
    assert words("112-light")[-2:] == ["camera", "lamp"] and words("115-spotlight")[-1] == "spotlight"
    (camera,) = [item for item in read("110-camera").objects if item.word == "camera"]
    assert camera.shapes[0].points[0] == near((-2, -8, 1.6))


def test_settings():
    assert read("170-scale-50").layers[0].scale == 50
    assert read("190-layer-name").layers[0].name != read("02-line").layers[0].name
