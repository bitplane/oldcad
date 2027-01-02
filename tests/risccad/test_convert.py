"""RiscCAD's files as general drawings, and back again. The numbers were typed into the program, or plotted by it."""

import itertools
import json
import math
import random
import re
import struct
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import risccad
from oldcad.formats.risccad import labels
from oldcad.formats.risccad.document import DEEPEST, OLD, START, Document, Record
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Marker, Pen, Place, Reference, Text
from oldcad.shared import dimensions, lettering, raster
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
RISCCAD = DATA / "risccad-8"
FILES = sorted(RISCCAD.glob("**/*,020"))
PLOTS = json.loads((RISCCAD / "plots.json").read_text())
near = pytest.approx


def find(name):
    path = RISCCAD / "fine" / f"{name},020"
    return path if path.exists() else RISCCAD / f"{name},020"


def sample(name):
    return oldcad.read(find(name))


def only(name):
    (item,) = sample(name).objects
    return item


def shape(name):
    (found,) = only(name).shapes
    return found


def end_points(values):
    return tuple(values[:2]), tuple(values[2:4])


def pieces(shapes):
    """The straight lines and the circles in some shapes, in millimetres."""
    lines, circles = [], []
    for shape in shapes:
        if isinstance(shape, Text):
            lines += [pair for points in lettering.lines(shape).lines for pair in itertools.pairwise(points)]
        elif isinstance(shape, Line):
            lines += itertools.pairwise([*shape.points, shape.points[0]] if shape.closed else shape.points)
        elif isinstance(shape, Arc):
            circles.append((*shape.centre, shape.radius))
    return [line for line in lines if math.dist(*line) > 0.012], circles


def same_lines(ours, theirs):
    """Whether two lists have the same lines in them, in any order and either way round."""
    left = [line for line in theirs if math.dist(*line) > 0.012]
    if len(ours) != len(left):
        return False
    for a, b in ours:
        found = [
            line
            for line in left
            if max(math.dist(a, line[0]), math.dist(b, line[1])) < 0.02
            or max(math.dist(b, line[0]), math.dist(a, line[1])) < 0.02
        ]
        if not found:
            return False
        left.remove(found[0])
    return True


def exported(name):
    """The lines and circles in a DXF that the program made."""
    rows = [row.strip() for row in (RISCCAD / "fine" / "exports" / name).read_text("latin-1").splitlines()]
    items = []
    for code, value in zip(rows[::2], rows[1::2], strict=False):
        if code == "0":
            items.append((value, {}))
        elif items:
            items[-1][1].setdefault(int(code), value)
    lines = [tuple(float(found[code]) for code in (10, 20, 11, 21)) for kind, found in items if kind == "LINE"]
    return [end_points(line) for line in lines]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_an_unchanged_file_is_written_as_it_was(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem) == ("RiscCAD", "")
    assert risccad.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["risccad"]]
    assert not raster.missing_parts(drawing)


def test_points_and_lines():
    line = shape("line")
    assert sorted(line.points) == [near((60, 220)), near((120, 220))]
    assert (line.pen.width, line.pen.on_paper, line.pen.dashes) == (0.3, True, ())
    assert shape("point") == Marker("point", [(100, 220)])


def test_round_things():
    circle = shape("circle-diameter-33")
    assert (circle.radius, circle.end - circle.start) == (16.5, near(math.tau))
    assert shape("circle-radius-12p5").radius == 12.5
    for name, turn in (("arc", 90), ("arc-270deg", 270), ("arc-half", 180), ("arc-clockwise", 270)):
        arc = shape(name)
        assert (arc.centre, arc.radius) == (near((100, 220), abs=2e-3), near(30, abs=2e-3))
        assert math.degrees(arc.end - arc.start) == near(turn, abs=0.01)


def test_texts():
    text = shape("text")
    assert (text.text, text.height, text.position, text.angle) == ("Sample text", 2, (100, 220), 0)
    assert math.degrees(shape("text-angle-30").angle) == near(30)
    assert shape("text-italic").slant == near(math.atan(0.5))
    assert shape("text-underline").underlined
    right, centre = shape("text-right"), shape("text-centred")
    # The program counts a gap after the last letter too.
    assert (right.position[0], centre.position[0]) == (near(100 - 16.5), near(100 - 8.25))
    letters, box = only("text-boxed").shapes
    assert (letters.text, box.closed, len(box.points)) == ("Sample text", True, 4)


