"""Reads TurboCAD's files, and compares them with what was drawn, with its DXF exports and with what it worked out."""

import itertools
import math
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import turbocad
from oldcad.formats.turbocad import document as raw
from oldcad.formats.turbocad import tables
from oldcad.formats.turbocad.convert import _Converter
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Lines, Marker, Reference, Text
from oldcad.shared import compound, curves, hatching
from tests.hatching import hatches

TESTS = Path(__file__).parents[1] / "data"
DATA = TESTS / "turbocad-4"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix.lower() in oldcad.FORMATS["turbocad"].extensions)
near = pytest.approx


def found(name):
    return next(path for path in FILES if path.stem == name)


def shapes(name):
    return [item.shape for item in oldcad.read(found(name)).walk()]


def close(points, others, away=1e-6):
    assert len(points) == len(others)
    for point, other in zip(points, others, strict=True):
        assert point[:2] == near(other, abs=away)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_reads_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["turbocad"]]
    drawing = turbocad.read(data)
    assert not drawing.problem and drawing.source.whole


def test_other_files_are_not_taken_for_one():
    others = [path for path in TESTS.rglob("*") if path.is_file() and DATA not in path.parents]
    assert not [path for path in others if path.stat().st_size < 1e6 and turbocad.accepts(path.read_bytes())]


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("line", [(1, 1), (4, 3)]),
        ("lnneg", [(-4, -3), (-1, -1)]),
        ("unit-inch", [(1, 2), (5, 3)]),
        ("unit-metric", [(100, 50), (200, 80)]),
        ("unit-metric50", [(100, 50), (2000, 1800)]),
        ("unit-paper", [(5000, 2500), (10000, 4000)]),
        ("unit-far", [(1234567.125, 7654321.25), (1234667.125, 7654351.25)]),
    ],
)
def test_lines_go_where_they_were_drawn(name, points):
    [line] = shapes(name)
    close(line.points, points)


def test_units_and_scale():
    assert oldcad.read(found("unit-inch")).unit == "in"
    drawing = oldcad.read(found("unit-metric50"))
    assert drawing.unit == "mm" and [layer.scale for layer in drawing.layers.values()] == [near(50)] * len(
        drawing.layers
    )


def test_round_things():
    first, second = shapes("circle")
    assert (first.centre[:2], first.radius) == (near((3, 3)), near(2))
    assert (second.centre[:2], second.radius) == (near((7, 4)), near(math.sqrt(2)))
    first, second, _ = shapes("arcs")
    assert isinstance(first, Arc) and (first.start, first.end) == near((math.radians(30), math.pi))
    assert second.end - second.start == near(math.radians(210))
    turned = shapes("ellipses")[1]
    assert isinstance(turned, Ellipse) and turned.centre[:2] == near((6, 3))
    assert sorted(turned.radii) == near([math.sqrt(1.25), math.sqrt(5)]) and turned.angle == near(math.atan(0.5))


@pytest.mark.parametrize("name", ["spline", "splineclosed", "bezier", "bezierclosed"])
def test_curves_go_where_the_program_draws_them(name):
    drawing = oldcad.read(found(name))
    [curve] = [shape for item in drawing.objects for shape in item.shapes]
    [item] = drawing.source.entries(raw.DRAWING)[0].children
    line = curves.flatten(curve, 1e-4)
    [inner] = [child for child in item.children if child.get(raw.TOOL) == raw.INTERNAL]
    for _, point in inner.points:
        assert min(_away(point, *ends) for ends in itertools.pairwise(line)) < 2e-4


def _away(point, start, end):
    """How far a point is from a line."""
    x, y = end[0] - start[0], end[1] - start[1]
    size = x * x + y * y
    along = ((point[0] - start[0]) * x + (point[1] - start[1]) * y) / size if size else 0
    along = min(1, max(0, along))
    return math.dist(point[:2], (start[0] + along * x, start[1] + along * y))


