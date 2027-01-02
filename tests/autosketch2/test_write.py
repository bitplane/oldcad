"""Drawings that oldcad made or changed, saved for AutoSketch. The limits were found by opening files in the program."""

import math
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import autosketch2
from oldcad.formats.autosketch2 import document as raw
from oldcad.formats.autosketch2 import tables
from oldcad.formats.autosketch2.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Fill, Line, Marker, Pen, Text
from oldcad.shared import lettering
from oldcad.shared.fonts import autosketch
from oldcad.shared.ruling import ruled
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "autosketch-acorn"
FINE = OURS / "fine" / "skd"
FILES = sorted(OURS.rglob("*,de9"))
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="in", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = autosketch2.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def forgotten(drawing):
    """A drawing without what it was read from, so that all of it is written from its shapes."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def flat(records):
    for record in records:
        yield record
        yield from flat(record.members)


def floats(record, *places):
    return [value for place, count in places for value in record.floats(place, count)]


# Where the numbers are that make a difference, by kind. There's old memory between them.
NUMBERS = {raw.POINT: [(38, 2)], raw.LINE: [(38, 4)], raw.CIRCLE: [(38, 3)], raw.ARC: [(38, 5)], raw.TEXT: [(38, 8)]}
STRAIGHT = [(38, 6), (66, 20), (146, 4)]
ANGLE = [(54, 2), (98, 12), (146, 4), (186, 8), (222, 10), (258, 1), (342, 2)]
# Not `b_clip` and `b_plot`, as their boxes are lost, nor what has a text that's cut up or has letters that aren't drawn.
SAME = [path for path in FILES if path.stem.split(",")[0] not in ("b_clip", "b_plot", "t_long", "x_accent")]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_an_unchanged_file_is_the_same(path):
    data, notes = autosketch2.write(oldcad.read(path))
    assert (data, notes) == (path.read_bytes(), [])


@pytest.mark.parametrize("path", SAME, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_records(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    after, notes = written(forgotten(oldcad.read(path)))
    before = Document.parse(path.read_bytes())
    assert not notes
    assert after.number(raw.COUNT) == before.number(raw.COUNT)
    for ours, theirs in zip(flat(after.records), flat(before.records), strict=True):
        assert (ours.kind, len(ours.data)) == (theirs.kind, len(theirs.data))
        assert floats(ours, (raw.BOX, 4)) == near(floats(theirs, (raw.BOX, 4)), rel=1e-5, abs=2e-5)
        assert ours.number(raw.FLAGS) == theirs.number(raw.FLAGS)
        if ours.kind != raw.GROUP:
            colour = theirs.number(raw.COLOUR)
            assert ours.number(raw.LAYER) == theirs.number(raw.LAYER)
            assert ours.number(raw.COLOUR) == (colour if 0 < colour < 8 else tables.BLACK)
        if ours.kind not in (raw.GROUP, raw.DIMENSION):
            assert ours.number(raw.STYLE) == theirs.number(raw.STYLE)
        places = NUMBERS.get(ours.kind, [])
        if ours.kind == raw.DIMENSION:
            text = ours.string(166, 20)
            assert (text, ours.string(274, 13)) == (theirs.string(166, 20), theirs.string(274, 13))
            places = ANGLE if text.endswith("%%d") else STRAIGHT
            # How many lines its arc is drawn with.
            assert places == STRAIGHT or ours.number(62) == theirs.number(62) == 8
        elif ours.kind == raw.PATH:
            assert ours.data[36:40] == theirs.data[36:40]
            places = [(42, 1), (raw.PATH_POINTS, (len(ours.data) - raw.PATH_POINTS - raw.CHECK) // 4)]
        elif ours.kind == raw.FILL:
            places = [(raw.FILL_POINTS, (len(ours.data) - raw.FILL_POINTS - raw.CHECK) // 4)]
        elif ours.kind == raw.TEXT:
            assert ours.data[86:-4] == theirs.data[86:-4] or ours.string(86, 13) == theirs.string(86, 13)
            assert ours.data[raw.LETTERS : -raw.CHECK] == theirs.data[raw.LETTERS : -raw.CHECK]
        # Where the arc of an angle is cut depends on how long its text is, which the program rounds.
        slack = 1e-3 if ours.kind == raw.DIMENSION else 2e-5
        assert floats(ours, *places) == near(floats(theirs, *places), rel=1e-5, abs=slack)


def test_the_header_of_a_new_file():
    """The program says that a drawing is bad if some of what looks like old memory isn't there."""
    after, _ = written(made(Line([(1, 1), (5, 4)], PEN)))
    empty = Document.parse((FINE / "empty,de9").read_bytes())
    assert after.head[0x244:0x24C] == bytes(4) + b"\xff" * 4
    assert after.head[: raw.COUNT] == empty.head[: raw.COUNT]
    assert struct.unpack_from("<I", after.head, raw.START - 4)[0] == raw.checksum(
        after.head[raw.CHECKED : raw.START - 4]
    )
    for place, count in ((raw.LIMITS, 4), (raw.VIEW, 5), (raw.STYLE_SIZE, 1)):
        size = 4 * count
        assert struct.unpack_from(f"<{count}f", after.head, place) == near(
            struct.unpack_from(f"<{count}f", empty.head[place : place + size]), rel=1e-4
        )


