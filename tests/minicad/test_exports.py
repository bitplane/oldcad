"""What we read from each of the fine test drawings, against what MiniCAD+ exported from it."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats.minicad import document as raw
from oldcad.formats.minicad import tables
from oldcad.model.shapes import Arc, Area, Bezier, Ellipse, Line, Marker, Outline, Table, Text
from oldcad.model.solids import Extrusion, Mesh, Turned, mesh
from oldcad.shared import curves
from tests.minicad.exports import steps

DATA = Path(__file__).parents[1] / "data" / "minicad-mac-1" / "fine"
NAMES = sorted(path.stem for path in DATA.glob("*.mcd"))
KINDS = {
    "BeginGroup": "group",
    "BeginMXtrd": "multiple extrusion",
    "BeginMesh": "mesh",
    "BeginSweep": "sweep",
    "BeginSym": "symbol",
    "BeginXtrd": "extrusion",
    "DimArcText": "dimension text",
    "DimText": "dimension text",
    "Line": "line",
    "Locus": "locus",
    "Oval": "oval",
    "Poly": "polygon",
    "Poly3D": "3D polygon",
    "RRect": "rounded rectangle",
    "Rect": "rectangle",
    "SprdSheet": "worksheet",
    "Symbol": "symbol",
    "Text": "text",
}
SOLID = Extrusion, Turned
# Its export has more than the file. A mesh is exported as its faces, and a multiple extrusion has lost its outlines.
INSIDE = "BeginMesh", "BeginMXtrd"


def objects(items):
    for item in items:
        yield item
        yield from objects(item.children)


def edge(shape):
    """The points of the edge of something."""
    if isinstance(shape, SOLID):
        shape = shape.outline
    if isinstance(shape, Area):
        shape = shape.boundaries[0]
    return shape if isinstance(shape, list) else curves.flatten(shape, 0.0005)


def around(shape):
    """The left, top, right and bottom of something, as the export has them."""
    xs, ys = zip(*(point[:2] for point in edge(shape)), strict=True)
    return min(xs), max(ys), max(xs), min(ys)


def arc_of(item):
    shape = item.shapes[-1]
    shape = shape.boundaries[0] if isinstance(shape, Area) else shape
    if isinstance(shape, Outline):
        shape = next(part for part in shape.parts if not isinstance(part, Line))
    assert isinstance(shape, (Arc, Ellipse))
    radii = (shape.radius, shape.radius) if isinstance(shape, Arc) else shape.radii
    (x, y), (across, up) = shape.centre, radii
    start, end = math.degrees(shape.start), math.degrees(shape.end)
    return [x - across, y + up, x + across, y - up, round(start, 6) % 360, end - start]


def corners(item):
    """The points that a polygon was made from, which its curves go through or towards."""
    shape = item.shapes[-1]
    found = shape.boundaries[0] if isinstance(shape, Area) else shape
    if isinstance(found, Bezier):
        points, smooth = found.points, item.source.data[43] & raw.SMOOTH
        if smooth == raw.SMOOTH:
            return points[: -1 if item.source.data[43] & 1 else None : 4]
        return points[1::2] if item.source.data[43] & 1 else [points[0], *points[1::2], points[-1]]
    return found if isinstance(found, list) else found.points


def same_numbers(item, kind, numbers, look, near):
    if not item.shapes and look.get("PenPat") == "0" and look.get("FillPat", "0") == "0" or not numbers:
        return
    shape = item.shapes[-1] if item.shapes else None
    if isinstance(shape, Mesh) and item.word not in ("mesh", "multiple extrusion"):
        return  # which is something turned that also rises
    if kind == "Line":
        points = edge(shape)
        assert [value for point in points for value in point] == pytest.approx(numbers, abs=near)
    elif kind in ("Rect", "Oval", "RRect"):
        left, top, right, bottom = numbers[:4]
        ours = around(shape)
        assert ours == pytest.approx((min(left, right), max(top, bottom), max(left, right), min(top, bottom)), abs=near)
    elif kind == "Arc":
        assert arc_of(item) == pytest.approx([*numbers[:4], numbers[4] % 360, numbers[5]], abs=near)
    elif kind in ("Poly", "Poly3D"):
        if isinstance(shape, SOLID):
            points = edge(shape)[: len(numbers) // 2]
        else:
            points = corners(item)
        assert [value for point in points for value in point] == pytest.approx(numbers, abs=near)
    elif kind == "Locus":
        assert isinstance(shape, Marker)
        assert shape.points == [tuple(numbers)]
    elif kind == "Text":
        assert shape.text == numbers[2]
        # The export has the top of the text, at the side that it's aligned to.
        x, y = shape.position
        turn, flip = int(look["TextRotate"][1:]), int(look["TextFlip"])
        if not turn and not flip:
            rise = tables.RISES.get(int(look["TextFont"]), tables.RISE)[0]
            assert (x, y) == pytest.approx((numbers[0], numbers[1] - rise * int(look["TextSize"]) / 72), abs=0.015)
        assert shape.align == {"1": "left", "2": "centre", "3": "right"}[look["TextJust"]]
        face = look.get("TextFace", "").title()
        assert (bool(shape.slant), shape.underlined) == ("Italic" in face, "Underline" in face)
        assert shape.bold == ("Bold" in face)
    elif kind == "Symbol":
        assert item.shapes[0].name == numbers[0]
        assert item.shapes[0].place.origin[:2] == pytest.approx(tuple(numbers[1:3]), abs=near)
        turn = item.shapes[0].place.angle
        turn = math.pi - turn if item.shapes[0].place.mirrored and item.shapes[0].place.x[0] < 0 else turn
        assert math.degrees(turn) % 360 == pytest.approx(numbers[3] % 360, abs=0.01)
    elif kind == "SprdSheet":
        assert isinstance(shape, Table)
        assert (*shape.position, len(shape.heights), len(shape.widths)) == pytest.approx(tuple(numbers), abs=near)
        if not any(look["cells"].values()):
            return  # its window was closed, and then it's exported without them
        for place, typed in look["cells"].items():
            same_cell(shape.cells.get(place), typed)
    elif kind in ("BeginXtrd", "BeginMXtrd"):
        if kind == "BeginXtrd":
            values = item.recipe[0].values
            low = values.get("start", 0)
            assert (low, low + values["depth"]) == pytest.approx(tuple(numbers), abs=near)
        else:
            heights = {point[2] for point in shape.points}
            assert (min(heights), max(heights)) == pytest.approx(tuple(numbers), abs=near)
    elif kind == "BeginSweep":
        values = item.recipe[0].values
        ours = [math.degrees(values[name]) for name in ("start", "angle", "step")]
        assert [*ours, values.get("pitch", 0)] == pytest.approx(numbers, abs=near)
    elif kind == "BeginSym":
        assert item.name == numbers[0]


def same_cell(cell, typed):
    """The program writes the names of its functions in small letters."""
    if not typed:
        assert cell is None or not cell.formula and cell.value in (None, "")
    elif typed.startswith("="):
        assert cell.formula.lower() == typed.lower()
    elif isinstance(cell.value, float):
        assert cell.value == pytest.approx(float(typed))
    else:
        assert str(cell.value) == typed


def not_filled(item, document):
    """The export doesn't say this, but the drawings were made with it."""
    source = item.source[0] if isinstance(item.source, list) else item.source
    return document.shown(source.data[16]) == raw.NOT_FILLED


