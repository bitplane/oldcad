"""Plans from XTrkCad against what was typed or drawn in it."""

import itertools
import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats.xtrkcad import document as raw
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Line, Text
from oldcad.shared import curves, extent

DATA = Path(__file__).parents[1] / "data" / "xtrkcad"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix.lower() in (".xtc", ".xti"))
near = pytest.approx


def read(name):
    return oldcad.read(DATA / f"{name}.xtc")


def only(name):
    (item,) = read(name).objects
    return item


def test_every_plan():
    assert len(FILES) > 140
    for path in FILES:
        drawing = oldcad.read(path)
        assert not drawing.notes
        assert len(drawing.objects) == path.read_bytes().count(b"END\r\n") + path.read_bytes().count(b"\nTEXT") - 1


@pytest.mark.parametrize("suffix", [".xtr", ".bmp", ".md"])
def test_others(suffix):
    for path in DATA.rglob(f"*{suffix}"):
        assert not oldcad.formats.xtrkcad.accepts(path.read_bytes())


@pytest.mark.parametrize(
    ("name", "a", "b"),
    [
        ("fine/line-black", (10, 10), (30, 20)),
        ("fine/line-fraction", (10.25, 10.75), (30.5, 20.083333)),
        ("fine/ops-moved", (15, 15), (35, 25)),
        ("fine/ops-moved-negative", (-2, -2), (18, 8)),
        ("fine/ops-rotated", (20, 0), (10, 20)),
        ("STRAIGHT", (5, 6), (25, 12)),
    ],
)
def test_lines(name, a, b):
    line = read(name).objects[0].shapes[0]
    assert line.points[0] == near(a, abs=1e-4)
    assert line.points[1] == near(b, abs=1e-4)


def test_colours_and_widths():
    assert only("fine/line-red").shapes[0].pen.colour.rgb == (255, 0, 0)
    assert only("BLUE").shapes[0].pen.colour.rgb == (0, 0, 128)
    assert only("fine/line-width10").shapes[0].pen.width == near(10 * 8 / 96)
    assert only("fine/line-black").shapes[0].pen.width == 0


@pytest.mark.parametrize(
    ("name", "centre", "radius", "through"),
    [
        ("fine/arc-quarter", (20, 20), 10, (20 + 50**0.5, 20 - 50**0.5)),
        ("fine/arc-across-0deg", (20, 10), 14.142, (20, 24.142)),
        ("fine/arc-270deg", (20, 20), 10, (20 + 50**0.5, 20 + 50**0.5)),
        ("fine/track-curve-left", (10, 30), 20, (10 + 200**0.5, 30 - 200**0.5)),
        ("fine/track-curve-right", (10, 10), 20, (10 + 200**0.5, 10 + 200**0.5)),
    ],
)
def test_arcs(name, centre, radius, through):
    (arc,) = only(name).shapes
    assert arc.centre == near(centre, abs=0.001)
    assert arc.radius == near(radius, abs=0.001)
    middle = (arc.start + arc.end) / 2
    found = centre[0] + radius * math.cos(middle), centre[1] + radius * math.sin(middle)
    assert found == near(through, abs=0.01)


def test_circle():
    (circle,) = only("fine/circle").shapes
    assert (circle.centre, circle.radius, circle.end - circle.start) == ((20, 20), 8, math.tau)


@pytest.mark.parametrize(
    "name", ["EASED", "fine/track-join-sharp", "fine/track-join-broad", "fine/track-scurve-easement"]
)
def test_easements(name):
    """They go from one end that the program worked out to the other, and run on from the tracks there."""
    found = [item for item in read(name).objects if item.word == "easement"]
    assert found
    for item in found:
        points = curves.flatten(item.shapes[0], 0.0001)
        ends = {end: part["angle"] for end, part in zip(item.source.ends, item.source.parts, strict=True)}
        for tip, before in (points[:2], points[:-3:-1]):
            end = min(ends, key=lambda place: math.dist(place, tip))
            assert math.dist(end, tip) < 0.005
            heading = math.degrees(math.atan2(tip[0] - before[0], tip[1] - before[1]))
            assert abs(math.remainder(heading - ends[end], 360)) < 1


