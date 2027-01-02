"""What's read from Thinking2D files, against the numbers that were noted when they were drawn."""

import math
import random
import re
import struct
import time
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import thinking2d
from oldcad.formats.thinking2d import document as raw
from oldcad.formats.thinking2d.convert import convert
from oldcad.formats.thinking2d.document import Document, Record
from oldcad.model.shapes import Area, Bezier, Dimension, Ellipse, Line, Marker, Outline, Text
from oldcad.shared.ruling import pairs

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "thinking2d"
FILES = sorted(MINE.rglob("*.2d"))
near = pytest.approx


def read(name):
    return oldcad.read(MINE / f"{name}.2d")


def shapes(name):
    """What was drawn, without the crosses in the middle."""
    return [shape for item in read(name).objects for shape in item.shapes if not isinstance(shape, Marker)]


def noted():
    """The kind, points, colour and label of each thing in the notes, for each file."""
    found, name = {}, None
    for row in (MINE / "README.md").read_text(encoding="utf-8").splitlines():
        if row.startswith("## "):
            name = row[3:].removesuffix(".2d")
        thing = re.search(r"`(C\w+)` at (.*?)\. RGB \((.*?)\)", row)
        if thing:
            points = [tuple(map(int, pair)) for pair in re.findall(r"\((-?\d+), (-?\d+)\)", thing[2])]
            label = re.search(r"Label `(.*?)`", row)
            colour = tuple(map(int, thing[3].split(",")))
            found.setdefault(name, []).append((thing[1], points, colour, label and label[1]))
    return found


NOTED = noted()


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == ([oldcad.FORMATS["thinking2d"]] if len(data) > 2 else [])
    assert not thinking2d.read(data).problem


@pytest.mark.parametrize("name", NOTED)
def test_numbers_in_the_notes(name):
    drawing = read(name)
    records = drawing.source.records
    assert len(records) == len(NOTED[name]) > 0
    for item, record, (kind, points, colour, label) in zip(drawing.objects, records, NOTED[name], strict=True):
        assert (record.kind, record.points) == (kind, points)
        shape = next(shape for shape in item.shapes if not isinstance(shape, Marker))
        assert shape.pen.colour.rgb == colour
        assert label is None or shape.text.strip() == label


def test_an_empty_drawing():
    assert thinking2d.read(bytes(2)).objects == []
    assert not thinking2d.accepts(bytes(2))


def test_places_are_hundredths_of_a_millimetre():
    drawing = read("line-box")
    line, box = shapes("line-box")
    assert drawing.unit == "mm"
    assert line.points == [near((37.5, -37.5)), near((60, -22.5))]
    assert box.closed and min(box.points) == near((77.5, -60)) and max(box.points) == near((120, -30))


def test_round_things():
    arc, chord, _, pie, filled, *waves = shapes("arcs")
    assert isinstance(arc, Ellipse) and arc.centre == near((41.25, -35)) and arc.radii == near((11.25, 7.5))
    # It goes anticlockwise from the direction of the third point to that of the fourth.
    start, end = ((x - 41.25) / 11.25 + 1j * (y + 35) / 7.5 for x, y in ((62.5, -35), (40, -20)))
    assert math.cos(arc.start) == near((start / abs(start)).real) and math.sin(arc.end) == near((end / abs(end)).imag)
    assert isinstance(chord, Outline) and isinstance(pie, Outline) and len(pie.parts) == 3
    assert isinstance(filled, Area) and all(isinstance(wave, Bezier) for wave in waves)


def test_pens():
    lines = shapes("pen-styles")
    assert len(lines) == 7 and [line.points[0][0] for line in lines] == [40] * 7
    assert [bool(line.pen.dashes) for line in lines] == [False, True, True, True, True, False, False]
    assert lines[6].pen.width == near(4 * 25.4 / 96)
    assert [line.pen.width for line in shapes("freehand")] == [near(4 * 25.4 / 96)] * 6


def test_fills():
    fills = [shape.fill for shape in shapes("fill-styles")]
    assert len(fills) == 14 and all(one not in fills[:place] for place, one in enumerate(fills))
    assert not (fills[0].rules or fills[0].dots)
    assert [len(pairs(fill)) for fill in fills[1:7]] == [1, 2, 2, 1, 1, 1]
    assert fills[5].rules[0].angle == 0 and fills[6].rules[0].angle == near(math.pi / 2)
    assert all(any(fill.dots) for fill in fills[7:])


def test_a_filled_chord():
    """No file from the program has one, but it opened one that was made by hand and drew it."""
    points = [(0, -3000), (4000, 0), (4000, -1500), (0, -1500)]
    [item] = convert(Document([Record(raw.FILLED_CHORD, points, 0, (1, 0))])).objects
    [edge] = item.shapes[0].boundaries
    assert len(edge.parts) == 2


@pytest.mark.parametrize(("name", "distance"), [("thr-a", 10), ("thr-b", 13), ("thr-c", 20)])
def test_threads(name, distance):
    """Its waves are as long as 2 pi times 25 times the distance that was typed."""
    [wave] = shapes(f"fine/{name}")
    xs, ys = zip(*wave.points[::3], strict=True)
    assert (min(xs), max(xs)) == near((25, 75))
    high, middle = 6.25, -31.25
    for x, y in zip(xs, ys, strict=True):
        assert y == near(middle + high * math.cos(x * 100 / (25 * distance)), abs=1e-6)


def test_a_thread_on_its_side():
    [wave] = shapes("fine/thr-flip")
    ys = [y for _, y in wave.points]
    assert (min(ys), max(ys)) == near((-37.5, -25))