@pytest.mark.parametrize("name", ["text", "text-boxed", "objects", "dim-linear-internal", "symbol-flag-placed-once"])
def test_what_the_program_explodes_has_the_same_lines(name):
    lines, _ = pieces(found.shape for found in sample(name).walk())
    assert same_lines(lines, exported(f"{name}-dxf-exploded,dea"))


def test_every_letter_is_like_the_programs():
    records, lines = PLOTS["letters"]
    head = find("empty").read_bytes()[: START[b"RCAD"]]
    drawing = oldcad.read(head + bytes.fromhex(records))
    ours, _ = pieces(found.shape for found in drawing.walk())
    assert len(ours) == 633
    assert same_lines(ours, map(end_points, lines))


@pytest.mark.parametrize("name", PLOTS["symbols"])
def test_the_built_in_symbols_are_like_the_programs(name):
    drawing = sample(name)
    lines, circles = pieces(found.shape for found in drawing.walk())
    theirs = [list(plot) for plot in PLOTS["symbols"][name]]
    assert same_lines(lines, map(end_points, theirs[0]))
    assert all(any(near(circle, abs=2e-3) == other for other in theirs[1]) for circle in circles)
    # It fills some of them, and the rest of its circles are only there for that.
    filled = [found.shape for found in drawing.walk() if isinstance(found.shape, Area)]
    assert len(filled) == {"symbols-electrical-27": 8, "symbols-mechanical-8": 2}[name]


def test_symbols_are_references():
    item = only("symbol-resistor-30deg")
    (use,) = item.shapes
    assert (use.name, item.worked_out) == ("Resistor 1", True)
    assert (use.place.origin[:2], math.degrees(use.place.angle)) == (near((100, 220)), near(30))


def test_every_dimension_is_like_the_programs():
    head = find("empty").read_bytes()[: START[b"RCAD"]]
    for record, lines, circles, texts in PLOTS["dimensions"]:
        (item,) = oldcad.read(head + bytes.fromhex(record) + b"\xff\0\0\0").objects
        ours, rings = pieces(found for found in item.picture if not isinstance(found, Text))
        assert same_lines(ours, map(end_points, lines)), record
        assert sorted(rings) == [near(circle, abs=2e-3) for circle in sorted(map(tuple, circles))]
        written = [found for found in item.picture if isinstance(found, Text)]
        assert [text.text for text in written] == [text[3] for text in texts]
        for text, (x, y, height, _, angle) in zip(written, texts, strict=True):
            assert (*text.position, text.height) == near((x, y, height), abs=0.012)
            assert math.degrees(text.angle) % 360 == near(angle % 360)


@pytest.mark.parametrize(
    ("name", "text"),
    [("dim-style-decimals-2", "60.00"), ("dim-linear-internal", "72"), ("dim-radius-internal", "30")],
)
def test_dimensions(name, text):
    (dimension,) = only(name).shapes
    assert (dimension.text, isinstance(dimension.style.source.style, labels.Style)) == (text, True)


def test_groups_and_layers():
    drawing = sample("group-in-group")
    assert any(child.children for item in drawing.objects for child in item.children)
    layers = sample("two-layers-one-hidden").layers
    assert (layers[9].name, layers[9].visible, layers[10].visible) == ("Light_outlines", True, False)
    assert (len(layers), layers[9].colour.rgb) == (32, (85, 85, 85))
    assert shape("line-style-3").pen.dashes == (6, 2, 2, 2)
    assert not only("display-lines-off").visible
    assert shape("display-line-weights-off").pen.width == 0


@pytest.mark.parametrize(
    ("name", "unit", "size"),
    [
        ("line-sloped", "mm", 1),
        ("setup-units-cm", "cm", 0.1),
        ("setup-units-inch", "in", 1 / 25.4),
        ("setup-scale-1-50", "mm", 50),
        ("setup-scale-2-1", "mm", 0.5),
        ("setup-units-user-2540", "mm", 1),
    ],
)
def test_everything_has_its_real_size(name, unit, size):
    drawing = sample(name)
    length = math.dist(*drawing.objects[0].shapes[0].points)
    assert (drawing.unit, length) == (unit, near(math.dist(*shape("line-sloped").points) * size))
    assert drawing.millimetres == (420, 297)


