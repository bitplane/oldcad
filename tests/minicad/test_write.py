"""New MiniCAD+ files, against the program's own with the same things in them."""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import minicad
from oldcad.formats.minicad import document as raw
from oldcad.formats.minicad.document import Document
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Colour, Ellipse, Fill, Line, Marker, Pen, Place, Reference, Text
from oldcad.model.solids import Mesh
from oldcad.shared import dimensions

DATA = Path(__file__).parents[1] / "data" / "minicad-mac-1"
FINE = DATA / "fine"
BLACK = Colour(rgb=(0, 0, 0))
PEN = Pen(colour=BLACK)
# The program makes these out of other things than a new file has.
OTHERS = {
    "arc-0-360": "a whole circle",
    "line-pat0": "nothing to see",
    "multi-extrude": "a solid",
    "pict-as-picture": "a picture",
    "poly3d-from-extrude": "one of them is a rectangle",
    "quarter-arc": "an arc",
    "quarter-arc-rot90": "an arc",
    "rect-rot90": "a rectangle",
    "layers-three": "an empty layer",
    "units-type4": "yards, which are metres in a new one",
    "poly3d": "it's closed in another way",
    "text-flip1": "it's the same as another way up",
}
NAMES = sorted(path.stem for path in FINE.glob("*.bin") if path.stem not in OTHERS)


def flat(records, deep=0):
    for record in records:
        yield deep, record
        yield from flat(record.children, deep + 1)


def new(name):
    """What the program has in its own file, and what's in one made from nothing with the same drawing."""
    drawing = oldcad.read(FINE / f"{name}.bin")
    source, drawing.source = drawing.source, None
    data, notes = minicad.write(drawing)
    return source, Document.parse(data), [note.text for note in notes]


@pytest.mark.parametrize("name", NAMES)
def test_records_are_the_same_as_the_programs(name):
    """Everything about an object that the program would write, but for its last digits."""
    theirs, ours, notes = new(name)
    theirs_flat, ours_flat = list(flat(theirs.layers)), list(flat(ours.layers))
    if notes or [(deep, r.kind, len(r.data)) for deep, r in theirs_flat] != [
        (deep, r.kind, len(r.data)) for deep, r in ours_flat
    ]:
        # It lost something on the way and says so, or its own symbols and text are put another way.
        assert notes or name.startswith(("dim-", "sheet-", "symbol", "text-just", "text-space", "rect-", "two-"))
        return
    assert ours.classes == theirs.classes
    assert ours.names == [name for name in theirs.names if name in ours.names]
    assert ours.steps == theirs.steps
    assert ours.per_inch == pytest.approx(theirs.per_inch)
    for (_, their), (_, our) in zip(theirs_flat[1:], ours_flat[1:], strict=True):
        assert our.data[4:8] == their.data[4:8]
        assert our.data[16] == their.data[16]
        if their.kind == raw.LAYER:
            assert raw.letters(our.data, 54) == raw.letters(their.data, 54)
            assert raw.extended(our.data, 104) == raw.extended(their.data, 104)
            assert raw.extended(our.data, 146) == pytest.approx(raw.extended(their.data, 146))
            continue
        if their.kind == raw.LOCUS:
            assert our.numbers(26, 2) == their.numbers(26, 2)
        elif their.kind != raw.TEXT and "cubic" not in name:  # as the box of a curve is only near it
            assert [*our.box] == pytest.approx([*their.box], abs=2)
        if their.kind in (raw.POLYGON, raw.FREEHAND) and their.kind == our.kind:
            count = their.number(44, "H")
            assert our.numbers(46, 2 * count) == pytest.approx(their.numbers(46, 2 * count), abs=2)


def test_pairs_of_lists_follow_on():
    """The program only reads as far as a record that says it's the last, and the layer for symbols is one."""
    drawing = oldcad.read(DATA.parent / "draftchoice" / "lines.dch")
    ours = Document.parse(minicad.write(drawing)[0])
    theirs = Document.parse((FINE / "rect.bin").read_bytes())
    for document in ours, theirs:
        assert [record.kind for record in document.lists] == [raw.CLASSES, raw.NAMES, raw.VIEW]
        assert all(record.data[4:8] == raw.MAGIC for record in document.lists)
        assert [any(layer.data[4:8]) for layer in document.layers] == [False, *[True] * (len(document.layers) - 1)]
        places = {struct.unpack_from(">I", document.settings, place)[0] for place in (8, 42, 46)}
        assert len(places) == 3 and 0 not in places


