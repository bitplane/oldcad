"""DraftChoice's files as general drawings, and back again."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import draftchoice
from oldcad.formats.draftchoice import document as raw
from oldcad.formats.draftchoice import tables
from oldcad.formats.draftchoice.convert import fill_of
from oldcad.formats.draftchoice.document import Document, pack_real, real
from oldcad.model import shapes
from oldcad.model.drawing import Drawing, Object
from oldcad.model.shapes import Area, Line, Pen
from oldcad.shared import raster
from tests.dimension_sheet import found, sheet
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "draftchoice"
NAMES = sorted(path.stem for path in DATA.glob("*.dch"))
MM = 0.001
# What a fill shows in. The program gives the others one too.
SHAPES = set(raw.OBJECTS) - set(raw.LABELS) - {raw.USE, raw.PICTURE, raw.TEXT, raw.MARK, raw.LINE}


def sample(name):
    return oldcad.read(DATA / f"{name}.dch")


def near(*numbers):
    return pytest.approx(tuple(number * MM for number in numbers), abs=1e-9)


def shape(name, place):
    """One shape, after the frame of the sheet, which is the first object."""
    (found,) = sample(name).objects[place].shapes
    return found


@pytest.mark.parametrize(
    ("data", "value"),
    [("820000000040", 3), ("800000000080", -0.5), ("000000000000", 0), ("810000000000", 1)],
)
def test_numbers(data, value):
    assert real(bytes.fromhex(data)) == value
    assert pack_real(value) == bytes.fromhex(data)


def test_numbers_that_are_hard_to_write():
    assert pack_real(1e-300) == bytes(6)
    assert real(pack_real(2 - 1e-15)) == 2
    for value in (1e300, math.inf, math.nan):
        with pytest.raises(oldcad.FormatError):
            pack_real(value)


def test_a_drawing():
    drawing = sample("layers")
    assert (drawing.program, drawing.unit, drawing.problem) == ("DraftChoice", "m", "")
    assert [(layer.name, layer.colour.number) for layer in list(drawing.layers.values())[:3]] == [
        ("WALLS", 7),
        ("DOORS", 4),
        ("BLACK", 0),
    ]
    assert [number for number, layer in drawing.layers.items() if not layer.visible] == [5]
    assert [item.layer for item in drawing.objects] == [1, 1, 2, 3, 4, 5, 6, 20]


def test_shapes_are_what_was_typed():
    """From the list of what was drawn, in the notes beside the files."""
    line = shape("lines", 4)
    assert (line.points[0], line.points[1]) == (near(160.5, 20.25), near(250.125, 99.875))
    circle = shape("shapes", 3)
    assert (circle.centre, circle.radius) == (near(150, 40), pytest.approx(20 * MM))
    ellipse = shape("shapes", 7)
    assert (ellipse.centre, ellipse.radii) == (near(150, 100), near(10, 25))
    assert shape("shapes", 8).points[0] == near(220, 100)
    assert len(shape("shapes", 8).points) == 6
    bezier = shape("curves", 1)
    assert [bezier.points[0], *bezier.points[1:]] == [near(20, 20), near(50, 80), near(100, 30)]
    text = shape("text1", 1)
    assert (text.text, text.height) == ("Left", pytest.approx(6 * MM))


def test_symbols():
    drawing = sample("symbols")
    assert [(symbol.name, len(symbol.children)) for symbol in drawing.symbols] == [("PANE", 3), ("RING", 1)]
    uses = [item.shapes[0] for item in drawing.objects if item.word == "symbol"]
    assert [use.name for use in uses] == ["PANE"] * 3
    assert uses[2].place.origin[:2] == near(130, 110)
    assert (uses[2].place.scale[0], uses[2].place.angle) == (pytest.approx(1.2), pytest.approx(math.radians(30)))


def test_labels():
    drawing = sample("feet")
    texts = [part.text for item in drawing.objects for part in item.drawn or [] if isinstance(part, shapes.Text)]
    assert texts == ["11'-0\"", "4'-6\""]
    dimensions = [item for item in drawing.objects if item.word == "dimension"]
    assert all(item.worked_out for item in dimensions)
    assert dimensions[0].shapes[0].style.source.style["unit"] == "ft"
    texts = [part.text for item in sample("measures").objects for part in item.drawn or [] if hasattr(part, "text")]
    assert texts[:2] == ["R30.00 MM", "Ø60.00 MM"]


def test_a_file_from_an_older_program():
    """The example from the notes on the format, which programs from 1991 and 1994 both opened."""
    data = bytes.fromhex(
        "00009900 02003000 000000000000 000000000000 880000000019 870000000048"
        "810000000000 810000000000 800000000000 800000000000"
        "11002600 0000000000000100 7ca4dfbe0e1c 810000000000 810000000000 820000000040 800000000080 01000000"
    )
    drawing = oldcad.read(data)
    assert drawing.objects[0].shapes == [shapes.Line([(1, 1), (4, 0.5)], Pen())]
    assert drawing.objects[0].layer == 1
    assert Document.parse(data).to_bytes() == data


@pytest.mark.parametrize("path", sorted(DATA.glob("**/*.dch")) + sorted(DATA.glob("other/*.sym")), ids=lambda p: p.name)
def test_an_unchanged_file_is_written_as_it_was(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert draftchoice.write(oldcad.read(data)) == (data, [])


def from_nothing(drawing):
    """The same drawing without anything that came straight from the file."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("name", NAMES)
