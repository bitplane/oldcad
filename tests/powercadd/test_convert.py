"""Professional Power CADD's files as general drawings, and back again. The numbers were typed into the program."""

import math
import random
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import powercadd
from oldcad.formats.powercadd import splines
from oldcad.formats.powercadd.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Marker, Pen, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "power-cadd"
DRAWINGS = sorted([*DATA.glob("**/*.DWG"), *DATA.glob("**/*.PRT")])
FILES = [*DRAWINGS, *sorted(DATA.glob("**/*.SYM"))]
near = pytest.approx


def sample(name):
    path = DATA / "fine" / name
    return oldcad.read(path if path.exists() else DATA / name)


def shapes(name):
    return [shape for item in sample(name).objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def close(*points):
    return [near(point, abs=1e-4) for point in points]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_an_unchanged_file_is_written_as_it_was(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem) == ("Professional Power CADD", "")
    assert Document.parse(data).to_bytes() == data
    assert powercadd.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["powercadd"]]


@pytest.mark.parametrize(
    ("name", "ends"),
    [
        ("BASE.DWG", [(-2, 0), (2, 0)]),
        ("NEG.DWG", [(-3.25, -1.75), (-0.125, -0.5)]),
        ("BIG.DWG", [(0, 0), (100000, 50000)]),
        ("TINY.DWG", [(0, 0), (0.01, 0.005)]),
        ("ROTATED.DWG", [(-1.7321, -1), (1.7321, 1)]),
        ("MBASE.DWG", [(-5.08, 0), (5.08, 0)]),
    ],
)
def test_lines(name, ends):
    assert only(name).points == close(*ends)
    assert sample(name).unit == ("cm" if name == "MBASE.DWG" else "in")


def test_how_lines_look():
    assert only("BASE.DWG").pen == Pen(colour=Colour(15, (255, 255, 255)))
    assert only("COL15.DWG").pen.colour.rgb == (255, 255, 85)
    assert only("STR2.DWG").pen.dots == (2, 2)
    drawing = sample("LMAX.DWG")
    assert (drawing.objects[0].layer, drawing.objects[0].shapes[0].pen.dots) == (120, (7, 1))
    assert "numbered width" in str(drawing.notes[0])
    assert [item.layer for item in sample("LAYERS.DWG").objects] == [1, 2, 120]


def test_round_things():
    circle = only("CIRC.DWG")
    assert (circle.centre, circle.radius, circle.end - circle.start) == ((0, 0), 1, near(math.tau))
    for name, start, turn in (("A90.DWG", 0, 90), ("A270.DWG", 90, 270), ("AX0.DWG", -90, 180)):
        arc = only(name)
        assert (math.degrees(arc.start), math.degrees(arc.end - arc.start)) == (near(start), near(turn))
    ellipse = only("EL30.DWG")
    assert ellipse.radii == near((2.6458, 1.3229), abs=1e-4)
    assert math.degrees(ellipse.angle) == near(30)
    part = only("ERARC.DWG")
    ends = [oldcad.shared.curves.flatten(part, 0.01)[place] for place in (0, -1)]
    assert (part.centre, part.radii) == (near((1, 1)), near((1.3229, 0.6614), abs=1e-4))
    assert ends == [near((2, 1), abs=1e-3), near((1, 1.7338), abs=1e-3)]


def test_texts():
    left, middle, right = (only(f"{name}.DWG") for name in ("T0", "TCENT", "TRIGHT"))
    assert (left.text, left.height, left.align) == ("ABC", 0.5, "left")
    # All three were put at the same place, which is off by the gap after the last letter.
    assert (middle.align, right.align) == ("centre", "right")
    assert middle.position[0] == near(left.position[0], abs=0.0626)
    assert right.position[0] == near(left.position[0], abs=0.1251)
    assert math.degrees(only("TROT30.DWG").angle) == near(30)
    assert (only("TFONT1.DWG").font, only("TITAL.DWG").slant > 0) == ("1", True)
    assert only("TBOLD.DWG").bold and only("TUNDL.DWG").underlined
    assert not any(found.shape.bold for found in sample("TBOLD.DWG").walk())  # as the screen doesn't show it


