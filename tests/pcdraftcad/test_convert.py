"""Drawings that PC-Draft-CAD saved, against the numbers that were typed for them."""

import itertools
import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import pcdraftcad
from oldcad.formats.pcdraftcad import document as raw
from oldcad.formats.pcdraftcad.curves import smooth
from oldcad.formats.pcdraftcad.dimensions import figure
from oldcad.model.shapes import Arc, Area, Bezier, Conic, Dimension, Ellipse, Line, Lines, Text

DATA = Path(__file__).parents[1] / "data" / "pc-draft-cad"
FILES = [path for path in sorted(DATA.rglob("*")) if path.suffix in (".dwg", ".lib", ".cav")]
near = pytest.approx


def shapes(name, exact=True):
    """All the shapes of a drawing where they are, in the program's own units with y down."""
    drawing = oldcad.read(DATA / name)
    scale = drawing.source.header.scale
    symbols = {symbol.id: symbol for symbol in drawing.symbols}

    def moved(place, point):
        x, y = place.point(point)[:2]
        return round(x / scale, 3), round(-y / scale, 3)

    for item in drawing.objects:
        for copy in item.shapes:
            for child in symbols[copy.target].children:
                for shape in child.shapes if exact else child.picture:
                    yield shape, lambda point, place=copy.place: moved(place, point)


def test_typed_shapes():
    found = list(shapes("shapes.dwg"))
    line, box, circle, other, quarter, most, ellipse, bent, joined, curve, *lines = found
    at = line[1]
    assert [at(point) for point in line[0].points] == [(14800, 13100), (15000, 13200)]
    assert at(box[0].points[0]) == (15100, 13100) and at(box[0].points[2]) == (15300, 13200) and box[0].closed
    assert (at(circle[0].centre), circle[0].radius * 16) == ((15500, 13160), near(80))
    assert (at(other[0].centre), other[0].radius * 16) == ((15780, 13200), near(80))
    for (arc, _), centre, ends in (
        (quarter, (16000, 13200), {(16100, 13200), (16000, 13100)}),
        (most, (16300, 13200), {(16380, 13200), (16300, 13100 + 20)}),
    ):
        assert isinstance(arc, Arc) and at(arc.centre) == centre
        x, y = arc.centre
        assert {
            at((x + arc.radius * math.cos(turn), y + arc.radius * math.sin(turn))) for turn in (arc.start, arc.end)
        } == ends
    assert [round(abs(arc.end - arc.start), 3) for arc, _ in (quarter, most)] == [1.571, 4.712]
    assert isinstance(ellipse[0], Ellipse)
    assert (at(ellipse[0].centre), ellipse[0].radii) == ((16650, 13150), (150 / 16, 50 / 16))
    assert isinstance(bent[0], Conic)
    assert [at(point) for point in (bent[0].start, bent[0].corner, bent[0].end)] == [
        (14800, 13500),
        (14900, 13400),
        (15100, 13500),
    ]
    assert [at(point) for point in joined[0].points] == [(15200, 13400), (15300, 13500), (15400, 13400), (15500, 13500)]
    assert isinstance(curve[0], Bezier)
    assert [at(point) for point in curve[0].points[::3]] == [
        (15600, 13400),
        (15700, 13500),
        (15800, 13400),
        (15900, 13500),
    ]
    assert [at(point) for shape, _ in lines for point in shape.points] == [
        (16000, 13400),
        (16200, 13500),
        (16300, 13500),
        (16100, 13400),
    ]


def test_double_lines_are_64_apart():
    found = [(shape, at) for shape, at in shapes("dblends.dwg") if isinstance(shape, Lines)]
    assert len(found) == 21
    (left, right), at = found[0][0].lines, found[0][1]
    assert abs(at(left[0])[1] - at(right[0])[1]) == 64


def test_texts():
    drawing = oldcad.read(DATA / "text.dwg")
    texts = [shape for shape, _ in shapes("text.dwg") if isinstance(shape, Text)]
    assert [text.text for text in texts][4:7] == ["Half", "One", "Three"]
    assert [round(text.height * 16) for text in texts[4:7]] == [39, 78, 234]
    assert [round(math.degrees(text.angle)) for text in texts[7:]] == [0, 45, 90, 180, 270, 330]
    assert any("font" in note.text for note in drawing.notes)


