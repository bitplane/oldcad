"""What's read from CAD Vantage files, against the numbers that were typed when they were drawn."""

import math
import random
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadvantage
from oldcad.formats.cadvantage import document as raw
from oldcad.formats.cadvantage import tables
from oldcad.formats.cadvantage.convert import convert
from oldcad.formats.cadvantage.document import Document, Element, Font, Header
from oldcad.model.shapes import Arc, Line, Lines, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "cad-vantage"
FILES = sorted(MINE.rglob("*.dwg"))
near = pytest.approx


def read(name):
    return oldcad.read(MINE / f"{name}.dwg")


def shapes(name):
    return [shape for item in read(name).objects for shape in item.shapes]


def made(*elements, fonts=(), scale=20.0):
    return convert(Document(Header(scale=scale), list(elements), list(fonts)))


def text(words=b"ABC", font=0, angle=0, turned=0, align=raw.BASELINE, height=0.5):
    return Element(raw.TEXT, 10.0, 20.0, (font, height, angle, turned, align, len(words) + 1), 0, words + b"\0")


def font(name, number=0):
    return Font(number, name.ljust(32, b"\0"))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["cadvantage"]]
    drawing = oldcad.read(path)
    assert not drawing.problem
    assert cadvantage.write(drawing) == (data, [])


def test_there_are_files():
    assert len(FILES) == 70


def test_lines():
    found = shapes("02-lines")
    assert [shape.pen.dots for shape in found[:5]] == list(tables.DASHES)
    wide = [shape.pen.width for shape in found if shape.pen.width]
    assert len(wide) >= 3 and all(shape.pen.round for shape in found if shape.pen.width)
    (one,) = shapes("fine/lcblack")
    assert one.points == [near((10, 80)), near((60, 80))] and one.pen.colour.rgb == (0, 0, 0)
    assert shapes("fine/lwide")[0].pen.width == 2
    assert shapes("fine/ltdash")[0].pen.dots == (18, 6)
    assert [shapes(f"fine/lc{name}")[0].pen.colour.rgb for name in ("red", "white")] == [(255, 0, 0), (255, 255, 255)]


def test_circles_and_arcs():
    (circle,), (arc,) = shapes("fine/circle"), shapes("fine/arc")
    assert (circle.centre, circle.radius, circle.end) == (near((60, 50)), 20, near(math.tau))
    assert (arc.centre, arc.radius, arc.start, arc.end) == (near((60, 50)), 20, 0, near(math.pi / 2))
    whole = [shape for shape in shapes("04-circles-arcs") if shape.end - shape.start == near(math.tau)]
    kinds = [item.kind for item in read("04-circles-arcs").objects]
    assert len(whole) == kinds.count("circle") + 1  # as one arc has the same angle twice


def test_points():
    (plus,), (cross,) = shapes("fine/ptplus"), shapes("fine/ptx")
    assert plus.lines == [[near((59, 50)), near((61, 50))], [near((60, 49)), near((60, 51))]]
    assert cross.lines[0] == [near((59, 49)), near((61, 51))]
    assert [type(shape) for shape in shapes("05-points")[:16:4]] == [Lines, Lines, Arc, Line]


def test_the_scale_is_for_the_paper():
    """10 units to an inch of it, so a unit is 2.54 millimetres."""
    (layer,) = read("fine/scale10").layers.values()
    assert 1 / layer.scale == near(2.54)
    (big,), (small,) = ([one for one in shapes(name) if one.font == "Arial"] for name in ("09-scale-50", "10-scale-10"))
    assert big.height == near(5 * small.height)


def test_texts():
    (plain,), (big,) = shapes("fine/txbase"), shapes("fine/txsize36")
    assert plain.text == "AB" and big.height == near(plain.height * 36 / 24)
    # The top of its place is at 50, and capitals are a bit lower.
    assert 50 - 24 / 72 * 20 < plain.position[1] < plain.position[1] + plain.height < 50
    (middle,) = shapes("fine/txcb")
    assert (middle.align, middle.position) == ("centre", near((60, 50)))
    assert shapes("fine/txang30")[0].angle == near(math.radians(30))
    assert shapes("fine/txbold")[0].bold and not plain.bold
    assert shapes("fine/txital")[0].slant and shapes("fine/txunder")[0].underlined
    struck, line = shapes("fine/txstrike")
    assert struck.position[1] < line.points[0][1] < struck.position[1] + struck.height


def test_alignment():
    texts = [shape for shape in shapes("06-text-justify") if isinstance(shape, Text)]
    assert [one.text.split()[0].replace("center", "centre") for one in texts] == [one.align for one in texts]
    for one, y in zip(texts, (85, 85, 85, 55, 55, 55, 25, 25, 25), strict=True):
        assert {85: one.position[1] < y - 4, 55: one.position[1] == y, 25: y < one.position[1] < y + 2}[y]


def test_angles():
    found = {shape.text: round(math.degrees(shape.angle), 6) for shape in shapes("07-text-angle")}
    assert found.pop("minus 30") == 330 and found.pop("22.5") == 22.5
    assert all(name == f"{angle:g} deg" for name, angle in found.items())


def test_letters():
    assert [shape.text for shape in shapes("11-characters")][4] == "é ü ñ ß ° ± ø £"
    (greek, _) = read("fine/symbol").objects
    assert (greek.shapes[0].text, greek.drawn[0].text) == ("abc", "αβχ")