def test_what_is_in_one_entity():
    drawing = sample("BCOMB.DWG")
    assert [[type(shape) for shape in item.shapes] for item in drawing.objects] == [[Line, Marker, Marker]]
    ported = sample("BATTR.DWG").objects[0]
    assert (ported.layer, [shape.layer for shape in ported.shapes]) == (1, [None, 2])
    assert [item.word for item in sample("FILLET.DWG").objects] == ["line", "line", "arc"]


def plotted(name):
    """The points of the curves in a plot, in inches from the first one."""
    words = (DATA / "fine" / name).read_text("ascii").replace("PAPU", "PU").split()
    numbers = [int(word) / 1016 for word in words if word.lstrip("-").isdigit()]
    points = list(zip(numbers[::2], numbers[1::2], strict=True))
    return [(x - points[0][0], y - points[0][1]) for x, y in points]


def test_a_spline_goes_where_the_program_plots_it():
    curve = only("SPL7.DWG")
    ours = oldcad.shared.curves.flatten(curve, 1e-5)
    for x, y in plotted("SPL7.PLT"):
        assert min(math.dist((x - 3, y), point) for point in ours) < 0.005


@pytest.mark.parametrize("name", ["GSPL.DWG", "SPL0.DWG", "SPL7.DWG", "SPLSL.DWG"])
def test_a_spline_is_as_big_as_the_program_says(name):
    drawing = sample(name)
    ys = [y for _, y in oldcad.shared.curves.flatten(drawing.objects[0].shapes[0], 1e-6)]
    _, low, _, high = struct.unpack("<4f", drawing.source.entities[0].head[6:])
    assert (min(ys), max(ys)) == near((low, high), abs=1e-3)


def test_which_curves_are_splines():
    points = [(0, 0), (1, 2), (3, 1), (3, 1), (4, 4)]
    curve = splines.curve(points, 0.5, -2)
    corners, start, end = splines.through(curve)
    assert (corners, start, end) == ([points[place] for place in (0, 1, 2, 4)], near(0.5), near(-2))
    assert splines.through([(0, 0), (0, 2), (2, 2), (2, 0)]) is None
    assert splines.through([(0, 0)] * 4) is None


def test_symbols():
    drawing = sample("FLAG.SYM")
    assert [symbol.name for symbol in drawing.symbols] == ["NONAME", "NONAME"]
    assert drawing.symbols[1].shapes[0].points == [(0, 0), (0, 1)]
    assert all(isinstance(item.shapes[0], Reference) for item in drawing.objects)
    seen = [found.place.point(point) for found in drawing.walk() for point in found.shape.points]
    assert len(seen) == 14
    assert "side by side" in str(drawing.notes[0])
    assert sample("BAR.SYM").symbols[0].name == "BAR"


def from_nothing(drawing):
    """The same drawing without anything that came straight from the file."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.name)
def test_a_new_file_is_like_the_one_the_program_made(path):
    """The records are the same as the program's own, but for the last digits of some numbers and unused widths."""
    old = Document.parse(path.read_bytes())
    data, notes = powercadd.write(from_nothing(oldcad.read(path)))
    new = Document.parse(data)
    assert notes == []
    assert (len(data), new.unit) == (path.stat().st_size, old.unit)
    for ours, theirs in zip(new.entities, old.entities, strict=True):
        assert ours.head[:6] == theirs.head[:6]
        if {element.kind for element in ours.elements} <= {1, 3}:
            assert struct.unpack("<4f", ours.head[6:]) == near(struct.unpack("<4f", theirs.head[6:]), abs=1e-5)
        for mine, other in zip(ours.elements, theirs.elements, strict=True):
            assert (mine.data[:4], mine.data[5:12]) == (other.data[:4], other.data[5:12])
            if mine.kind in (1, 2, 4, 5):
                assert mine.numbers() == near(other.numbers(), rel=1e-6, abs=1e-6)