def test_only_what_changed_is_different():
    path = FINE / "mix,de9"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.append(model.Object(999, "line", 2, shapes=[Line([(1, 1), (9, 8)], Pen(colour=Colour(1)))]))
    del drawing.objects[0]
    after, notes = written(drawing)
    assert not notes
    assert [record.to_bytes() for record in after.records[:-1]] == [r.to_bytes() for r in before.records[1:]]
    assert after.number(raw.COUNT) == before.number(raw.COUNT)
    line = after.records[-1]
    look = [line.number(place) for place in (raw.LAYER, raw.COLOUR, raw.STYLE, raw.FLAGS)]
    assert (line.kind, look, line.floats(38, 4)) == (raw.LINE, [2, 1, 0, 1], (1, 1, 9, 8))
    # The settings stay, and there's a new check value.
    assert after.head[: raw.COUNT] == before.head[: raw.COUNT]
    assert after.head[raw.VIEW : raw.LAYERS_SHOWN] == before.head[raw.VIEW : raw.LAYERS_SHOWN]


def test_into_and_out_of_a_group():
    """There's a mark on whatever is in a group. Without it, the program saves a group that's in another one twice."""
    drawing = oldcad.read(FINE / "g_nested,de9")
    (outer,) = drawing.objects
    inner = next(child for child in outer.children if child.word == "group")
    outer.children.remove(inner)
    drawing.objects.append(inner)
    after, _ = written(drawing)
    assert [record.number(raw.FLAGS) for record in after.records] == [1, 1]
    assert all(member.number(raw.FLAGS) == 5 for record in after.records for member in record.members)
    assert after.number(raw.COUNT) == 2


def test_shapes():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    after, notes = written(
        made(
            Line(square, PEN, True),
            Line(square, PEN),
            Line(square[:2], PEN),
            Arc((1, 1), 2, 0, math.tau, PEN),
            Arc((1, 1), 2, -1, 1, PEN),
            Bezier(square, PEN),
            Marker("point", [(3, 2)]),
        )
    )
    assert not notes
    assert [record.kind for record in after.records] == [4, 4, 2, 8, 9, 4, 1]
    assert [record.number(raw.SORT) for record in after.records if record.kind == raw.PATH] == [1, 0, 2]
    assert after.records[4].floats(38, 5) == near((1, 1, 2, math.tau - 1, 1))
    assert floats(after.records[4], (raw.BOX, 4)) == near(
        (1 + 2 * math.cos(1), 1 - 2 * math.sin(1), 3, 1 + 2 * math.sin(1))
    )


def test_an_area_is_behind_its_edges():
    red, black = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 0, 0))
    edges = [[(0, 0), (4, 0), (4, 4), (0, 4)], [(1, 1), (2, 1), (2, 2), (1, 2)]]
    after, _ = written(made(Area(edges, Fill(red), Pen(colour=black))))
    (group,) = after.records
    looks = [(record.kind, record.number(raw.COLOUR)) for record in group.members]
    # It's in pieces because of the hole.
    assert looks[-2:] == [(4, 7), (4, 7)] and len(looks) > 3 and set(looks[:-2]) == {(17, 1)}


def test_an_area_with_a_lot_of_corners():
    """The program loses the end of a fill with 128 corners or more."""
    ring = [(math.cos(turn / 200 * math.tau), math.sin(turn / 200 * math.tau)) for turn in range(200)]
    after, notes = written(made(Area([ring], Fill(Colour(rgb=(255, 0, 0))))))
    fills = [record for record in flat(after.records) if record.kind == raw.FILL]
    assert len(fills) > 1 and max(record.data[raw.FILL_COUNT] for record in fills) <= 100
    assert "An area with more than 100 corners was cut up" in notes
    total = 0
    for record in fills:
        points = record.points(raw.FILL_POINTS, record.data[raw.FILL_COUNT])
        total += abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1], strict=True))) / 2
    assert total == near(100 * math.sin(math.tau / 200), rel=1e-4)