@pytest.mark.parametrize(
    "name",
    ["hatch-world", "hatch-entity", "hatch-entx", "hatch-enty", "hatch-ent20", "brushset", "starwinding"],
)
def test_patterns_have_the_lines_that_the_program_worked_out(name):
    document = oldcad.read(found(name)).source
    reader = _Converter(document, False)
    [item] = [item for item in document.entries(raw.DRAWING)[0].children if item.get(raw.TOOL) == b"TCW25Brush"]
    families = reader.families(item, reader.patterns[item.get(raw.FILL)][1])
    [inner] = [child for child in item.children if child.get(raw.TOOL) == raw.INTERNAL]
    ours, theirs = hatching.strokes(reader.runs(item), families, False), reader.runs(inner)
    assert len(ours) == len(theirs)
    ours = [sorted(point[:2] for point in line) for line in ours]
    for line in theirs:
        ends = sorted(point[:2] for point in line)
        assert min(max(map(math.dist, ends, other)) for other in ours) < 1e-9


def test_a_hatch_without_an_outline_is_shown():
    data, _ = turbocad.write(_loose("hatch-ent20"))
    first = oldcad.read(data).objects[0]
    assert first.visible and hatches(first.shapes[:1]) and isinstance(first.drawn[0], Lines)


def _loose(name):
    """A drawing that has forgotten where it came from."""
    drawing = oldcad.read(found(name))
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def test_fills_and_holes():
    area = next(shape for shape in shapes("hatchhole") if isinstance(shape, Area))
    assert len(area.boundaries) == 2
    rgb = [shape.fill.colour.rgb for shape in shapes("orderfront") if isinstance(shape, Area)]
    assert rgb == [(0, 255, 0), (0, 0, 255), (255, 0, 0)]


def test_layers():
    layers = {layer.name: layer for layer in oldcad.read(found("layers")).layers.values()}
    assert next(iter(layers)) == "0" and set(layers) == {"0", "WALLS", "PIPES", "LOCKED", "FROZEN"}
    assert not layers["PIPES"].visible and layers["WALLS"].visible
    drawing = oldcad.read(found("layers"))
    assert [drawing.layers[item.layer].name for item in drawing.objects] == ["0", "WALLS", "PIPES", "LOCKED"]


def test_texts():
    texts = {text.text: text for text in shapes("textstyles") if isinstance(text, Text)}
    assert texts["Arial"].font == "Arial" and texts["Right"].align == "right" and texts["Center"].align == "centre"
    assert texts["Red"].pen.colour.rgb == (255, 0, 0)
    assert "ü" in shapes("txtlat")[0].text and len(shapes("txtlong")[0].text) == 300
    assert "\n" in shapes("txttwo")[0].text


@pytest.mark.parametrize(
    ("name", "texts"),
    [
        ("dimentity", {"3.00", "2.00", "3.61"}),
        ("dim-follow", {"4.50", "2.00", "4.92"}),
        ("bench", {"923.80", "461.80"}),
    ],
)
def test_dimensions(name, texts):
    drawing = oldcad.read(found(name))
    dimensions = [item for item in drawing.objects if any(isinstance(shape, Dimension) for shape in item.shapes)]
    assert {shape.text for item in dimensions for shape in item.drawn if isinstance(shape, Text)} == texts


def test_symbols_and_groups():
    drawing = oldcad.read(found("nested"))
    assert {symbol.name for symbol in drawing.symbols} == {"WEDGE", "PAIR"}
    assert sum(isinstance(shape, Reference) for item in drawing.objects for shape in item.shapes) == 2
    [group] = oldcad.read(found("groupnested")).objects
    assert group.name == "fence" and [child.name for child in group.children if child.children] == ["gate"]
    # The wedge, mirrored at 4,5, and at 5,2, turned by 30 and then 3 times as wide.
    _, sheared, mirrored = oldcad.read(found("blockshear")).objects
    assert mirrored.shapes[0].place.x[0] * mirrored.shapes[0].place.y[1] < 0
    place = sheared.shapes[0].place
    assert (*place.x[:2], *place.y[:2]) == near((3 * math.cos(math.pi / 6), 0.5, -1.5, math.cos(math.pi / 6)))


