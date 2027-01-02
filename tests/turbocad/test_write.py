"""Drawings that oldcad made or changed, saved for TurboCAD. The rules were found by opening files in the program."""

import math
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import turbocad
from oldcad.formats.turbocad import dimensions, tables
from oldcad.formats.turbocad import document as raw
from oldcad.formats.turbocad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import raster
from tests.dimension_sheet import SHEET, sheet
from tests.dimension_sheet import found as measured
from tests.hatching import hatched
from tests.pictures import wrong_pixels

TESTS = Path(__file__).parents[1] / "data"
DATA = TESTS / "turbocad-4"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix.lower() in oldcad.FORMATS["turbocad"].extensions)
PEN = Pen()
near = pytest.approx


def found(name):
    return next(path for path in FILES if path.stem == name)


def made(*shapes, unit="mm", symbols=(), **more):
    objects = [model.Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = more.pop("layers", {0: model.Layer(0, Colour(0, (0, 0, 0)), "0", scale=1)})
    return model.Drawing("test", objects, unit, layers=layers, symbols=list(symbols), paper=(255, 255, 255), **more)


def written(drawing):
    data, notes = turbocad.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def items(document):
    return document.entries(raw.DRAWING)[0].children


def one(shape, **more):
    document, notes = written(made(shape, **more))
    assert not notes
    [item] = items(document)
    return item


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_an_unchanged_file_is_the_same(path):
    data, notes = turbocad.write(oldcad.read(path))
    assert data == path.read_bytes() and not notes


# These have something that the model can't hold: where a pattern starts, what its dashes are, or letters as outlines.
# The views on a sheet are left out as well, as what's in them gets the size that it has on paper.
OTHER = {"brushes", "fills", "brushset", "staralternate", "starwinding", "points", "tree-bench", "workshop"}
OTHER |= {"textmodes", "textmodes2", "textmodes3", "viewport1", "viewport2", "paper-viewport", "model-only-viewport"}
# The numbers of these dimensions were made wider than the program makes them when it opens the file again.
OTHER |= {"dimh", "dimhe", "dimp", "dimv", "dim-more"}
PLAIN = [path for path in FILES if path.stem not in OTHER and "hatch-" not in path.stem and "boxh" not in path.stem]


@pytest.mark.parametrize("path", PLAIN, ids=lambda path: path.stem)
def test_a_new_file_looks_the_same(path):
    """Everything is written from the shapes alone."""
    drawing = oldcad.read(path)
    before = raster.draw(drawing, (600, 600))[0].convert("L")
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after = raster.draw(oldcad.read(turbocad.write(drawing)[0]), (600, 600))[0].convert("L")
    assert before.size == after.size and wrong_pixels(before, after) < 0.1


def test_a_change_only_changes_that():
    drawing = oldcad.read(found("dimentity"))
    before = drawing.source
    line = drawing.objects[0]
    line.shapes[0].points[1] = 5, 3
    after, notes = written(drawing)
    assert not notes and [section.kind for section in after.sections] == [section.kind for section in before.sections]
    for section, other in zip(after.sections, before.sections, strict=True):
        if section.kind not in (raw.HEAD, raw.DRAWING, raw.LINKS, raw.LAYERS):
            assert section == other
    assert after.folder.entries["VersionInfo"] == before.folder.entries["VersionInfo"]
    changed, *same = items(after)
    assert changed.points[1][1] == (5, 3)
    for item, other in zip(same, items(before)[1:], strict=True):
        assert (item.number, item.points, item.get(raw.TEXT)) == (other.number, other.points, other.get(raw.TEXT))
        assert len(item.children) == len(other.children)


def test_new_objects_get_their_own_numbers():
    drawing = oldcad.read(found("groupnested"))
    drawing.objects.append(model.Object(999, "line", min(drawing.layers), shapes=[Line([(0, 0), (1, 1)], PEN)]))
    after, _ = written(drawing)
    numbers, left = [], items(after)
    while left:
        item = left.pop()
        numbers.append(item.number)
        left += item.children
    assert len(set(numbers)) == len(numbers)
    [free] = [value for key, _, value in after.entries(raw.HEAD) if key == raw.NEXT]
    assert free > max(numbers)


def test_a_renamed_layer_keeps_its_objects():
    drawing = oldcad.read(found("layers"))
    [number] = [number for number, layer in drawing.layers.items() if layer.name == "WALLS"]
    drawing.layers[number].name = "BRICK"
    after, _ = written(drawing)
    assert [item.get(raw.LAYER) for item in items(after)] == [b"0", b"BRICK", b"PIPES", b"LOCKED"]
    again = {layer.name: layer.visible for layer in oldcad.read(turbocad.write(drawing)[0]).layers.values()}
    assert "WALLS" not in again and not again["PIPES"]


def test_round_things_have_six_numbers():
    item = one(Arc((3, 3), 2, math.radians(30), math.pi, PEN))
    assert item.kind == raw.CIRCLE and item.points[0][1] == (3, 3)
    assert item.points[2][1] == near((1, 3))
    back = oldcad.read(turbocad.write(made(Ellipse((5, 1), (3, 1), 0.5, 0, math.tau, PEN)))[0]).objects[0].shapes[0]
    assert isinstance(back, Ellipse) and back.radii == near((3, 1)) and back.angle == near(0.5)


@pytest.mark.parametrize(
    "curve",
    [
        Bezier([(0, 0), (1, 2), (3, 2), (4, 0), (5, -2), (7, -2), (8, 0)], PEN),
        BSpline([(-1, -3), (0, 0), (1, 3), (3, 1), (5, 4), (7, 7)], PEN),
    ],
    ids=["bezier", "spline"],
)
def test_curves_stay_curves(curve):
    item = one(curve)
    assert item.get(raw.TOOL) == tables.CURVE and [child.kind for child in item.children] == [raw.TOOL_DATA, raw.PATH]
    back = oldcad.read(turbocad.write(made(curve))[0]).objects[0].shapes[0]
    assert type(back) is type(curve) and len(back.points) == len(curve.points)
    for point, other in zip(back.points, curve.points, strict=True):
        assert point == near(other)


def test_values_have_the_types_that_the_program_wants():
    """It refuses a file where one of these is different."""
    font = tables.font("Arial")
    spacing = font.cell / font.capital
    item = one(Text((1, 1), "Post\nand rail", "Arial", 3, 2, 0, line_spacing=spacing, bold=True, pen=PEN))
    types = {key: kind for key, (kind, _) in item.look.items()}
    assert (types[raw.MODE], types[raw.ALIGN], types[raw.TEXT_BITS]) == (raw.WORD, raw.WORD, raw.WORD)
    assert (types[raw.KIND], types[raw.FLAGS], types[raw.SPACE]) == (raw.BYTE, raw.LONG, raw.BYTE)


def test_texts():
    long = one(Text((1, 1), "oak " * 100, "Arial", 3, 2, 0, pen=PEN))
    assert long.get(raw.LONG_TEXT) == b"oak " * 100 and raw.TEXT not in long.look
    assert one(Text((1, 1), "Ø 5 ü", "Arial", 3, 2, 0, pen=PEN)).get(raw.TEXT) == "Ø 5 ü".encode("cp1252")
    before = Text((10, 20), "Gate", "Arial", 3, 2, math.pi / 6, align="right", underlined=True, pen=PEN)
    after = oldcad.read(turbocad.write(made(before))[0]).objects[0].shapes[0]
    assert (after.text, after.align, after.underlined) == ("Gate", "right", True)
    assert after.position[:2] == near((10, 20), abs=1e-5)
    assert (after.height, after.angle) == near((3, math.pi / 6), rel=1e-5)


def test_fills():
    square = [(0, 0), (10, 0), (10, 10), (0, 10)]
    hole = [(3, 3), (6, 3), (6, 6)]
    item = one(Area([square, hole], Fill(Colour(0, (255, 0, 0))), PEN))
    assert item.get(raw.FILL) == tables.SOLID and item.get(raw.FILL_COLOUR) == 255
    assert [kind & 1 for kind, _ in item.points] == [0, 1, 1, 1, 1, 0, 1, 1, 1]
    item = one(hatched([square], 2, 0.5, PEN))
    assert item.get(raw.STYLE) == tables.INVISIBLE and item.get(raw.FILL_SCALE) == 2
    assert item.get(raw.FILL_ANGLE) == near(0.5)


def test_dots_become_the_colour_that_they_look_like():
    grey = Fill(Colour(0, (0, 0, 0)), cover=0.25, back=Colour(0, (255, 255, 255)))
    document, notes = written(made(Area([[(0, 0), (1, 0), (1, 1)]], grey, None)))
    assert items(document)[0].get(raw.FILL_COLOUR) == 0xBFBFBF
    assert notes == ["An area with dots has the colour that they look like"]


def test_symbols_and_groups():
    round_one = model.Object(101, "", None, shapes=[Arc((0, 0), 1, 0, math.tau, PEN)])
    inner = model.Object(1, "symbol", name="BOLT", children=[round_one])
    use = model.Object(102, "", None, shapes=[Reference("BOLT", Place((5, 0, 0)), 1)])
    outer = model.Object(2, "symbol", name="PLATE", children=[use])
    drawing = made(Reference("PLATE", Place((10, 10, 0)), 2), symbols=[outer, inner])
    drawing.objects.append(
        model.Object(
            9, "group", 0, name="fence", children=[model.Object(10, "", 0, shapes=[Marker("cross", [(1, 1)])])]
        )
    )
    document, _ = written(drawing)
    assert [entry[0][2] for entry in document.entries(raw.BLOCKS)] == [b"BOLT", b"PLATE"]
    back = oldcad.read(turbocad.write(drawing)[0])
    [arc] = [item for item in back.walk() if isinstance(item.shape, Arc)]
    assert arc.place.point((*arc.shape.centre[:2], 0))[:2] == near((15, 10))
    assert back.objects[1].name == "fence" and len(back.objects[1].children) == 1


@pytest.mark.parametrize(
    "path",
    [
        "claris-cad/seed-drying-screen-stationery.cst.bin",
        "draftchoice/wagon.dch",
        "easy-draw-atari/SHAPES.GEM",
        "macdraft-1/parade-wagon.bin",
        "power-cadd/HGWHEEL.DWG",
    ],
)
def test_other_programs_drawings(path):
    path = next(TESTS.glob(path), None) or next((TESTS / path.split("/")[0]).rglob(path.split("/")[1]))
    drawing = oldcad.read(path)
    data, _ = turbocad.write(drawing)
    back = oldcad.read(data)
    assert back.objects and not back.problem and turbocad.write(back) == (data, [])


def test_a_big_drawing_takes_no_more_than_it_should():
    points = [(math.cos(place / 500) * place, math.sin(place / 500) * place) for place in range(60000)]
    drawing = made(Line(points, PEN), Area([points[:50000]], Fill(), None))
    tracemalloc.start()
    data, _ = turbocad.write(drawing)
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert len(data) < 4e6 and most < 3e8


def test_an_empty_drawing():
    document, notes = written(made())
    assert not notes and not items(document) and document.layout == raw.KNOWN and document.whole


def again(drawing):
    data, notes = turbocad.write(drawing)
    return oldcad.FORMATS["turbocad"].read(data), [note.text for note in notes]


def settings(drawing):
    shapes = (shape for item in drawing.everything() for shape in item.shapes)
    return [shape.style.source.style for shape in shapes if isinstance(shape, Dimension)]


def test_dimensions_of_another_program_stay_dimensions():
    after, notes = again(sheet())
    assert not any("dimension" in note for note in notes)
    numbers = "100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100", "see note"
    assert [said for _, said in measured(after)] == list(numbers)
    assert [size for size, _ in measured(after)] == [size for size, _ in measured(sheet())]


@pytest.mark.parametrize("name", SHEET)
def test_a_dimension_without_a_picture(name):
    after, _ = again(sheet(name, drawn=False))
    assert [size for size, _ in measured(after)] == [size for size, _ in measured(sheet(name))]


def test_the_line_after_a_dimension_is_only_a_line():
    """The program gives an object the tool of the one before, unless it has its own."""
    document, _ = written(sheet("level", "radius"))
    tools = [item.get(raw.TOOL) for item in items(document)]
    assert len(tools) == 4 and [bool(tool) for tool in tools] == [False, True, False, True]
    assert tools[2] == b""


def test_a_whole_number_has_no_point_after_it():
    """The program writes 100. if it's told to leave the zeros out and there are none."""
    [style] = settings(again(sheet("level"))[0])
    assert style[dimensions.ZEROS] == 0
    assert turbocad.write(sheet("level"))[0].count(b"$LUPREC") == 1


def test_a_dimension_keeps_its_number_at_another_scale():
    drawing = sheet("level")
    for layer in drawing.layers.values():
        layer.scale = 10
    after, _ = again(drawing)
    assert [said for _, said in measured(after)] == ["100"]


def test_a_dimension_whose_lines_were_taken_away_is_lines():
    drawing = sheet("level")
    item = drawing.objects[1]
    item.drawn = [shape for shape in item.drawn if isinstance(shape, Text)]
    after, notes = again(drawing)
    assert not measured(after) and any("dimension" in note for note in notes)