def test_a_text_without_a_font():
    """It's in the System font, at one size and never turned."""
    drawing = read("fine/fnt2")
    assert [shape.font for item in drawing.objects for shape in item.shapes] == ["Arial", "System"]
    assert any("without sizes" in note.text for note in drawing.notes)
    assert made(text(font=-1, angle=1.0)).objects[0].shapes[0].angle == 0
    drawing = made(text(font=7))
    assert any("isn't in the file" in note.text for note in drawing.notes)


@pytest.mark.parametrize(
    ("angle", "turned", "quarters"),
    [
        *((30, 0, 0), (44, 0, 0), (46, 0, 1), (90, 0, 1), (135, 0, 2), (180, 0, 2), (270, 0, 3)),
        *((0, 44, 0), (0, 46, 1), (0, 180, 2), (0, 314, 3), (0, 316, 0)),
        *((30, 30, 1), (30, 330, 0), (90, 90, 2), (90, 270, 0), (180, 90, 3), (180, 180, 0), (20, 20, 0)),
    ],
)
def test_fonts_made_of_lines_turn_by_quarters(angle, turned, quarters):
    """As Windows 3.1 showed them in the program."""
    (item,) = made(text(angle=math.radians(angle), turned=math.radians(turned)), fonts=[font(b"Roman")]).objects
    assert item.shapes[0].angle == near(math.radians(angle))
    if not quarters:
        assert item.drawn is None
        return
    assert [shape.text for shape in item.drawn] == list("ABC")
    assert all(shape.angle == near(math.radians(angle - 90 * quarters)) for shape in item.drawn)


def test_odd_numbers_look_as_they_do_in_the_program():
    def one(kind, *values):
        return made(Element(kind, 50.0, 50.0, values)).objects[0].shapes

    assert one(raw.LINE, 0, -3.0, 60.0, 50.0)[0].pen.width == 3
    assert one(raw.LINE, -1, 0.0, 60.0, 50.0)[0].pen.dots == ()
    assert one(raw.LINE, 5, 3.0, 60.0, 50.0) == []
    assert one(raw.CIRCLE, 0, 0.0, -5.0)[0].radius == 5
    assert one(raw.CIRCLE, 0, 4.0, 0.0) == []
    assert one(raw.ARC, 0, 0.0, 0.0, 1.0, -5.0)[0].start == near(math.pi)
    assert one(raw.POINT, 0, 2.0) == one(raw.POINT, 1, 2.0) == one(raw.POINT, 9, 2.0)


def test_numbers_that_cannot_be_right():
    for value in (math.nan, math.inf, 1e300):
        drawing = made(Element(raw.LINE, 0.0, 0.0, (0, 0.0, value, 1.0)), text(), fonts=[font(b"Arial")], scale=value)
        assert drawing.objects[0].shapes == [] and len(drawing.notes) == 2
        raster.draw(drawing, (50, 50))


def test_other_programs_files_are_not_taken():
    others = (path for folder in DATA.iterdir() if folder.name != "cad-vantage" for path in folder.rglob("*"))
    taken = []
    for path in others:
        if path.is_file():
            with path.open("rb") as file:
                taken += [path] * cadvantage.accepts(file.read(100))
    assert not taken
    for version in (b"AC1009", b"AC1015"):
        assert oldcad.FORMATS["cadvantage"] not in oldcad.identify(version + bytes(500))


@pytest.mark.parametrize("size", [0, 5, 12, 101, 105, 111, 130, 500, 1000, 1690])
def test_cut_short(size):
    data = (MINE / "08-fonts.dwg").read_bytes()[:size]
    with pytest.raises(FormatError):
        cadvantage.read(data)
    if size < 111:
        with pytest.raises(FormatError):
            cadvantage.read(data, tolerant=True)
        return
    drawing = cadvantage.read(data, tolerant=True)
    assert drawing.problem and cadvantage.write(drawing)[0] == data


def test_something_unknown_in_the_middle():
    """What's before it can be read, and so can the fonts."""
    data = (MINE / "08-fonts.dwg").read_bytes()
    place = 250
    data = data[:place] + struct.pack("<h", 3) + data[place + 2 :]
    with pytest.raises(FormatError):
        cadvantage.read(data)
    drawing = cadvantage.read(data, tolerant=True)
    assert len(drawing.objects) == 2 and len(drawing.source.fonts) == 10
    assert "kind of object" in drawing.problem and cadvantage.write(drawing)[0] == data
    drawing.objects.pop()
    data, notes = cadvantage.write(drawing)
    assert not cadvantage.read(data).problem
    assert any("couldn't be read" in note.text for note in notes)


@pytest.mark.parametrize("seed", range(60))
def test_damage(seed):
    chance = random.Random(seed)
    name = chance.choice(["compass", "08-fonts", "22-orientation", "05-points", "fine/vra30o30"])
    data = bytearray((MINE / f"{name}.dwg").read_bytes())
    for _ in range(chance.choice([1, 5, 50])):
        data[chance.randrange(len(data))] = chance.randrange(256)
    try:
        drawing = cadvantage.read(bytes(data), tolerant=True)
    except FormatError:
        return
    assert drawing.source.to_bytes() == bytes(data)
    raster.draw(drawing, (60, 60))
