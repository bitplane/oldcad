"""Drawings that oldcad made or changed, saved for Visual CADD. The limits were found by opening files in the program."""

import copy
import math
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import visualcadd
from oldcad.formats.visualcadd import document as raw
from oldcad.formats.visualcadd import tables
from oldcad.formats.visualcadd.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    Colour,
    Fill,
    Line,
    Lines,
    Pen,
    Place,
    Reference,
    Rule,
    Text,
)
from oldcad.shared import ruling
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "visual-cadd" / "fine"
FILES = sorted(path for path in FINE.parent.rglob("*") if path.suffix.lower() in (".vcd", ".vcs"))
near = pytest.approx
PEN = Pen()
LOOK, LETTERS, INSERT = 33, 2, 9


def colour(number):
    return Colour(number, tables.PALETTE[number])


def made(*shapes, unit="in", symbols=(), **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, symbols=list(symbols), **more)


def written(drawing):
    data, notes = visualcadd.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def forget(drawing):
    """The same drawing without anything that's left of its file."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def look(entity):
    """An entity without its number, which only counts up."""
    colour, layer, style, weight = entity.find(LOOK).unpack("4H")
    points = [tuple(round(value, 8) + 0.0 for value in point) for point in entity.points]
    # Both are curves through any number of points.
    kind = raw.CURVE if entity.kind == raw.CONTINUOUS else entity.kind
    return kind, colour, layer, style, max(1, weight), points, [list(map(look, loop)) for loop in entity.loops]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_same_file(path):
    data = path.read_bytes()
    assert visualcadd.write(oldcad.read(data)) == (data, [])


# The ones that only have what can be made again. Dimensions become lines, and most patterns of hatches have
# rows of dashes that aren't level with each other.
PLAIN = [
    path
    for path in FILES
    if path.suffix != ".vcs"
    and not any(
        entity.kind in (raw.LINEAR, raw.ANGULAR, raw.RADIAL, raw.DIAMETER, raw.HATCH, raw.LEADER)
        for entity in Document.parse(path.read_bytes()).entities
    )
    and path.stem != "TEXTFONT"
]


@pytest.mark.parametrize("path", PLAIN, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_entities(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = drawing.source
    after, notes = written(forget(drawing))
    assert not notes
    known = [entity for entity in before.entities if entity.kind != raw.ATTRIBUTE]
    assert len(after.entities) == len(known)
    for ours, theirs in zip(after.entities, known, strict=True):
        if ours.kind in (
            raw.LINE,
            raw.CONTOUR,
            raw.CIRCLE,
            raw.POINT,
            raw.INSERT,
            raw.TEXT,
            raw.BEZIER,
            raw.CURVE,
            raw.ELLIPSE,
        ):
            assert (look(ours)[0], *look(ours)[2:]) == (look(theirs)[0], *look(theirs)[2:])
            assert ours.kind == raw.POINT or look(ours)[1] == look(theirs)[1]
        assert look(ours)[0] == look(theirs)[0]
        assert (ours.word, len(ours.points)) == (theirs.word, len(theirs.points))
        assert [found.tag for found in ours.properties] == [found.tag for found in theirs.properties]
        for tag in (LETTERS, INSERT):
            one, other = ours.find(tag), theirs.find(tag)
            assert (one and (one.index, len(one.data), one.extra)) == (
                other and (other.index, len(other.data), other.extra)
            )
        if ours.kind == raw.INSERT:
            assert ours.find(INSERT).data[57:] == theirs.find(INSERT).data[57:]
    # Drawn again it's the same too.
    again = oldcad.read(visualcadd.write(drawing)[0])
    for one, other in zip(again.walk(), drawing.walk(), strict=True):
        assert (one.layer, type(one.shape)) == (other.layer, type(other.shape))


def test_only_what_changed_is_different():
    data = (FINE / "MIX.VCD").read_bytes()
    drawing = oldcad.read(data)
    before = Document.parse(data)
    drawing.objects.append(model.Object(999, "line", 5, 1, [Line([(0, 0), (3, 4)], Pen(colour=colour(9)))]))
    drawing.layers[5] = model.Layer(5, colour(1), "ADDED")
    after, notes = written(drawing)
    assert not notes
    assert after.entities[:-1] == before.entities
    assert (after.symbols, after.patterns, after.line_types) == (before.symbols, before.patterns, before.line_types)
    assert after.layers[5].name.rstrip(b"\0") == b"ADDED"
    [added] = after.entities[-1:]
    assert added.points == [(0, 0), (3, 4)]
    numbers = [entity.find(LOOK).unpack("I", 8) for entity in after.entities]
    assert numbers[-1] > max(numbers[:-1])


def test_a_changed_symbol_file_stays_one():
    drawing = oldcad.read(FINE.parent / "bracket.vcs")
    drawing.objects.append(model.Object(999, "circle", 0, shapes=[Arc((1, 1), 0.5, 0, math.tau, PEN)]))
    after, notes = written(drawing)
    assert not notes
    assert after.header
    assert [entity.kind for entity in after.symbols[0].entities] == [raw.LINE, raw.LINE, raw.CIRCLE]


@pytest.mark.parametrize(("unit", "inches"), [("in", 1), ("ft", 12), ("mm", 1 / 25.4), ("m", 1000 / 25.4)])
def test_units(unit, inches):
    data, _ = visualcadd.write(made(Line([(0, 0), (2, 1)], PEN), unit=unit))
    assert Document.parse(data).entities[0].points[1] == near((2 * inches, inches))
    again = oldcad.read(data)
    assert again.unit == unit
    assert again.objects[0].shapes[0].points[1] == near((2, 1))


def test_dashes():
    paper, real = Pen(dashes=(3, 1, 1, 1), on_paper=True), Pen(dashes=(0.5, 0.25))
    known = Pen(dashes=(0.87 * 25.4, 0.13 * 25.4), on_paper=True)
    pens = paper, real, known, paper
    data, notes = visualcadd.write(made(*(Line([(0, 0), (9, 0)], pen) for pen in pens)))
    assert not notes
    styles = [entity.find(LOOK).unpack("H", 4) for entity in Document.parse(data).entities]
    assert styles[2] == 1
    assert styles[0] == styles[3] != styles[1]
    for item, pen in zip(oldcad.read(data).objects, pens, strict=True):
        found = item.shapes[0].pen
        assert (found.dashes, found.on_paper) == (near(pen.dashes), pen.on_paper)


def test_widths():
    data, _ = visualcadd.write(made(Line([(0, 0), (9, 0)], Pen(width=0.5)), Line([(0, 0), (9, 0)], Pen(weight=3))))
    pens = [item.shapes[0].pen for item in oldcad.read(data).objects]
    assert [(pen.width, pen.weight) for pen in pens] == [(0.5, 1), (0, 3)]


def test_hatches():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    hole = Arc((2, 2), 1, 0, math.tau, PEN)
    shapes = [ruling.hatched([square, hole], *(Rule(angle, 0.5, Pen(colour=colour(3))) for angle in (0, math.pi / 2)))]
    drawing = made()
    drawing.objects = [model.Object(1, "", 1, shapes=shapes)]
    data, notes = visualcadd.write(drawing)
    assert notes
    [hatch] = Document.parse(data).entities
    assert [[side.kind for side in loop] for loop in hatch.loops] == [[raw.CONTOUR], [raw.CIRCLE]]
    [pattern] = Document.parse(data).patterns
    assert [(strokes.angle, strokes.step) for strokes in pattern.strokes] == [
        (0, (0, 0.5)),
        (near(math.pi / 2), (0, 0.5)),
    ]
    [found] = oldcad.read(data).objects
    assert {type(shape) for shape in found.shapes} <= {Line, Area, Arc, Lines}


def test_areas_with_a_line_around_them():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    after, _ = written(made(Area([square], Fill(colour(9)), Pen(colour=colour(12)))))
    assert [entity.kind for entity in after.entities] == [raw.FILL, raw.CONTOUR]
    assert [entity.find(LOOK).unpack("H") for entity in after.entities] == [9, 12]


def test_symbols_in_the_colour_of_each_copy():
    """The program does that for a whole copy, or not at all."""
    plain = model.Object(
        10,
        "symbol",
        name="PLAIN",
        children=[model.Object(11, "", 1, shapes=[Line([(0, 0), (1, 0)], Pen(colour=BY_SYMBOL))])],
    )
    own = model.Object(
        20,
        "symbol",
        name="OWN",
        children=[model.Object(21, "", 1, shapes=[Line([(0, 0), (1, 0)], Pen(colour=colour(9)))])],
    )
    copies = [
        Reference(name, Place.at((place, 0)), target, colour(number))
        for place, (name, target, number) in enumerate([("PLAIN", 10, 12), ("PLAIN", 10, 10), ("OWN", 20, 12)])
    ]
    data, notes = visualcadd.write(made(*copies, symbols=[plain, own]))
    assert not notes
    assert [entity.find(INSERT).unpack("B", 59) for entity in Document.parse(data).entities] == [1, 1, 0]
    again = oldcad.read(data)
    seen = [found.colour if found.shape.pen.colour.by == "symbol" else found.shape.pen.colour for found in again.walk()]
    assert [colour.number for colour in seen] == [12, 10, 9]


def test_copies_inside_symbols():
    """The program only asks the copy on the outside about the colour, so what's further in has to have it already."""
    line = Line([(0, 0), (1, 0)], Pen(colour=BY_SYMBOL))
    inner = model.Object(10, "symbol", name="INNER", children=[model.Object(11, "", 1, shapes=[line])])
    shapes = [Reference("INNER", Place.at((0, 0)), 10, colour(9)), Line([(0, 1), (1, 1)], Pen(colour=colour(14)))]
    outer = model.Object(20, "symbol", name="OUTER", children=[model.Object(21, "", 1, shapes=shapes)])
    data, notes = visualcadd.write(made(Reference("OUTER", Place.at((5, 5)), 20, colour(12)), symbols=[inner, outer]))
    assert not notes
    again = oldcad.read(data)
    assert [seen.shape.pen.colour.number for seen in again.walk()] == [9, 14]


