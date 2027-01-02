"""Drawings that oldcad made or changed, saved for Malz++Kassner CAD. The program opened files like these."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import malzkassner
from oldcad.formats.malzkassner import document as raw
from oldcad.formats.malzkassner import tables
from oldcad.formats.malzkassner.document import Document, Parts
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import raster
from tests.dimension_sheet import found, sheet
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "malz-kassner-cad-45"
DRAWINGS = sorted(OURS.rglob("*.t4g"))
PEN = Pen(width=0.5, on_paper=True)
RED, GREEN = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 255, 0))
near = pytest.approx


def made(*shapes, **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    more.setdefault("sheets", [model.Sheet("", (210, 297), "mm")])
    return model.Drawing("test", objects, more.pop("unit", "mm"), (255, 255, 255), **more)


def written(drawing):
    data, notes = malzkassner.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["malzkassner"]]
    return Document.parse(data), [note.text for note in notes]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def numbers(row):
    """A row with its numbers as numbers, where 0 is often left out."""
    found = []
    for field in row:
        try:
            found.append(raw.number(field))
        except FormatError:
            found.append(field)
    return found


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_records(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    before = Document.parse(path.read_bytes())
    after, notes = written(forgotten(path))
    assert not notes
    assert after.rows("PAGE") == before.rows("PAGE")
    for section in raw.BLOCKS, raw.OBJECTS:
        for one, other in zip(after.records(section), before.records(section), strict=True):
            members = zip([one, *one.members], [other, *other.members], strict=True)
            for mine, theirs in members:
                _same(mine, theirs)


def _same(mine, theirs):
    # A hatched area is also only lines, and a segment or a sector is an area like any other.
    others = {"CircSec": "Surface", "CircSegm": "Surface"}
    assert mine.kind == others.get(theirs.kind, theirs.kind)
    if theirs.kind in others or theirs.kind in (raw.INSERT, raw.BLOCK):
        return
    one, other = Parts(mine.rows), Parts(theirs.rows)
    assert (one.layer, one.texts, one.ways) == (other.layer, other.texts, other.ways)
    if theirs.kind.startswith("Dim"):
        return
    if theirs.kind in ("Ellipse", "ElliArc"):
        assert one.points[0] == near(other.points[0], abs=1e-6)
        return
    if theirs.kind in ("Circle", "CircArc"):
        assert one.points[0] == near(other.points[0], abs=1e-6)
        assert math.dist(*one.points[:2]) == near(math.dist(*other.points[:2]))
        return
    if theirs.kind == "StdText":
        assert numbers(one.style[9:]) == near(numbers(other.style[9:]), abs=1e-6)
    assert [tag for tag, _ in one.tagged] == [tag for tag, _ in other.tagged]
    assert [value for point in one.points for value in point] == near(
        [value for point in other.points for value in point], abs=1e-6
    )
    assert [value for bend in one.bends for value in bend] == near([value for bend in other.bends for value in bend])


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_looks_the_same(path):
    drawing = forgotten(path)
    before, after = (
        raster.draw(one, (400, 400))[0].convert("L") for one in (drawing, oldcad.read(malzkassner.write(drawing)[0]))
    )
    assert before.size == after.size
    assert wrong_pixels(before, after) == 0


def test_only_what_changed_is_different():
    path = OURS / "21-block.t4g"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.append(model.Object(999, "line", 1, shapes=[Line([(1, 1), (2, 3)], PEN)]))
    after, notes = written(drawing)
    assert not notes
    assert [section.name for section in after.sections] == [section.name for section in before.sections]
    for one, other in zip(after.sections, before.sections, strict=True):
        if one.name != raw.OBJECTS:
            assert one.written() == other.written()
    objects = after.records(raw.OBJECTS)
    assert objects[:-1] == before.records(raw.OBJECTS)
    assert Parts(objects[-1].rows).points == [near((-104, -147.5)), near((-103, -145.5))]


def test_a_new_symbol():
    path = OURS / "21-block.t4g"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    line = model.Object(1000, "", None, shapes=[Line([(0, 0), (2, 0)], PEN)])
    drawing.symbols.append(model.Object(999, "symbol", name="Neu", children=[line]))
    after, notes = written(drawing)
    assert not notes
    *old, new = after.records(raw.BLOCKS)
    assert old == before.records(raw.BLOCKS)
    assert (raw.letters(new.rows[0][11]), [record.kind for record in new.members]) == ("Neu", ["Line"])
    assert after.records(raw.OBJECTS) == before.records(raw.OBJECTS)


def test_an_older_file_becomes_a_new_one():
    """The program doesn't want the objects of version 4.5 in a file from version 4."""
    data = (OURS / "fine" / "line.t4g").read_bytes()
    drawing = oldcad.read(data.replace(raw.STARTS[0], raw.STARTS[-1]))
    assert malzkassner.write(drawing)[0].startswith(raw.STARTS[-1])
    drawing.objects.append(model.Object(999, "line", 1, shapes=[Line([(1, 1), (2, 3)], PEN)]))
    assert written(drawing)[0].head.startswith(raw.HEADS[0])


