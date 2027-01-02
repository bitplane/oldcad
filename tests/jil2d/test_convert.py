"""What's read from JIL2D's files, against what was typed when they were drawn."""

import math
import random
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats import jil2d
from oldcad.formats.jil2d import document as raw
from oldcad.formats.jil2d import figures
from oldcad.formats.jil2d.document import Document
from oldcad.model.shapes import Arc, Dimension, Line, Lines, Outline, Reference, Text
from oldcad.shared import dimensions

DATA = Path(__file__).parents[1] / "data/jil2d"
FINE = DATA / "fine"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in (".DWG", ".FIG", ".LIB", ".FNT"))
LIBRARY = (FINE / "MY.LIB").read_bytes()


def near(value, off=1e-6):
    return pytest.approx(value, abs=off)


def one(name, kind=None):
    """The one shape in a drawing, or the one of a kind."""
    (shape,) = (
        shape
        for item in oldcad.read(DATA / name).objects
        for shape in item.shapes
        if kind is None or isinstance(shape, kind)
    )
    return shape


def said(name):
    """What the dimensions in a drawing say."""
    return [
        dimensions.wording(item.drawn) or next(shape.text for shape in item.drawn if isinstance(shape, Text))
        for item in oldcad.read(DATA / name).objects
        if isinstance(item.shapes[0], Dimension)
    ]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["jil2d"]]
    drawing = oldcad.read(path)
    assert not drawing.problem
    assert jil2d.write(drawing) == (data, [])
    if path.suffix != ".LIB":
        assert Document.parse(data).to_bytes() == data


def test_a_drawing_and_a_figure_have_the_same_in_them():
    for path in FINE.glob("*.DWG"):
        assert oldcad.read(path).objects == oldcad.read(path.with_suffix(".FIG")).objects


def test_there_are_files():
    assert len(FILES) > 220


def test_lines():
    assert one("fine/LINE.DWG").points == [(1, 1), (5, 3)]
    closed, opened = one("fine/TRICLOSE.DWG"), one("fine/TRIOPEN.DWG")
    assert (closed.closed, opened.closed) == (True, False)
    assert {*closed.points} == {*opened.points} == {(1, 1), (4, 1), (4, 3)}
    assert oldcad.read(DATA / "CONSTR.DWG").objects[0].word == "construction line"
    assert [item.shapes[0].pen.dots for item in oldcad.read(DATA / "STYLES.DWG").objects] == [
        (), (12, 4), (), (2, 6), (), (8, 3, 2, 3), ()
    ]  # fmt: skip


def test_numbers_are_the_ones_that_were_typed():
    assert one("fine/TINY.DWG").points == [near((0.001, 0.001), 1e-9), near((0.005, 0.003), 1e-9)]
    assert one("fine/HUGE.DWG").points == [(-1e9, 0), (1e9, 5e8)]
    assert one("fine/FRAC.DWG").points[0] == near((1 / 3, 2 / 7))


def test_layers():
    drawing = oldcad.read(FINE / "LAYTWO.DWG")
    assert [(item.layer, item.shapes[0].points[0]) for item in drawing.objects] == [(0, (1, 1)), (5, (1, 3))]
    assert oldcad.read(FINE / "LINE31K.DWG").objects[0].layer == 31999


@pytest.mark.parametrize(
    ("name", "centre", "start", "turn"),
    [
        ("ARCQ90P", (2, 2), 0, -270),
        ("ARCQ90M", (2, 2), 0, 90),
        ("ARC0P", (2, 2), -30, -300),
        ("ARC0M", (2, 2), -30, 60),
        ("ARC3UP", (2, 2), 180, -180),
        ("CIRC3PT", (2, 2), 0, -360),
        ("CIRCNEG", (-2.5, -1.5), 0, -360),
    ],
)
def test_arcs_go_either_way(name, centre, start, turn):
    arc = one(f"fine/{name}.DWG")
    assert arc.centre == near(centre)
    assert math.cos(arc.start - math.radians(start)) == near(1)
    assert math.degrees(arc.end - arc.start) == near(turn, 1e-4)


