"""Writing TurboDraw's drawings. The program itself has opened files like these, and saved them with the same records."""

import itertools
import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import turbodraw
from oldcad.formats.turbodraw import document as raw
from oldcad.formats.turbodraw.document import Document
from oldcad.model import drawing
from oldcad.model.drawing import Layer, Object, Sheet, View
from oldcad.model.shapes import BY_LAYER, Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Pen, Text

DATA = Path(__file__).parents[1] / "data" / "turbodraw"
FILES = sorted(DATA.rglob("*.DRW"))
BLACK, WHITE, RED = (Pen(colour=Colour(rgb=rgb)) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0)))
SQUARE = [(1, 1), (3, 1), (3, 3), (1, 3)]


def new(*shapes, unit="in", **more):
    objects = [Object(number, "thing", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return drawing.Drawing("test", objects, unit, **{"layers": {0: Layer(0, Colour(rgb=(0, 0, 0)))}} | more)


def elements(original):
    data, notes = turbodraw.write(original)
    return Document.parse(data).elements, [note.text for note in notes]


def plain(element):
    """What an element says, without the bytes that it doesn't use."""
    letters = element.letters if element.type in (raw.TEXT, raw.NAME) else b""
    return element.type, element.style, element.numbers, letters, element.first, element.styles


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_an_unchanged_file_stays_the_same(path):
    assert turbodraw.write(oldcad.read(path)) == (path.read_bytes(), [])


# Without the arrowheads that are one thing, two lines of text together, or a curve that says it's wide.
ANEW = [path for path in FILES if path.stem not in ("LIBRARY", "OBJNAME", "LIB_ALL", "TEXT", "ST_ARC")]


@pytest.mark.parametrize("path", ANEW, ids=lambda path: path.stem)
def test_a_drawing_that_is_written_anew_has_the_same_records(path):
    original = oldcad.read(path)
    found, notes = elements(replace(original, source=None))
    assert not notes
    assert list(map(plain, found)) == list(map(plain, original.source.elements))


def test_the_rest_stays_when_something_changes():
    original = oldcad.read(DATA / "SLED.DRW")
    gone = original.objects.pop(3)
    original.objects.append(Object(900, "line", shapes=[Line([(1, 1), (3, 1.5)], WHITE)], name="STRIP"))
    found, notes = elements(original)
    kept = [element for element in original.source.elements if not any(element is one for one in gone.source)]
    assert not notes and found[:-2] == kept
    assert (found[-2].type, found[-2].letters) == (raw.NAME, b"STRIP")
    assert found[-1].points == [(400, 2800), (1200, 2600)]


def test_links():
    """The last record has a 0, which is where the program stops, and no other does."""
    data, _ = turbodraw.write(new(Line(SQUARE, BLACK, True)))
    assert [bool(link) for link in Document.parse(data).links] == [True, True, True, False]


def test_shapes():
    found, _ = elements(
        new(
            Line(SQUARE, BLACK, True),
            Arc((5, 5), 1, 0, math.tau, BLACK),
            Ellipse((5, 5), (2, 1), math.pi / 2, 0, math.tau, BLACK),
            Ellipse((5, 5), (2, 1), 0.3, 0, math.tau, BLACK),
            Arc((5, 5), 1, math.pi, 0, BLACK),
            Arc((5, 5), 1, 0, math.radians(350), BLACK),
            Bezier([(1, 1), (2, 2), (3, 2), (4, 1), (5, 0), (6, 1), (7, 1)], BLACK),
        )
    )
    kinds = [element.type for element in found]
    assert kinds == [raw.LINE] * 4 + [raw.ELLIPSE] * 2 + [raw.BEZIER] * 4 + [raw.ARC] * 3 + [raw.BEZIER] * 2
    assert found[5].points == [(1600, 400), (2400, 2000)]
    assert found[10].points == [(1600, 1200), (2400, 1200)] and found[10].sweep == -796
    assert sum(element.first for element in found) == 7


def test_what_is_read_back_is_where_it_was():
    for start, turn in ((0.3, 1), (2, -3), (5, 4.5), (1, 6)):
        arc = Arc((4, 4), 2, start, start + turn, BLACK)
        again = turbodraw.read(turbodraw.write(new(arc, Line([(1, 1), (9, 1)], BLACK)))[0])
        pieces = again.objects[0].shapes
        assert sum(piece.end - piece.start for piece in pieces) == pytest.approx(turn, abs=0.02)
        assert max(math.dist(piece.centre, (4, 4)) for piece in pieces) < 0.02
    oval = Ellipse((4, 4), (3, 1), 0.5, 1, 4, BLACK)
    first, *_, last = elements(new(oval))[0]
    ends = [(4 + 3 * math.cos(way) * math.cos(0.5) - math.sin(way) * math.sin(0.5)) * 400 for way in (1, 4)]
    assert [first.points[0][0], last.points[-1][0]] == pytest.approx(ends, abs=0.6)


def test_nothing_that_stops_the_program():
    """It doesn't draw a line or an ellipse without a size, and it never comes back from some arcs like that."""
    tiny = [Line([(1, 1), (1, 1)], BLACK), Arc((2, 2), 1e-5, 0, 2, BLACK), Ellipse((1, 1), (0, 0), 0, 0, 7, BLACK)]
    found, _ = elements(new(Line(SQUARE, BLACK), *tiny, Ellipse((5, 5), (1, 0), 0, 0, math.tau, BLACK)))
    assert {element.type for element in found} == {raw.LINE}
    assert all(element.points[0] != element.points[1] for element in found)


def test_colours_change_with_the_paper():
    found, _ = elements(new(Line(SQUARE, BLACK), Line(SQUARE, RED), Line(SQUARE, Pen())))
    assert [element.colour for element in found if element.first] == [0, 4, 0]
    dark = new(Line(SQUARE, WHITE), paper=(0, 0, 0))
    assert [element.colour for element in elements(dark)[0]] == [0, 0, 0]
    faint = Line(SQUARE, Pen(colour=Colour(rgb=(51, 51, 51))))
    assert len(elements(new(faint, paper=(0, 0, 0)))[0]) == 3


def test_colours_by_layer():
    layers = {number: Layer(number, Colour(rgb=rgb)) for number, rgb in ((3, (0, 0, 255)), (4, (0, 255, 0)))}
    original = new(Line(SQUARE, Pen()), Line(SQUARE, Pen()), Area([SQUARE], Fill(BY_LAYER)), layers=layers)
    for item, layer in zip(original.objects, (3, 4, 4), strict=True):
        item.layer = layer
    assert [element.colour for element in elements(original)[0] if element.first] == [1, 2, 2]


def test_widths():
    lines = [Line([(1, 1), (3, 1)], replace(BLACK, width=width, on_paper=True)) for width in (0.1, 0.34, 0.5, 0.6)]
    found, _ = elements(new(*lines, sheets=[Sheet("", (11, 8.5), "in")], views={}))
    assert [element.look for element in found] == [0, 1, 2, 2]
    found, _ = elements(new(Line([(1, 1), (3, 1)], replace(BLACK, width=0.1))))
    ys = [y for element in found for _, y in element.points]
    assert (min(ys), max(ys)) == (2780, 2820) and len(found) > 6


def test_areas():
    """A narrow one is solid, and there are gaps in a wide one for what's on it."""
    wall = [(1, 1), (5, 1), (5, 1.08), (1, 1.08)]
    found, notes = elements(new(Area([wall], Fill(Colour(rgb=(0, 0, 0))))))
    rows = sorted({element.points[0][1] for element in found if element.look == 2})
    assert all(b - a <= 8 for a, b in itertools.pairwise(rows)) and len(rows) == 3
    assert "A filled area became lines" in notes
    hole = [(1.5, 1.5), (2.5, 1.5), (2.5, 2.5), (1.5, 2.5)]
    found, _ = elements(new(Area([SQUARE, hole], Fill(Colour(rgb=(255, 0, 0))))))
    assert {element.colour for element in found} == {4} and 40 < len(found) < 80
    inside = [element for element in found if 2210 < element.points[0][1] < 2590 and element.first is False]
    assert not [one for one in inside if min(x for x, _ in one.points) < 800 < max(x for x, _ in one.points)]


def test_an_area_that_cannot_be_seen():
    box = Area([SQUARE], Fill(Colour(rgb=(255, 255, 240))), BLACK)
    found, notes = elements(new(box))
    assert len(found) == 4 and "An area that's the colour of the paper doesn't hide what's behind it" in notes


def test_texts():
    texts = [
        Text((1, 5), "Usual", "x", 0.15, 0.1, pen=BLACK),
        Text((1, 4), "small", "x", 0.1, 0.05, pen=BLACK),
        Text((1, 3), "LARGE", "x", 0.22, 0.15, pen=BLACK),
        Text((5, 5), "ab", "x", 0.15, 0.1, align="right", pen=BLACK),
        Text((5, 4), "5° ±1 ♥", "x", 0.15, 0.1, pen=BLACK),
    ]
    found, _ = elements(new(*texts))
    assert [element.look for element in found] == [0, 1, 2, 0, 0]
    assert [element.letters for element in found[:4]] == [b"Usual", b"small", b"LARGE", b"ab"]
    assert found[4].letters.decode("cp437") == "5º +/-1 ?"
    again = [shape for item in turbodraw.read(turbodraw.write(new(*texts))[0]).objects for shape in item.shapes]
    assert again[0].position == pytest.approx((1, 5), abs=0.002)
    assert again[3].position[0] + again[3].length == pytest.approx(5, abs=0.002)


def test_texts_that_become_lines():
    turned = Text((4, 4), "Up", "x", 0.15, 0.1, math.pi / 2, pen=BLACK)
    _, *found = elements(new(Line([(1, 1), (9, 1)], BLACK), turned))[0]
    assert {element.type for element in found} == {raw.LINE}
    xs, ys = zip(*(point for element in found for point in element.points), strict=True)
    assert max(ys) - min(ys) > max(xs) - min(xs) - 30 and 1530 < min(xs) and max(xs) < 1625
    assert {element.type for element in elements(new(Text((1, 1), "BIG.", "x", 1, 0.6, pen=BLACK)))[0]} == {raw.LINE}


def test_a_long_text_goes_on_in_more_records():
    found, _ = elements(new(Text((0.1, 1), "abcdefghijklmnopqrst", "x", 0.15, 0.1, pen=BLACK)))
    assert len(found[0].data) == 36 and found[0].letters == b"abcdefghijklmnopqrst"


@pytest.mark.parametrize(
    ("shape", "unit", "sheet", "scale"),
    [
        (Line([(1, 1), (9, 7)], BLACK), "in", "A", 1),
        (Line([(0, 0), (30, 20)], BLACK), "in", "D", 1),
        (Line([(0, 0), (20, 30)], BLACK), "in", "D'", 1),
        (Line([(0, 0), (12000, 8000)], BLACK), "mm", "A", 50),
        (Line([(0, 0), (3, 2)], BLACK), "mm", "A", 0.05),
    ],
)
def test_sheets_and_scales(shape, unit, sheet, scale):
    data, notes = turbodraw.write(new(shape, unit=unit))
    again = turbodraw.read(data)
    (line,) = again.objects[0].shapes
    size = math.dist(*shape.points) * (1 if unit == "in" else 1 / 25.4)
    assert again.front.name == sheet and math.dist(*line.points) * scale == pytest.approx(size, rel=0.002)
    assert all(0 <= x <= again.front.size[0] and 0 <= y <= again.front.size[1] for x, y in line.points)
    assert any("on the sheet" in note.text for note in notes) == (scale != 1)


def test_the_scale_of_a_layer():
    layers = {0: Layer(0, Colour(rgb=(0, 0, 0)), scale=48)}
    data, notes = turbodraw.write(new(Line([(0, 0), (20, 15)], BLACK), unit="ft", layers=layers))
    (line,) = turbodraw.read(data).objects[0].shapes
    assert math.dist(*line.points) == pytest.approx(25 * 12 / 48, abs=0.01)
    assert "It's at 1:48 on the sheet" in [note.text for note in notes]


def test_a_sheet_that_the_program_has_stays():
    line = Line([(1, 1), (5, 5)], BLACK)
    original = new(line, sheets=[Sheet("", (17, 11), "in")], views={1: View()})
    original.objects[0].view = 1
    again = turbodraw.read(turbodraw.write(original)[0])
    assert again.front.name == "B" and again.objects[0].shapes[0].points == [(0.5, 0.75), (4.5, 4.75)]


def test_the_scale_of_a_sheet():
    """It doesn't matter whether the layers have it, or a view."""
    layers = {0: Layer(0, Colour(rgb=(0, 0, 0)), scale=10)}
    sheet = Sheet("", (11, 8.5), "in")
    (line,) = elements(new(Line([(10, 10), (60, 40)], BLACK), sheets=[sheet], layers=layers))[0]
    assert line.points == [(300, 2900), (2300, 1700)]


def test_something_far_from_the_rest():
    lines = [Line([(1, 1 + row), (9, 1 + row)], BLACK) for row in range(5)]
    found, notes = elements(new(*lines, Line([(1e6, 1e6), (1e6, 2e6)], BLACK)))
    assert len(found) == 5 and "Something that's too far away for TurboDraw was left out" in notes


def test_too_much():
    """The program shows nothing of a file with too many records. Lines in areas are the first to go."""
    wall = [(0, 0), (10, 0), (10, 0.09), (0, 0.09)]
    many = [Area([[(x, y + row * 0.0001) for x, y in wall]], Fill(Colour(rgb=(0, 0, 0)))) for row in range(3200)]
    found, _ = elements(new(*many))
    assert 3200 * 4 < len(found) <= 24000
    with pytest.raises(oldcad.FormatError, match="records"):
        turbodraw.write(new(Line([(x % 7, x % 5) for x in range(25000)], BLACK)))


def test_nothing():
    data, _ = turbodraw.write(new())
    assert len(data) == 16 and not turbodraw.read(data).objects


def test_names_are_cut():
    original = new(Line([(1, 1), (2, 2)], BLACK))
    original.objects[0].name = "a name that's too long"
    found, notes = elements(original)
    assert found[0].letters == b"a name that" and "The name of an object was cut to 11 letters" in notes
