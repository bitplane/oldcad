"""MiniCAD+ files as general drawings, and changes to them."""

import itertools
import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import draftchoice, minicad
from oldcad.formats.minicad.document import Document
from oldcad.model.drawing import Object
from oldcad.model.shapes import Area, Colour, Ellipse, Fill, Line, Pen, Text
from oldcad.model.solids import Extrusion, Turned, mesh
from oldcad.shared import curves
from oldcad.shared.macfile import checksum

DATA = Path(__file__).parents[1] / "data" / "minicad-mac-1"
FILES = sorted([*DATA.glob("*.mcd"), *DATA.glob("*.bin")])
NUMBER = re.compile(r"""(-?)(?:(\d+)')?-?(?:(\d+)(?: |(?=")))?(?:(\d+)/(\d+))?"?$""")


def sample(name):
    return oldcad.read(DATA / f"{name}.mcd")


def inches(text):
    """A length as the program writes it, such as -2'-3 591/1024"."""
    sign, feet, whole, top, bottom = NUMBER.match(text.strip()).groups()
    size = 12 * int(feet or 0) + int(whole or 0) + (int(top) / int(bottom) if top else 0)
    return -size if sign else size


def exported(name):
    """The shapes in the program's own export, up to the end of any solid: what each is, and its numbers in inches."""
    text = (DATA / f"{name}-export.txt").read_bytes().decode("mac_roman").replace("\r", "\n")
    text = text[text.index("{Object Creation Code}") :].split("EndXtrd")[0]
    found = re.findall(r"^(Rect|Oval|Poly|MoveTo|LineTo|TextOrigin|DimText)\(([^)]*)\)", text, re.MULTILINE)
    return [(kind, [inches(number) for number in numbers.split(",")]) for kind, numbers in found]


def test_reading_lengths():
    texts = ["0'", '-2"', '1 825/2048"', "-2'-3 591/1024\"", '-185/2048"', "4'-3\""]
    assert [inches(text) for text in texts] == [0, -2, 1 + 825 / 2048, -27 - 591 / 1024, -185 / 2048, 51]


def test_a_plate_is_what_the_program_exports():
    rectangle, oval, *lines = (item.shapes for item in sample("plate").objects)
    theirs = exported("plate")
    left, top, right, bottom = theirs[0][1]
    assert rectangle[0].boundaries == [[(left, top), (right, top), (right, bottom), (left, bottom)]]
    assert oval[0].boundaries[0].radii == (0.5, 0.5)
    ends = [(a[1], b[1]) for a, b in itertools.pairwise(theirs) if (a[0], b[0]) == ("MoveTo", "LineTo")]
    ours = [found[0].points for found in lines if isinstance(found[0], Line)]
    assert ours == [[tuple(a), tuple(b)] for a, b in ends]
    assert lines[0][0].ends == ("arrow", "arrow")
    corners = [found[0].boundaries[0][0] for found in lines if isinstance(found[-1], Text)]
    assert corners == [tuple(numbers) for kind, numbers in theirs if kind in ("DimText", "TextOrigin")]
    assert [found[-1].text for found in lines if isinstance(found[-1], Text)] == ['4"', "PLATE_4x2"]


def test_a_wheel_is_what_the_program_exports():
    drawing = sample("millwheel")
    wheel, rendering = drawing.objects
    assert drawing.layers[1].scale == 24
    assert (rendering.kind, rendering.visible) == ("rendering", False)
    assert wheel.recipe[0].values == {"depth": 24}
    theirs = exported("millwheel")
    assert len(wheel.children) == len(theirs)
    for item, (kind, numbers) in zip(wheel.children, theirs, strict=True):
        (solid,) = item.shapes
        assert isinstance(solid, Extrusion)
        assert solid.push == (0, 0, 24)
        points = curves.flatten(solid.outline, 0.001)
        if kind == "Poly":
            assert points[:-1] == list(zip(numbers[::2], numbers[1::2], strict=True))
        else:
            left, top, right, bottom = numbers
            xs, ys = zip(*points, strict=True)
            assert (min(xs), max(ys), max(xs), min(ys)) == pytest.approx((left, top, right, bottom), abs=0.01)
    assert [bool(item.shapes[0].fill) for item in wheel.children[:3]] == [False, False, True]


@pytest.mark.parametrize("name", ["extrude", "extrude-deep", "sweep", "millwheel"])
def test_solids_are_what_the_program_made(name):
    """The file has the outline, and the points that the program worked out from it."""
    step = 1 / 4096
    for item in sample(name).objects[0].children:
        ours, theirs = mesh(item.shapes[0], 0.01), item.drawn[0]
        if isinstance(item.shapes[0], Extrusion) and not isinstance(item.shapes[0].outline, Line):
            sizes = [[max(axis) - min(axis) for axis in zip(*found.points, strict=True)] for found in (ours, theirs)]
            assert sizes[0] == pytest.approx(sizes[1], rel=0.01)
            continue
        for point in theirs.points:
            assert min(math.dist(point, other) for other in ours.points) < 2 * step
    depths = {"extrude": 2, "extrude-deep": 23, "millwheel": 24}
    if name in depths:
        assert item.shapes[0].push[2] == depths[name]
    else:
        assert isinstance(item.shapes[0], Turned)
        assert item.shapes[0].step == pytest.approx(math.radians(10))