def test_a_changed_layer():
    path = OURS / "20-two-layers.t4g"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    number = drawing.objects[-1].layer
    drawing.layers[number] = model.Layer(number, Colour(rgb=(0, 0, 0)), "Näu", visible=False, scale=1)
    drawing.layers[50] = model.Layer(50, Colour(rgb=(0, 0, 0)), "More", scale=1)
    after, notes = written(drawing)
    assert not notes
    rows, old = after.rows("LAYER"), before.rows("LAYER")
    assert (len(rows), raw.whole(rows[0][0])) == (len(old) + 1, len(rows) - 1)
    assert [row for row in rows[1:-1] if raw.whole(row[1]) != number] == [
        row for row in old[1:] if raw.whole(row[1]) != number
    ]
    again = oldcad.read(after.to_bytes())
    assert (again.layers[number].name, again.layers[number].visible) == ("Näu", False)
    assert again.layers[50].name == "More"
    assert after.records(raw.OBJECTS) == before.records(raw.OBJECTS)


def test_shapes():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    after, notes = written(
        made(
            Line(square[:2], PEN),
            Line(square, PEN),
            Line(square, PEN, True),
            Arc((1, 2), 3, 0, math.tau, PEN),
            Arc((1, 2), 3, math.pi / 2, 0, PEN),
            Ellipse((0, 0), (1, 2), 0.5, 0, math.tau, PEN),
            Bezier([(0, 0), (1, 1), (2, 1), (3, 0)], PEN),
            Outline([Line([(0, 0), (4, 0)], PEN), Arc((2, 0), 2, 0, math.pi, PEN)], PEN, closed=True),
            Area([square, Arc((2, 2), 1, 0, math.tau, PEN)], Fill(RED)),
            Marker("point", [(5, 6)]),
            Marker("guide line", [(5, 6), (7, 8)]),
        )
    )
    assert not notes
    records = after.records(raw.OBJECTS)
    kinds = "Line Curve Surface Circle CircArc Ellipse Curve Surface Surface Mark GeoLine"
    assert [record.kind for record in records] == kinds.split()
    # From here on, places are from the middle of the sheet.
    parts = [Parts(record.rows) for record in records]
    assert parts[0].points == [near((-105, -148.5)), near((-101, -148.5))]
    assert parts[4].points[2:] == [near((-104, -143.5)), near((-101, -146.5))]
    assert parts[4].ways == [-1]
    assert [tag for tag, _ in parts[6].tagged] == [1, 7, 8, 2]
    assert parts[7].bends == [(1, 0)]
    look = parts[8].look
    assert (raw.whole(look[2]), raw.colour(look[3])) == (tables.FILLED, (255, 0, 0))
    assert [tag for tag, _ in parts[8].tagged].count(tables.START) == 2
    # The program keeps the number of its kind in each object too.
    assert [raw.whole(record.rows[0][11]) for record in records] == [tables.NUMBERS[record.kind] for record in records]


def test_dashes():
    """They're in hundredths of the width, and of 0.1 mm for a thin line."""
    pens = [Pen(width=width, dashes=(3, 1), on_paper=True) for width in (0.5, 0, 0.5)]
    after, notes = written(made(*(Line([(0, 0), (99, 0)], pen) for pen in pens)))
    assert not notes
    assert [row[2:] for row in after.rows("LINE")[1:]] == [["1", "", "600", "200"], ["1", "", "3000", "1000"]]
    assert [raw.whole(record.rows[0][8]) for record in after.records(raw.OBJECTS)] == [1, 2, 1]
    drawing = oldcad.read(OURS / "fine" / "lstyle5.t4g")
    drawing.objects.append(model.Object(99, "", 1, shapes=[Line([(0, 0), (9, 0)], pens[0])]))
    drawing.objects.append(model.Object(100, "", 1, shapes=[Line([(0, 0), (9, 0)], drawing.objects[0].shapes[0].pen)]))
    data, _ = malzkassner.write(drawing)
    again = oldcad.read(data)
    found = [item.shapes[0].pen.dashes for item in again.objects]
    assert found[1] == near((3, 1))
    assert found[2] == near(found[0])


