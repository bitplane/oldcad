"""What's read from MaxonCAD's files. Most of them are in the ways of version 1 and 2, and both say the same."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats.maxoncad import document as raw
from oldcad.formats.maxoncad import letters
from oldcad.formats.maxoncad.convert import convert
from oldcad.formats.maxoncad.document import Document, Element, Layer
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Lines, Marker, Reference, Text
from oldcad.shared.dimensions import measure_of

MINE = Path(__file__).parents[1] / "data" / "maxoncad-full"
FILES = sorted(
    path for path in MINE.rglob("*") if path.suffix in (".mcdraw", ".mclib", ".v1", ".v1lib") or path.name == "angle-v1"
)
BOTH = [path for path in FILES if path.suffix == ".mcdraw" and path.with_suffix(".v1").exists()]
ANGLE = math.radians(122.41)


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def read(name):
    return oldcad.read(MINE / name)


def shapes(name, kind=None):
    found = [shape for item in read(name).everything() for shape in item.shapes]
    return [shape for shape in found if kind is None or isinstance(shape, kind)]


def made(*elements, **more):
    """A drawing with some of the file's own objects."""
    return convert(Document(layers=[Layer(1, 0x53, 1, b"one")], elements=list(elements), **more))


def text(said, looks=b"", **more):
    """One with letters in a place that's 10 mm high."""
    return Element("TEXT", 1, numbers=(0, 0, 10000, 1, 0, 0.2618), text=said, looks=looks or b"\1" * len(said), **more)


