"""Drawings that oldcad made or changed, saved for JustCad. The limits were found by loading files in the program."""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import justcad
from oldcad.formats.justcad import tables
from oldcad.formats.justcad.document import (
    ANGULAR,
    ARC,
    CIRCLE,
    ELLIPSE,
    LAYER,
    LEADER,
    LINE,
    LINEAR,
    POINT,
    RADIAL,
    RADIUS,
    TEXT,
    USED,
    Document,
)
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Text,
    named,
)
from oldcad.shared import dimensions
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "justcad"
FINE = OURS / "fine"
DRAWINGS = sorted(OURS.rglob("*.jcd"))
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = justcad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["justcad"]]
    return Document.parse(data), [note.text for note in notes]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def turn(angle):
    return pytest.approx([math.cos(angle), math.sin(angle)], abs=1e-5)


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_objects(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = Document.parse(path.read_bytes())
    after, notes = written(forgotten(path))
    assert not notes
    ours, theirs = (
        sorted(document.records, key=lambda record: (record.kind == LAYER, record.kind == LAYER and record.text))
        for document in (after, before)
    )
    for one, other in zip(ours, theirs, strict=True):
        assert (one.kind, one.layer, one.colour) == (other.kind, other.layer, other.colour)
        assert one.style == other.style or one.kind == POINT  # which looks the same in any of them
        if one.kind == LAYER:
            assert (one.text, one.numbers(1)) == (other.text, other.numbers(1))
            continue
        # The rest is either the same in another way, or left from before and different in each file.
        count = {ARC: 2, TEXT: 5, LEADER: 6, ANGULAR: 6}.get(one.kind, USED[one.kind])
        assert one.numbers(count) == near(other.numbers(count), rel=1e-5, abs=0.02)
        if one.kind in (CIRCLE, ARC):
            assert one.numbers(1, RADIUS) == near(other.numbers(1, RADIUS))
        if one.kind in (ARC, ANGULAR):
            for mine, right in zip(one.doubles(52, 2), other.doubles(52, 2), strict=True):
                assert [math.cos(mine), math.sin(mine)] == turn(right)
        if one.kind == ANGULAR:
            assert one.numbers(5, 8) == near(other.numbers(5, 8), abs=0.02)
            assert one.doubles(68)[0] == near(other.doubles(68)[0], abs=1e-3)
        if one.kind in (TEXT, LINEAR):
            assert one.doubles(52)[0] == near(other.doubles(52)[0], abs=1e-3)
        if one.kind in (LINEAR, RADIAL, LEADER):
            assert (one.numbers(4, 8), one.doubles(60)) == (near(other.numbers(4, 8), rel=1e-5), other.doubles(60))
        if one.kind >= TEXT:
            assert (one.text, one.font) == (other.text, other.font)


def test_only_what_changed_is_different():
    path = OURS / "layernames.jcd"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.append(model.Object(999, "line", 5, shapes=[Line([(1, -1), (2, -3)], PEN)]))
    drawing.layers[5] = model.Layer(5, Colour(1), "added")
    drawing.objects[0].shapes[0].points[0] = (0, 0)
    after, notes = written(drawing)
    assert not notes
    assert after.settings == before.settings
    first, *others = after.records
    assert first.numbers(4) == (0, 0, *before.records[0].numbers(2, 2))
    line, name = (record for record in others if record not in before.records)
    assert [record for record in others if record in before.records] == before.records[1:]
    assert (line.kind, line.layer, line.numbers(4)) == (LINE, 5, (12, 12, 24, 36))
    # A layer's name is with its number and 2 more.
    assert (name.kind, name.layer, name.text, name.numbers(1)) == (LAYER, 0, b"added", (7,))


def test_what_is_deleted():
    drawing = oldcad.read(FINE / "ell.jcd")
    del drawing.objects[1]
    after, _ = written(drawing)
    assert after.records == Document.parse((FINE / "ell-deleted.jcd").read_bytes()).records


def test_the_working_layer_is_one_that_is_there():
    drawing = oldcad.read(FINE / "line-layer15.jcd")
    drawing.layers = {3: model.Layer(3, Colour(3))}
    drawing.objects[0].layer = 3
    after, _ = written(drawing)
    assert (after.settings.layer, after.records[0].layer) == (3, 3)


def test_shapes():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    after, notes = written(
        made(
            Line(square, PEN, True),
            Arc((1, 2), 3, math.pi / 2, 0, PEN),
            Ellipse((0, 0), (1, 2), 0, 0, math.tau, PEN),
            Ellipse((0, 0), (2, 2), 1, 0, 1, PEN),
            Marker("point", [(5, 6)]),
            Line([(5, 6), (5, 6)], PEN),
        )
    )
    assert not notes
    kinds = [LINE] * 4 + [ARC, ELLIPSE, ARC, POINT, POINT]
    assert [record.kind for record in after.records] == kinds
    assert after.records[3].numbers(4) == (0, -48, 0, 0)
    # One that goes clockwise has its ends the other way round.
    assert after.records[4].doubles(52, 2) == (0, near(math.pi / 2))
    # The longer half of an ellipse is what the file has.
    assert after.records[5].numbers(5) == near((0, -24, 0, 0, 0.5), abs=1e-5)
    assert after.records[6].doubles(52, 2) == near((1, 2))
    assert after.records[7].numbers(2) == (60, -72)


def test_what_there_is_no_shape_for():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    after, notes = written(
        made(
            Ellipse((0, 0), (3, 2), 0, 0, 1, PEN),
            Area([square], Fill(Colour(rgb=(255, 0, 0)))),
            Outline([Line([(0, 0), (1, 0)], PEN), Arc((1, 1), 1, -math.pi / 2, 0, PEN)], PEN, True),
            Marker("cross", [(0, 0)]),
        )
    )
    assert {LINE, ARC} == {record.kind for record in after.records}
    assert {"A curve became short lines", "A filled area became lines", "A mark for the screen was left out"} <= set(
        notes
    )


def test_colours():
    """It has a black background and eight pens."""
    white, black, navy = (255, 255, 255), (0, 0, 0), (0, 0, 128)
    lines = [Line([(0, 0), (1, 1)], Pen(colour=Colour(rgb=rgb))) for rgb in (black, white, navy, (255, 255, 0))]
    after, notes = written(made(*lines))
    # What was black on white is white, and what didn't show is left out.
    assert [tables.rgb(record.colour) for record in after.records] == [white, (0, 0, 255), (255, 255, 0)]
    assert "Something that was the colour of the paper was left out" in notes


def test_styles():
    dashes = (), (5, 2), (0.5, 1), (8, 2, 1, 2), (8, 2, 1, 2, 1, 2)
    lines = [Line([(0, 0), (99, 0)], Pen(dashes=style, on_paper=True)) for style in dashes]
    after, _ = written(made(*lines))
    assert [record.style for record in after.records] == [0, 1, 2, 3, 4]


def test_texts():
    looks = {"height": 2 * tables.CAPITAL, "width": 2 * tables.LETTER, "pen": PEN}
    after, notes = written(
        made(
            Text((10, 10), "One\nTwo", "Arial", line_spacing=1.5, **looks),
            Text((10, 10), "é° 日", "Tahoma", align="right", underlined=True, **looks),
            Text((10, 10), "Up", "ROMANS", angle=math.pi / 2, **looks),
            Text((10, 10), "x" * 2000, "Arial", **looks),
            Text((10, 10), "squeezed", "Arial", length=1, **looks),
        )
    )
    one, two, right, up, *long, small = after.records
    top = 10 + 2 * tables.FONT
    assert [one.text, two.text, right.text, up.text] == [b"One", b"Two", b"\xe9\xb0 ?", b"Up"]
    assert one.numbers(5) == near((120, -12 * top, 24, 0, 0))
    assert two.numbers(2)[1] - one.numbers(2)[1] == near(12 * 1.5 * looks["height"])
    x, _, _, align, under, _, *middle = right.numbers(8)
    assert (align, under, middle) == (1, 1, near([120, -12 * top]))
    assert x == near(120 - 24 * tables.width("é° ?"))
    # The font of another program is Arial here.
    assert (up.font, right.font, up.doubles(52)[0]) == (b"Arial", b"Tahoma", near(90))
    assert up.numbers(2) == near((120 - 24 * tables.FONT, -120))
    assert b"".join(record.text for record in long) == b"x" * 2000
    assert max(len(record.text) for record in long) <= justcad.LIMITS.text
    assert small.numbers(3)[2] == near(12 / tables.width("squeezed"))
    assert "A text is smaller, as the letters are wider" in notes


def test_layers():
    """There are only numbers, but any of them can have a name."""
    lines = [Line([(0, 0), (1, 1)], PEN, layer=number) for number in (3, 700)]
    drawing = made(*lines)
    drawing.layers = {number: model.Layer(number, Colour(rgb=(255, 0, 0)), f"no. {number}") for number in (3, 700)}
    after, _ = written(drawing)
    names = {round(record.numbers(1)[0]) - 2: record.text for record in after.records if record.kind == LAYER}
    layers = [record.layer for record in after.records if record.kind == LINE]
    assert names[3] == b"no. 3" and names[layers[1]] == b"no. 700"
    assert all(tables.rgb(record.colour) == (255, 0, 0) for record in after.records if record.kind == LINE)


def test_units():
    after, _ = written(made(Line([(0, 0), (25.4, 0)], PEN), unit="mm"))
    assert after.records[0].numbers(4) == near((0, 0, 12, 0), abs=1e-5)
    # It writes lengths as metres then.
    assert after.settings.display == b"br"
    assert written(made())[0].settings.display == b""


def test_a_new_drawing_starts_like_one_of_its_own():
    after, notes = written(model.Drawing("test", [], "in", layers={1: model.Layer(1, Colour(3))}))
    assert (after.to_bytes(), notes) == ((FINE / "empty.jcd").read_bytes(), [])


def test_a_changed_dimension():
    drawing = oldcad.read(FINE / "dim-horizontal.jcd")
    (shape,) = drawing.objects[1].shapes
    shape.points = named(tuple(shape.points), [(x + 10, y) for x, y in shape.places])
    shape.text = "ABOUT 10'"
    after, notes = written(drawing)
    before = Document.parse((FINE / "dim-horizontal.jcd").read_bytes())
    moved = [value + 120 * (place % 2 == 0) for place, value in enumerate(before.records[1].numbers(10))]
    assert (after.records[1].kind, after.records[1].text, notes) == (LINEAR, b"ABOUT 10'", [])
    assert after.records[1].numbers(10) == near(moved)


def test_a_dimension_that_was_turned_is_lines():
    drawing = oldcad.read(FINE / "dim-horizontal.jcd")
    drawing.objects[1].place = Place.at((0, 0), angle=1)
    after, _ = written(drawing)
    assert {record.kind for record in after.records} == {LINE, TEXT}


def test_a_dimension_from_another_program():
    after, _ = written(made(Dimension("length", [(0, 0), (1, 0)], text="1")))
    kinds = [record.kind for record in after.records]
    assert set(kinds) == {LINE, TEXT} and kinds.count(TEXT) == 1


def test_an_associate_stays_one():
    drawing = oldcad.read(FINE / "flag.jca")
    drawing.objects.append(model.Object(99, "", 1, shapes=[Arc((0, 0), 5, 0, math.tau, PEN)]))
    after, notes = written(drawing)
    before = Document.parse((FINE / "flag.jca").read_bytes())
    assert (after.kind, after.records[:2], notes) == ("associate", before.records, [])
    assert struct.unpack_from("<H", after.to_bytes(), len(after.to_bytes()) - 6)[0] == CIRCLE + 10
    drawing.layers[1].name = "flags"
    assert "An associate doesn't have names for layers" in written(drawing)[1]


def test_a_hatch_stays_one():
    path = FINE / "arctile.jch"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    (hatch,) = drawing.objects
    hatch.children.append(model.Object(99, "", shapes=[Arc((80, -80), 10, 0, math.tau, PEN)]))
    after, notes = written(drawing)
    assert (after.kind, after.records[:2], notes) == ("hatch", before.records, [])
    assert (after.records[2].kind, after.records[2].size, after.records[2].name) == (
        2,
        before.records[0].size,
        b"ARCTILE",
    )
    # Everything in it has its name and size.
    hatch.name = "OTHER"
    hatch.attributes["tile width"] = model.Attribute(200, "length", "in")
    after, _ = written(drawing)
    assert {(record.name, record.size) for record in after.records} == {(b"OTHER", (2400, 1920))}
    assert after.records[1].numbers(8) == near(before.records[1].numbers(8), abs=0.01)
    assert after.records[1].doubles(44, 2) == near(before.records[1].doubles(44, 2), abs=1e-6)
    hatch.children = []
    assert written(drawing)[0].kind == "drawing"


def test_multiple_lines_stay_them():
    path = FINE / "double.jcm"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    (lines,) = drawing.objects
    lines.children[1].attributes["offset"] = model.Attribute(-5, "length", "in")
    after, notes = written(drawing)
    assert (after.kind, after.records[0], after.records[1].offset, notes) == (
        "multiple lines",
        before.records[0],
        60,
        [],
    )
    drawing.objects.append(model.Object(99, "", 1, shapes=[Line([(0, 0), (1, 1)], PEN)]))
    assert written(drawing)[0].kind == "drawing"


def test_limits():
    with pytest.raises(FormatError, match="too far away"):
        justcad.write(made(Line([(0, 0), (1e10, 0)], PEN)))
    many = Line([(place % 7, place) for place in range(60000)], PEN)
    with pytest.raises(FormatError, match="50000 objects"):
        justcad.write(made(many))


def test_the_original_is_left_alone():
    drawing = oldcad.read(FINE / "everything.jcd")
    changed = replace(drawing, objects=drawing.objects[1:])
    written(changed)
    assert drawing == oldcad.read(FINE / "everything.jcd")


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = justcad.write(sheet(drawn=drawn))
    texts = ["100", "80", "100", "85.2925", "R50", "60.2551°", "about 100", "see note"]
    assert [text for _, text in found(justcad.read(data))] == texts
    assert "A dimension became lines and text" in [note.text for note in notes]  # as it has none for a diameter


DIMENSIONS = sorted(path for path in FINE.glob("dim-*.jcd") if path.stem != "dim-base")


@pytest.mark.parametrize("path", DIMENSIONS, ids=lambda path: path.stem)
def test_dimensions_are_made_again_as_they_were(path):
    original = oldcad.read(path)
    original.source = None
    styles = []
    for item in original.objects:
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                styles.append((shape.style.source.style, shape.places, shape.text))
                shape.style = None
    new = [
        (shape.style.source.style, shape.places, shape.text)
        for item in justcad.read(justcad.write(original)[0]).objects
        for shape in item.shapes
        if isinstance(shape, Dimension)
    ]
    assert len(new) == len(styles) > 0
    for (style, points, text), (before, places, said) in zip(new, styles, strict=True):
        assert (style.arrow, text) == (before.arrow, said)
        assert (style.size, style.height, style.angle) == near((before.size, before.height, before.angle), rel=1e-3)
        assert points[-1] == near(places[-1], abs=0.05)
        assert points[0] == near(places[0], abs=0.01)


def test_a_text_in_its_line_goes_beside_it():
    drawing = oldcad.read(DATA / "felixcad" / "TROUGHCOVER.flx")
    after = justcad.read(justcad.write(drawing)[0])
    for item in after.objects:
        if item.word == "dimension" and item.shapes[0].kind == "linear":
            _, _, a, b, _ = item.shapes[0].places
            (text,) = (shape for shape in item.drawn if isinstance(shape, Text))
            _, across = dimensions.beside(dimensions.middle_of(text), a, b)
            assert abs(across) > text.height / 2