def test_a_drawing_that_is_written_again_looks_the_same(name):
    drawing = sample(name)
    data, notes = draftchoice.write(from_nothing(sample(name)))
    again = oldcad.read(data)
    assert not again.problem
    view = raster.frame(drawing)
    scale = 600 / view.millimetres[0]
    pictures = [
        raster.render(one, (600, 440), (scale, scale), 1 / scale, view).convert("L") for one in (drawing, again)
    ]
    assert wrong_pixels(*pictures) < 0.5  # only the ends of labels, whose letters aren't as wide in our font
    allowed = "A dimension became", "DraftChoice doesn't have some of the letters", "Something hidden"
    assert all(str(note).startswith(allowed) for note in notes)


@pytest.mark.parametrize(
    "name", ["lines", "shapes", "arcs", "curves", "styles", "widths", "fills", "symbols", "hatches"]
)
def test_shapes_are_the_same_when_they_are_written_and_read(name):
    before = from_nothing(sample(name))
    after = from_nothing(oldcad.read(draftchoice.write(before)[0]))
    assert after.layers == before.layers
    for one, other in zip(before.objects, after.objects, strict=True):
        assert (one.layer, len(one.shapes)) == (other.layer, len(other.shapes))
        for mine, theirs in zip(one.shapes, other.shapes, strict=True):
            assert type(mine) is type(theirs)
            assert flat(mine) == pytest.approx(flat(theirs), abs=1e-9)


@pytest.mark.parametrize("name", ["hatches", "fills", "shed", "testsheet", "widths"])
def test_looks_are_the_same_as_the_program_writes(name):
    """The program shows nothing of a hatch whose spacing is too big, and a line of width 255 is as wide as a road."""
    theirs = Document.parse((DATA / f"{name}.dch").read_bytes())
    ours = Document.parse(draftchoice.write(from_nothing(sample(name)))[0])
    looks = []
    for document in (theirs, ours):
        found = [document.look(record) for record in document.records if record.kind in SHAPES]
        # Two of the hatches look the same, so either will do.
        looks.append([look for look in found if look.fill > tables.SOLID and look.width < tables.NO_LINE])
    assert [(fill_of(look.fill), look.width) for look in looks[1]] == [
        (fill_of(look.fill), look.width) for look in looks[0]
    ]
    sizes = [[look.spacing for look in found] for found in looks]
    assert sizes[1] == pytest.approx(sizes[0], rel=0.01)
    assert ours.one(raw.NEW_SIZES).reals(54, 1) == pytest.approx(theirs.one(raw.NEW_SIZES).reals(54, 1), rel=0.01)


def test_nothing_new_has_the_width_that_the_program_spoils():
    """An area without a line gets the thinnest."""
    drawing = Drawing("", [Object(1, "", 1, shapes=[Area([[(0, 0), (9, 0), (9, 9)]], shapes.Fill())])], "mm")
    document = Document.parse(draftchoice.write(drawing)[0])
    assert [document.look(record).width for record in document.records if record.kind == raw.POLYLINE] == [0]


