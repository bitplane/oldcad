"""What's read from Rad CAD files, against the numbers that were typed when they were drawn."""

import math
import random
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import radcad
from oldcad.formats.radcad import document as raw
from oldcad.formats.radcad.document import Document, Record
from oldcad.model.shapes import Line, Marker
from oldcad.model.solids import Mesh
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "rad-cad"
FILES = sorted(MINE.rglob("*.cad"))
near = pytest.approx
THE_L = [(100, 100), (200, 100), (200, 140), (140, 140), (140, 220), (100, 220)]


def read(name):
    return oldcad.read(MINE / f"{name}.cad")


def seen(name):
    """The shapes that the program shows, with y going down as it does there."""
    drawing = read(name)
    return [(shape, places(shape, drawing)) for item in drawing.objects if item.visible for shape in item.shapes]


def places(shape, drawing):
    down = drawing.source.down
    return [(x, down - y, *z) for x, y, *z in shape.points]


def middle(points):
    return [(min(values) + max(values)) / 2 for values in zip(*points, strict=True)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["radcad"]]
    drawing = radcad.read(data)
    assert not drawing.problem and not drawing.notes


def test_lines():
    ends = [points for _, points in seen("lines")]
    assert ends == [
        [(40, 60), (140, 90)],
        [(40, 120), (200, 120)],
        [(240, 60), (240, 200)],
        [(300, 220), (330, 60)],
    ]


def test_outlines():
    found = seen("polygons")
    assert [shape.closed for shape, _ in found] == [False, True, True]
    assert found[0][1] == [(60, 60), (160, 60), (160, 140), (260, 200)]
    assert found[1][1] == [(360, 80), (500, 80), (500, 120), (400, 120), (400, 240), (360, 240)]
    assert found[2][1] == [(80, 300), (180, 330), (60, 400)]


def test_circles():
    noted = [(3, 40, 60, 80), (5, 40, 180, 80), (6, 40, 300, 80), (8, 40, 420, 80)]
    noted += [(18, 60, 80, 220), (36, 60, 240, 220), (72, 90, 440, 260)]
    for (shape, points), (sides, radius, x, y) in zip(seen("circles"), noted, strict=True):
        assert shape.closed and len(points) == sides
        assert [math.dist(point, (x, y)) for point in points] == near([radius] * sides, abs=1e-3)


def test_points():
    """Each is one dot on the screen."""
    drawing = read("points")
    assert all(isinstance(item.shapes[0], Marker) for item in drawing.objects)
    assert [points for _, points in seen("points")] == [
        [(60, 60)],
        [(100, 80)],
        [(200, 60)],
        [(300, 100), (340, 140), (420, 120), (440, 200)],
    ]
    assert sum(len(found.shape.lines) for found in drawing.walk()) == 7


def test_other_positions():
    """What was moved has how it was before after it, and that's hidden."""
    now, before = read("fine/mov").objects
    assert (now.visible, before.visible, before.word) == (True, False, "other position")
    drawing = read("fine/mov")
    assert places(before.shapes[0], drawing) == THE_L
    assert middle(places(now.shapes[0], drawing)) == [350, 160]
    assert len(list(drawing.walk())) == 1 and len(list(drawing.walk(hidden=True))) == 2
    assert len(read("cleaned").objects) == 1
    # Undo swaps them.
    drawing = read("undone")
    assert middle(places(drawing.objects[0].shapes[0], drawing)) == [100, 110]


@pytest.mark.parametrize(
    ("name", "wide", "high"), [("scd", 200, 240), ("scu", 200, 220), ("rz90", 120, 100), ("rx60", 100, 60)]
)
def test_sizes_after_a_change(name, wide, high):
    ((_, points),) = seen(f"fine/{name}")
    xs, ys, *_ = zip(*points, strict=True)
    assert (max(xs) - min(xs), max(ys) - min(ys)) == near((wide, high), abs=1e-3)


def test_turning_has_depth():
    """Turned 60 degrees about the level line through its middle, or the upright one."""
    turn = math.radians(60)
    ((_, points),) = seen("fine/rx60")
    wanted = [(x, 160 + (y - 160) * math.cos(turn), -(y - 160) * math.sin(turn)) for x, y in THE_L]
    assert [value for point in points for value in point] == near([v for point in wanted for v in point], abs=1e-3)
    ((_, points),) = seen("fine/ry60")
    wanted = [(150 + (x - 150) * math.cos(turn), y, (x - 150) * math.sin(turn)) for x, y in THE_L]
    assert [value for point in points for value in point] == near([v for point in wanted for v in point], abs=1e-3)