def same_look(item, look, drawing):
    """The pen, the fill and their colours."""
    shape = item.shapes[-1]
    if isinstance(shape, Text) or not hasattr(shape, "pen"):
        return
    colours = {
        name: tuple(round(int(level) / 257) for level in look[name].split(","))
        for name in ("PenFore", "PenBack", "FillFore", "FillBack")
        if name in look
    }
    pattern, weight = int(look.get("PenPat", 2)), int(look.get("PenSize", 1))
    pen = shape.pen
    if pattern == 0:
        assert pen is None or all(not found.pen for found in item.shapes if isinstance(found, Area))
    elif pen:
        assert drawing.rgb(pen.colour) == colours["PenBack" if pattern == 1 else "PenFore"]
        assert pen.dots == (tables.STYLES[-pattern] if pattern < 0 else ())
        assert pen.width == (0 if weight <= 14 else pytest.approx(weight * 0.0254))
    if item.word == "line" or "FillPat" not in look or isinstance(shape, (Mesh, Table)):
        return
    fill, number = getattr(item.shapes[0], "fill", None), int(look["FillPat"])
    assert (fill is None) == (number == 0 or not_filled(item, drawing.source))
    if fill and number > 1:
        assert drawing.rgb(fill.colour) == colours["FillFore"]
    if fill and number > 2:
        assert drawing.rgb(fill.back) == colours["FillBack"]


@pytest.mark.parametrize("name", NAMES)
def test_reads_what_the_program_exports(name):
    drawing = oldcad.read(DATA / f"{name}.bin")
    found = [item for item in objects([*drawing.symbols, *drawing.objects]) if item.word != "picture"]
    left = [step for step in steps(DATA / f"{name}-export.txt") if step[0] != "BeginFolder"]
    for item in found:
        kind, numbers, look = left.pop(0)
        assert item.word == KINDS.get(kind, item.word if kind == "Arc" else None)
        near = 2 * drawing.source.per_inch / 1024 if drawing.unit != "in" else 1 / 1000
        same_numbers(item, kind, numbers, look, near)
        if item.shapes and kind in INSIDE:
            left = [step for step in left if step[0] not in ("Poly3D", "Rect")]
        if item.shapes and kind != "Symbol":
            same_look(item, look, drawing)
        if look.get("name") and kind != "BeginSym":
            assert item.name == look["name"]
        group = look.get("NameClass", "'None'").strip("'")
        if group != "None" and kind not in ("Symbol", "BeginGroup", "BeginSym", "DimText", "DimArcText"):
            assert item.attributes["class"].value == group
        if item.layer is not None:
            assert drawing.layers[item.layer].name == look["Layer"].strip("'")
            assert drawing.layers[item.layer].scale == float(look["SetScale"])
    assert not left


@pytest.mark.parametrize("name", [name for name in NAMES if name.startswith(("extrude", "sweep"))])
def test_solids_have_the_points_that_the_program_worked_out(name):
    """Of everything that's straight. Its circles have other corners than ours."""
    drawing = oldcad.read(DATA / f"{name}.mcd")
    parts = [item for item in objects(drawing.objects) if item.drawn]
    assert parts or "pitch" in name
    for item in parts:
        ours, theirs = mesh(item.shapes[0], 0.001), item.drawn[0]
        if isinstance(item.shapes[0].outline, Line):
            for a, b in ((ours, theirs), (theirs, ours)):
                assert all(min(math.dist(point, other) for other in b.points) < 0.002 for point in a.points)
        else:
            for a, b in zip(zip(*ours.points, strict=True), zip(*theirs.points, strict=True), strict=True):
                assert (min(a), max(a)) == pytest.approx((min(b), max(b)), abs=0.02)