def test_units_scales_and_classes():
    drawing = sample("classes")
    assert (drawing.unit, drawing.layers[1].scale) == ("mm", 2)
    assert drawing.objects[0].attributes["class"].value == "PARTS"
    assert [item.visible for item in drawing.objects[:2]] == [False, True]
    assert drawing.objects[0].shapes[0].boundaries[0][0] == pytest.approx((-50.8, 25.4), abs=1e-4)
    texts = [shape.text for item in drawing.objects for shape in item.shapes if isinstance(shape, Text)]
    assert texts == ["101.600mm", "PLATE 4 x 2"]


def test_layers():
    for name, visible in (("layers", [True, True]), ("layers-hidden", [False, True])):
        drawing = sample(name)
        assert [layer.name for layer in drawing.layers.values()] == ["Untitled", "PARTS"]
        assert [layer.visible for layer in drawing.layers.values()] == visible
        assert [item.layer for item in drawing.objects] == [1, 2]


def test_symbols_and_groups():
    drawing = sample("symbol")
    assert [symbol.name for symbol in drawing.symbols] == ["BOLT"]
    assert [item.shapes[0].place.origin for item in drawing.objects] == [(-1.9375, -0.0625, 0), (1.0625, -0.0625, 0)]
    middles = [sum(found.place.point(point)[0] for point in found.shape.boundaries[0]) / 4 for found in drawing.walk()]
    assert middles == [-1.9375, 1.0625]
    (group,) = sample("group").objects
    assert [child.shapes[0].boundaries[0][3] for child in group.children] == [(-2, 0), (1, 0)]


def test_a_worksheet():
    table = sample("sheet").objects[0].shapes[1]
    assert (len(table.widths), len(table.heights)) == (3, 8)
    values = {place: cell.value for place, cell in table.cells.items()}
    assert values == {(0, 0): 10, (1, 0): 20, (2, 0): 30, (3, 0): None}
    assert (table.cells[2, 0].formula, table.cells[3, 0].problem) == ("=A1+A2", "#FAC?")