def test_line_ends():
    """The program's arrowheads are as big as the line is wide, so others are drawn."""
    size = 10 * PEN.width
    after, _ = written(
        made(
            Line([(0, 0), (90, 0)], PEN, ends=("arrow", ""), end_sizes=(size, 0)),
            Arc((50, 50), 40, 0, 2, PEN, ends=("", "arrow"), end_sizes=(0, size)),
            Line([(0, 0), (90, 0)], PEN, ends=("arrow", ""), end_sizes=(2 * size, 0)),
        )
    )
    line, arc, *others = after.records(raw.OBJECTS)
    assert (line.kind, Parts(line.rows).row(tables.ARROWS)[4:8]) == ("LineStr", ["1", "", "", ""])
    assert (arc.kind, Parts(arc.rows).row(tables.ARROWS)[4:8]) == ("LineCurved", ["", "", "1", ""])
    assert [record.kind for record in others] == ["Line", "Surface"]


def test_texts():
    size = {"height": 5 * tables.CAPITAL, "width": 5 * tables.LETTER, "pen": Pen(colour=RED)}
    after, notes = written(
        made(
            Text((105, 148.5), 'a;b|"c"\\,€\nd', "Arial", **size, align="right", underlined=True, bold=True),
            Text((105, 148.5), "x", "Arial", **size, angle=math.pi / 2, mirrored=True),
            Text((105, 148.5), "wide", "Arial", 5, 5, underlined=True),
        )
    )
    assert not notes
    one, two, line, wide = after.records(raw.OBJECTS)
    parts = Parts(one.rows)
    assert parts.texts == [f'a;b|"c"\\,€{raw.NEW_LINE}d']
    assert parts.font == ["1", "2", "700", '"Arial"']
    assert numbers(parts.style[9:15]) == near([5, 0, 0, 5, 0, 0])
    assert numbers(parts.style[15:])[3] == 2
    assert raw.colour(parts.style[3]) == (255, 0, 0)
    assert numbers(Parts(two.rows).style[9:15]) == near([0, 5, 5, 0, 0, 0], abs=1e-9)
    # The program doesn't underline letters that are stretched.
    assert (line.kind, Parts(wide.rows).font[1]) == ("Line", "")


def test_symbols():
    by_copy = Pen(width=0.5, on_paper=True, colour=Colour(by="symbol"))
    by_layer = Pen(width=0.5, on_paper=True, colour=Colour(by="layer"))
    drawing = made(
        Reference("", Place.at((50, 60), (2, 2), math.pi / 2), 11, RED),
        Reference("", Place.at((9, 9), (1, 1)), 12, RED),
        layers={1: model.Layer(1, GREEN, "Green")},
    )
    inner = model.Object(13, "", None, shapes=[Line([(0, 0), (1, 0)], by_copy)])
    plain = model.Object(14, "", None, shapes=[Line([(0, 0), (1, 0)], by_layer)])
    drawing.symbols = [
        model.Object(11, "symbol", name='A "door"', children=[inner]),
        model.Object(12, "symbol", name='A "door"', children=[plain]),
    ]
    after, notes = written(drawing)
    assert not notes
    names = [raw.letters(block.rows[0][11]) for block in after.records(raw.BLOCKS)]
    assert names == ['A "door"', 'A "door"-2']
    first, second = (copy.rows[0] for copy in after.records(raw.OBJECTS))
    assert [raw.letters(row[12]) for row in (first, second)] == names
    assert numbers(first[13:19]) == near([0, 2, -2, 0, -55, -88.5], abs=1e-9)
    # Both say it, but one has the colour of its layer.
    assert [raw.colour(row[6]) for row in (first, second)] == [(255, 0, 0), (0, 255, 0)]
    again = oldcad.read(after.to_bytes())
    assert [found.shape.pen.colour.rgb for found in again.walk()] == [(255, 0, 0), (0, 255, 0)]


