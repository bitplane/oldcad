"""Files that oldcad made or changed for VersaCAD. What's in them was tried in the program itself."""

import copy
import math
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import versacadmac
from oldcad.formats.versacadmac.document import ANGULAR, LINE, LINEAR, PLACED, POLYGON, RECTANGLE, ROUND, TEXT, Document
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Line,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared.dimensions import towards
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
HERE = DATA / "versacad-mac"
FINE = HERE / "fine"
FILES = [path for path in sorted(HERE.rglob("*.vcad*")) if path.suffix != ".png"]
DRAWINGS = [path for path in FILES if path.suffix == ".vcad"]
PEN = Pen(colour=Colour(255, (0, 0, 0)))
RED = Pen(colour=Colour(rgb=(255, 0, 0)))
near = pytest.approx


def made(*shapes, unit="mm", symbols=(), **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, symbols=list(symbols), **more)


def written(drawing):
    data, notes = versacadmac.write(drawing)
    return versacadmac.read(data), [note.text for note in notes]


def symbol(number, *shapes, layer=None, name="part"):
    children = [model.Object(number + place, "", layer, shapes=[shape]) for place, shape in enumerate(shapes, 1)]
    return model.Object(number, "symbol", name=name, children=children)


def seen(drawing):
    return [(type(found.shape).__name__, found.layer, found.place, found.shape) for found in drawing.walk()]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_the_same_bytes(path):
    data = path.read_bytes()
    drawing = oldcad.read(path)
    assert versacadmac.write(drawing) == (data, [])
    # That isn't only a copy, as putting the parts together again gives the same.
    whole = drawing.source.file.data
    if path.name.startswith("import-from-dxf"):
        whole = whole[: len(drawing.source.to_bytes())]  # the program left some of an older drawing after it
        whole = whole[:8] + drawing.source.to_bytes()[8:12] + whole[12:]
    assert drawing.source.to_bytes() == whole


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_only_what_changed_is_different(path):
    drawing = oldcad.read(path)
    before = copy.deepcopy(drawing.source)
    drawing.objects.append(model.Object(9999, "", min(drawing.layers, default=1), shapes=[Line([(0, 0), (5, 5)], PEN)]))
    data, notes = versacadmac.write(drawing)
    after = Document.parse(data)
    assert not notes
    assert after.head[14:] == before.head[14:]
    count = len(before.records)
    assert [record.to_bytes()[:0x7C] for record in after.records[:count] if record.shown] == [
        record.to_bytes()[:0x7C] for record in before.records if record.shown
    ]
    (new,) = after.records[count:]
    assert (new.kind, new.place, new.reals(0x50, 2)) == (LINE, (0, 0), (5, 5))
    assert [part.name for part in after.symbols] == [part.name for part in before.symbols]
    assert seen(versacadmac.read(data)) == seen(drawing)