def test_the_sheet():
    assert sample("setup-paper-a4").millimetres == (297, 210)
    assert sample("setup-paper-a4-portrait").millimetres == (210, 297)
    assert sample("setup-paper-colour").paper == (221, 221, 221)
    moved, still = shape("setup-origin-100-50").points, shape("line-sloped").points
    assert moved == [near((x - 100, y - 50)) for x, y in still]


def old_file(objects):
    head = bytearray(START[OLD])
    head[: len(OLD)] = OLD
    struct.pack_into("<2I", head, 0x24, 297000, 420000)
    head[0x2D:0x4D] = bytes(range(16)) + bytes(15) + b"\2"
    struct.pack_into("<I", head, 0x14, len(head) + len(objects) + 4)
    return bytes(head) + objects + b"\xff\0\0\0" + b"left"


def test_files_from_before_version_8():
    """The layers are the ones that version 8 put these numbers on, when it opened a file like this."""
    numbers = {0: 1, 5: 3, 8: 1, 9: 2, 15: 0, 16: 5, 255: 1}
    data = old_file(
        b"".join(Record(2, old, 0, (0, 0, 9000, 0), struct.pack("<4i", 9000, 0, 0, 0)).to_bytes() for old in numbers)
    )
    drawing = oldcad.read(data)
    assert [item.layer for item in drawing.objects] == list(numbers.values())
    assert (drawing.millimetres, drawing.layers[3].colour.number) == ((420, 297), 3)
    assert risccad.write(drawing) == (data, [])
    drawing.objects.pop()
    assert len(risccad.read(risccad.write(drawing)[0]).objects) == len(numbers) - 1


# Writing


def rewritten(drawing):
    data, notes = risccad.write(drawing)
    return risccad.read(data), [note.text for note in notes]


def stored(data):
    """What's in each object that isn't a group, without what the program leaves in them by chance."""
    left, found = Document.parse(data).records[::-1], []
    while left:
        record = left.pop()
        left += reversed(record.members)
        if record.kind == 1:
            found.append((1, record.data[:8]))
        elif record.kind == 3:
            found.append((3, record.data[8:]))
        elif record.kind == 5:
            found.append((5, record.numbers(4), record.string(16)))
        elif not record.members:
            found.append((record.kind, record.data))
    return found


# Where a number is rounded another way, a text starts from its left end, or there's nothing to see.
SAID_ANOTHER_WAY = {
    "arc-across-0",
    "arc-end-then-middle",
    "arc-fixed-30deg",
    "display-lines-off",
    "objects-x-scaled-1p5",
    "objects-y-scaled-1p5",
    "text-centred",
    "text-one-space",
    "text-right",
}


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_in_it(path):
    drawing = replace(oldcad.read(path), source=None)
    data, _ = risccad.write(drawing)
    name = path.name.removesuffix(",020")
    if name in SAID_ANOTHER_WAY or drawing.front is None:
        return
    before, after = stored(path.read_bytes()), stored(data)
    assert [found[0] for found in after] == [found[0] for found in before]
    plain = [pair for pair in zip(before, after, strict=True) if pair[0][0] < 0x46]
    assert all(one == other for one, other in plain)
    new = risccad.read(data)
    assert (new.unit, new.front) == (drawing.unit, drawing.front)
    looks = [
        [(one.rgb(BY, found.layer), found.shape.pen) for found in one.walk() if hasattr(found.shape, "pen")]
        for one in (drawing, new)
    ]
    assert looks[0] == looks[1]


BY = Colour(by="layer")