def test_measured_lines():
    level, upright, sloping, named = (shapes(f"fine/meas-{name}")[0] for name in ("h", "v", "d", "lbl"))
    assert all(isinstance(shape, Dimension) for shape in (level, upright, sloping, named))
    assert [math.dist(*shape.places) for shape in (level, upright, sloping, named)] == near([50] * 4)
    assert named.text == "WIDTH 50" and level.text == "5000 "


def test_texts():
    [text] = shapes("fine/text-8bit")
    assert isinstance(text, Text) and text.text == "Aø25 ±1° é µBC"
    assert any("font" in str(note) for note in read("fine/text-abc").notes)
    long = read("fine/text-long")
    assert long.objects[0].shapes[0].text.startswith("ABCDEFGHIJ" * 2)
    assert any("20 letters" in str(note) for note in long.notes)


def test_the_fill_brush_is_only_a_mark():
    drawing = read("fine/flood-a")
    [mark] = drawing.objects[1].shapes
    assert isinstance(mark, Marker) and mark.points == [near((50, -37.5))]
    assert any("fill brush" in str(note) for note in drawing.notes)


def test_a_cross_in_the_middle():
    assert [type(shape) for shape in read("fine/cen-on").objects[0].shapes] == [Line, Marker]
    assert read("fine/cen-on").objects[0].shapes[1].points == [near((50, -37.5))]
    assert not any(isinstance(shape, Marker) for item in read("piesafe").objects for shape in item.shapes)


def test_the_joint():
    drawing = read("knuckle-joint")
    kinds = [item.word for item in drawing.objects]
    assert [kinds.count(kind) for kind in ("line", "arc", "rectangle", "ellipse")] == [32, 21, 1, 2]


def test_other_programs_files_are_not_taken():
    taken = []
    for folder in DATA.iterdir():
        if folder == MINE or not folder.is_dir():
            continue
        for path in folder.rglob("*"):
            if path.is_file() and thinking2d.accepts(path.read_bytes()):
                taken.append(path)
    assert not taken


def test_a_class_with_the_same_name_is_not_enough():
    """Other programs have a `CLine` too, with other things in it."""
    head = struct.pack("<4H", 1, 0xFFFF, 3, 5) + b"CLine"
    assert thinking2d.accepts(head + struct.pack("<4iI2i", 1, 2, 3, 4, 255, 1, 0))
    assert not thinking2d.accepts(head.replace(b"\3\0", b"\1\0", 1) + bytes(28))
    assert not thinking2d.accepts(head + struct.pack("<4d", 1, 2, 3, 4))
    assert not thinking2d.accepts(head + bytes(60))
    assert not thinking2d.accepts(b"") and not thinking2d.accepts(bytes(3))


def test_things_it_does_not_have_are_noted():
    found = convert(
        Document(
            [
                Record(raw.POLYGON, [(0, 0), (500, 0), (0, 500)], 0, (1, 0, 7)),
                Record(raw.FILLED_RECTANGLE, [(0, 0), (500, 500)], 0, (99, 0)),
            ]
        )
    )
    notes = [note.text for note in found.notes]
    assert any("polygon" in note for note in notes) and any("fill that the program" in note for note in notes)


def test_a_thing_that_is_there_twice_or_not_at_all():
    line = Record(raw.LINE, [(0, 0), (5, 5)], 0, (1, 0))
    data = Document([line, None, line]).to_bytes()
    again = Document.parse(data)
    assert again.records[0] is again.records[2] and again.records[1] is None
    assert len(thinking2d.read(data).objects) == 2
    assert thinking2d.write(thinking2d.read(data)) == (data, [])


@pytest.mark.parametrize("name", ["arcs", "labels", "knuckle-joint"])
def test_cut_short(name):
    data = (MINE / f"{name}.2d").read_bytes()
    for size in range(0, len(data), 1 if len(data) < 500 else 37):
        with pytest.raises(FormatError):
            thinking2d.read(data[:size])
        try:
            drawing = thinking2d.read(data[:size], tolerant=True)
        except FormatError:
            assert size < 60
            continue
        assert drawing.problem and thinking2d.write(drawing)[0] == data[:size]
    assert len(drawing.objects) == len(Document.parse(data).records) - 1


@pytest.mark.parametrize("seed", range(80))
def test_damage(seed):
    chance = random.Random(seed)
    data = bytearray((MINE / f"{chance.choice(['arcs', 'labels', 'threads', 'piesafe', 'shapes'])}.2d").read_bytes())
    for _ in range(chance.choice([1, 5, 50])):
        data[chance.randrange(len(data))] = chance.randrange(256)
    try:
        drawing = thinking2d.read(bytes(data), tolerant=True)
    except FormatError:
        return
    assert thinking2d.write(drawing)[0] == bytes(data)
    list(drawing.walk())
    for item in drawing.objects:
        item.source = None
    drawing.source = None
    thinking2d.write(drawing)


def test_damage_does_not_take_long_or_much_memory():
    ends = [(-(2**31), -(2**31)), (2**31 - 1, 2**31 - 1)]
    thread = Record(raw.THREAD, ends, 0, (1, 0))
    many = Document([Record(raw.THREAD, ends, 0, (900, 0)) for _ in range(2000)] + [thread]).to_bytes()
    counts = struct.pack("<HI", 0xFFFF, 2**32 - 1) + (MINE / "red-solid.2d").read_bytes()[2:]
    tracemalloc.start()
    began = time.monotonic()
    try:
        assert any("too many waves" in str(note) for note in thinking2d.read(many).notes)
        assert len(thinking2d.read(counts, tolerant=True).objects) == 1
        assert tracemalloc.get_traced_memory()[1] < 300e6
    finally:
        tracemalloc.stop()
    assert time.monotonic() - began < 30