def test_a_changed_drawing_keeps_the_rest_as_it_was():
    drawing = sample("BLINEAT.DWG")
    drawing.objects.append(model.Object(99, "line", 3, shapes=[Line([(0, 0), (1, 1)], Pen(colour=Colour(12)))]))
    data, notes = powercadd.write(drawing)
    old = (DATA / "BLINEAT.DWG").read_bytes()
    assert (notes, data[: len(old) - 4]) == ([], old[:-4])
    added = oldcad.read(data).objects[-1]
    assert (added.layer, added.shapes[0].points) == (3, [(0, 0), (1, 1)])


def test_a_changed_set_of_symbols():
    drawing = sample("FLAG.SYM")
    before = drawing.source.entities
    drawing.symbols.append(model.Object(99, "symbol", 1, shapes=[Arc((0, 0), 1, 0, math.tau, Pen())], name="RING"))
    data, _ = powercadd.write(drawing)
    after = Document.parse(data)
    assert [(entity.page, entity.slot, entity.name) for entity in after.entities][2] == (1, 3, "RING")
    assert [entity.elements for entity in after.entities[:2]] == [entity.elements for entity in before]
    # The page starts with the first, and each says where the next is.
    place, places = struct.unpack_from("<I", data, 0x70)[0], []
    while place != 0xFFFFFFFF:
        places.append(place)
        place = struct.unpack_from("<I", data, place + 8)[0]
    assert places == [0x670, 0x710, 0x710 + len(before[1].to_bytes())]
    # The first is changed and stays where it is, and the new one goes in the place of the other.
    drawing.symbols[0].shapes.pop()
    drawing.symbols.pop(1)
    after = Document.parse(powercadd.write(drawing)[0])
    assert [(entity.slot, len(entity.elements)) for entity in after.entities] == [(1, 3), (2, 1)]


def made(*shapes, unit="in", **more):
    return model.Drawing("test", [model.Object(1, "thing", 1, shapes=list(shapes))], unit, **more)


def test_shapes_that_the_program_lacks():
    black = Colour(rgb=(0, 0, 0))
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    drawing = made(
        Line(square, Pen(colour=black, dashes=(6, 2)), closed=True),
        Arc((0, 0), 1, 1, 0, Pen(colour=black)),
        Bezier([(0, 0), (0, 2), (2, 2), (2, 0)], Pen(colour=black)),
        Area([square], Fill(black)),
        Area([square], Fill(Colour(rgb=(255, 255, 255)))),
        Text((2, 1), "Wide", "Roman", 1, 0.5, align="right", pen=Pen(colour=black)),
        layers={1: model.Layer(1, black, "WALLS")},
    )
    data, notes = powercadd.write(drawing)
    (item,) = oldcad.read(data).objects
    assert {shape.pen.colour.number for shape in item.shapes} == {15}  # as the paper's black here
    assert [type(shape) for shape in item.shapes[:5]] == [Line] * 4 + [Arc]
    assert (item.shapes[4].start, item.shapes[4].end) == (near(0, abs=1e-6), near(1))
    text = item.shapes[-1]
    assert (text.height, text.align, text.position) == (0.5, "right", near((2, 1)))
    for part in ("names for layers", "colour", "short lines", "filled area became", "doesn't hide", "text is smaller"):
        assert any(part in str(note) for note in notes), part


def test_units_and_big_things():
    data, _ = powercadd.write(made(Line([(0, 0), (1000, 0)], Pen()), unit="mm"))
    drawing = oldcad.read(data)
    assert (drawing.unit, drawing.objects[0].shapes[0].points[1]) == ("cm", near((100, 0)))
    points = [(place % 7, place) for place in range(5000)]
    drawing = oldcad.read(powercadd.write(made(Line(points, Pen())))[0])
    assert sum(len(item.shapes) for item in drawing.objects) == 4999
    assert max(len(entity.to_bytes()) for entity in drawing.source.entities) < 0x8000
    with pytest.raises(oldcad.FormatError, match="too far away"):
        powercadd.write(made(Line([(0, 0), (1e35, 0)], Pen())))