@pytest.mark.parametrize("name", ["POINTS", "PECO", "KATO", "SECTIONS", "CREAMERY", "fine/turnout-medium-right-45deg"])
def test_turnouts(name):
    """Where the program says the ends are, which it keeps apart from the tracks between them."""
    path = next(path for path in FILES if path.stem == Path(name).name and path.suffix.lower() == ".xtc")
    for item in oldcad.read(path).objects:
        if item.word == "turnout":
            tips = [point for shape in item.shapes for point in curves.flatten(shape, 0.001)]
            for end in item.source.ends:
                assert min(math.dist(end, tip) for tip in tips) < 0.02


def test_rails():
    item = only("fine/track-straight")
    rails = [shape for shape in item.drawn if len({round(y, 6) for _, y in shape.points}) == 1]
    assert sorted(line.points[0][1] for line in rails) == near([10 - 0.3531 / 2, 10 + 0.3531 / 2])
    (arc,) = only("fine/track-curve-left").shapes
    sides = [shape.radius for shape in only("fine/track-curve-left").drawn if isinstance(shape, Arc)]
    assert sorted(sides) == near([arc.radius - 0.3531 / 2, arc.radius + 0.3531 / 2])


def test_tracks_know_each_other():
    first, second = read("SPLIT").objects
    assert (first.id, second.id) == (1, 3)
    assert first.attributes["joined to"].value == (3,)
    assert only("POINTS").attributes["ways"].value == ("Normal", "Reverse")
    assert only("POINTS").name == "Short left"


def test_turntable():
    circle, bridge = only("TABLE").shapes
    assert (circle.centre, circle.radius) == ((44, 23), 4)
    assert bridge.points == [(40, 23), (48, 23)]


def test_structure():
    shapes = only("SHEDTURN").shapes
    assert all(isinstance(shape, Line) for shape in shapes)
    # The corner (0.5, 0.395833) turned by 270 degrees clockwise, which is a quarter the other way.
    assert shapes[0].points[0] == near((20 - 0.395833, 25.416667 + 0.5), abs=1e-5)
    assert only("fine/structure-tree").name == '6" Shade Tree'


@pytest.mark.parametrize(
    ("name", "words", "points"),
    [
        ("text-small", "ABC", 36),
        ("text-large", "ABC", 144),
        ("text-quotes", 'Say "stop" now', 72),
        ("text-accents", "aàbècüdñeçføgµh±i½j×kälß°", 72),
    ],
)
def test_texts(name, words, points):
    (text,) = only(f"fine/{name}").shapes
    assert isinstance(text, Text)
    assert text.text == words
    assert text.height == near(points / 72 * 0.716)


def test_layers():
    drawing = read("fine/layers-2-3-hidden")
    assert [drawing.layers[number].visible for number in range(3)] == [True, False, False]
    assert [item.layer for item in drawing.objects] == [0, 1, 2]
    assert len(list(drawing.walk())) == 1
    assert only("fine/layer-10").layer == 9


PLAN = (DATA / "fine" / "mixed.xtc").read_bytes()


def test_damaged():
    for end in range(0, len(PLAN), 41):
        cut = PLAN[:end]
        with pytest.raises(FormatError):
            raw.Document.parse(cut)
        if oldcad.formats.xtrkcad.accepts(cut):
            assert oldcad.formats.xtrkcad.read(cut, tolerant=True).problem
    for old, new in (
        (b"10.000000", b"nan"),
        (b"10.000000", b"1e999"),
        (b"STRAIGHT 2 0", b"STRAIGHT 2 99"),
        (b"\tE ", b"\tQ "),
    ):
        data = PLAN.replace(old, new, 1)
        assert data != PLAN
        with pytest.raises(FormatError):
            oldcad.read(data)
        found = oldcad.read(data, tolerant=True)
        assert found.problem
        assert len(found.objects) >= 5


def test_newer():
    with pytest.raises(FormatError, match="newer"):
        oldcad.read(PLAN.replace(b"VERSION 4", b"VERSION 12"))