def test_a_ring_is_cut_up_without_slits():
    rings = [
        [(size * math.cos(turn / 90 * math.tau), size * math.sin(turn / 90 * math.tau)) for turn in range(90)]
        for size in (2, 1)
    ]
    after, _ = written(made(Area(rings, Fill(Colour(rgb=(255, 0, 0))))))
    fills = [record for record in flat(after.records) if record.kind == raw.FILL]
    total = 0
    for record in fills:
        points = record.points(raw.FILL_POINTS, record.data[raw.FILL_COUNT])
        total += abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1], strict=True))) / 2
        # Nothing goes across the hole.
        for a, b in zip(points, points[1:] + points[:1], strict=True):
            assert math.dist(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (0, 0)) > 0.99
    assert total == near((4 - 1) * 45 * math.sin(math.tau / 90), rel=1e-4)


def test_an_area_that_meets_itself_is_in_pieces():
    """AutoSketch's own DXF only has the edges of a fill like the line round a wide circle, and all of any other."""
    dent = [(0, 0), (4, 0), (4, 4), (2, 1), (0, 4)]
    crossed = [(0, 0), (4, 4), (4, 0), (0, 4)]
    after, _ = written(made(*(Area([points], Fill(Colour(rgb=(255, 0, 0)))) for points in (dent, crossed))))
    assert [record.kind for record in after.records] == [raw.FILL, raw.GROUP]
    after, _ = written(made(Arc((0, 0), 5, 0, math.tau, Pen(width=1))))
    (group,) = after.records
    fills = [record for record in group.members if record.kind == raw.FILL]
    assert len(fills) > 4 and max(record.data[raw.FILL_COUNT] for record in fills) <= 4


def test_what_a_text_says():
    text = Text((1, 1), "Ø5 ±1° é 50%%", "Other", 0.3, 0.2, underlined=True)
    after, notes = written(made(text))
    (record,) = after.records
    assert record.data[raw.LETTERS : -raw.CHECK] == b"%%u%%c5 %%p1%%d ? 50%%%%%%"
    assert record.string(86, 13) == "txt"
    assert "AutoSketch 2.0 doesn't have some of the letters" in notes
    (back,) = autosketch2.read(after.to_bytes()).objects[0].shapes
    assert (back.text, back.underlined) == ("Ø5 ±1° ? 50%%", True)


def test_a_text_that_ends_somewhere_else():
    """One on the right of its place starts further left, and has the length that it had."""
    after, _ = written(made(Text((5, 1), "ABC", "Other", 0.3, 0.2, align="right", length=2)))
    start, end = after.records[0].points(38, 2)
    assert (start, end) == (near((3, 1)), near((5, 1)))


def test_dimensions():
    """Another program's dimension becomes one of these if it can, and this one's own can be changed."""
    original = oldcad.read(DATA / "draftchoice" / "angle.dch")
    after, _ = written(original)
    (record,) = [record for record in flat(after.records) if record.kind == raw.DIMENSION]
    assert record.string(166, 20).endswith("%%d")
    drawing = oldcad.read(FINE / "d_h,de9")
    shape = drawing.objects[0].shapes[0]
    drawing.objects[0].shapes = [Dimension(shape.kind, [(2, 2), (8, 2), (4, 5)], 0, "6.000", shape.pen, shape.style)]
    drawing.objects[0].drawn = None
    after, notes = written(drawing)
    assert not notes
    item = autosketch2.read(after.to_bytes()).objects[0]
    line = item.drawn[2]
    assert (item.shapes[0].text, line.points) == ("6.000", [(2, 5), (8, 5)])
    text = item.drawn[-1]
    assert text.position == near((4.475, 5.15), abs=1e-3)


def test_a_dimension_with_its_points_in_another_order():
    """RiscCAD has the text's place first."""
    after, notes = written(oldcad.read(DATA / "risccad-8" / "dim,020"))
    assert "A dimension became lines and text" not in notes
    [item] = [item for item in autosketch2.read(after.to_bytes()).objects if isinstance(item.shapes[0], Dimension)]
    assert item.shapes[0].text == "40"
    assert item.shapes[0].places[:2] == [near((40, 225)), near((80, 225))]
    assert [near((40, 245)), near((80, 245))] in [line.points for line in item.drawn if isinstance(line, Line)]


