"""Writing First CADD's drawings. The program itself has opened files like these, and saved them again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import firstcadd
from oldcad.formats.firstcadd import document as raw
from oldcad.formats.firstcadd.document import Document
from oldcad.model import drawing
from oldcad.model.drawing import Object
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Pen, Place, Reference, Text

DATA = Path(__file__).parents[1] / "data" / "first-cadd-atari"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in (".DWG", ".CMP", ".FNT"))
RED = Pen(colour=Colour(2, (255, 0, 0)))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_an_unchanged_file_stays_the_same(path):
    assert firstcadd.write(oldcad.read(path)) == (path.read_bytes(), [])


def records(original):
    data, notes = firstcadd.write(original)
    return Document.parse(data).records, [note.text for note in notes]


def new(*shapes, **more):
    objects = [Object(number, "thing", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {0: drawing.Layer(0, Colour(1, (0, 0, 0)))}
    return drawing.Drawing("test", objects, "in", layers=layers, **more)


def same_records(one, other, near=2e-6):
    looks = [
        [(record.kind, record.layer, record.colour, record.style, len(record.points)) for record in found]
        for found in (one, other)
    ]
    assert looks[0] == looks[1]
    for a, b in zip(one, other, strict=True):
        for point, there in zip(a.points, b.points, strict=True):
            assert math.dist(point, there) <= near * max(1, *map(abs, there))


# Without letters, and without anything stretched.
PLAIN = [
    "POINT",
    "LINE",
    "LINECOL",
    "LINETYPE",
    "LINELAY",
    "RECT",
    "POLYGON",
    "CIRC2",
    "COMP",
    "CURVE",
    "fine/NEST3",
    "fine/MANY",
    "fine/CPL1",
]


@pytest.mark.parametrize("name", PLAIN)
def test_a_drawing_that_is_written_anew_has_the_same_records(name):
    """The shapes alone give the program's own records again, down to how it says a polygon or a curve."""
    original = oldcad.read(DATA / f"{name}.DWG")
    theirs = original.source.records
    found, _ = records(replace(original, source=None))
    same_records(found, theirs, 1e-4 if name == "CURVE" else 2e-6)
    assert [record.name for record in found] == [record.name for record in theirs]
    if name != "LINE":
        numbers = [record.component for record in theirs if record.kind != raw.POLYGON]
        assert [record.component for record in found if record.kind != raw.POLYGON] == numbers


def test_the_rest_stays_when_something_changes():
    original = oldcad.read(DATA / "porch-rail/PORCH.DWG")
    theirs = original.source.records
    gone = original.objects.pop(3)
    found, notes = records(original)
    assert not notes
    kept = [record for record in theirs if record is not gone.source]
    assert found == kept


def test_a_new_text_has_its_own_letters():
    original = oldcad.read(DATA / "TEXT.DWG")
    known = replace(original.objects[0].shapes[0], text="PLANE", position=(1, 2))
    original.objects.append(Object(90, "text", 0, shapes=[known]))
    found, notes = records(original)
    assert not notes and len(found) == len(original.source.records) + 5
    assert [record.name for record in found[-5:]] == [b"MAINP", b"MAINL", b"MAINA", b"MAINN", b"MAINE"]
    original.objects[-1].shapes = [replace(known, text="PLUM")]
    found, notes = records(original)
    assert notes and [record.name for record in found[-4:]] == [b"OLDCADP", b"OLDCADL", b"OLDCADU", b"OLDCADM"]
    defined = {record.name for record in found if record.kind == raw.LETTER}
    assert {record.name for record in found if record.kind == raw.PLACED_LETTER} == defined


def test_a_new_text_is_as_long_as_it_was():
    text = Text((3, 4), "ab c", "Other", 2, 1.5, math.radians(30), length=20, pen=RED)
    again = firstcadd.read(firstcadd.write(new(text))[0])
    (shape,) = again.objects[0].shapes
    assert (shape.text, shape.height, shape.pen.colour.number) == ("ab c", 2, 2)
    assert (shape.length, math.degrees(shape.angle)) == pytest.approx((20, 30))
    assert not [record for record in again.source.records if record.kind == raw.LETTER and not record.name]