def test_a_symbol_with_both_kinds_of_copies():
    """The same symbol of a file is two in the drawing, but it's still one if it's saved again."""
    data = bytearray((FINE / "SYMTWICE.VCD").read_bytes())
    document = Document.parse(bytes(data))
    last = [entity for entity in document.entities if entity.kind == raw.INSERT][-1].find(INSERT)
    last.data = last.data[:59] + b"\0" + last.data[60:]
    drawing = oldcad.read(document.to_bytes())
    assert [symbol.name for symbol in drawing.symbols] == ["BRACKET", "BRACKET"]
    drawing.objects.append(model.Object(999, "line", 0, shapes=[Line([(0, 0), (3, 4)], PEN)]))
    after, notes = written(drawing)
    assert not notes
    assert after.symbols == document.symbols
    assert after.entities[:-1] == document.entities


def test_the_colour_and_layer_of_text():
    """The program goes by the ones that are with the letters, and not by the ones that every entity has."""
    after, _ = written(made(Text((0, 0), "ABC", "HELVET", 1, 0.65, pen=Pen(colour=colour(9)))))
    [text] = after.entities
    assert text.find(LOOK).unpack("2H") == text.find(LETTERS).unpack("2H", 75) == (9, 0)
    found = text.find(LOOK)
    found.data = b"\1\0\1\0" + found.data[4:]
    [item] = oldcad.read(after.to_bytes()).objects
    assert (item.layer, item.shapes[0].pen.colour.number) == (0, 9)