def test_a_change_leaves_the_rest_alone():
    path = find("one-of-everything")
    drawing = oldcad.read(path)
    (circle,) = [item for item in drawing.everything() if item.word == "circle"]
    circle.shapes[0].radius *= 2
    drawing.layers[9].name = "Renamed"
    data, notes = risccad.write(drawing)
    assert not notes
    before, after = path.read_bytes(), data
    assert len(before) == len(after)
    changed = [one != other for one, other in zip(stored(before), stored(after), strict=True)]
    assert sum(changed) == 0  # as where a circle starts isn't compared
    new = risccad.read(data)
    assert new.layers[9].name == "Renamed"
    assert [item.shapes[0].radius for item in new.everything() if item.word == "circle"] == [circle.shapes[0].radius]


def test_moved_symbols_and_dimensions_stay_what_they_are():
    drawing = sample("objects")
    for item in drawing.objects:
        if item.word in ("symbol", "dimension"):
            item.place = Place.at((10, 5))
    new, notes = rewritten(drawing)
    assert not notes
    assert [item.word for item in new.objects] == [item.word for item in drawing.objects]
    for old, item in zip(drawing.objects, new.objects, strict=True):
        if item.word == "symbol":
            assert item.shapes[0].place.origin == near([a + b for a, b in zip(old.shapes[0].place.origin, (10, 5, 0))])


def test_a_symbol_that_is_mirrored_becomes_lines():
    drawing = sample("symbol-resistor")
    drawing.objects[0].place = Place.at((200, 0), (-1, 1))
    new, notes = rewritten(drawing)
    assert any("built-in symbol became lines" in note for note in notes)
    xs = [x for found in new.walk() for x, _ in found.shape.points]
    assert (min(xs), max(xs)) == (near(95), near(100))


def test_looks_become_layers():
    red, thin = Colour(rgb=(221, 0, 0)), Pen()
    looks = [thin, thin, Pen(width=1, on_paper=True), Pen(dashes=(6, 2, 2, 2), on_paper=True), Pen(colour=red)]
    objects = [
        model.Object(number, "line", 5, shapes=[Line([(0, number), (9, number)], pen)])
        for number, pen in enumerate(looks)
    ]
    layers = {
        5: model.Layer(5, Colour(rgb=(0, 0, 0)), "Walls"),
        6: model.Layer(6, Colour(rgb=(0, 0, 0)), "Hidden", False),
    }
    new, notes = rewritten(model.Drawing("", objects, "mm", layers=layers))
    assert any("split" in note for note in notes)
    pens = [item.shapes[0].pen for item in new.objects]
    assert [(pen.width, pen.dashes) for pen in pens] == [(0, ()), (0, ()), (1, ()), (0, (6, 2, 2, 2)), (0, ())]
    assert [item.layer for item in new.objects][:2] == [5, 5]
    assert new.rgb(BY, new.objects[4].layer) == (221, 0, 0)
    assert (new.layers[5].name, new.layers[new.objects[4].layer].name[:5]) == ("Walls", "Walls")
    assert (new.layers[6].name, new.layers[6].visible) == ("Hidden", False)


def test_too_many_looks_and_layers():
    objects = [
        model.Object(
            number, "line", number, shapes=[Line([(0, number), (9, number)], Pen(width=number / 10, on_paper=True))]
        )
        for number in range(1, 60)
    ]
    layers = {number: model.Layer(number, Colour(rgb=(0, 0, 0)), f"L{number}") for number in range(1, 60)}
    new, notes = rewritten(model.Drawing("", objects, "mm", layers=layers))
    assert any("only has 32 layers" in note for note in notes)
    assert len(new.objects) == 59


@pytest.mark.parametrize(("size", "scale"), [(9000, 50), (300, 1), (20, 0.1), (3e6, 10000)])
def test_a_drawing_without_a_sheet_gets_one(size, scale):
    line = model.Object(1, "line", shapes=[Line([(0, 0), (size, size / 9)], Pen())])
    new, _ = rewritten(model.Drawing("", [line], "mm"))
    assert (new.millimetres, new.views[1].scale) == ((420, 297), near(scale))
    assert new.objects[0].shapes[0].points == [near((0, 0), abs=scale), near((size, size / 9), abs=scale / 500)]
    on_sheet = [(x + start) / scale for x, start in zip((size, size / 9), new.views[1].origin, strict=True)]
    assert 0 < on_sheet[0] < 420
    assert 0 < on_sheet[1] < 297