def test_turned_ellipses_have_the_right_box():
    ellipse = Ellipse((1, 2), (3, 1), 0.5, 0, math.tau, Pen())
    entity = Document.parse(powercadd.write(made(ellipse))[0]).entities[0]
    box = struct.unpack("<4f", entity.head[6:])
    points = oldcad.shared.curves.flatten(ellipse, 1e-7)
    assert box == near(tuple(pick(values) for pick in (min, max) for values in zip(*points, strict=True)), abs=1e-5)


def test_hidden_layers_are_left_out():
    drawing = made(Line([(0, 0), (1, 0)], Pen()), layers={1: model.Layer(1, Colour(rgb=(255, 0, 0)), visible=False)})
    data, notes = powercadd.write(drawing)
    assert oldcad.read(data).objects == []
    assert "Something hidden was left out" in [note.text for note in notes]


def test_the_name_of_the_format(tmp_path):
    drawing = sample("BASE.DWG")
    with pytest.raises(oldcad.FormatError, match="name of the format: .*powercadd"):
        oldcad.write(drawing, tmp_path / "out.dwg")
    assert oldcad.write(drawing, tmp_path / "out.dwg", format="powercadd") == []


def test_other_kinds_of_dwg():
    assert not powercadd.accepts(b"AC1009" + bytes(500))
    assert not powercadd.accepts(b"\x02" + bytes(range(1, 40)))
    assert not powercadd.accepts(b"\x02")


def test_damage():
    data = (DATA / "HGWHEEL.DWG").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        oldcad.read(data[:-900])
    drawing = oldcad.read(data[:-900], tolerant=True)
    assert "cut short" in drawing.problem
    assert len(drawing.objects) > 10
    data = bytearray((DATA / "fine" / "LAYERS.DWG").read_bytes())
    data[0x9E + 22 + 12 : 0x9E + 22 + 16] = struct.pack("<f", math.nan)
    drawing = oldcad.read(bytes(data), tolerant=True)
    assert (len(drawing.objects), drawing.problem) == (3, "A shape has a number that isn't one")


@pytest.mark.parametrize("name", ["fine/ALL.DWG", "fine/SPL7.DWG", "fine/FLAG.SYM"])
def test_damaged_files_do_not_crash(name):
    whole = (DATA / name).read_bytes()
    chance = random.Random(name)
    for _ in range(60):
        copy = bytearray(whole[: chance.choice((len(whole), chance.randrange(1, len(whole))))])
        for _ in range(chance.choice((1, 5, 50))):
            copy[chance.randrange(len(copy))] = chance.choice((0, 255, chance.randrange(256)))
        try:
            drawing = oldcad.read(bytes(copy), tolerant=True)
            raster.draw(drawing, size=(64, 64))
            powercadd.write(from_nothing(drawing))
        except oldcad.FormatError:
            pass


def test_a_drawing_at_a_scale_gets_its_real_size():
    """The view shows it ten times smaller, and there's only one size in a file."""
    line = model.Object(1, shapes=[Line([(0, 0), (100, 50)], Pen())], view=1)
    plan = model.Drawing(unit="mm", objects=[line], views={1: model.View("", unit="mm", scale=10)})
    plan.sheets = [model.Sheet("", (210, 297), "mm")]
    new = powercadd.read(powercadd.write(plan)[0])
    assert new.unit == "cm" and new.objects[0].shapes[0].places[1][:2] == near((10, 5))


def test_a_closed_line_that_ends_where_it_starts():
    corners = [(0, 0), (4, 0), (4, 3), (0, 0)]
    plan = model.Drawing(unit="in", objects=[model.Object(1, shapes=[Line(corners, Pen(), closed=True)])])
    [item] = powercadd.read(powercadd.write(plan)[0]).objects
    assert sum(len(shape.places) - 1 for shape in item.shapes) == 3
