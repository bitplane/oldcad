"""Drawings that oldcad made or changed, saved for DeltaCad. The rules were found by opening files in the program."""

import math
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import deltacad, svg
from oldcad.formats.deltacad import document as raw
from oldcad.formats.deltacad import tables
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
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
OWN = DATA / "deltacad"
DRAWINGS = sorted(OWN.rglob("*.DC"))
FILES = [*DRAWINGS, *sorted(OWN.rglob("*.SYM"))]
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="mm", symbols=(), **more):
    objects = [model.Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = more.pop("layers", {0: model.Layer(0, Colour(0, (0, 0, 0)), "0", scale=1)})
    return model.Drawing("test", objects, unit, layers=layers, symbols=list(symbols), paper=tables.WHITE, **more)


def again(drawing):
    data, notes = deltacad.write(drawing)
    return deltacad.read(data), [note.text for note in notes]


def written(drawing):
    data, notes = deltacad.write(drawing)
    return raw.parse(data), [note.text for note in notes]


def one(shape, **more):
    [record] = written(made(shape, **more))[0].records
    return record


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem + path.suffix)
def test_an_unchanged_file_is_the_same(path):
    drawing = oldcad.read(path)
    data, notes = deltacad.write(drawing)
    assert data == path.read_bytes() and not notes


def look(record, settings):
    """What matters in a record. The program works out boxes and the widths of texts again."""
    kind, numbers = record.kind, record.numbers
    if kind == raw.TEXT:
        numbers = *numbers[:2], *numbers[4:6], *numbers[8:10]
    elif kind == raw.DIMENSION:
        numbers = numbers[4:]
    elif kind in (raw.ARC, raw.ELLIPTICAL_ARC, raw.TURNED_ELLIPSE):
        # One of them is only what was in memory.
        numbers = numbers[:2] + numbers[3:] if kind == raw.TURNED_ELLIPSE else numbers[:8] + numbers[9:]
    width = record.weight if kind == raw.DIMENSION else abs(settings.thickness[record.weight])
    width = 0 if kind in (raw.TEXT, raw.GROUP, raw.POINT) or record.pattern == tables.FILLED else width
    subtype = record.subtype & 0xE3 if kind == raw.LINE else 0  # and not how steep it is, which can be rounded
    points = [value for point in record.points for value in point]
    return (kind, record.pattern * (kind != raw.POINT), width, subtype, record.colour, record.layer), [
        *numbers,
        *points,
    ]


# These have texts with another place that they're put by, or have wraps that the program put in.
OTHER_WAYS = {"TEXT-ANCHOR-MIDDLE-CENTER", "TEXT-ANCHOR-TOP-RIGHT", "TEXT-JUST-CENTER", "TEXT-JUST-RIGHT"}
OTHER_WAYS |= {"TEXT-JUST-FULL", "TEXT-FONT-SANS-BOLD", "TEXT-FONT-SANS-BOOK", "TEXT-TWO-FONTS", "TEXT-WRAPPED"}
OTHER_WAYS |= {"TEXT-MULTILINE", "TEXT-MULTILINE-CENTER", "TEXT-MULTILINE-SPACING"}
OTHER_WAYS |= {"TEMPLATE-SIZE-A-LANDSCAPE", "TEMPLATE-SIZE-D"}