def test_points_and_guides():
    kinds = [shape.kind for item in oldcad.read(found("points")).objects for shape in item.shapes]
    assert kinds == list(tables.SPOTS)
    markers = [shape for item in oldcad.read(found("constr")).objects for shape in item.shapes]
    markers = [shape for shape in markers if isinstance(shape, Marker)]
    assert len([shape for shape in markers if shape.kind == "guide line"]) == 3


def test_a_window_shows_its_view_at_the_right_size():
    drawing = oldcad.read(found("tree-bench"))
    assert drawing.front and any(view.scale == near(12 / 1.996, rel=1e-3) for view in drawing.views.values())


def _dxf_points(shape):
    if isinstance(shape, Line):
        return shape.points
    return [shape.centre] if isinstance(shape, (Arc, Ellipse)) else []


@pytest.mark.parametrize("name", ["blockshear", "bezier"])
def test_is_where_the_programs_dxf_has_it(name):
    """The program says what it means in another format."""
    ours = [point for shape in shapes(name) for point in _dxf_points(shape) or curves.flatten(shape, 1e-3)]
    theirs = [item.shape for item in oldcad.read(DATA / f"{name}.dxf").walk()]
    theirs = [point for shape in theirs for point in _dxf_points(shape)]
    for axis in range(2):
        # It turns and scales a sheared block, so that is only roughly right.
        away = 0.6 if name == "blockshear" else 2e-3
        assert min(p[axis] for p in ours) == near(min(p[axis] for p in theirs), abs=away)
        assert max(p[axis] for p in ours) == near(max(p[axis] for p in theirs), abs=away)


def test_another_version_is_read_with_a_note():
    folder = compound.read(found("line").read_bytes())
    head = struct.pack("<BBH", raw.LAYOUT, raw.WORD, raw.KNOWN)
    assert folder.entries[raw.CONTENTS].count(head) >= 1
    folder.entries[raw.CONTENTS] = folder.entries[raw.CONTENTS].replace(
        head, struct.pack("<BBH", raw.LAYOUT, raw.WORD, 0x300), 1
    )
    drawing = oldcad.read(compound.pack(folder))
    assert len(drawing.objects) == 1 and drawing.notes


@pytest.mark.parametrize("name", ["brushset", "nested", "dimentity", "viewport1", "bezier"])
def test_damaged_files(name):
    data = found(name).read_bytes()
    folder = compound.read(data)
    stream = folder.entries[raw.CONTENTS]
    damaged = [data[:size] for size in range(0, len(data), len(data) // 25)]
    for place in range(0, len(stream), max(1, len(stream) // 120)):
        folder.entries[raw.CONTENTS] = stream[:place]
        damaged.append(compound.pack(folder))
        folder.entries[raw.CONTENTS] = stream[:place] + b"\xff\xfe\x7f\xff" + stream[place + 4 :]
        damaged.append(compound.pack(folder))
    for one in damaged:
        try:
            drawing = turbocad.read(one)
        except oldcad.FormatError:
            continue
        list(drawing.walk())
        turbocad.write(drawing)


def test_a_fine_pattern_is_not_drawn_line_by_line():
    data, _ = turbocad.write(_loose("hatch-ent20"))
    folder = compound.read(data)
    stream = folder.entries[raw.CONTENTS]
    scale = struct.pack("<BBf", raw.FILL_SCALE, raw.FLOAT, 0.25)
    assert scale in stream
    folder.entries[raw.CONTENTS] = stream.replace(scale, struct.pack("<BBf", raw.FILL_SCALE, raw.FLOAT, 1e-7))
    tracemalloc.start()
    drawing = oldcad.read(compound.pack(folder))
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert most < 1e8 and [note.text for note in drawing.notes] == ["A pattern is too fine to draw"]


def test_a_window_only_shows_what_is_in_the_model():
    drawing = oldcad.read(found("paper-viewport"))
    line, text, *model, frame = drawing.objects
    assert isinstance(text.shapes[0], Text) and {line.view, text.view} == {frame.view}
    assert {item.view for item in model} == {1}
    everything = oldcad.read(found("model-only-viewport")).objects
    assert [item.view for item in everything] == [1, 1, 1, 1, frame.view]