def test_groups_stay_groups():
    inner = model.Object(3, "group", children=[model.Object(4, "circle", shapes=[Arc((5, 5), 2, 0, math.tau, Pen())])])
    line = model.Object(2, "line", shapes=[Line([(0, 0), (9, 9), (9, 0)], Pen(), True)])
    new, notes = rewritten(model.Drawing("", [model.Object(1, "group", children=[line, inner])], "mm"))
    assert not notes
    (group,) = new.objects
    # A line with several parts is a group of its own.
    assert [len(child.children) for child in group.children] == [3, 1]


def test_texts_from_other_programs():
    texts = [
        Text((0, 0), "Right", "Arial", 5, 2.5, align="right"),
        Text((0, 10), "Narrow", "Arial", 5, 1),
        Text((0, 20), "x" * 100, "Arial", 5, 2.5, math.radians(12.4)),
        Text((0, 30), "caf\u00e9 \u4e00`", "Arial", 5.04, 2.6),
    ]
    objects = [model.Object(number, "text", shapes=[text]) for number, text in enumerate(texts)]
    new, notes = rewritten(model.Drawing("", objects, "mm", sheets=[model.Sheet("", (420, 297), "mm")]))
    found = [found.shape for found in new.walk()]
    assert found[0].position == near((-found[0].length, 0), abs=1e-3)
    assert found[1].height == 2
    assert [len(text.text) for text in found[2:4]] == [84, 16]
    assert found[4].text == "caf\u00e9 ?'"
    for part in ("smaller", "whole number of degrees", "cut up", "tenth of a millimetre", "a gap", "doesn't have some"):
        assert any(part in note for note in notes), part


def test_solid_areas_have_no_gaps():
    square = Area([[(0, 0), (20, 0), (20, 20), (0, 20)]], Fill(Colour(rgb=(0, 0, 0))))
    new, notes = rewritten(model.Drawing("", [model.Object(1, "area", shapes=[square])], "mm"))
    assert notes[0] == "A filled area became lines"
    widths = Counter(found.shape.pen.width for found in new.walk())
    ((width, count),) = widths.most_common(1)
    assert width * count >= 20 / new.views[1].scale


def test_what_is_too_far_away():
    line = model.Object(1, "line", shapes=[Line([(0, 0), (1e9, 0)], Pen())])
    with pytest.raises(oldcad.FormatError, match="too far away"):
        risccad.write(model.Drawing("", [line], "mm", sheets=[model.Sheet("", (420, 297), "mm")]))


def test_the_end_of_a_risc_os_name_picks_the_format(tmp_path):
    drawing = oldcad.read(DATA / "xcad" / "fine" / "circle25.xdr")
    for name in ("plan,020", "v1.2 plan,020"):
        oldcad.write(drawing, tmp_path / name)
        assert oldcad.read(tmp_path / name).program == "RiscCAD"
    oldcad.write(drawing, tmp_path / "plan", format="risccad")
    assert (tmp_path / "plan").read_bytes()[:4] == b"RCAD"
    with pytest.raises(oldcad.FormatError, match=",021"):
        oldcad.write(drawing, tmp_path / "plan,021")


@pytest.mark.parametrize(
    "name", ["draftchoice/behind.dch", "xcad/dimensions.xdr", "xcad/fills.xdr", "minicad-mac-1/colours.mcd"]
)
def test_drawings_from_other_programs(name):
    drawing = oldcad.read(DATA / name)
    new, _ = rewritten(drawing)
    assert (new.problem, new.unit, risccad.write(new)[1]) == ("", drawing.unit, [])


# Damage


def test_damaged_files():
    """Each one is read, or says what's wrong, and never takes long."""
    dice = random.Random(8)
    paths = [find(name) for name in ("objects-group-rotated-30", "one-of-everything", "coach", "dim-pointer-4-bubble")]
    for path in paths:
        data = path.read_bytes()
        for _ in range(60):
            start = dice.choice((0, 0x4C8))
            broken = bytearray(data[: dice.randrange(start, len(data)) if dice.random() < 0.3 else None])
            for _ in range(dice.randrange(1, 6)):
                if len(broken) > start + 1:
                    broken[dice.randrange(start, len(broken))] = dice.choice(
                        (0, 1, 127, 128, 200, 255, dice.randrange(256))
                    )
            if not risccad.accepts(broken):
                continue
            drawing = risccad.read(bytes(broken), tolerant=True)
            raster.draw(drawing, size=(60, 60))
            if drawing.source.problem:
                with pytest.raises(oldcad.FormatError):
                    risccad.read(bytes(broken))
            try:
                risccad.write(replace(drawing, source=None))
            except oldcad.FormatError:
                pass