def test_lines_and_arcs_in_one():
    slot = one("fine/SLOT.DWG")
    assert isinstance(slot, Outline)
    assert [type(part) for part in slot.parts] == [Line, Arc, Line, Arc]
    fillet = one("FILLET.DWG")
    assert (fillet.parts[0].points, fillet.parts[2].points) == ([(1, 2), (3.5, 2)], [(4, 2.5), (4, 5)])
    assert not fillet.closed


def test_an_arc_that_starts_in_its_middle_is_nothing():
    (item,) = oldcad.read(DATA / "ARC2.DWG").objects
    assert item.word == "point" and not item.drawn


def test_a_gap_in_a_line():
    assert one("VISGAP.DWG").points == [(4, 2), (4, 5)]


def test_hatching():
    drawing = oldcad.read(FINE / "HATANG0.DWG")
    hatching = drawing.objects[1]
    assert (hatching.word, drawing.layers[hatching.layer].name) == ("hatching", "hatching")
    assert isinstance(hatching.shapes[0], Lines)
    assert all(a[1] == near(b[1]) for a, b in hatching.shapes[0].lines)


@pytest.mark.parametrize(
    ("name", "align", "place", "angle"),
    [
        ("TXT", "left", (1, 1), 0),
        ("TXTA90", "left", (1, 1), 90),
        ("TXTAM45", "left", (1, 1), -45),
        ("TXTJ00", "centre", (1 - 0.17 / 8, 1 - 0.125), 0),
        ("TXTJ11", "right", (1 - 0.17 / 4, 0.75), 0),
    ],
)
def test_texts(name, align, place, angle):
    text = one(f"fine/{name}.DWG")
    assert (text.text, text.font, text.align) == ("Text 123", "JIL2D", align)
    assert (text.position, text.height) == (near(place), 0.25)
    assert math.degrees(text.angle) == near(angle, 1e-4)
    assert text.length == near(7.83 * 0.25)


def test_the_ataris_own_letters():
    (item,) = oldcad.read(FINE / "TXTACC.DWG").objects
    assert item.shapes[0].text == "café über ß ° ±"
    assert item.drawn[0].text == "caf   ber b   Ø"


@pytest.mark.parametrize(
    ("name", "says"),
    [
        ("fine/DIMBASE", "4.00"),
        ("fine/DIMPRZ3", "4.000"),
        ("fine/DIMFRAC", "4"),
        ("fine/DIMFTIN", "0 FT - 4 IN"),
        ("fine/DIMINCH", "0' 4\""),
        ("fine/DIMMM", "101.60mm"),
        ("fine/DIMDUAL", "4.000 \n[101.6mm]"),
        ("TOLDIM", "4.00±0.03"),
        ("ANGULAR", "90.0°"),
        ("SKDIM", "4.47"),
        ("VDIM", "3.00"),
        ("RADIN", "1.25R"),
        ("DIAMIN", "2.50DIA"),
    ],
)
def test_what_dimensions_say(name, says):
    assert said(f"{name}.DWG") == [says]


@pytest.mark.parametrize(
    ("words", "value", "says"),
    [
        ("#.##", 0.6, ".60"),
        ("#.##", 0, "0.00"),
        ("#.##", 1.455, "1.46"),
        ("##.#", 4, "4.0"),
        ("#", 4.5, "4.500000"),
        ("about #.#mm", 4, "about 4.0mm"),
        ("see note", 4, "see note4.000000"),
        ("#:frac:", 6.53125, "6 17/32"),
        ("#:frac:", 0.3125, "5/16"),
        ("#:frac:", 5.99, "5"),  # which is what the program makes of it
        ("#:ft-in:", 30.1, "2 FT - 6 3/32 IN"),
        ("#:ft-in:", 0.3125, "0 FT - 0 5/16 IN"),
        ("#:'\":", 125, "10' 5\""),
        ("#:mm2in:", 4, ".157in"),
        ("#:mm2dual:", 4, " 4.0 \n[.157in]"),
        ("#:dimval*25.4:", 2, "50.80"),
        ("#:dimval/3:", 3, "1.00"),
        ("#:(see note):", 4, "0.00 note):"),
        ("#:null:", 4, "0.00"),
    ],
)
def test_ways_to_write_a_number(words, value, says):
    assert figures.written(words, value) == says