def draw(*shapes, symbols=(), **fields):
    items = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("x", items, **{"unit": "mm", "layers": {1: Layer(1, BLACK, "One")}, "symbols": [*symbols], **fields})


def again(drawing):
    data, notes = minicad.write(drawing)
    return oldcad.read(data), {note.text for note in notes}


def symbol(*shapes):
    return Object(100, "symbol", 1, name="PART", shapes=[*shapes])


@pytest.mark.parametrize(
    ("shape", "place", "kept"),
    [
        (Line([(0, 0), (9, 5)], PEN), Place.at((5, 5)), True),
        (Line([(0, 0), (9, 5)], PEN), Place.at((5, 5), angle=0.5), True),
        (Line([(0, 0), (9, 5)], PEN), Place.at((5, 5), scale=(2, 2)), False),
        (Line([(0, 0), (9, 5)], PEN), Place.at((5, 5), mirrored=True), False),
        (Line([(0, 0), (9, 5)], PEN), Place.at((5, 5), angle=math.pi, mirrored=True), True),
        (Arc((0, 0), 5, 0, 1, PEN), Place.at((5, 5), angle=0.5), True),
        (Arc((0, 0), 5, 0, 1, PEN), Place.at((5, 5), angle=math.pi, mirrored=True), False),
        (Ellipse((0, 0), (5, 3), 0, 0, math.tau, PEN), Place.at((5, 5), angle=math.pi, mirrored=True), True),
        (Text((0, 0), "Abc", "Geneva", 5, 3, pen=PEN), Place.at((5, 5)), True),
        (Text((0, 0), "Abc", "Geneva", 5, 3, pen=PEN), Place.at((5, 5), angle=0.5), False),
    ],
)
def test_copies_of_a_symbol_that_the_program_shows_wrong(shape, place, kept):
    """It ignores the size of one, and has trouble with what's turned or mirrored."""
    drawing, notes = again(draw(Reference("PART", place, 100), symbols=[symbol(shape)]))
    shapes = [shape for item in drawing.objects for shape in item.picture]
    assert any(isinstance(shape, Reference) for shape in shapes) == kept
    assert ("A copy of a symbol became loose shapes" in notes) != kept


def test_text_only_turns_a_quarter_at_a_time():
    """The program keeps any angle, and then shows the text level."""
    texts = [
        Text((0, 40 * n), "Abc", "Geneva", 5, 3, angle=math.radians(turn), pen=PEN) for n, turn in enumerate((90, 70))
    ]
    drawing, notes = again(draw(*texts[:1]))
    assert not notes
    assert drawing.objects[0].shapes[0].angle == pytest.approx(math.pi / 2)
    drawing, notes = again(draw(*texts))
    assert drawing.objects[1].shapes[0].angle == pytest.approx(math.pi / 2)
    assert notes == {"A text has the nearest angle there is"}


def test_points_in_a_symbol():
    """FelixCAD keeps a dimension as one, with the points that it was measured between."""
    drawing, notes = again(oldcad.read(DATA.parent / "felixcad" / "annotated.flx"))
    assert "A dimension became lines and text" in notes
    assert not any(isinstance(shape, Marker) for item in drawing.everything() for shape in item.shapes)


def test_points_are_only_kept_if_they_are_all_there_is():
    line, mark = Line([(0, 0), (9, 5)], PEN), Marker("point", [(3, 3)])
    drawing = draw(mark)
    drawing.objects.append(Object(2, "thing", 1, shapes=[line, mark]))
    found, notes = again(drawing)
    assert [[type(shape) for shape in item.picture] for item in found.objects] == [[Marker], [Line]]
    assert notes == {"A mark for the screen was left out"}