def test_colours_on_white_paper():
    greys = [Colour(rgb=(shade,) * 3) for shade in (0, 100, 200, 255)]
    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    after, notes = written(made(*(Line(square, Pen(colour=colour)) for colour in greys)))
    assert [record.number(raw.COLOUR) for record in after.records] == [7, 7, 7]
    assert "Something that's the colour of the paper was left out" in notes
    after, notes = written(made(*(Area([square], Fill(colour)) for colour in greys)))
    assert [record.number(raw.COLOUR) for record in after.records] == [7, 7]
    assert "A pale grey area was left out, as it could only be black" in notes


def test_the_widths_of_pens():
    """Lines don't have a width, so one that a pen has isn't kept, and a wider one is an area."""
    pens = Pen(width=0.35, on_paper=True), Pen(width=5, on_paper=True), Pen(width=0.35)
    after, notes = written(made(*(Line([(0, 0), (9, 0)], pen) for pen in pens), unit="mm"))
    assert [record.kind for record in after.records] == [raw.LINE, raw.GROUP, raw.GROUP]
    assert "A line has the width of the plotter's pen" in notes


def test_dashes_have_one_scale():
    after, notes = written(made(*(Line([(0, y), (9, y)], Pen(dashes=(2, 1))) for y in range(3))))
    assert not notes
    size = after.float(raw.STYLE_SIZE)
    for record in after.records:
        assert [length * size for length in tables.STYLES[record.number(raw.STYLE)]] == near([2, 1])


def test_hidden_layers():
    drawing = made(Line([(0, 0), (1, 1)], PEN), Line([(0, 1), (1, 2)], PEN))
    drawing.layers = {1: model.Layer(1, Colour(), ""), 2: model.Layer(2, Colour(), "", False)}
    drawing.objects[1].layer = 2
    after, _ = written(drawing)
    assert not after.number(raw.LAYERS_SHOWN) >> 2 & 1
    assert after.number(raw.LAYERS_SHOWN) >> 1 & 1


@pytest.mark.parametrize("size", [0.001, 0.3, 1, 25.4, 1e5])
def test_everything_is_in_view(size):
    after, _ = written(made(Line([(-2 * size, -size), (9 * size, 7 * size)], PEN)))
    left, bottom, right, top = struct.unpack_from("<4f", after.head, raw.LIMITS)
    assert left <= -2 * size and bottom <= -size and right >= 9 * size and top >= 7 * size
    assert right - left <= 60 * size
    x, y, high = struct.unpack_from("<3f", after.head, raw.VIEW)
    assert y - high / 2 <= -size and y + high / 2 >= 7 * size and x + high * 640 / 464 / 2 >= 9 * size


def test_far_away_and_big():
    with pytest.raises(oldcad.FormatError):
        autosketch2.write(made(Line([(0, 0), (1e35, 0)], PEN)))
    tracemalloc.start()
    hatch = Area([[(0, 0), (1, 0), (1, 1), (0, 1)]], Fill(rules=ruled(((0.5, 1e-9),))), PEN)
    autosketch2.write(made(hatch))
    assert tracemalloc.get_traced_memory()[1] < 3e8
    tracemalloc.stop()


def test_the_letters_are_the_programs():
    """The length of each text in the samples, which the program worked out, is what ours says."""
    checked = 0
    for path in FILES:
        for record in flat(Document.parse(path.read_bytes()).records):
            if record.kind != raw.TEXT or record.floats(66, 1)[0]:
                continue
            text, _ = tables.plain(record.data[raw.LETTERS : -raw.CHECK].decode("latin-1"))
            font = lettering.KNOWN[autosketch.FONTS[record.string(86, 13).lower()]]
            if not text.isascii():
                continue
            height, _, factor = record.floats(54, 3)
            assert math.dist(*record.points(38, 2)) == near(
                font.starts(text)[1] / font.height * height * factor, rel=1e-4
            )
            checked += 1
    assert checked > 20


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    """It has none for radius and diameter."""
    after = oldcad.FORMATS["autosketch2"].write(sheet(drawn=drawn))[0]
    sizes = [size for size, _ in found(oldcad.FORMATS["autosketch2"].read(after))]
    assert sizes == ["100", "80", "100", "85.29", "60.26°", "100", "100"]
