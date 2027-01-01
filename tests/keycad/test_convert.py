"""Key CAD Complete's files as general drawings, next to what was typed and what the program exported."""

import math
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import keycad
from oldcad.formats.keycad import document as raw
from oldcad.formats.keycad import letters, tables
from oldcad.formats.keycad.document import Document, Record, pack
from oldcad.model import shapes

DATA = Path(__file__).parents[1] / "data" / "keycad"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in (".KCF", ".LIB"))
EXPORTS = sorted(path for path in DATA.rglob("*.DXF"))
FOOT = 1 / 3.28084
# In its exports a tape is one line.
TAPES = "EVERY", "TAPE3", "TAPEW1"


def read(name):
    return oldcad.read(DATA / f"{name}.KCF")


def feet(*numbers):
    return pytest.approx(tuple(number * FOOT for number in numbers), abs=1e-6)


def only(name):
    """The shape of the only object that isn't the sheet."""
    _, item = read(name).objects
    (shape,) = item.shapes
    return shape


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_everything_is_known(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["keycad"]]
    drawing = keycad.read(data)
    assert not drawing.notes and not drawing.problem
    assert drawing.source.to_bytes() == data


def test_a_drawing():
    drawing = read("fine/LAYOFF")
    assert (drawing.program, drawing.unit, drawing.objects[0].kind) == ("Key CAD Complete", "m", "sheet")
    assert [(layer.name, layer.colour.number, layer.visible) for layer in list(drawing.layers.values())[:3]] == [
        ("1-Layer", 10, True),
        ("2-Layer", 9, False),
        ("3-Layer", 11, True),
    ]
    assert {item.layer for item in drawing.objects} == {1, 2}
    assert {layer.scale for layer in drawing.layers.values()} == {12}
    assert read("fine/SCALE4").layers[1].scale == 48
    assert read("DIAL").layers[1].scale == 1
    assert read("fine/SHEETB").objects[0].shapes[0].points[2] == feet(16, 10)
    assert read("fine/LINERED").layers[1].colour.number == 4
    assert read("fine/LAYNEW").layers[17].name == "PIPES"


def test_shapes_are_what_was_typed():
    assert only("fine/LINEFRAC").points == [feet(1.234567, 2.345678), feet(7.654321, 3.456789)]
    circle = only("CIRCLE")
    assert (*circle.centre, circle.radius) == feet(5, 4, 2)
    arc = only("fine/ARC30")
    assert sorted((math.degrees(arc.start) % 360, math.degrees(arc.end) % 360)) == pytest.approx([30, 90], abs=0.01)
    ellipse = only("fine/ELLIPSE")
    assert (ellipse.centre, ellipse.radii) == (feet(5, 4), feet(3, 1))
    assert only("fine/CIRCASP").radii == feet(2, 4)
    assert only("BEZIER").points == [feet(2, 2), feet(4, 6), feet(7, 2)]
    assert only("POLYLINE").points == [feet(1, 1), feet(4, 1), feet(4, 3), feet(6, 4)]
    assert only("SPLINE").parts[1].points == [feet(1, 1), feet(3, 4), feet(5, 2), feet(7, 4)]
    assert only("TAPE").points[:3] == [feet(1, 1), feet(5, 1), feet(5, 4)]
    assert only("PENTAGON").points[0] == feet(7, 4)
    assert len(only("fine/HEXAGON").points) == 6
    assert len(read("fine/MANY").objects) == 337


def test_text():
    text = only("TEXT")
    width = 0.2 * tables.tables.LETTER_WIDTH
    assert (text.text, text.width, text.angle) == ("Old CAD 123", pytest.approx(width * FOOT, abs=1e-6), 0)
    assert text.position[0] == pytest.approx(2 * FOOT, abs=1e-6)
    assert math.degrees(only("fine/TEXT45").angle) == pytest.approx(45)
    assert only("fine/TEXTACC").text == "Café ÄÖÜ ß°"
    # A centred text and one to the right of a point are saved by their left ends, so they say how wide it is.
    for name, left in (("fine/TEXTC", 3.722), ("fine/TEXTR", 3.445)):
        assert only(name).position[0] == pytest.approx(left * FOOT, abs=0.0005 * FOOT)
    assert only("fine/TEXTF2").font == letters.SECOND


def test_lines():
    pens = {name: only(f"fine/{name}").pen for name in ("LINEBASE", "LINEFAT", "LINEPHAN", "DASHWIDE", "LINEFENC")}
    assert [pen.weight for pen in pens.values()] == [1, 5, 1, 1, 1]
    assert pens["LINEPHAN"].dashes == tuple(size / 16 for size in tables.PHANTOM)
    assert pens["DASHWIDE"].dashes == (1 / 16, 1 / 32)
    assert pens["LINEFENC"].name == "fence"
    assert read("fine/LINENONE").objects[1].shapes == []
    assert read("LINETHIK").objects[1].shapes[0].pen.weight == 3


def test_fills():
    brick, blank = (item.shapes[0].fill for item in read("fine/HOLE").objects[1:])
    assert brick.lines and blank.cover == 0 and blank.back.number == 0
    assert only("fine/BOXSOLID").fill == shapes.Fill()
    solid, clear = (only(f"fine/{name}").fill for name in ("BOXPAT3", "BOXSEE"))
    assert solid.dots == clear.dots and solid.back and not clear.back