def test_what_can_be_read_of_a_short_file():
    data = find("rectangles-10-by-10").read_bytes()
    drawing = risccad.read(data[: len(data) // 2], tolerant=True)
    assert drawing.problem == "The file is cut short"
    assert 40 < len(list(drawing.walk())) < 400
    with pytest.raises(oldcad.FormatError, match="Not a RiscCAD"):
        risccad.read(b"RCAX" + data[4:])


def test_endless_groups():
    record = Record(1, 9, 0, (0, 0, 0, 0), bytes(16))
    for _ in range(DEEPEST + 5):
        record = Record(200, 9, 0, (0, 0, 0, 0), members=[record])
    data = find("empty").read_bytes()[: START[b"RCAD"]] + record.to_bytes() + b"\xff\0\0\0"
    with pytest.raises(oldcad.FormatError, match="too many groups"):
        risccad.read(data)
    drawing = risccad.read(data, tolerant=True)
    assert drawing.problem
    risccad.write(replace(drawing, source=None))


def test_references_and_dimensions_from_elsewhere():
    """Only what's from RiscCAD can stay a symbol or a dimension."""
    items = [
        model.Object(1, "symbol", shapes=[Reference("Tree")], drawn=[Line([(0, 0), (1, 1)], Pen())]),
        model.Object(2, "dimension", shapes=[Dimension("length", [(0, 0), (9, 0), (5, 3)], text="9")]),
    ]
    new, _ = rewritten(model.Drawing("", items, "mm"))
    assert "dimension" not in {item.word for item in new.everything()}
    assert "9" in {found.shape.text for found in new.walk() if isinstance(found.shape, Text)}


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = risccad.write(sheet(drawn=drawn))
    texts = [text for _, text in found(risccad.read(data))]
    assert texts == ["100", "80", "100", "R50", "Ø100", "about 100"]
    assert "A dimension became lines and text" in [note.text for note in notes]  # as it has none for an angle


STRAIGHT = sorted(
    path for path in RISCCAD.glob("fine/dim-*,020") if not re.search("pointer|external-(left|right)", path.name)
)


@pytest.mark.parametrize("path", STRAIGHT, ids=lambda path: path.stem)
def test_dimensions_are_made_again_as_they_were(path):
    original, before = oldcad.read(path), oldcad.read(path)
    original.source = None
    for item in original.everything():
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                shape.style = None
    data, _ = risccad.write(original)
    were, now = (
        [item for item in drawing.everything() if any(isinstance(shape, Dimension) for shape in item.shapes)]
        for drawing in (before, risccad.read(data))
    )
    assert len(now) == len(were) > 0
    for new, old in zip(now, were, strict=True):
        assert (new.shapes[0].kind, new.shapes[0].text) == (old.shapes[0].kind, old.shapes[0].text)
        one, other = (next(shape for shape in item.drawn if isinstance(shape, Text)) for item in (new, old))
        assert one.height == near(other.height, rel=0.05)
        assert math.dist(dimensions.middle_of(one), dimensions.middle_of(other)) < other.height / 2


def test_a_dimension_in_a_scaled_view_says_its_real_size():
    data, _ = risccad.write(oldcad.read(DATA / "turbocad-4" / "workshop.tcw"))
    after = risccad.read(data)
    assert [text for _, text in found(after)] == ["3700.00", "2900.00", "1600.00"] * 2


def test_a_new_bubble_keeps_its_text():
    original = only("dim-pointer-3-bubble")
    drawing = model.Drawing(unit="mm", objects=[original])
    (item,) = risccad.read(risccad.write(drawing)[0]).objects
    assert item.shapes[0].text == "B1"