def test_other_shapes():
    (points,) = sample("poly").objects[0].shapes[0].boundaries
    assert points == [(-1.9375, 0.9375), (0.0625, 0.9375), (1.0625, -1.0625), (-1.9375, -1.0625)]
    assert len(sample("free").objects[0].shapes[0].points) == 6
    arc = sample("qarc").objects[0].shapes[1]
    assert (arc.centre, arc.radii, arc.end) == ((-2, -1), (4, 2), math.pi / 2)
    assert sample("thick").objects[0].shapes[0].pen.width == pytest.approx(70 * 0.0254)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_an_unchanged_file_is_written_as_it_was(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert minicad.write(oldcad.read(data)) == (data, [])


def test_colours_are_what_the_program_exports():
    """The fill's colours and the pen's are different, so that they can't be mixed up."""
    text = (DATA / "colours-export.txt").read_text("mac_roman").replace("\r", "\n")
    found = re.findall(r"(\w+)\((\d+),(\d+),(\d+)\)", text.split("{Object Creation Code}")[1])
    colours = {name: tuple(int(level) // 257 for level in levels) for name, *levels in found}
    drawing = sample("colours")
    solid, back, oval, light, line = (item.shapes[0] for item in drawing.objects)
    assert solid.fill.colour.rgb == oval.fill.colour.rgb == light.fill.colour.rgb == colours["FillFore"]
    assert back.fill.colour.rgb == oval.fill.back.rgb == light.fill.back.rgb == colours["FillBack"]
    assert solid.pen.colour.rgb == line.pen.colour.rgb == colours["PenFore"]
    assert light.pen.colour.rgb == colours["PenBack"]
    # What's written has them where the program has them.
    item = drawing.objects[0]
    theirs = item.source.data[20:24]
    item.source, item.attributes = None, {}
    drawing.objects.append(drawing.objects.pop(0))
    drawing.objects[-1].id = 9999
    ours = oldcad.read(minicad.write(drawing)[0]).objects[-1].source.data[20:24]
    assert (ours[0], ours[2]) == (theirs[0], theirs[2])


def test_both_kinds_of_file_have_the_same_drawing():
    assert sample("plate").objects == oldcad.read(DATA / "plate.bin").objects
    wrapper = (DATA / "plate.bin").read_bytes()[:128]
    assert checksum(wrapper[:124]) == int.from_bytes(wrapper[124:126], "big")


def outline(shape):
    if isinstance(shape, Area):
        edge = shape.boundaries[0]
        return Line(edge, shape.pen, True) if isinstance(edge, list) else edge
    return shape


@pytest.mark.parametrize("name", ["classes.mcd", "millwheel.bin", "symbol.bin"])
def test_new_things_are_added_to_a_file(name):
    drawing = oldcad.read(DATA / name)
    pen, red = Pen(colour=Colour(255, (0, 0, 0))), Colour(35, (255, 0, 0))
    new = [
        Line([(0, 0), (3, 2)], pen, ends=("", "arrow")),
        Line([(0, 0), (3, 2), (4, 0)], pen),
        Area([[(0, 0), (1, 0), (1, 1)]], Fill(red), pen),
        Ellipse((5, 5), (2, 1), 0, 0, math.tau, pen),
    ]
    count = len(drawing.objects)
    drawing.objects += [Object(90000 + place, "new", 1, shapes=[shape]) for place, shape in enumerate(new)]
    words = Text((1, 2), "Café", "Geneva", 9 * 25.4 / 72, 2, on_paper=True, pen=pen)
    drawing.objects.append(Object(95000, "new", 1, shapes=[words]))
    data, notes = minicad.write(drawing)
    again = oldcad.read(data)
    assert not notes
    assert [item.source for item in again.objects[:count]] == [item.source for item in drawing.objects[:count]]
    for item, shape in zip(again.objects[count:], new, strict=False):
        (found,) = item.shapes
        assert type(found) is type(shape)
        assert found.pen == shape.pen
        pairs = zip(curves.flatten(outline(found), 0.01), curves.flatten(outline(shape), 0.01), strict=True)
        assert all(math.dist(a, b) < 0.0005 for a, b in pairs)
    assert again.objects[count].shapes[0].ends == ("", "arrow")
    assert again.objects[count + 2].shapes[0].fill == Fill(red)
    (text,) = again.objects[-1].shapes
    assert (text.text, text.font) == ("Café", "Geneva 12")
    assert text.position == pytest.approx((1, 2), abs=0.001)


def test_what_can_be_changed():
    drawing = sample("layers")
    drawing.layers[1].visible = False
    again = oldcad.read(minicad.write(drawing)[0])
    assert [layer.visible for layer in again.layers.values()] == [False, True]
    drawing.objects.pop()
    assert len(oldcad.read(minicad.write(drawing)[0]).objects) == 1
    drawing.layers[2].name = "OTHERS"
    again = oldcad.read(minicad.write(drawing)[0])
    assert again.layers[max(again.layers)].name != "PARTS"


def test_hiding_a_layer_changes_what_the_program_changes():
    drawing = sample("layers")
    drawing.layers[1].visible = False
    ours, theirs = Document.parse(minicad.write(drawing)[0]), Document.parse((DATA / "layers-hidden.mcd").read_bytes())
    assert ours.layers[1].data[76:78] == theirs.layers[1].data[76:78]


def test_turning_one_into_another_program():
    """The circle has its real size, though it's drawn at half of it, and the notes say what went. The box is hidden."""
    data, notes = draftchoice.write(sample("classes"))
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.unit) == ("DraftChoice", "m")
    outlines = [item.shapes[0] for item in drawing.objects if isinstance(item.shapes[0], (Line, Area))]
    points = curves.flatten(outline(outlines[0]), 0.001)
    assert (min(points)[0], max(points)[0]) == pytest.approx((-0.0127, 0.0127), abs=1e-6)
    texts = [shape.text for item in drawing.objects for shape in item.shapes if isinstance(shape, Text)]
    assert texts == ["101.600mm", "PLATE 4 x 2"]
    assert "Something hidden was left out" in map(str, notes)
    data, notes = draftchoice.write(sample("millwheel"))
    text = " ".join(map(str, notes))
    assert "A solid became the lines of its edges (23 times)" in text
    assert "Something hidden was left out" in text
    assert len(oldcad.read(data).objects) > 300


def test_damage():
    data = (DATA / "plate.mcd").read_bytes()
    with pytest.raises(oldcad.FormatError):
        oldcad.read(data[:-90])
    drawing = oldcad.read(data[:-90], tolerant=True)
    assert drawing.problem
    assert len(drawing.objects) > 3


@pytest.mark.parametrize(("byte", "names"), [(1, "arrow"), (6, "arrow"), (9, "bullet")])
def test_what_is_on_the_ends(byte, names):
    """The program's menu has five kinds, and the byte before says how many points long they are."""
    data = bytearray((DATA / "fine" / "line-arrow1.mcd").read_bytes())
    place = data.index(bytes([12, 1]), 2600)
    data[place : place + 2] = 24, byte
    (line,) = oldcad.read(bytes(data)).objects[0].shapes
    assert [end for end in line.ends if end] == [names]
    assert max(line.end_sizes) == pytest.approx(24 / 72)


@pytest.mark.parametrize(("byte", "strokes"), [(13, 1), (15, 2), (17, 2), (19, 4), (21, 0)])
def test_slashes_and_crosses(byte, strokes):
    data = bytearray((DATA / "fine" / "line-arrow1.mcd").read_bytes())
    data[data.index(bytes([12, 1]), 2600) + 1] = byte
    line, *marks = oldcad.read(bytes(data)).objects[0].shapes
    assert len(marks) == strokes
    for mark in marks:
        middle = [sum(values) / 2 for values in zip(*mark.points, strict=True)]
        assert min(math.dist(middle, point) for point in line.points) < 1e-9