def test_dimensions():
    found = [shape for shape, _ in shapes("fine/dimlen.dwg") if isinstance(shape, Dimension)]
    assert [abs(shape.places[1][0] - shape.places[0][0]) for shape in found] == [1, 10, 100]
    seen = [shape.text for shape, _ in shapes("smithy.dwg", False) if isinstance(shape, Text) and "'" in shape.text]
    assert seen == ["20'- 0\"", "11'- 0\"", "5'- 0\""]


def test_figures():
    """As the program printed them."""
    assert [figure(value) for value in (25, 10, 12.5)] == ["2'- 1\"", "0'- 10\"", "1'- 0 1 /2\""]
    assert figure(8.8125, True) == "0'- 8 13/16\""


def test_copies():
    drawing = oldcad.read(DATA / "objects.dwg")
    places = [shape.place for item in drawing.objects for shape in item.shapes if shape.name == "arrow"]
    turns = [round(math.degrees(place.angle)) % 360 for place in places]
    assert turns == [0, 30, 90, 0, 315, 180]
    assert [place.scale[0] for place in places] == near([1, 1, 1, 2, 0.5, 1.25])


def test_layers():
    drawing = oldcad.read(DATA / "layers.dwg")
    assert [(layer.name, layer.visible) for layer in drawing.layers.values()] == [
        ("first", True),
        ("hidden", False),
        ("third", True),
    ]
    assert (drawing.source.header.scale, drawing.unit) == (0.125, "in")


def test_width_does_not_grow_with_a_copy():
    header = raw.new_header()
    item = raw.Object(b"", 1, elements=[raw.Element(raw.LINE, (0, 0, 100, 0), bytes(4), 1, 16)])
    places = [raw.Placement(16000, 13500, 1.0, 0, 1), raw.Placement(16000, 13600, 2.0, 0, 1)]
    drawing = pcdraftcad.read(raw.Document(header, [raw.Layer(placements=places)], [item]).to_bytes())
    assert [symbol.children[0].shapes[0].pen.width for symbol in drawing.symbols] == [1, 0.5]


def test_patterns():
    drawing = oldcad.read(DATA / "fills.dwg")
    areas = [child for symbol in drawing.symbols for child in symbol.children if isinstance(child.shapes[0], Area)]
    assert [area.shapes[0].fill.pattern for area in areas] == ["tile", "ring"]
    assert sum(isinstance(shape, Arc) for shape in areas[1].drawn) == 11 * 8


def pattern(area, turn=0, number=2):
    tile = raw.Object(b"", 2, (0, 0, 40, 40), [raw.Element(raw.LINE, (0, 0, 40, 40), bytes(4))])
    filled = raw.Object(b"", 1, area, [raw.Element(raw.PATTERN, area, bytes([number, 0, 0, 0]))])
    layer = raw.Layer(placements=[raw.Placement(16000, 13500, 1.0, turn, 1)])
    drawing = pcdraftcad.read(raw.Document(raw.new_header(), [layer], [filled, tile]).to_bytes())
    (symbol,) = [symbol for symbol in drawing.symbols if symbol.source.number == 1]
    return symbol.children[0].drawn, " ".join(note.text for note in drawing.notes)


def test_patterns_that_are_not_drawn():
    assert pattern((0, 0, 400, 400))[0]
    assert pattern((0, 0, 400, 400), 30)[0] == [] and "turned" in pattern((0, 0, 400, 400), 30)[1]
    assert pattern((0, 0, 400, 400), number=9)[0] == [] and "isn't in the file" in pattern((0, 0, 9, 9), number=9)[1]
    assert pattern((-30000, -30000, 30000, 30000))[0] == []  # which would be two million lines
    assert "too much" in pattern((-30000, -30000, 30000, 30000))[1]