def test_symbols():
    drawing = read("fine/SYMTURN")
    (symbol,), (_, copy) = drawing.symbols, drawing.objects
    use = copy.shapes[0]
    assert (use.name, use.target, math.degrees(use.place.angle)) == ("SYM", symbol.id, pytest.approx(90))
    assert read("fine/SYMUNEVN").objects[1].shapes[0].place.scale == pytest.approx((2, 0.5))
    library = oldcad.read(DATA / "fine" / "SYMTWO.LIB")
    assert [symbol.name for symbol in library.symbols] == ["SYM", "OUTER"] and not library.objects


@pytest.mark.parametrize(
    ("name", "text"),
    [
        ("fine/DIMNOTCH", "3.162 FT"),
        ("fine/UNITIN", "37.947 IN"),
        ("fine/UNITMM", "948.683 MM"),
        ("DIAMETER", "4.000 FT"),
        ("RADIUS", "2.000 FT"),
        ("ANGLE", "326.310"),
    ],
)
def test_labels(name, text):
    drawn = [shape for item in read(name).objects for shape in item.drawn or () if isinstance(shape, shapes.Text)]
    assert [shape.text.strip() for shape in drawn] == [text]


def things(drawing):
    """The lines, circles and texts that are in an export as they are, in metres."""
    lines, circles, texts = [], [], []
    for found in drawing.walk():
        shape = found.shape
        shape = shape.boundaries[0] if isinstance(shape, shapes.Area) else shape
        shape = shapes.Line(shape, None, True) if isinstance(shape, list) else shape
        place = found.place or shapes.Place()
        if isinstance(shape, shapes.Line):
            points = [place.point(point)[:2] for point in shape.points]
            lines.append(points + points[:1] if shape.closed else points)
        elif isinstance(shape, shapes.Arc):
            size = math.sqrt(math.prod(place.scale))
            circles.append((*place.point(shape.centre)[:2], shape.radius * size, abs(shape.end - shape.start)))
        elif isinstance(shape, shapes.Text):
            texts.append((shape.text, *shape.position[:2], shape.angle))
    return lines, circles, texts


@pytest.mark.parametrize("path", EXPORTS, ids=lambda path: path.stem)
def test_is_what_the_program_exports(path):
    drawing, export = oldcad.read(path.with_suffix(".KCF")), oldcad.read(path)
    for layer in drawing.layers.values():
        layer.visible = True  # an export has what's hidden too
    for item in drawing.objects:
        item.drawn = [] if item.source.kind in raw.LABELS else None
    (lines, circles, texts), (their_lines, their_circles, their_texts) = things(drawing), things(export)
    near = 1e-4 if path.stem != "LINEBIG" else 10

    def same(one, other):
        return len(one) == len(other) and all(math.dist(a, b) < near for a, b in zip(one, other, strict=True))

    if path.stem not in TAPES:
        for line in lines:
            assert any(same(line, one) or same(line[::-1], one) for one in their_lines)
    if path.stem != "SYMUNEVN":  # has an ellipse
        for circle in circles:
            assert any(math.dist(circle, one) < 1e-4 for one in their_circles)
    accents = path.stem == "TEXTACC"  # are in DOS's letters there
    assert len(texts) <= len(their_texts)
    for text, x, y, angle in texts:
        found = [one for one in their_texts if accents or one[0] == text]
        # Their texts are 0.0231 of a letter's height further up, which isn't where they're drawn.
        assert any(math.dist((x, y, angle), one[1:]) < 0.03 for one in found)


def test_damaged_files():
    data = (DATA / "fine" / "EVERY.KCF").read_bytes()
    for size in range(0, len(data), 7):
        try:
            drawing = keycad.read(data[:size], tolerant=True)
        except FormatError:
            assert size < 20
        else:
            assert drawing.problem
            with pytest.raises(FormatError):
                keycad.read(data[:size])
    for place in range(20, len(data), 11):
        spoilt = bytearray(data)
        spoilt[place] ^= 0xFF
        keycad.read(bytes(spoilt), tolerant=True)


def test_unknown_things():
    document = Document.parse((DATA / "LINE.KCF").read_bytes())
    document.objects.append(Record(99, b"something"))
    drawing = keycad.read(document.to_bytes())
    assert [note.text for note in drawing.notes] == ["There's an object of a kind that oldcad doesn't know"]
    assert drawing.objects[-1].source.data == b"something"


def test_text_in_a_mirrored_copy_is_readable():
    """As the program plotted it."""
    document = Document.parse((DATA / "TEXT.KCF").read_bytes())
    text = document.objects.pop()
    document.symbols = [raw.Symbol(Record(raw.SYMBOL, b"\0\0\x01A"), [text])]
    looks = text.data[: raw.LOOKS.size]
    document.objects = [Record(raw.COPY, looks + pack(1, 1, -1, 1, 0, 0) + struct.pack("<H", 1))]
    copy = keycad.read(document.to_bytes()).objects[0]
    assert copy.shapes[0].place.mirrored
    (shown,) = copy.drawn
    assert not shown.mirrored and shown.angle == 0 and shown.position[0] == pytest.approx(1 - 2 * FOOT)