def test_text_is_as_long_as_it_was():
    data, notes = visualcadd.write(made(Text((0, 0), "Another font", "Times", 1, 0.5, length=7)))
    assert notes
    [text] = oldcad.read(data).objects[0].shapes
    assert (text.font, text.length) == (tables.USUAL_FONT, near(7))


def test_names():
    """The program crashes if the name of a layer is too long, and the names of symbols have to differ."""
    layers = {1: model.Layer(1, Colour(), "A very long name for a layer, longer than fits")}
    inside = [model.Object(5, "", 1, shapes=[Line([(0, 0), (1, 0)], PEN)])]
    symbols = [model.Object(number, "symbol", name="S" * 40, children=copy.deepcopy(inside)) for number in (10, 11)]
    copies = [Reference("", Place.at((0, 0)), symbol.id) for symbol in symbols]
    after, _ = written(made(*copies, layers=layers, symbols=symbols))
    assert len(after.layers[1].name.rstrip(b"\0")) <= 31
    names = [symbol.name.rstrip(b"\0") for symbol in after.symbols]
    assert len(set(names)) == 2
    assert max(map(len, names)) <= 32
    assert [entity.find(INSERT).data[:33].rstrip(b"\0") for entity in after.entities] == names


def test_long_lines_and_curves():
    """An entity has at most 64 KB."""
    line = Line([(place, place % 7) for place in range(10000)], PEN)
    curve = Bezier([(place, place % 7) for place in range(9001)], PEN)
    data, _ = visualcadd.write(made(line, curve))
    document = Document.parse(data)
    assert len(document.entities) > 4
    assert max(len(entity.points) for entity in document.entities) < 4096
    assert oldcad.read(data).objects


