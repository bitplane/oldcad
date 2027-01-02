"""What's in the drawings from Campus CAD, Campus Draft and Technobox's Drafter."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import campus
from oldcad.formats.campus import document as raw
from oldcad.formats.campus import letters
from oldcad.formats.campus.document import Document
from oldcad.model.shapes import Arc, Dimension, Line, Lines, Text

DATA = Path(__file__).parents[1] / "data"
CAD, DRAFT, DRAFTER = (DATA / name for name in ("campus-cad-12es", "campus-draft-atari", "technobox-drafter-atari"))
ENDINGS = ".CAD", ".DRA", ".TDR", ".PLT", ".TPL", ".SYM", ".TSY"
FILES = sorted(path for folder in (CAD, DRAFT, DRAFTER) for path in folder.rglob("*") if path.suffix in ENDINGS)


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def shapes(path, kind):
    return [seen.shape for seen in oldcad.read(path).walk() if isinstance(seen.shape, kind)]


def dimension(path):
    """The one dimension that there is."""
    ((item, shape),) = [
        (item, shape) for item in oldcad.read(path).objects for shape in item.shapes if isinstance(shape, Dimension)
    ]
    return item, shape


@pytest.mark.parametrize("path", FILES, ids=lambda path: f"{path.parent.name}-{path.name}")
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.FORMATS["campus"] in oldcad.identify(data)
    drawing = oldcad.read(data)
    assert drawing.format == "campus"
    assert campus.write(drawing) == (data, [])
    assert not drawing.problem


def test_there_are_files():
    assert len(FILES) > 600


def test_numbers():
    for value in (0, 1, -1, 0.1, 148, 99.37, -2.5e-9, 1e15):
        assert raw.number(raw.packed(value)) == near(value, abs(value) * 1e-6)
    assert raw.packed(1) == bytes.fromhex("80000041")
    with pytest.raises(FormatError):
        raw.packed(1e30)


def test_lines_and_arcs():
    drawing = oldcad.read(CAD / "fine" / "BOX.CAD")
    assert drawing.objects[0].shapes[0].points == [(30, 40), (90, 40)]
    assert {item.kind for item in drawing.objects} == {"line"}
    (circle,) = shapes(DRAFTER / "CIRCLE.TDR", Arc)
    assert (circle.centre, circle.radius, circle.end - circle.start) == ((100, 100), 10, near(math.tau))
    (left,), (right,) = (shapes(DRAFTER / name, Arc) for name in ("ARCL.TDR", "ARCR.TDR"))
    assert (left.start, left.end) == (0, near(math.radians(135)))
    assert (right.start, right.end) == (near(-math.radians(225)), 0)


def test_pens_and_types_of_line():
    drawing = oldcad.read(CAD / "PENS.CAD")
    assert len({item.shapes[0].pen.colour.number for item in drawing.objects}) > 3
    assert {item.shapes[0].pen.colour.rgb for item in drawing.objects} == {(0, 0, 0)}
    assert len({item.shapes[0].pen.dots for item in oldcad.read(CAD / "STYLES.CAD").objects}) == 6


def test_layers():
    drawing = oldcad.read(DRAFT / "fine" / "LAYERHID.DRA")
    assert [layer.visible for layer in drawing.layers.values()].count(False) == 1
    hatched = oldcad.read(CAD / "HATCH.CAD")
    assert not hatched.layers[0].visible  # where the program keeps a copy of the edges


def test_scales_and_the_origin():
    drawing = oldcad.read(DRAFT / "fine" / "ORIGIN.DRA")
    assert drawing.views[1].origin == (50, 40)
    small = oldcad.read(DRAFTER / "fine" / "SCALE10.TDR")
    assert small.views[1].scale == 10
    assert shapes(DRAFTER / "fine" / "SCALE10.TDR", Line)[0].points == [(20, 20), (120, 20)]
    assert small.front.size == (420, 297)


def test_layers_with_their_own_scales():
    document = Document.parse((CAD / "LAYERS.CAD").read_bytes())
    layer = document.layers[1]
    layer.head = layer.head[:12] + raw.packed_all((10, 20)) + layer.head[20:36] + raw.packed(0.02)
    drawing = oldcad.read(document.to_bytes())
    assert [(view.scale, view.origin) for view in drawing.views.values()] == [(1, (0, 0)), (50, (500, 1000))]
    (x, y), _ = drawing.objects[-1].shapes[0].points
    assert layer.records[-1].numbers[:2] == [near(x / 50 + 10), near(y / 50 + 20)]
    gone = drawing.objects.pop(0)
    data, _ = campus.write(drawing)
    after = Document.parse(data)
    assert after.layers[1].to_bytes() == layer.to_bytes()
    assert gone.source not in after.layers[0].records


def test_texts():
    (text,) = shapes(DRAFT / "fine" / "TEXTITAL.DRA", Text)
    assert math.degrees(text.slant) == near(15)
    (text,) = shapes(DRAFT / "fine" / "TEXTA45.DRA", Text)
    assert (text.text, math.degrees(text.angle)) == ("HELLO", near(45))
    assert text.length == near(5 * text.height)
    (text,) = shapes(DRAFT / "fine" / "TEXTUND.DRA", Text)
    assert text.underlined
    (text,) = shapes(DRAFT / "fine" / "TEXTACC.DRA", Text)
    assert text.text == "äöüÄÖÜ§"


def test_letters():
    plain = "".join(map(chr, range(32, 127))) + "äöüÄÖÜß±°□øΔ"
    assert letters.decode(letters.encode(plain)) == plain
    assert letters.encode("é–„Ø²★") == letters.encode('e-"ø2?')
    assert letters.decode(bytes((5, 0xF8))) == letters.LOST * 2  # which has a letter on the Atari, and not here


@pytest.mark.parametrize(
    ("path", "kind", "text", "value"),
    [
        (CAD / "fine" / "DIMLINE.CAD", "linear", "80.0", 80),
        (CAD / "fine" / "DIMDIA.CAD", "diameter", "40.0", 40),
        (CAD / "fine" / "DIMCIN.CAD", "diameter", "40.0", 40),
        (CAD / "fine" / "DIMCOUT.CAD", "diameter", "40.0", 40),
        (CAD / "fine" / "DIMRIN.CAD", "radius", "R20.0", 20),
        (CAD / "fine" / "DIMPT2.CAD", "aligned", "89.4", 89.443),
        (CAD / "fine" / "DIMSC10.CAD", "linear", "800.0", 800),
        (DRAFT / "fine" / "DIMSLANT.DRA", "linear", "100.0", 100),
        (DRAFT / "fine" / "DIMANG.DRA", "angle", "90.0", math.pi / 2),
        (DRAFTER / "fine" / "DANG2.TDR", "angle", "45.0", math.pi / 4),
    ],
    ids=lambda value: getattr(value, "stem", None),
)
def test_dimensions(path, kind, text, value):
    item, shape = dimension(path)
    assert (shape.kind, shape.text, item.worked_out) == (kind, text, True)
    assert oldcad.shared.dimensions.measure_of(shape).value == near(value, 0.01)
    assert any(isinstance(part, Text) and part.text == text for part in item.drawn)


def test_limits_of_a_dimension():
    item, shape = dimension(CAD / "fine" / "DIMTOL.CAD")
    assert shape.text == "100"
    assert [(part.text, part.height) for part in item.drawn if isinstance(part, Text)] == [
        ("100", 3.5),
        ("+1", near(7 / 3)),
        ("-2", near(7 / 3)),
    ]


def test_hatchings_and_symbols():
    (hatching,) = [item for item in oldcad.read(DRAFT / "fine" / "HATCH.DRA").objects if item.word == "hatching"]
    assert isinstance(hatching.shapes[0], Lines)
    (symbol,) = [item for item in oldcad.read(CAD / "SYMB.CAD").objects if item.word == "symbol"]
    assert (symbol.name, [child.kind for child in symbol.children]) == ("ELE", ["line"])


def test_libraries():
    drawing = oldcad.read(DRAFT / "fine" / "SYMTWO.SYM")
    assert len(drawing.objects) == len(drawing.symbols) == 2
    assert all(symbol.name for symbol in drawing.symbols)
    assert drawing.is_library and len(drawing.notes) == 1
    assert [note.code for note in oldcad.read(DRAFT / "fine" / "SYMDEL.SYM").notes] == ["symbol-info"] * 2


def test_other_files_arent_taken():
    assert not campus.accepts(b"")
    assert not campus.accepts(raw.START)
    assert not campus.accepts(raw.START + bytes(40))
    data = (CAD / "OURS.SYM").read_bytes()
    assert campus.accepts(data) and not campus.accepts(data[:-1])


def test_damaged_files():
    data = (CAD / "DIMS.CAD").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-10])
    assert oldcad.read(data[:-10], tolerant=True).problem
    broken = bytearray(data)
    broken[raw.HEAD.size + raw.LAYER.size + 2] = 0
    with pytest.raises(FormatError):
        oldcad.read(bytes(broken))


def test_a_file_that_says_the_wrong_size_keeps_it():
    data = (DRAFTER / "RECT.TDR").read_bytes()
    assert Document.parse(data).to_bytes() != data
    assert campus.write(oldcad.read(data), "tdr") == (data, [])