@pytest.mark.parametrize("path", [path for path in DRAWINGS if path.stem not in OTHER_WAYS], ids=lambda path: path.stem)
def test_a_new_file_has_the_same_records(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = drawing.source
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after, notes = written(drawing)
    assert not notes
    if any(record.kind == raw.POINT and record.colour for record in before.records):
        return  # points don't have a pen
    ours = [record for part in (after, *after.groups) for record in part.records]
    theirs = [record for part in (before, *before.groups) for record in part.records]
    for mine, own in zip(ours, theirs, strict=True):
        if mine.kind == raw.ELLIPSE and own.kind != raw.ELLIPSE:
            continue  # one that turned out to be level
        if mine.kind == raw.TURNED_ELLIPSE:
            assert [abs(value) for value in mine.numbers[3:]] == near(
                [abs(value) for value in own.numbers[3:]], abs=1e-4
            )
            assert mine.numbers[:2] == near(own.numbers[:2], abs=2)
            continue
        (same, numbers), (other, others) = look(mine, after.settings), look(own, before.settings)
        assert same == other and numbers == near(others, abs=2)


def test_a_change_only_changes_that():
    drawing = oldcad.read(OWN / "SHUTTLE.DC")
    before = drawing.source
    [item] = [item for item in drawing.objects if getattr(item.shapes[0], "text", "") == "BOAT SHUTTLE"]
    item.shapes[0].text = "BOAT"
    after, notes = written(drawing)
    assert not notes and after.header == before.header and after.fonts == before.fonts
    changed = [
        place for place, pair in enumerate(zip(after.records, before.records, strict=True)) if pair[0] != pair[1]
    ]
    [place] = changed
    assert after.records[place].text == b"BOAT\0"


def test_a_changed_library_is_still_one():
    drawing = oldcad.read(OWN / "fine" / "TAGGED.SYM")
    before = drawing.source
    symbol = drawing.symbols[0]
    symbol.children.append(model.Object(999, "line", 0, shapes=[Line([(0, 0), (0.5, 0.5)], PEN)]))
    after, _ = written(drawing)
    assert isinstance(after, raw.Library)
    assert [(symbol.section, symbol.name, symbol.base) for symbol in after.symbols] == [
        (symbol.section, symbol.name, symbol.base) for symbol in before.symbols
    ]
    assert after.symbols[1] == before.symbols[1]
    assert len(after.symbols[0].document.records) == len(before.symbols[0].document.records) + 1
    assert after.symbols[0].document.records[-1].box == (0, 5000, 5000, 0)


@pytest.mark.parametrize(
    ("ends", "box", "way"),
    [
        (((0, 0), (2, 0)), (0, 0, 20000, 0), 0),
        (((0, 0), (0, 2)), (0, 20000, 0, 0), 1),
        (((0, 0), (2, 1)), (0, 10000, 20000, 0), 2 | 4 << 2),
        (((2, 0), (0, 1)), (0, 10000, 20000, 0), 3 | 4 << 2),
        (((0, 0), (1, 2)), (0, 20000, 10000, 0), 2 | 4 << 2 | 0x20),
    ],
)
def test_the_way_of_a_line(ends, box, way):
    record = one(Line(list(ends), PEN))
    assert (record.kind, record.box, record.subtype) == (raw.LINE, box, way)


def test_arrowheads():
    """The pattern and the bits both have to say so, or they aren't drawn."""
    for ends, points, pattern, bits in (
        (("arrow", ""), [(0, 0), (2, 1)], tables.ARROW, 0x80),
        (("", "arrow"), [(0, 0), (2, 1)], tables.ARROW, 0x40),
        (("arrow", ""), [(2, 1), (0, 0)], tables.ARROW, 0x40),
        (("arrow", "arrow"), [(0, 0), (2, 1)], tables.TWO_ARROWS, 0xC0),
    ):
        record = one(Line(points, PEN, ends=ends, end_sizes=(4, 4)))
        assert (record.pattern, record.subtype & 0xC0) == (pattern, bits)
    # A line can't have both, so these heads are triangles.
    pen = Pen(dashes=(3, 1), on_paper=True)
    after, _ = written(made(Line([(0, 0), (90, 0)], pen, ends=("arrow", ""), end_sizes=(4, 0))))
    assert [(record.kind, record.pattern) for record in after.records] == [
        (raw.LINE, after.records[0].pattern),
        (raw.POLYGON, tables.FILLED),
    ]
    assert after.records[0].pattern in (tables.HIDDEN, tables.CUTTING, tables.STITCH)


@pytest.mark.parametrize(
    ("degrees", "way"), [(0, 0), (30, 4), (90, 1), (120, 5), (180, 2), (210, 6), (270, 3), (300, 7), (-30, 7)]
)
def test_a_text_says_which_quarter_it_goes_to(degrees, way):
    """The program doesn't draw one that says another."""
    record = one(Text((0, 0), "SLOT", "", 5, 4, math.radians(degrees)))
    assert (record.kind, record.pattern, record.numbers[8]) == (raw.TEXT, way, degrees % 360 * 10)


def test_texts():
    text = Text((10, 20), "caf\u00e9 \u2192", "Helvetica", 5, 4, align="right", bold=True)
    after, notes = written(made(text))
    [record] = after.records
    assert record.text == b"caf\xe9 ?\0" and "DeltaCad 2.4 doesn't have some of the letters" in notes
    assert record.numbers[4:6] == (100000, 200000)
    assert record.numbers[-1] & 6 == 4  # its right end is there
    [font] = after.fonts
    assert (font.name.rstrip(b"\0"), font.weight) == (b"Arial", 700)
    assert record.numbers[9] / 1000 == near(5 / 0.716 / 25.4 * 72, abs=0.01)
    # A wide text has its letters further apart, and a narrow one closer, or is smaller.
    for length, gap in ((100, 1), (20, -1)):
        record = one(Text((0, 0), "A WIDE TEXT", "", 5, 4, length=length))
        assert record.numbers[2] == length * 10000 and record.numbers[6] * gap > 0
    lines = one(Text((0, 0), "ONE\nTWO", "", 5, 4, line_spacing=2))
    assert lines.text == b"ONE\nTWO\0" and lines.numbers[3] == 2 and lines.numbers[-1] & 0x80
    back = oldcad.read(deltacad.write(made(Text((3, 4), "ONE\nTWO", "", 5, 4, line_spacing=2)))[0])
    [found] = back.objects[0].shapes
    assert (found.position, found.line_spacing, found.height) == (near((3, 4)), near(2, abs=1e-3), near(5, abs=1e-3))


def test_changed_lines_stay_as_far_apart():
    for name in ("TEXT-MULTILINE", "TEXT-MULTILINE-SPACING"):
        drawing = oldcad.read(OWN / "fine" / f"{name}.DC")
        [before] = drawing.source.records
        drawing.objects[0].shapes[0].text = "FIRST LINE\nLAST"
        [record] = written(drawing)[0].records
        assert record.text == b"FIRST LINE\nLAST\0" and record.numbers[7] == near(before.numbers[7], abs=1)


def test_dashes_become_the_settings():
    pens = [Pen(dashes=dashes, on_paper=True) for dashes in ((8, 4), (2, 2), (20, 2, 4, 2), (30, 3, 5, 3, 5, 3))]
    after, notes = written(made(*(Line([(0, row), (200, row)], pen) for row, pen in enumerate(pens))))
    assert not notes
    styles = dict(zip(tables.STYLES, after.settings.styles, strict=True))
    found = [tuple(length * 25.4 for length in styles[record.pattern]) for record in after.records]
    assert found == [near(style, abs=0.01) for style in ((8, 4), (2, 2), (4, 2), (5, 3))]
    assert [record.pattern for record in after.records[2:]] == [tables.CENTRE, tables.PHANTOM]
    many = [Pen(dashes=(size, 1), on_paper=True) for size in (1, 3, 9, 27)]
    _, notes = written(made(*(Line([(0, row), (200, row)], pen) for row, pen in enumerate(many))))
    assert "A line has the nearest style there is" in notes


def test_widths_become_the_settings():
    pens = [Pen(width=width, on_paper=True) for width in (0.18, 0.35, 0.7)]
    after, notes = written(made(*(Line([(0, row), (9, row)], pen) for row, pen in enumerate(pens))))
    assert not notes and [record.weight for record in after.records] == [0, 1, 2]
    assert [width * 25.4 for width in after.settings.thickness] == near([0.18, 0.35, 0.7], abs=1e-3)
    pens.append(Pen(width=1.4, on_paper=True))
    _, notes = written(made(*(Line([(0, row), (9, row)], pen) for row, pen in enumerate(pens))))
    assert "A line has the nearest width of the three that there are" in notes


def test_round_things():
    assert one(Arc((5, 5), 3, 0, math.tau, PEN)).box == (20000, 80000, 80000, 20000)
    arc = one(Arc((0, 0), 1, math.pi / 2, 0, PEN))
    assert arc.kind == raw.ARC and arc.numbers == (0, 0, 10000, 0, 0, 10000, 10000, 10000, 0, near(90))
    flat = one(Ellipse((0, 0), (2, 1), math.pi / 2, 0, math.tau, PEN))
    assert (flat.kind, flat.box) == (raw.ELLIPSE, (-10000, 20000, 10000, -20000))
    turned = one(Ellipse((0, 0), (2, 1), math.pi / 6, 0, math.tau, PEN))
    assert turned.kind == raw.TURNED_ELLIPSE and turned.numbers[3:] == (near(0.5), near(math.sqrt(0.75)))
    part = one(Ellipse((0, 0), (2, 1), math.pi / 6, 0, 1, PEN))
    assert part.kind == raw.ELLIPTICAL_ARC and part.numbers[-3:] == (
        near(math.sqrt(0.75)),
        near(-0.5),
        near(180 / math.pi),
    )
    # Part of a circle is only filled to its centre, so this goes straight from one end to the other.
    filled = one(Area([Arc((0, 0), 1, 0, 2, PEN)], Fill()))
    assert (filled.kind, filled.pattern) == (raw.POLYGON, tables.FILLED)


def test_areas_and_curves():
    corners = [(0, 0), (9, 0), (9, 5), (0, 5)]
    after, _ = written(made(Area([corners, [(2, 2), (4, 2), (3, 4)]], Fill(Colour(rgb=(250, 0, 0))), None)))
    assert [(record.kind, record.pattern, record.colour) for record in after.records] == [
        (raw.POLYGON, tables.FILLED, 1)
    ]
    assert one(Area([corners], Fill(), None)).kind == raw.RECTANGLE
    curve = Bezier([(0, 0), (1, 2), (3, 2), (4, 0), (5, -2), (7, -2), (8, 0)], PEN)
    record = one(curve)
    assert record.kind == raw.SPLINE and [(x / 10000, y / 10000) for x, y in record.points] == curve.points
    # The program doesn't fill curves.
    assert one(Area([Bezier([(0, 0), (0, 5), (5, 5), (5, 0)], PEN)], Fill(), None)).kind == raw.POLYGON
    zigzag = [(x, x % 2) for x in range(40)]
    assert one(Line(zigzag, PEN)).kind == raw.SPLINE
    after, notes = written(made(Line(zigzag[:4], PEN)))
    assert [record.kind for record in after.records] == [raw.LINE] * 3
    assert "A line with corners became a line for each side" in notes


def test_groups():
    inner = model.Object(
        50, "symbol", name="Inner", children=[model.Object(51, "", 0, shapes=[Line([(0, 0), (1, 0)], PEN)])]
    )
    outer = model.Object(
        60,
        "symbol",
        name="Outer",
        children=[model.Object(61, "", 0, shapes=[Reference("Inner", Place.at((5, 5)), 50)])],
    )
    places = Place.at((10, 20), (2, 2), math.radians(30)), Place.at((0, 0), (1, 1), 0, True)
    uses = [Reference("Outer", place, 60) for place in places]
    after, notes = written(made(*uses, Reference("Inner", Place.at((0, 0), (2, 1)), 50), symbols=[outer, inner]))
    assert [group.name.rstrip(b"\0") for group in after.groups] == [b"Inner", b"Outer"]  # what's inside comes first
    number = after.groups[1].number
    assert after.records[0].numbers == (number, 100000, 200000, 2, 300000, 0)
    # Upside down here is back to front and half a turn there.
    assert after.records[1].numbers == (number, 0, 0, 1, 1800000, 1)
    # One that's stretched can't be a group.
    assert after.records[2].kind == raw.LINE and "A copy of a symbol became loose shapes" in notes
    whole = model.Object(1, "group", 0, name="G", children=inner.children)
    drawing = made()
    drawing.objects = [whole]
    after, _ = written(drawing)
    assert [record.kind for record in after.records] == [raw.GROUP] and len(after.groups) == 1


def test_layers_and_colours():
    layers = {
        3: model.Layer(3, Colour(rgb=(0, 0, 250)), "Walls and windows of it", True, True, 50),
        7: model.Layer(7, Colour(rgb=(0, 0, 0)), "Off", False, True, 50),
    }
    drawing = made(
        Line([(0, 0), (9, 9)], PEN), Line([(0, 9), (9, 0)], Pen(colour=Colour(rgb=(130, 0, 0)))), layers=layers
    )
    drawing.objects[0].layer, drawing.objects[1].layer = 3, 7
    after, notes = written(drawing)
    assert after.layers[0] == (3, b"Walls and windo\0") and after.layers[1][0] == 7
    assert [(record.layer, record.colour) for record in after.records] == [(3, 4), (7, 6)]
    assert after.settings.shows(3) and not after.settings.shows(7)
    assert after.settings.scale == near(50 * 25.4)
    assert "A layer's name was cut to 15 letters" in notes


@pytest.mark.parametrize(
    ("unit", "end", "size"),
    [("in", 5, 5), ("ft", 5, 60), ("mm", 5, 5), ("cm", 5, 50), ("m", 5, 5000), ("m", 50, 50), ("km", 5, 5000)],
)
def test_units(unit, end, size):
    record = one(Line([(0, 0), (end, 0)], PEN), unit=unit)
    assert record.box[2] == size * 10000


def test_something_too_far_away():
    with pytest.raises(oldcad.FormatError, match="too far"):
        deltacad.write(made(Line([(0, 0), (1e9, 0)], PEN), unit="m"))


def test_dimensions_can_be_moved_and_turned():
    drawing = oldcad.read(OWN / "fine" / "DIM-FEET-INCHES.DC")
    [item] = drawing.objects
    [shape] = item.shapes
    before = item.source
    shape.points = named(tuple(shape.points), [(x + 1, y + 2) for x, y in shape.places])
    [moved] = written(drawing)[0].records
    assert moved.text == before.text and moved.pattern == before.pattern
    assert moved.numbers[4:6] == (10000, 20000) and moved.numbers[-2:] == before.numbers[-2:]
    shape.points = named(tuple(shape.points), [(-y, x) for x, y in shape.places])
    [turned] = written(drawing)[0].records
    assert turned.pattern == 2 and turned.numbers[-2:] == (900000, 1800000)  # it's a sloping one now
    shape.text = "ABOUT 3'"
    assert written(drawing)[0].records[0].text == b"ABOUT 3'\0"


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    after, notes = again(sheet(drawn=drawn))
    texts = ["100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100", "see note"]
    assert [text for _, text in found(after)] == texts
    assert "A dimension became lines and text" not in notes


@pytest.mark.parametrize(
    "path",
    [OWN / f"{name}.DC" for name in ("DIM", "DIMANGLE", "DIMPOLAR", "DIMSLOPE", "DIMVERT", "PLATE", "SHUTTLE")],
    ids=lambda path: path.stem,
)
def test_dimensions_are_made_again_as_they_were(path):
    """Without what only this program has, so that it's all from the points and the picture."""
    original = oldcad.read(path)
    original.source = None
    styles = []
    for item in original.objects:
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                styles.append(shape.style.source.style)
                shape.style = None
    after, _ = again(original)
    new = [shape.style.source.style for item in after.objects for shape in item.shapes if isinstance(shape, Dimension)]
    assert len(new) == len(styles)
    for style, old in zip(new, styles, strict=True):
        assert (style.text, style.flags) == (old.text, old.flags)
        assert style.size == near(old.size, rel=1e-3)
        assert style.angles == near(old.angles, abs=0.1)
        assert style.points[2] == near(old.points[2], abs=0.02)


def test_the_lengths_of_dimensions_are_those_that_most_have():
    settings = written(sheet(size=6))[0].settings
    inch = settings.scale
    assert (settings.arrow * inch, settings.after * inch, settings.ratio) == near((6, 3, 2.5), abs=0.01)


def test_a_dimension_with_other_arrows_becomes_lines():
    drawing = sheet("level", "upright", "aligned")
    big = sheet("turned", size=18)
    for item in big.objects:
        drawing.add(*item.shapes, layer=0, drawn=item.drawn)
    after, notes = again(drawing)
    assert [text for _, text in found(after)] == ["100", "80", "100"]
    assert "A dimension became lines and text" in notes


def test_dimensions_in_a_view_with_a_scale():
    settings = written(oldcad.read(DATA / "x-cad-designer" / "written" / "everything.xdr"))[0].settings
    assert settings.arrow * 25.4 == near(28.5714 / 20, abs=0.01)


def test_a_dimension_with_nowhere_for_its_text_becomes_lines():
    drawing = sheet("level", drawn=False)
    drawing.objects[1].shapes[0].text = "a text that is longer than all of its line and has no room there"
    _, notes = again(drawing)
    assert "A dimension became lines and text" in notes


OTHERS = [
    "xcad/windpump.xdr",
    "xcad/dimensions.xdr",
    "xcad/symbols.xdr",
    "drafix-atari/GUARD.DWG",
    "felixcad/annotated.flx",
    "power-cadd/HGWHEEL.DWG",
    "draftchoice/testsheet.dch",
    "allycad/BUSLOOP.DRG",
]


@pytest.mark.parametrize("name", OTHERS)
def test_drawings_from_other_programs(name):
    """DeltaCad opened these and saved the same records again."""
    data, _ = deltacad.write(oldcad.read(DATA / name))
    back = oldcad.read(data)
    assert back.objects and oldcad.identify(data) == [oldcad.FORMATS["deltacad"]]
    assert back.source.to_bytes() == data
    svg.write(back)


def test_a_big_drawing_takes_no_more_than_it_should():
    points = [(math.cos(place / 500) * place, math.sin(place / 500) * place) for place in range(60000)]
    drawing = made(Line(points, PEN), Area([points[:50000]], Fill(), None))
    tracemalloc.start()
    data, _ = deltacad.write(drawing)
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert len(data) < 4e6 and most < 3e8


def test_an_empty_drawing_and_points():
    after, _ = written(made())
    assert not after.records and after.layers and after.fonts and after.regions
    record = one(Marker("point", [(1, 2)]))
    assert (record.kind, record.box) == (raw.POINT, (10000, 20000, 10000, 20000))