@pytest.mark.parametrize(
    "name",
    [
        "xcad/windpump.xdr",
        "risccad-8/coach,020",
        "felixcad/annotated.flx",
        "drafix-atari/GUARD.DWG",
        "cocreate-drafting/plate.dxf",
        "tigercad/curve-fit.tgc",
    ],
)
def test_other_formats(name):
    """These are in the files that Visual CADD opened, and it showed them as they are."""
    drawing = oldcad.read(DATA / name)
    tracemalloc.start()
    data, _ = visualcadd.write(drawing)
    most = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert most < 60e6
    again = oldcad.read(data)
    assert oldcad.identify(data) == [oldcad.FORMATS["visualcadd"]]
    assert again.objects
    # A second time there's nothing left to lose.
    _, more = visualcadd.write(forget(again))
    assert {note.text for note in more} <= {
        "A hatch has a line around it, as it always does in Visual CADD",
        "Visual CADD doesn't keep the name of a layer if it's only a number",
    }


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = visualcadd.write(sheet(drawn=drawn))
    dimensions = found(visualcadd.read(data))
    assert [text for _, text in dimensions] == [
        "100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100", "see note"
    ]  # fmt: skip
    assert "A dimension became lines and text" not in [note.text for note in notes]


@pytest.mark.parametrize("name, kind", [("level", raw.LINEAR), ("radius", raw.RADIAL), ("diameter", raw.DIAMETER)])
def test_a_dimension_has_its_settings_in_the_order_of_the_program(name, kind):
    """It fails as it draws a round one if they're in another."""
    own = {raw.LINEAR: "DIMHORS", raw.RADIAL: "DIMRAD", raw.DIAMETER: "DIMDIA"}[kind]
    data, _ = visualcadd.write(sheet(name))
    made, real = (
        next(entity for entity in Document.parse(file).entities if entity.kind == kind)
        for file in (data, (FINE / f"{own}.VCD").read_bytes())
    )
    assert [(one.tag, len(one.data)) for one in made.properties] == [
        (one.tag, len(one.data)) for one in real.properties
    ]


def test_the_text_of_a_radius_is_inside_its_circle():
    data, _ = visualcadd.write(sheet("radius"))
    centre, edge, place, _ = next(one for one in Document.parse(data).entities if one.kind == raw.RADIAL).points
    assert math.dist(centre, place) == near(math.dist(centre, edge) / 2)


def test_a_dimension_without_a_unit_is_in_millimetres():
    drawing = sheet("level")
    drawing.unit = ""
    data, _ = visualcadd.write(drawing)
    assert found(visualcadd.read(data))[0][1] == "100"


def test_a_hatch_with_a_curved_edge():
    """The edges of this one have B-splines, which the program doesn't have."""
    drawing = oldcad.read(DATA / "cocreate-drafting" / "bell.dxf")
    data, notes = visualcadd.write(drawing)
    assert any(one.kind == raw.HATCH for one in Document.parse(data).entities)
    assert "curve-changed" in {note.code for note in notes}