def test_a_radius_points_at_the_side_that_was_clicked():
    drawing = oldcad.read(DATA / "RADPAIR.DWG")
    radius, diameter = (item.shapes[0] for item in drawing.objects if isinstance(item.shapes[0], Dimension))
    assert (radius.kind, diameter.kind) == ("radius", "diameter")
    assert dimensions.measure_of(radius).value == near(1.25)
    assert dimensions.measure_of(diameter).value == near(2.5)


def test_figures_from_a_library():
    drawing = oldcad.read(FINE / "MYFIGTWO.DWG", beside={"*.lib": LIBRARY}.get)
    assert [item.name for item in drawing.symbols] == ["flag"]
    places = [item.shapes[0].place for item in drawing.objects]
    assert {(place.origin[:2], place.scale[0], round(math.degrees(place.angle))) for place in places} == {
        ((1, 1), 1, 0), ((3, 2), 2, 90)
    }  # fmt: skip


def test_a_figure_can_be_a_file_of_its_own():
    drawing = oldcad.read(FINE / "MYFIG.DWG")
    assert [found.shape.points for found in drawing.walk()] == [[(0, 0), (1, 0), (1, 0.5)]]


def test_a_figure_that_is_nowhere():
    drawing = oldcad.read((FINE / "MYFIG.DWG").read_bytes())
    (item,) = drawing.objects
    assert isinstance(item.shapes[0], Reference) and item.shapes[0].name == "flag"
    assert [note.code for note in drawing.notes] == ["symbol-lost"]
    # The program can't do without this one, so it's always here.
    assert not oldcad.read((FINE / "FIGONE.DWG").read_bytes()).notes


def test_a_library():
    drawing = oldcad.read(FINE / "MY.LIB")
    assert [item.name for item in drawing.symbols] == ["nest", "flag", "arrow"]
    assert len(drawing.objects) == 3


def text_buffers(*found):
    """A drawing with a line, a text and some text buffers."""
    data = bytearray((DATA / "RTEXT.DWG").read_bytes()[:-2])
    data += struct.pack(">H", len(found))
    return bytes(data) + b"".join(part + b"\0" for buffer in found for part in buffer)


def test_the_scale_says_how_big_texts_are():
    plain = oldcad.read(text_buffers())
    assert (plain.unit, plain.objects[1].shapes[0].height, plain.layers[0].scale) == ("in", 0.5, None)
    scaled = oldcad.read(text_buffers((b"DWGSCALE", b"0.25", b"print-title")))
    assert (scaled.objects[1].shapes[0].height, scaled.layers[0].scale) == (2, 4)
    metric = oldcad.read(text_buffers((b"UNITS", b"mm", b""), (b"DWGSCALE", b"0.03937008", b"")))
    assert (metric.unit, metric.layers[0].scale) == ("mm", near(1, 1e-5))
    assert metric.objects[1].shapes[0].height == near(12.7, 1e-4)


def test_refuses_what_is_something_else():
    with pytest.raises(UnknownFormat):
        jil2d.read(b"")
    assert not jil2d.accepts(struct.pack(">3H", raw.DRAWING, 1, 1) + bytes(40))
    assert not jil2d.accepts(struct.pack(">3H", raw.DRAWING, 99, 0) + bytes(4))


@pytest.mark.parametrize("name", ["fine/MIXED.DWG", "fine/MY.LIB", "LABEL.DWG"])
def test_a_file_that_ends_too_early(name):
    data = (DATA / name).read_bytes()
    whole = len(oldcad.read(data).objects)
    for length in range(20, len(data) - 2, 37):
        if jil2d.accepts(data[:length]):
            with pytest.raises(FormatError, match="too early"):
                jil2d.read(data[:length])
            drawing = jil2d.read(data[:length], tolerant=True)
            assert drawing.problem and len(drawing.objects) <= whole


def test_nonsense_does_not_stop_a_tolerant_reader():
    dice = random.Random(1988)
    for path in FILES[::3]:
        for _ in range(4):
            data = bytearray(path.read_bytes())
            for _ in range(6):
                data[dice.randrange(6, len(data))] = dice.randrange(256)
            if jil2d.accepts(bytes(data)):
                jil2d.read(bytes(data), tolerant=True)