@pytest.mark.parametrize(
    "name", ["rectangle", "polygon6", "ellipse-30deg", "arc-cw", "bezier-2control", "text-40chars"]
)
def test_a_new_file_has_the_same_objects(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(FINE / f"{name}.vcad")
    (before,) = drawing.source.records
    drawing.source = drawing.objects[0].source = None
    data, notes = versacadmac.write(drawing)
    (after,) = Document.parse(data).records
    assert not notes
    assert after.data[:0x2C] == before.data[:0x2C]
    assert after.data[0x4E:0x50] == before.data[0x4E:0x50]
    count = {TEXT: 2, ROUND: 4}.get(after.kind, 6)
    assert after.reals(0x50, count) == near(before.reals(0x50, count), abs=1e-9)
    assert after.text == before.text or after.kind != TEXT


def test_shapes():
    box = [(1, 1), (3, 2), (2, 4), (0, 3)]
    ring = [(math.cos(side * math.tau / 7), math.sin(side * math.tau / 7)) for side in range(7)]
    after, notes = written(
        made(
            Line(box, RED, True),
            Line(ring, PEN, True),
            Line([(0, 0), (4, 0), (4, 9)], PEN, ends=("arrow", "arrow")),
            Ellipse((5, 5), (4, 2), 0.5, 2, 1, PEN),
            Arc((0, 0), 3, 0, math.tau, PEN),
            Bezier([(0, 0), (1, 2), (3, 2), (4, 0), (5, -2), (6, 0), (7, 0)], PEN),
            Marker("point", [(8, 8)]),
        )
    )
    records = after.source.records
    assert [record.kind for record in records] == [RECTANGLE, ROUND, LINE, LINE, ROUND, ROUND, 6, 6, 7]
    assert notes == ["A line with corners became separate lines"]
    assert after.objects[0].shapes[0].points == [near(corner) for corner in box]
    assert after.objects[0].shapes[0].pen.colour.rgb == (255, 0, 0)
    assert records[1].number(0x72) & POLYGON
    # The program only draws one at the end of a line, so the first goes the other way.
    assert [item.shapes[0].points[1] for item in after.objects[2:4]] == [(0, 0), (4, 9)]
    assert all(item.shapes[0].ends == ("", "arrow") for item in after.objects[2:4])
    curve = after.objects[4].shapes[0]
    assert (curve.start, curve.end) == near((2, 1)) and curve.angle == 0.5


def test_widths_and_dashes():
    """Every width is some steps of one size, which is in the drawing and not on paper."""
    wide = [Line([(0, y), (100, y)], Pen(width=y, colour=PEN.colour)) for y in (0.7, 1.4, 2.1)]
    dashed = Line([(0, 9), (100, 9)], Pen(dashes=(5, 5), colour=PEN.colour))
    after, notes = written(made(*wide, dashed))
    assert not notes
    assert [item.shapes[0].pen.width for item in after.objects] == near([0.7, 1.4, 2.1, 0])
    assert after.objects[3].shapes[0].pen.dashes == near((5, 5))
    paper = Pen(width=0.5, on_paper=True, colour=PEN.colour)
    layers = {1: model.Layer(1, PEN.colour, scale=20)}
    after, _ = written(made(Line([(0, 0), (900, 0)], paper), layers=layers))
    assert after.objects[0].shapes[0].pen.width == near(10)


def test_texts():
    long = "0123456789" * 13
    after, notes = written(
        made(
            Text((0, 0), "Twenty nine letters exactly!!", "VersaCAD Round", 5, 4, pen=PEN),
            Text((0, 9), long, "Helvetica", 5, 4, letter_spacing=0.5, pen=PEN),
            Text((0, 20), "Ä", "VersaCAD Stick", 5, 4, 2.5, mirrored=True, pen=PEN),
        )
    )
    shapes = [item.shapes[0] for item in after.objects]
    assert [shape.text for shape in shapes] == ["Twenty nine letters exactly!!", long[:124], long[124:], "Ä"]
    assert shapes[0].font == "VersaCAD Round"
    assert shapes[2].position == near((124 * 6, 9))
    assert (shapes[3].mirrored, shapes[3].angle) == (True, 2.5)
    assert any("cut up" in note for note in notes) and any("plain font" in note for note in notes)


def test_symbols():
    """Their corner has to be at 0, and there can't be one inside another."""
    inner = symbol(100, Line([(5, 5), (9, 5)], PEN), name="inner")
    outer = symbol(200, Line([(2, 3), (12, 3)], PEN), Reference("inner", Place.at((1, 1)), 100), name="a long name")
    copies = Reference("a", Place.at((50, 50), (2, 2), 0.5), 200), Reference("a", Place.at((90, 50), (1, -1)), 200)
    before = made(*copies, symbols=[inner, outer])
    after, notes = written(before)
    assert [record.kind for record in after.source.records] == [PLACED, PLACED]
    assert [part.name for part in after.source.symbols] == ["inner", "a long n"]
    assert "A copy of a symbol became loose shapes" in notes
    assert after.source.symbols[1].records[0].place == (0, 0)

    def ends(drawing):
        places = [found.place.point(point) for found in drawing.walk() for point in found.shape.points]
        return [near(point[:2], abs=1e-9) for point in places]

    assert [point[:2] for found in before.walk() for point in map(found.place.point, found.shape.points)] == ends(after)


def test_a_copy_gives_its_look():
    whole = symbol(100, Line([(0, 0), (9, 5)], Pen(colour=Colour(by="symbol"))))
    use = Reference("part", Place(), 100, Colour(rgb=(255, 0, 0)))
    layers = {3: model.Layer(3, PEN.colour), 4: model.Layer(4, PEN.colour, visible=False)}
    drawing = made(use, use, symbols=[whole], layers=layers)
    drawing.objects[0].layer, drawing.objects[1].layer = 3, 4
    after, notes = written(drawing)
    assert not [note for note in notes if "name" not in note]
    assert [found.layer for found in after.walk(hidden=True)] == [3, 4]
    assert all(found.shape.pen.colour.rgb == (255, 0, 0) for found in after.walk(hidden=True))
    assert [after.layers[number].visible for number in (3, 4)] == [True, False]


def test_a_copy_of_a_symbol_can_be_moved():
    drawing = oldcad.read(FINE / "symbol-attributes.vcad")
    (item,) = drawing.objects
    item.shapes[0].place = Place.at((10, 20))
    after, notes = written(drawing)
    assert not notes
    assert after.objects[0].shapes[0].place.origin[:2] == (10, 20)
    (found,) = after.walk()
    assert (found.layer, found.shape.pen.colour.number) == (2, 35)


def test_a_changed_library():
    drawing = oldcad.read(FINE / "library.vcadlib")
    drawing.symbols[0].children[0].shapes[0] = Line([(0, 0), (7, 0)], PEN)
    drawing.symbols.append(symbol(900, Arc((5, 5), 5, 0, math.tau, PEN), name="ring"))
    data, _ = versacadmac.write(drawing)
    after = versacadmac.read(data)
    assert after.source.library
    assert [(part.name, part.cell) for part in after.source.symbols] == [("rect-sma", 0), ("chamfer1", 1), ("ring", 2)]
    assert after.symbols[0].children[0].shapes[0].points == [(0, 0), (7, 0)]
    before = Document.parse((FINE / "library.vcadlib").read_bytes())
    assert after.source.symbols[1].records == before.symbols[1].records
    assert (before.slots, after.source.slots) == (2, 3)


@pytest.mark.parametrize("name", ["clariscad", "dxf", "felixcad", "minicad", "xcad"])
def test_drawings_from_other_programs(name):
    folder = {"clariscad": "claris-cad", "xcad": "xcad-2000"}.get(name, name)
    paths = [path for path in sorted((DATA / folder).glob("*")) if path.is_file() and path.stat().st_size < 60000]
    drawings = []
    for path in paths:
        try:
            drawings.append(oldcad.read(path))
        except oldcad.FormatError:
            continue
    for drawing in drawings[:12]:
        data, _ = versacadmac.write(drawing)
        assert versacadmac.accepts(data) and versacadmac.accepts(data[:16])
        after = versacadmac.read(data)
        assert not after.problem
        assert after.source.to_bytes() == after.source.file.data


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    after, notes = written(sheet(drawn=drawn))
    assert notes.count("A dimension became lines and text") == 1  # of both circles
    assert found(after) == [
        *(("100", "100"), ("80", "80"), ("100", "100"), ("85.29", "85.2925")),
        *(("60.26°", "60.2551"), ("100", "about 100"), ("100", "see note")),
    ]
    kinds = [record.kind for record in after.source.records]
    assert kinds.count(LINEAR) == 6 and kinds.count(ANGULAR) == 1
    # The number is always right after the lines.
    assert all(kinds[place + 1] == TEXT for place, kind in enumerate(kinds) if kind in (LINEAR, ANGULAR))


@pytest.mark.parametrize("path", sorted(FINE.glob("dim-*.vcad")), ids=lambda path: path.stem)
def test_its_own_dimensions_made_again(path):
    """One that has only what any other program's has comes back with the same numbers in its record."""
    before = versacadmac.read(path.read_bytes())
    again = versacadmac.read(path.read_bytes())
    again.source = None
    for item in again.objects:
        item.source = None
    after, _ = written(again)
    pairs = [
        pair
        for pair in zip(before.source.records, after.source.records, strict=True)
        if pair[0].kind in (LINEAR, ANGULAR) and pair[0].kind == pair[1].kind
    ]
    assert len(pairs) == sum(isinstance(shape, Dimension) for item in before.objects for shape in item.shapes)
    for old, new in pairs:
        assert old.place == near(new.place)
        if old.kind == LINEAR:
            assert old.reals(0x50, 3) == near(new.reals(0x50, 3), abs=1e-6)
            assert old.number(0x78) & 0x3CC == new.number(0x78) & 0x3CC  # its ends
        else:
            # The lines along its sides can have no length, and then ours aren't there.
            assert old.reals(0x60, 2) == near(new.reals(0x60, 2), abs=1e-6)
            assert old.number(0x7C) & ~3 == new.number(0x7C) & ~3
            assert old.reals(0x70, 1, "f") == near(new.reals(0x70, 1, "f"))


@pytest.mark.parametrize("start, end, sides", [(40, 110, 0), (120, 390, 20), (200, 290, 60)])
def test_an_angle_that_starts_anywhere(start, end, sides):
    """The program was seen to go by the turn of the record. All of its own samples start at 0."""
    ways = [math.radians(way) for way in (start, end, (start + end) / 2)]
    ends = [towards((5, 7), way, 40) for way in ways]
    shape = Dimension("angle", named(("corner", "first", "second", "line"), [(5, 7), *ends]), pen=PEN)
    lines = [Line([towards((5, 7), way, sides), tip], PEN) for way, tip in zip(ways, ends[:2], strict=False)]
    text = Text(ends[2], "x", "", 4, 4, align="centre", length=4, pen=PEN)
    arc = Arc((5, 7), 40, *ways[:2], PEN)
    drawing = made(shape)
    drawing.objects[0].drawn = [arc, text, *(lines if sides else [])]
    after, _ = written(drawing)
    (record, _) = after.source.records
    clockwise = end - start > 180
    assert record.rotation == near(math.remainder(ways[clockwise], math.tau))
    assert sum(record.reals(0x60, 2)) == near(40)
    assert record.reals(0x68, 1) == near((sides or 40,))
    assert record.reals(0x70, 1, "f") == near((math.radians(90 if clockwise else end - start),))
    assert record.number(0x7C) & 0x83 == (0x80 if clockwise else 0) + (3 if sides else 0)
    (item,) = after.objects
    first, *_ = (part for part in item.drawn if isinstance(part, Arc))
    assert (first.centre, first.radius) == (near((5, 7)), near(40))
    assert found(after)[0][0] == f"{end - start}°"


def test_too_much_for_a_file():
    lines = [Line([(x, 0), (x, 1)], PEN) for x in range(70000)]
    with pytest.raises(oldcad.FormatError):
        versacadmac.write(made(*lines))


def test_little_memory():
    data = (FINE / "hatch-pattern-concrete.vcad").read_bytes()
    tracemalloc.start()
    try:
        versacadmac.write(versacadmac.read(data))
        assert tracemalloc.get_traced_memory()[1] < 60 * len(data) + 1e6
    finally:
        tracemalloc.stop()