def test_dimensions():
    roles = "first", "second", "line"
    after, _ = written(
        made(
            Dimension("aligned", named(roles, [(0, 0), (40, 0), (0, 9)]), text="40"),
            Dimension("aligned", named(roles, [(0, 0), (40, 0), (0, 9)]), text="about 40 mm"),
            Dimension("aligned", named(roles, [(0, 0), (40, 0), (0, 9)]), text="a door"),
            Dimension("radius", named(("centre", "edge"), [(50, 50), (60, 50)]), 10, "R 10"),
        )
    )
    records = after.records(raw.OBJECTS)
    assert [record.kind for record in records] == ["DimDist"] * 3 + ["DimRad"]
    texts = [Parts(record.rows).texts[:3] for record in records]
    assert texts == [["", "40", ""], ["about ", "40", " mm"], ["", "a door", ""], ["R ", "10", ""]]
    # Whether the program works out the number itself, which is only right if it's there.
    assert [raw.whole(Parts(record.rows).style[15]) for record in records] == [1, 1, 0, 1]


def test_dimensions_of_other_programs():
    """They only stay dimensions if this program draws them in about the same way."""
    drawing = oldcad.read(DATA / "technobox-cad4-win" / "DIMS.TCD")
    after, notes = written(drawing)
    kinds = [record.kind for record in after.records(raw.OBJECTS)]
    assert sum(kind.startswith("Dim") for kind in kinds) >= 7
    assert "A dimension became lines and text" in notes


def test_a_unit_and_a_scale():
    drawing = made(Line([(1, 2), (3, 2)], PEN), unit="m", layers={1: model.Layer(1, RED, "One", scale=50)})
    after, notes = written(drawing)
    assert not notes
    row = after.rows("SYSTEM")[1]
    assert (raw.number(row[4]), raw.whole(row[9])) == (0.02, 4)
    assert Parts(after.records(raw.OBJECTS)[0].rows).points == [near((-85, -108.5)), near((-45, -108.5))]
    again = oldcad.read(after.to_bytes())
    assert (again.unit, again.objects[0].shapes[0].points[0]) == ("m", near((1, 2)))
    assert again.layers[1].scale == near(50)


def test_a_sheet_that_fits():
    after, _ = written(made(Line([(1000, 1000), (3000, 1000)], PEN), sheets=[]))
    assert after.rows("PAGE")[0] == ["1", "2", "297", "210"]
    points = Parts(after.records(raw.OBJECTS)[0].rows).points
    assert points == [near((-100, 0), abs=1e-6), near((100, 0), abs=1e-6)]


def test_a_sheet_that_fits_in_metres():
    after, _ = written(made(Line([(1, 1), (21, 1)], PEN), sheets=[], unit="m"))
    assert after.rows("PAGE")[0] == ["1", "2", "297", "210"]
    points = Parts(after.records(raw.OBJECTS)[0].rows).points
    assert points == [near((-100, 0), abs=1e-6), near((100, 0), abs=1e-6)]


def test_white_lines():
    """Its paper is always white."""
    drawing = made(Line([(0, 0), (9, 9)], Pen(colour=Colour(rgb=(255, 255, 255)))))
    drawing.paper = (0, 0, 0)
    after, notes = written(drawing)
    assert raw.colour(after.records(raw.OBJECTS)[0].rows[0][6]) == (0, 0, 0)
    assert notes == ["Something has another colour, because the paper does"]


def test_limits():
    after, notes = written(made(layers={1: model.Layer(1, RED, "x" * 99)}))
    assert raw.letters(after.rows("LAYER")[1][0]) == "x" * 63
    assert notes == ["A layer's name was cut to 63 letters"]
    zigzag = [(number / 100, number % 2) for number in range(7000)]
    after, notes = written(made(Line(zigzag, PEN), Area([[*zigzag, (0, 99)]], Fill(RED))))
    assert max(len(Parts(record.rows).points) for record in after.records(raw.OBJECTS)) <= 3000
    assert len(notes) == 2
    with pytest.raises(FormatError, match="too far away"):
        malzkassner.write(made(Line([(0, 0), (1e10, 0)], PEN)))


def test_the_original_is_left_alone():
    path = OURS / "rocking7.t4g"
    drawing, before = oldcad.read(path), oldcad.read(path)
    for one in drawing, before:
        one.objects.pop()
    written(drawing)
    assert drawing == before


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    """Its own only go along what they measure, so the rest of a line up to a level one is left over."""
    after = oldcad.FORMATS["malzkassner"].write(sheet(drawn=drawn))[0]
    sizes = [size for size, _ in found(oldcad.FORMATS["malzkassner"].read(after))]
    assert sizes == ["100", "80", "100", "85.29", "R50", "Ø100", "60.26°", "100", "100"]
