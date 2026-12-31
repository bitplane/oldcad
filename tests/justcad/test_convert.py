"""JustCad's files as general drawings. The numbers were typed into the program, or are in its own exports."""

import itertools
import math
from pathlib import Path

import pytest

import oldcad
from oldcad import justcad
from oldcad.justcad import tables
from oldcad.shapes import Arc, Ellipse, Line, Text

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "justcad"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix.lower() in justcad.EXTENSIONS)
EXPORTS = sorted(path for path in OURS.rglob("*.dxf") if path.with_suffix(".jcd").exists())
STYLES = "CONTINUOUS", "DASHED", "DOT", "DASHDOT", "PHANTOM"
near = pytest.approx


def sample(name):
    return oldcad.read(next(path for path in FILES if path.relative_to(OURS).as_posix() == name))


def shapes(name):
    return [shape for item in sample(f"fine/{name}.jcd").objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def degrees(*angles):
    return [round(math.degrees(angle) % 360, 2) % 360 for angle in angles]


def exported(path):
    """What's in one of the program's own exports, as (kind, pen, style, numbers, text), without a DXF reader."""
    lines = [line.strip() for line in path.read_bytes().decode("cp1252").splitlines()]
    pairs = list(zip(lines[::2], lines[1::2], strict=False))
    found, inside = [], False
    for code, value in pairs:
        if (code, value) == ("2", "ENTITIES"):
            inside = True
        elif inside and code == "0":
            found.append({"0": value})
        elif inside:
            found[-1][code] = value
    for item in found:
        codes = {"LINE": "10 20 11 21", "CIRCLE": "10 20 40", "ARC": "10 20 40 50 51", "TEXT": "10 20 40 50"}
        if item["0"] in codes:
            numbers = [float(item[code]) for code in codes[item["0"]].split()]
            yield item["0"], int(item["62"]), STYLES.index(item["6"]), numbers, item.get("1", "")


def drawn(drawing):
    """The same from what we read, with every side of a line on its own."""
    for found in drawing.walk():
        shape = found.shape
        pen = shape.pen
        look = pen.colour.number, tables.DASHES.index(pen.dots)
        if isinstance(shape, Text):
            # The export has other sizes for letters: two thirds of the height, and the bottom is all of it down.
            height = shape.height / tables.CAPITAL
            along = {"left": 0, "centre": 0.5, "right": 1}[shape.align] * shape.length
            up, cos, sin = height * (tables.FONT - 1), math.cos(shape.angle), math.sin(shape.angle)
            x, y = shape.position
            place = x - along * cos - up * sin, y - along * sin + up * cos
            yield "TEXT", *look, [*place, height * 2 / 3, math.degrees(shape.angle)], shape.text
        elif isinstance(shape, Arc) and shape.end - shape.start >= math.tau:
            yield "CIRCLE", *look, [*shape.centre, shape.radius], ""
        elif isinstance(shape, Arc):
            yield "ARC", *look, [*shape.centre, shape.radius, *map(math.degrees, (shape.start, shape.end))], ""
        elif isinstance(shape, Line):
            points = [*shape.points, shape.points[0]] if shape.closed else shape.points
            for one, other in itertools.pairwise(points):
                yield "LINE", *look, [*one, *other], ""


def same(ours, theirs):
    if (*ours[:3], ours[4]) != (*theirs[:3], theirs[4]):
        return False
    one, other = list(ours[3]), theirs[3]
    turned = {"ARC": 3, "TEXT": 3}.get(ours[0], len(one))
    size = max(map(abs, other[:turned])) * 2e-6 + 2e-3
    ways = [one, one[2:] + one[:2]] if ours[0] == "LINE" else [one]
    if not any(all(abs(a - b) < size for a, b in zip(way[:turned], other, strict=False)) for way in ways):
        return False
    return all(abs((a - b + 180) % 360 - 180) < 0.01 for a, b in zip(one[turned:], other[turned:], strict=True))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem, drawing.notes) == ("JustCad", "", [])
    assert justcad.write(drawing) == (data, [])
    assert oldcad.identify(data) == [justcad]


# The export of a few doesn't have all of the drawing in it, as only what's picked is exported.
PARTS = {"dim-rotated30": 10}
NAMES = {"mixed": "layerwork"}


@pytest.mark.parametrize("path", [*EXPORTS, OURS / "mixed.dxf"], ids=lambda path: path.stem)
def test_against_the_export(path):
    drawing = oldcad.read(path.with_name(NAMES.get(path.stem, path.stem) + ".jcd"))
    ours, theirs = list(drawn(drawing)), list(exported(path))
    extra = []
    for mine in ours:
        place = next((place for place, other in enumerate(theirs) if same(mine, other)), None)
        if place is None:
            extra.append(mine)
        else:
            theirs.pop(place)
    # It has 36 lines for each ellipse.
    round_ones = sum(isinstance(found.shape, Ellipse) for found in drawing.walk())
    assert len(extra) == PARTS.get(path.stem, 0), (extra, theirs)
    assert len(theirs) == 36 * round_ones, theirs
    assert theirs or ours