def test_steps_of_a_spun_shape():
    """Each is the same outline, spun with steps of so many degrees round its own upright line."""
    for (shape, points), step, x in zip(
        seen("steps"), (10, 18, 20, 24, 30, 36, 72, 90), (70, 215, 360, 505) * 2, strict=True
    ):
        assert isinstance(shape, Mesh)
        assert len(shape.points) == 4 * 360 // step and len(shape.faces) == 3 * 360 // step
        for place, (px, _, pz) in enumerate(points):
            assert math.hypot(px - x, pz) == near((40, 20, 30, 10)[place % 4], abs=1e-3)


def test_what_can_be_spun():
    line, closed, ring, group, point, twice = (shape for shape, _ in seen("spinkind"))
    # A closed outline has its first point twice in the file. Its last side is a face too.
    assert (len(line.points), len(line.faces)) == (24, 12)
    assert (len(closed.points), len(closed.faces)) == (36, 36)
    assert (len(ring.points), len(ring.faces)) == (96, 96)
    # The program joins up points that were spun.
    assert (len(group.points), len(group.faces)) == (36, 24)
    assert isinstance(point, Line) and point.closed and len(point.points) == 12
    assert (len(twice.points), len(twice.faces)) == (15, 10)


def test_it_is_seen_from_the_front():
    drawing = read("leg")
    assert drawing.views and all(item.view in drawing.views for item in drawing.objects)
    assert not read("lines").views


def test_other_screens():
    """A place is as far from the bottom of its own screen as it was drawn."""
    for name, down in (("ega", 349), ("cga", 199)):
        assert read(name).source.down == down
        shape, points = seen(name)[0]
        assert points == [(40, 60), (140, 90)]
        assert shape.points[0] == (40, down - 60)
    ((_, points), *_) = seen("fine/egavga")
    assert points[0] == near((40, 60 * 479 / 349), abs=1e-3)


def test_boxes_like_the_programs():
    """A new object gets the same box and middle as the program works out, which finds objects by those."""
    for path in FILES:
        if path.parent.name == "written":
            continue
        for record in Document.parse(path.read_bytes()).records:
            for state in filter(None, (record, record.other)):
                made = Record.made(state.kind, state.points, state.per)
                assert (made.data[4:6], made.data[8:16]) == (state.data[4:6], state.data[8:16])
                theirs, ours = (struct.unpack_from("<3f", one.data, 16) for one in (state, made))
                assert ours == near(theirs, abs=1e-2)
                assert made.data[raw.OBJECT.size :] == state.data[raw.OBJECT.size :]


def test_other_programs_files_are_not_taken():
    for path in DATA.rglob("*"):
        if path.is_file() and MINE not in path.parents:
            with path.open("rb") as file:
                data = file.read(6)
            assert data[:2] != b"\x7f\x02" or not radcad.accepts(path.read_bytes()), path


def test_too_little_to_tell():
    for data in (
        b"",
        b"\x7f\x02\xdf\x01",
        b"\x7f\x02\xdf\x01\0\0",
        b"\x7f\x02\xdf\x01\1\0",
        b"\x7f\x02\xdf\x01\1\0" + bytes(90),
    ):
        assert not radcad.accepts(data)


def test_only_as_many_as_it_says():
    """One of the program's own samples has an object more than it says. The program doesn't show that one."""
    data = bytearray((MINE / "lines.cad").read_bytes())
    data[4] = 3
    drawing = radcad.read(bytes(data))
    assert len(drawing.objects) == 3 and "after the last object" in drawing.notes[0].text
    assert radcad.write(drawing) == (bytes(data), [])


def test_cut_short():
    data = (MINE / "animate.cad").read_bytes()
    whole = radcad.read(data)
    for size in range(0, len(data), 7):
        if not radcad.accepts(data[:size]):
            assert size < 1000
            continue
        with pytest.raises(FormatError, match="cut short"):
            radcad.read(data[:size])
        part = radcad.read(data[:size], tolerant=True)
        assert part.problem and part.source.to_bytes() == data[:size]
        assert [item.shapes for item in part.objects] == [item.shapes for item in whole.objects][: len(part.objects)]


@pytest.mark.parametrize("seed", range(40))
def test_damage(seed):
    chance = random.Random(seed)
    data = bytearray((MINE / chance.choice(["pump.cad", "spinkind.cad", "points.cad"])).read_bytes())
    for _ in range(chance.randrange(1, 9)):
        data[chance.randrange(6, len(data))] = chance.choice([0, 1, 127, 255, chance.randrange(256)])
    try:
        drawing = radcad.read(bytes(data), tolerant=True)
    except FormatError:
        return
    raster.draw(drawing, (60, 60))
    assert drawing.source.to_bytes() == data


def test_a_big_shape_does_not_take_much_memory():
    record = Record.made(raw.SPUN, [(place % 600, place % 400, 1) for place in range(65532)], 4)
    data = Document(records=[record]).to_bytes()
    tracemalloc.start()
    drawing = radcad.read(data)
    assert len(drawing.objects[0].shapes[0].faces) == 65532 // 4 * 3
    assert tracemalloc.get_traced_memory()[1] < 100e6
    tracemalloc.stop()