@pytest.mark.parametrize("end", ["arrow", "bullet"])
def test_ends_of_lines(end):
    sizes = 6 * 25.4 / 72, 0
    (item,) = again(draw(Line([(0, 0), (50, 20)], PEN, ends=(end, ""), end_sizes=sizes)))[0].objects
    assert item.shapes[0].ends == (end, "")
    assert item.shapes[0].end_sizes == pytest.approx(sizes)


def test_other_layers_are_not_grey():
    layers = {number: Layer(number, BLACK, f"L{number}", visible=number < 3) for number in (1, 2, 3)}
    drawing = draw(layers=layers)
    drawing.objects = [
        Object(number, "thing", number, shapes=[Line([(0, 0), (9, number)], PEN)]) for number in (1, 2, 3)
    ]
    data, notes = minicad.write(drawing)
    assert not notes
    assert Document.parse(data).settings[148] == 0
    assert [(layer.name, layer.visible) for layer in oldcad.read(data).layers.values()] == [
        ("L1", True),
        ("L2", True),
        ("L3", False),
    ]


def test_new_patterns():
    fill = Fill(BLACK, cover=0.25, back=Colour(rgb=(255, 255, 255)), dots=(1, 2, 4, 8, 1, 2, 4, 255))
    fill = replace(fill, cover=sum(row.bit_count() for row in fill.dots) / 64)
    corners = [(0, 0), (30, 0), (30, 20), (0, 20)]
    drawing, notes = again(draw(oldcad.model.shapes.Area([corners], fill, PEN)))
    assert not notes
    assert drawing.objects[0].shapes[0].fill.dots == fill.dots


@pytest.mark.parametrize("name", ["everything", "windpump"])
def test_what_the_program_saved_again(name, monkeypatch):
    """The program opened these conversions of ours and saved them. They still have the same things in them."""
    # It was saved when dimensions like these were only plain lines.
    monkeypatch.setattr(dimensions, "measure_of", lambda shape: None)
    sources = {"everything": "allycad/fine/everything.drg", "windpump": "xcad/plain/windpump.xdr"}
    ours = Document.parse(minicad.write(oldcad.read(DATA.parent / sources[name]))[0])
    theirs = Document.parse((DATA / "written" / f"{name}.bin").read_bytes())
    assert theirs.classes == ours.classes
    pairs = list(zip(flat(ours.layers), flat(theirs.layers), strict=True))
    assert len(pairs) > 15
    for (deep, our), (their_deep, their) in pairs:
        assert (deep, our.kind, our.text, our.children == []) == (
            their_deep,
            their.kind,
            their.text,
            their.children == [],
        )
        if our.kind not in (raw.LAYER, raw.GROUP, raw.SYMBOL):
            assert our.data[14:42] == their.data[14:42]


def test_a_group_on_several_layers():
    layers = {number: Layer(number, BLACK, f"L{number}") for number in (1, 2)}
    lines = [Object(number, "line", number - 1, shapes=[Line([(0, 0), (9, number)], PEN)]) for number in (2, 3)]
    drawing = Drawing("x", [Object(1, "group", 1, children=lines)], "mm", layers=layers)
    found, notes = again(drawing)
    assert [item.layer for item in found.objects] == [1, 2]
    assert notes == {"A group or part came apart"}
    lines[1].layer = None
    (group,) = again(drawing)[0].objects
    assert (group.word, len(group.children)) == ("group", 2)


@pytest.mark.parametrize(("pen", "fill"), [(Pen(), None), (None, Fill(Colour(rgb=(0, 0, 0)))), (Pen(), Fill())])
def test_a_mesh_can_be_seen(pen, fill):
    """The program has the pen on the mesh as well as on its faces."""
    box = Mesh([(0, 0, 0), (9, 0, 0), (9, 9, 0), (0, 0, 9)], [[0, 1, 2], [0, 1, 3]], pen, fill)
    data, _ = minicad.write(Drawing("", [Object(1, "solid", shapes=[box])], unit="mm"))
    ((found,),) = (item.shapes for item in minicad.read(data).objects)
    assert found.faces == box.faces
    assert bool(found.pen) == bool(pen)
    assert found.pen or found.fill