def test_smooth_curves_go_through_their_points():
    points = [(0, 0), (1, 5), (4, 2), (4, 2), (9, 7), (9, 9)]
    curve = smooth(points)
    assert curve[::3] == [(0, 0), (1, 5), (4, 2), (9, 7), (9, 9)]
    for (a, middle, b), one, other in zip(
        zip(curve[2::3], curve[3::3], curve[4::3], strict=False),
        (math.dist(*pair) for pair in itertools.pairwise(curve[::3])),
        (math.dist(*pair) for pair in itertools.pairwise(curve[3::3])),
        strict=False,
    ):
        # It doesn't change how fast it goes at a point.
        assert [(m - p) / one for m, p in zip(middle, a, strict=True)] == near(
            [(p - m) / other for m, p in zip(middle, b, strict=True)]
        )
    assert smooth([(0, 0), (0, 0), (1, 1)]) == []


@pytest.mark.parametrize("name", ["shed", "fills", "dims", "styles", "rose", "text", "slants", "dblends"])
def test_text_form(name):
    """The same drawing written out as text by the program."""
    one, other = (oldcad.read(DATA / f"{name}{ending}") for ending in (".cav", ".dwg"))
    ours, theirs = ([kept for item in d.source.objects for kept in item.elements if kept.kind] for d in (one, other))
    assert len(ours) == len(theirs)
    for a, b in zip(ours, theirs, strict=True):
        assert (a.kind, a.points, a.width, a.text) == (b.kind, b.points, b.width, b.text)
        assert a.angle == near(b.angle, abs=1e-3) if a.kind == raw.ARC else True
    assert [layer.placements for layer in one.source.layers] == [layer.placements for layer in other.source.layers]


def test_text_form_without_its_points():
    drawing = oldcad.read(DATA / "smithy.cav")
    assert any("lost its points" in note.text for note in drawing.notes)


def test_libraries_are_laid_out():
    drawing = oldcad.read(DATA / "smithy.lib")
    names = ["forge", "bellows", "anvil", "barrel", "bench", "bars", "hammer", "shoe", "floor"]
    assert [item.name for item in drawing.objects] == names
    corners = [item.shapes[0].place.origin[:2] for item in drawing.objects]
    assert all(math.dist(a, b) > 20 for a, b in itertools.combinations(corners, 2))


@pytest.mark.parametrize("path", FILES, ids=lambda path: str(path.relative_to(DATA)))
def test_only_this_program_has_them(path):
    assert oldcad.identify(path.read_bytes()) == [oldcad.FORMATS["pcdraftcad"]]


def test_other_programs_drawings():
    """Files with the same ending, and an AutoCAD one, which start in other ways."""
    folders = "power-cadd", "drafix-atari", "first-cadd-atari"
    others = [path for name in folders for path in (DATA.parent / name).rglob("*") if path.suffix.lower() == ".dwg"]
    assert others
    data = [path.read_bytes() for path in others]
    data += [version + bytes(2000) for version in (b"AC1009", b"AC1015", b"AC1032", b"MC0.0", b"")]
    assert not any(map(pcdraftcad.accepts, data))
    for some in (b"", bytes(5000), b"\xff" * 5000):
        with pytest.raises(FormatError):
            pcdraftcad.read(some)


@pytest.mark.parametrize("name", ["smithy.dwg", "shed.cav", "smithy.lib", "text.dwg"])
def test_damaged(name):
    """A bad file gives an error or some of the drawing, whichever way it's read."""
    data, chance = (DATA / name).read_bytes(), random.Random(3)
    for count in range(60):
        bad = bytearray(data)
        if count % 2:
            del bad[chance.randrange(len(bad)) :]
        else:
            for _ in range(5):
                bad[chance.randrange(len(bad))] = chance.randrange(256)
        for tolerant in (False, True):
            try:
                drawing = pcdraftcad.read(bytes(bad), tolerant)
                list(drawing.walk())
            except FormatError:
                pass


def test_a_cut_file_gives_what_is_there():
    drawing = pcdraftcad.read((DATA / "smithy.dwg").read_bytes()[:2000], tolerant=True)
    assert drawing.problem and drawing.objects


def test_lines_have_their_dashes():
    looks = [shape.pen for shape, _ in shapes("styles.dwg") if isinstance(shape, Line)]
    assert looks[1].dots == (12, 4)
    assert [round(pen.width * 16) for pen in looks if pen.width][:5] == [2, 4, 8, 16, 32]