def test_outlines_have_few_enough_corners():
    """The program counts them in one byte: it showed 44 of 300, and nothing of 256."""
    many = [(math.cos(turn / 500 * math.pi) * 90, math.sin(turn / 500 * math.pi) * 90) for turn in range(1000)]
    holes = [[(x / size, y / size) for x, y in many] for size in (1, 2)]
    drawing = Drawing("", [Object(1, "", 1, shapes=[Area(holes, shapes.Fill())])], "mm")
    for one in (drawing, from_nothing(sample("picture"))):
        data, _ = draftchoice.write(one)
        lines = [record for record in Document.parse(data).records if record.kind == raw.POLYLINE]
        # What an outline has before its points is 14 bytes for its look, 12 for its start and 4 for the count.
        assert max((len(record.data) - 30) // 12 for record in lines) < 256
    images = [
        raster.draw(one, (300, 300))[0].convert("L") for one in (drawing, oldcad.read(draftchoice.write(drawing)[0]))
    ]
    black = [sum(image.histogram()[:40]) for image in images]
    assert black[1] == pytest.approx(black[0], rel=0.05)  # as there's a thin line round each part


def flat(thing):
    """All the numbers in a shape, in one list."""
    if isinstance(thing, bool) or thing is None or isinstance(thing, str):
        return []
    if isinstance(thing, (int, float)):
        return [thing]
    if isinstance(thing, shapes.Reference):
        return [value for axis in (thing.place.origin, thing.place.x, thing.place.y) for value in axis]
    if isinstance(thing, (list, tuple)):
        return [number for part in thing for number in flat(part)]
    return [number for part in vars(thing).values() for number in flat(part)]


def test_a_changed_drawing_keeps_the_rest_as_it_was():
    drawing = sample("wagon")
    drawing.objects.append(oldcad.model.drawing.Object(9999, "line", 3, shapes=[shapes.Line([(0, 0), (1, 1)], Pen())]))
    data, notes = draftchoice.write(drawing)
    old, new = Document.parse((DATA / "wagon.dch").read_bytes()), Document.parse(data)
    objects = [[record for record in document.records if record.kind in raw.OBJECTS] for document in (old, new)]
    assert (objects[1][:-1], notes) == (objects[0], [])
    assert objects[1][-1].kind == raw.LINE


def test_damage():
    data = (DATA / "wagon.dch").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        oldcad.read(data[:-20])
    drawing = oldcad.read(data[:-20], tolerant=True)
    assert "cut short" in drawing.problem
    assert len(drawing.objects) > 80


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    """Those with other words stay lines, as the program always works out what to write."""
    data, notes = oldcad.FORMATS["draftchoice"].write(sheet(drawn=drawn))
    dimensions = found(oldcad.FORMATS["draftchoice"].read(data))
    assert [text for _, text in dimensions] == [
        "100 MM", "80 MM", "100 MM", "85.2925 MM", "R50 MM", "Ø100 MM", "60.2551"
    ]  # fmt: skip
    assert "A dimension became lines and text" in [note.text for note in notes]


def test_lines_up_to_a_dimension_are_loose():
    data, _ = oldcad.FORMATS["draftchoice"].write(sheet("level"))
    item = oldcad.FORMATS["draftchoice"].read(data)
    lines = [shape.points for one in item.objects for shape in one.shapes if isinstance(shape, Line)]
    assert len(lines) == 3  # what it measures, and one from each end


def test_a_dimension_in_feet_and_inches():
    drawing = sheet("level", drawn=False)
    drawing.unit = "ft"
    drawing.objects[1].shapes[0].text = "100'-0\""
    data, _ = oldcad.FORMATS["draftchoice"].write(drawing)
    assert found(oldcad.FORMATS["draftchoice"].read(data))[0][1] == "100'-0\""


def test_every_pattern_is_drawn_as_on_the_screen():
    found = []
    for name in "fills-1", "fills-2", "fills-3":
        drawing = oldcad.read(DATA / f"fine/{name}.dch")
        found += [shape.fill for item in drawing.objects[1:] for shape in item.picture]
    assert len(found) == 36
    assert all(len(fill.dots) == 8 and not fill.pattern for fill in found)
    assert len({fill.dots for fill in found}) == 36


def test_a_line_without_a_width_is_not_seen():
    """The program only shows a mark where it starts. A box without one gets a very wide line instead."""
    drawing = oldcad.read(DATA / "fine/line-width-none.dch")
    assert not drawing.objects[1].picture
    assert oldcad.read(DATA / "none.dch").objects[1].picture[0].pen.weight > 5