def test_shapes():
    square = Line([(0, 0), (2, 0), (2, 1), (0, 1)], RED, True)
    found, _ = records(
        new(
            square,
            Arc((5, 5), 2, 0, math.tau, RED),
            Arc((5, 5), 2, math.pi, 0, RED),
            Ellipse((0, 0), (3, 1), math.pi / 2, 0, math.tau, RED),
            Line([(0, 0), (1, 0), (1, 5)], RED),
        )
    )
    kinds = [record.kind for record in found]
    assert kinds == [raw.RECTANGLE, raw.CIRCLE, raw.ARC, raw.ELLIPSE, raw.LINE, raw.LINE]
    assert found[1].points == [(5, 5), (7, 5)]
    assert found[2].points[1] == pytest.approx((5, 7))
    ends = [value for point in found[3].points for value in point]
    assert ends == pytest.approx([0, -3, 0, 3, 1, 0, -1, 0], abs=1e-6)
    assert all(record.colour == 2 for record in found)


def test_other_curves():
    curve = Bezier([(0, 0), (0, 10), (10, 10), (10, 0)], RED)
    data, notes = firstcadd.write(new(curve))
    (item,) = firstcadd.read(data).objects
    assert item.kind == "curve" and len(item.source.points) < 60 and notes
    top = max(y for _, y in item.shapes[0].points)
    assert top == pytest.approx(7.5, abs=0.01)
    assert min(math.dist(point, (5, 7.5)) for point in item.shapes[0].points) < 0.3


def test_a_stretched_copy_with_a_circle_comes_apart():
    """As the program would leave the circle round."""
    symbol = Object(50, "symbol", name="a very long name", children=[])
    symbol.children = [Object(51, "arc", shapes=[Arc((0, 0), 1, 0, math.tau, RED)])]
    even = Reference(symbol.name, Place.at((5, 5), (2, 2), 1), 50)
    uneven = Reference(symbol.name, Place.at((5, 5), (2, 1)), 50)
    found, notes = records(new(even, uneven, symbols=[symbol]))
    assert [record.kind for record in found] == [30, 10, 31, 32, 12]
    assert found[0].name == found[3].name == b"A_VERY_LONG_"
    assert "A copy of a symbol became loose shapes" in notes


def test_a_filled_area_becomes_lines():
    area = Area([[(0, 0), (4, 0), (4, 4), (0, 4)]], Fill(Colour(2, (255, 0, 0))))
    found, notes = records(new(area))
    assert "A filled area became lines" in notes and {record.kind for record in found} <= {raw.LINE, raw.RECTANGLE}


def test_too_many_symbols():
    symbols = [
        Object(
            1000 + 2 * n,
            "symbol",
            name=f"S{n}",
            children=[Object(1001 + 2 * n, "l", shapes=[Line([(0, 0), (n, 1)], RED)])],
        )
        for n in range(300)
    ]
    found, notes = records(new(*(Reference(item.name, Place(), item.id) for item in symbols), symbols=symbols))
    assert [record.kind for record in found] == [raw.LINE] * 300 and notes


def test_a_component_stays_one():
    original = oldcad.read(DATA / "PAD.CMP")
    original.symbols[0].children[1].shapes = [Arc((2, 2), 1.5, 0, math.tau, RED)]
    found, _ = records(original)
    assert [record.kind for record in found] == [raw.COMPONENT, raw.RECTANGLE, raw.CIRCLE, raw.COMPONENT_END]
    assert found[2].points == [(2, 2), (3.5, 2)]


def test_the_pc_s_kind_stays_that():
    original = oldcad.read(DATA / "COMPPC.DWG")
    original.objects.pop(0)
    data, _ = firstcadd.write(original)
    again = firstcadd.read(data)
    assert again.source.for_pc and len(again.objects) == len(original.objects)


def test_too_far_away():
    with pytest.raises(oldcad.FormatError):
        firstcadd.write(new(Line([(0, 0), (1e30, 0)], RED)))


def test_nothing():
    assert firstcadd.write(new())[0] == (DATA / "fine/EMPTY.DWG").read_bytes()