def test_what_is_unknown():
    """It stays in the file, with a note."""
    data = PLAN.replace(b"\r\nTURNOUT", b"\r\nHELIX 90 0 1.0\r\n\tX 5\r\n\tEND\r\nTURNOUT", 1)
    assert data != PLAN
    drawing = oldcad.read(data)
    assert [note.text for note in drawing.notes] == ["Something of a kind that oldcad doesn't know was left out"]
    assert len(drawing.objects) == len(oldcad.read(PLAN).objects) + 1
    assert oldcad.formats.xtrkcad.write(drawing) == (data, [])
    drawing.objects.pop()
    assert b"\r\nHELIX 90 0 1.0\r\n\tX 5\r\n\tEND\r\n" in oldcad.formats.xtrkcad.write(drawing)[0]


def test_table_edge():
    """Only the registered program draws them, but some of its samples have them."""
    data = PLAN.replace(b"\r\nTURNOUT", b"\r\nTABLEEDGE 90 3 0 0 0 1.0 2.0 3.0 4.0\r\nTURNOUT", 1)
    (edge,) = (item for item in oldcad.read(data).objects if item.word == "table edge")
    assert (edge.id, edge.layer, edge.shapes[0].points) == (90, 3, [(1, 2), (3, 4)])


def test_notes():
    body = (
        b"NOTE 1 0 0 0 30.0 20.0 12\r\nOne\r\nTwo END\r\n    END\r\nNOTE MAIN 0 0 0 0 5\r\nEND!\r\n    END\r\nEND\r\n"
    )
    drawing = oldcad.read(b"#XTrkCad Version: 1.1.2, Date: x\r\n\r\nVERSION 4\r\n" + body)
    assert [item.attributes["text"].value for item in drawing.objects] == ["One\nTwo END", "END!"]
    assert not drawing.notes


def boxes(drawing):
    """How far each object goes, as its lowest and highest corner."""
    return [
        extent.corners(model.Drawing("test", [item], drawing.unit, layers=drawing.layers)) for item in drawing.objects
    ]


@pytest.mark.parametrize(
    ("name", "names"),
    [
        ("CUSTOM", ["Short left", "Short right", "Low shed"]),
        ("DESIGNS", ["Three-way test", "Straight test section", "Curve test section"]),
    ],
)
def test_libraries(name, names):
    drawing = oldcad.read(DATA / f"{name}.xtp")
    assert [item.name for item in drawing.objects] == names
    assert [note.code for note in drawing.notes] == ["place-info"]
    found = boxes(drawing)
    assert [low[0] for low, _ in found] == near([0] * len(names), abs=1e-6)
    for (low, _), (_, high) in itertools.pairwise(found):
        assert low[1] - high[1] == near(1, abs=1e-3)


def test_sizes_in_a_library():
    _, straight, curve = oldcad.read(DATA / "DESIGNS.xtp").objects
    assert math.dist(*straight.shapes[0].points) == near(6)
    (arc,) = curve.shapes
    assert (arc.radius, abs(arc.end - arc.start)) == near((10, math.pi / 4), abs=1e-4)


def test_names_in_a_library():
    """Some that came with the program start with a quote too many."""
    piece = b"STRUCTURE HO %s\r\n\tL 0 0 0.0 0.0 3.0 0.0\r\n\tEND\r\n"
    names = b'"Shed"', b'"1"" Tree"', b'"""Old"" barn"', b'""Crossing #1"'
    data = b"CONTENTS Things\r\n# A remark\r\n" + b"".join(piece % name for name in names)
    drawing = oldcad.read(data)
    assert drawing.source.titles[0] == "Things"
    assert [item.name for item in drawing.objects] == ["Shed", '1" Tree', '"Old" barn', "Crossing #1"]


def test_a_damaged_library():
    data = (DATA / "CUSTOM.xtp").read_bytes()
    data = data[: data.rindex(b"\tEND")]
    with pytest.raises(oldcad.DamagedFile):
        oldcad.read(data)
    drawing = oldcad.read(data, tolerant=True)
    assert [item.name for item in drawing.objects] == ["Short left", "Short right"]
    assert drawing.problem