def test_there_are_files():
    assert len(FILES) > 150 and len(BOTH) > 70


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    document = Document.parse(data)
    assert document.is_old or document.to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["maxoncad"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and oldcad.dumps(drawing, "maxoncad") == data
    assert drawing.is_library == document.is_library == ("symbol-info" in [note.code for note in drawing.notes])
    assert all(note.text.startswith("A symbol isn't drawn") or drawing.is_library for note in drawing.notes)


def outline(item, kinds=(Line, Lines, Arc, Ellipse, Text, Dimension, Reference)):
    """What an object is, for something that the two versions store in their own ways."""
    found = []
    for shape in item.shapes:
        if isinstance(shape, kinds):
            points = hasattr(shape, "points") and shape.places or [getattr(shape, "centre", None) or (0, 0)]
            found.append((type(shape).__name__, *(round(value, 1) for point in points for value in point[:2])))
    return found + [one for child in item.children for one in outline(child)]


@pytest.mark.parametrize("path", BOTH, ids=lambda path: path.stem)
def test_the_versions_say_the_same(path):
    new, old = oldcad.read(path), oldcad.read(path.with_suffix(".v1"))
    # Diameters and points aren't the same in version 1, and it says lines from the other end.
    counts = [sorted(one[0] for item in drawing.objects for one in outline(item)) for drawing in (new, old)]
    assert counts[0] == counts[1]
    assert {layer.name for layer in new.layers.values()} == {layer.name for layer in old.layers.values()} or not counts[
        0
    ]
    if new.extent() and "marks" not in path.name and "text-font" not in path.name:  # as version 1 has no fonts
        for a, b in zip(new.extent(), old.extent(), strict=True):
            assert a == near(b, 0.3)


def test_lengths_are_real_ones_and_the_scale_is_the_layers():
    drawing = read("bunkhouse.mcdraw")
    assert drawing.unit == "mm" and all(layer.scale == near(50) for layer in drawing.layers.values())
    said = {shape.text: shape for item in drawing.objects for shape in item.shapes if isinstance(shape, Dimension)}
    assert said.keys() == {"7200", "4800", "1050"}
    for number, shape in said.items():
        assert measure_of(shape).value == near(float(number))


def test_symbols_come_from_the_libraries_beside_a_drawing():
    drawing = read("bunkhouse.mcdraw")
    assert [symbol.name for symbol in drawing.symbols] == ["Kiste"]
    copies = [shape for item in drawing.objects for shape in item.shapes if isinstance(shape, Reference)]
    assert sum(copy.target is not None for copy in copies) == 4
    (note,) = drawing.notes
    assert note.code == "symbol-lost" and note.count == 6
    alone = oldcad.read((MINE / "bunkhouse.mcdraw").read_bytes())
    assert not alone.symbols and alone.notes[0].count == 10


@pytest.mark.parametrize("name", ["parts.mclib", "parts.v1lib", "Pickers.mclib"])
def test_a_library_shows_its_symbols(name):
    drawing = read(name)
    assert drawing.symbols and len(drawing.objects) == len(drawing.symbols)
    (left, bottom), _ = drawing.extent()
    assert (left, bottom) == (near(0), near(0))


def test_dimensions():
    (level,) = shapes("fine/dim-base.mcdraw", Dimension)
    assert level.text == "70" and measure_of(level).value == near(70)
    (round_one,) = shapes("fine/dim-diameter.mcdraw", Dimension)
    assert round_one.text == "50" and measure_of(round_one).value == near(50, 0.01)
    found = {shape.text: measure_of(shape).value for shape in shapes("annotation.mcdraw", Dimension)}
    assert (found["72"], found["122.41°"]) == (near(71.74, 0.01), near(ANGLE, 0.0001))
    _, radius = shapes("plate.mcdraw", Dimension)
    assert radius.text == "R15" and measure_of(radius).value == near(14.69, 0.01)


def test_an_angle_starts_where_it_says():
    pen = (0, 0, 1)
    ellipse = Element("REAC", 1, pen, (50000, 120000, 40000, 10000, 0.6, 0.5, 2))
    arc = Element("CARC", 1, pen, (0, 0, 10000, 5, 1))
    (first,), (second,) = (item.shapes for item in made(arc, ellipse).objects)
    assert (first.centre, first.radii, first.angle, first.start, first.end) == ((50, 120), (40, 10), 0.6, 0.5, 2)
    assert (second.start, second.end) == (5, near(1 + math.tau, 1e-9))


def test_what_is_on_top():
    under, over = (Element("LINE", layer, (0, 0, 2), (0, 0, 1000, 0)) for layer in (1, 2))
    document = Document(layers=[Layer(2, 0x53, 1, b"new"), Layer(1, 0x53, 1, b"old")], elements=[over, under])
    drawing = convert(document)
    assert [item.layer for item in drawing.objects] == [1, 2] and drawing.layer_order == [1, 2]


def test_colours():
    lines = [Element("LINE", 1, (0, 0, colour), (0, 0, 1000, 0)) for colour in (0, 4)]
    drawing = made(*lines)
    assert [item.shapes[0].pen.colour.rgb for item in drawing.objects] == [(255, 255, 0), (0, 0, 0)]
    drawing = convert(Document(layers=[Layer(1, 0x57, 2, b"one")], elements=lines))
    assert {drawing.rgb(item.shapes[0].pen.colour, 1) for item in drawing.objects} == {(0, 136, 0)}


@pytest.mark.parametrize(
    ("code", "said"),
    [
        (b"1,13<5!", "1,13⁵"),
        (b"Hi<12>-3!g", "Hi¹² -3g"),
        (b"M10<x!", "M10 x"),
        (b"a<<b>>c!!", "a<b>c!"),
        (b"", ""),
    ],
)
def test_raised_and_lowered_letters(code, said):
    found, _ = letters.pieces(code, b"", letters.STANDARD)
    assert letters.said(found) == said


def test_raised_and_lowered_letters_start_at_the_same_place():
    (item,) = made(text(b"8<12>-3!x")).objects
    first, up, down, last = item.drawn
    assert up.position[0] == down.position[0] == near(first.position[0] + 10 - 10 / 12)
    assert up.position[1] - down.position[1] == near(7)
    assert (up.height, last.height) == (near(4.5), near(9))
    assert last.position[0] == near(first.position[0] + 20)
    assert letters.coded("2⁵<", letters.STANDARD) == (b"2<5!<<", True)
    assert letters.coded("Ω", letters.STANDARD)[1] is False


@pytest.mark.parametrize("align", [raw.LEFT, raw.CENTRE, raw.RIGHT])
def test_the_place_of_a_text(align):
    (item,) = made(replace(text(b"HH"), kind=align)).objects
    (shape,) = item.shapes
    # Each place is 10 wide, and a letter has 1.67 on each side of it.
    edge = {"left": 10 / 6, "centre": 0, "right": -10 / 6}
    assert shape.position == (near(edge[shape.align]), near(0.5))
    assert (shape.height, shape.length) == (near(9), near(20 - 10 / 3))


def test_points():
    kinds = {
        item.source.kind: item
        for item in made(*(Element("POIN", 1, numbers=(0, 0), kind=one) for one in (1, 2, 4))).objects
    }
    assert {number: item.shapes[0].kind for number, item in kinds.items()} == {1: "point", 2: "cross", 4: "circle"}
    assert isinstance(kinds[1].shapes[0], Marker) and kinds[4].drawn[0].radius == 1


def test_saved_views():
    drawing = made(views=[(4, 10000, 20000, 2)])
    (view,) = drawing.saved_views
    assert view.name == "4" and view.box == (10, 20, near(111.6), near(100.95))


def test_damage():
    data = (MINE / "annotation.mcdraw").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-60])
    drawing = oldcad.read(data[:-60], tolerant=True)
    assert drawing.problem and len(drawing.objects) >= 9
    old = (MINE / "annotation.v1").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(old[:-60])
    assert oldcad.read(old[:-60], tolerant=True).problem
    with pytest.raises(FormatError, match="newer"):
        oldcad.read(data[:8] + bytes([2, 0, 2, 0]) + data[12:])


@pytest.mark.parametrize("name", ["annotation.mcdraw", "annotation.v1", "parts.mclib", "parts.v1lib", "marks.v1"])
def test_damage_anywhere_is_only_damage(name):
    data = (MINE / name).read_bytes()
    for place in range(0, len(data), 7):
        for broken in (data[:place], data[:place] + b"\xff" + data[place + 1 :], data[:place] + data[place + 3 :]):
            try:
                drawing = oldcad.read(broken, format="maxoncad", tolerant=True)
                drawing.extent()
            except FormatError:
                continue
