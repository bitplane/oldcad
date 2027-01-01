"""What's in NorthCAD-3D's own files, as the README files say that it was drawn."""

import itertools
import math
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import northcad
from oldcad.formats.northcad import document as raw
from oldcad.formats.northcad.document import Document

DATA = Path(__file__).parents[1] / "data" / "northcad-3d"
FILES = sorted(DATA.rglob("*.n3d"))
COUNTS = {"empty": 0, "line1": 1, "axes3": 3, "cube12": 12, "colors16": 16, "limits": 6, "palette": 4, "settings": 3}
COUNTS |= {"moved": 1, "scaled": 1, "erased": 11, "boat": 38, "shed": 26, "mast": 33}
WRITTEN = {"edit": 29, "solids": 1028}  # by oldcad, and then by the program
AXES = [(1, (0, 0, 0), (1000, 0, 0)), (2, (0, 0, 0), (0, 2000, 0)), (3, (0, 0, 0), (0, 0, 3000))]
FINE = {
    "axes3": AXES,
    "recolor": [*AXES[:2], (5, *AXES[2][1:])],
    "add1": [*AXES, (3, (1000, 0, 3000), (1000, 0, 2000))],
    "add1away": [*AXES, (3, (1000, 0, 3000), (1000, 0, 2000))],
    "snapline": [*AXES, (3, (0, 0, 3000), (1000, 0, 0))],
    "erase1": AXES[:2],
    "eraseall": [],
    "movert": [(c, (1000, 0, 0), (1000 + x, y, z)) for c, _, (x, y, z) in AXES],
    "small50": [(c, a, tuple(value // 2 for value in b)) for c, a, b in AXES],
    "large50": [(c, a, tuple(value * 3 // 2 for value in b)) for c, a, b in AXES],
}


def lines(drawing):
    """The colour and ends of each line."""
    return [(item.shapes[0].pen.colour.number, *item.shapes[0].points) for item in drawing.objects]


def read(name):
    return oldcad.read(DATA / f"{name}.n3d")


def joined(text):
    """The lines between places that are written one after another."""
    places = [tuple(map(int, place.split(","))) for place in text.split(";")]
    return list(itertools.pairwise(places))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file_is_whole(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["northcad"]]
    assert Document.parse(data).to_bytes() == data
    drawing = northcad.read(data)
    assert not drawing.problem and not drawing.notes
    known = COUNTS | WRITTEN if path.parent.name != "fine" else {}
    known = known.get(path.stem) if known else len(FINE.get(path.stem, AXES))
    assert len(drawing.objects) == known


@pytest.mark.parametrize("name", FINE)
def test_lines_that_changed(name):
    assert lines(read(f"fine/{name}")) == FINE[name]


def test_places_are_the_ones_on_the_screen():
    assert lines(read("line1")) == [(1, (100, 200, 300), (1100, -400, 700))]
    assert lines(read("axes3")) == AXES
    assert lines(read("moved")) == [(1, (-800, -1200, -800), (1200, 800, 1200))]
    assert lines(read("scaled")) == [(1, (-500, -1500, -750), (500, 1500, 750))]
    far = [tuple(way * 7000 * (place == axis) for place in range(3)) for axis in range(3) for way in (-1, 1)]
    assert lines(read("limits")) == [
        (1, (0, 0, 0), (1, 0, 0)),
        (2, (0, 0, 0), (0, 0, 0)),
        (3, (123, -456, 789), (-987, 654, -321)),
        *((5, a, b) for a, b in zip(far[::2], far[1::2], strict=True)),
    ]


def test_joined_lines():
    cube = joined(
        "-500,-500,-500; 500,-500,-500; 500,500,-500; -500,500,-500; -500,-500,-500; "
        "-500,-500,500; 500,-500,500; 500,500,500; -500,500,500; -500,-500,500"
    )
    uprights = [((x, y, -500), (x, y, 500)) for x, y in ((500, -500), (500, 500), (-500, 500))]
    assert lines(read("cube12")) == [(6, *ends) for ends in cube] + [(12, *ends) for ends in uprights]
    assert lines(read("erased")) == [line for place, line in enumerate(lines(read("cube12"))) if place != 10]
    hull = joined(
        "0,-2000,-1000; -600,-1000,-1200; -800,400,-1200; -600,1800,-1000; "
        "600,1800,-1000; 800,400,-1200; 600,-1000,-1200; 0,-2000,-1000"
    )
    boat = lines(read("boat"))
    assert boat[: len(hull)] == [(1, *ends) for ends in hull]
    assert boat.count((2, (0, -600, -1800), (0, -600, 2200))) == 1


def test_colours():
    drawing = read("colors16")
    assert lines(drawing) == [(n, (-1500 + 200 * n, 0, -1000), (-1500 + 200 * n, 0, 1000)) for n in range(16)]
    assert drawing.paper == (0, 0, 0) == drawing.objects[0].shapes[0].pen.colour.rgb
    assert read("palette").paper == (0, 0, 0xB6)
    assert read("palette").source.settings.palette[:3] == (47, 56, 12)
    assert read("palette").source.settings.palette[7] == 38


def test_settings():
    settings = read("settings").source.settings
    assert (settings.rotation, settings.tip, settings.zoom) == (30, 20, 9 - 4)
    assert (settings.axes, settings.cursor, settings.relative, settings.plane) == (2, 1, 2, raw.TOP_BOTTOM)
    assert (settings.unit, settings.move, settings.colour) == (37, 77, 9)
    assert settings.scale == pytest.approx(0.8)
    fine = {name: read(f"fine/{name}").source.settings for name in ("step15", "unit250", "moveu77", "newcol7", "bg4")}
    assert (fine["step15"].step, fine["unit250"].unit, fine["moveu77"].move) == (15, 250, 77)
    assert (fine["newcol7"].colour, fine["bg4"].background) == (7, 4)


@pytest.mark.parametrize(
    ("name", "right", "up"),
    [
        ("axes3", (1, 0, 0), (0, 0, 1)),
        ("fine/vtop", (1, 0, 0), (0, 1, 0)),
        ("fine/vright", (0, 1, 0), (0, 0, 1)),
        ("fine/vleft", (0, -1, 0), (0, 0, 1)),
    ],
)
def test_views(name, right, up):
    (view,) = read(name).views.values()
    assert view.turn.point(right) == pytest.approx((1, 0, 0))
    assert view.turn.point(up) == pytest.approx((0, 1, 0))


def test_a_view_from_a_corner():
    turn = read("shed").views[1].turn
    across, up, towards = zip(turn.x, turn.y, turn.z, strict=True)
    cos, sin = math.cos(math.radians(30)), math.sin(math.radians(30))
    assert across == pytest.approx((cos, sin, 0))
    assert towards[2] == pytest.approx(math.sin(math.radians(20)))
    assert towards[1] < 0 < up[2]  # it's the front that you see, and from above


@pytest.mark.parametrize("name", ("boat", "axes3", "fine/erase1"))
def test_files_that_are_cut_short(name):
    data = (DATA / f"{name}.n3d").read_bytes()
    whole = Document.parse(data)
    end = len(data) - len(whole.rest)
    for length in range(end):
        if length < raw.SIZE:
            assert not northcad.accepts(data[:length])
            continue
        with pytest.raises(oldcad.FormatError):
            northcad.read(data[:length])
        found = northcad.read(data[:length], tolerant=True)
        assert found.problem
        assert lines(found) == lines(northcad.read(data))[: len(found.objects)]
    assert len(found.objects) == len(whole.lines)


def test_damaged_numbers():
    data = bytearray((DATA / "axes3.n3d").read_bytes())
    for place in range(raw.SIZE, len(data) - 1):
        for value in (b"\xff\xff", b"\xff\x7f", b"\0\0"):
            damaged = bytes(data[:place]) + value + bytes(data[place + 2 :])
            try:
                northcad.read(damaged)
            except oldcad.FormatError:
                pass
            oldcad.formats.northcad.write(northcad.read(damaged, tolerant=True))


def test_a_file_that_says_it_is_empty():
    """The program opened one like this without any lines."""
    data = bytearray((DATA / "axes3.n3d").read_bytes())
    struct.pack_into("<h", data, 92, 0)
    drawing = northcad.read(bytes(data))
    assert len(drawing.objects) == 3 and not list(drawing.walk())
    assert [note.text for note in drawing.notes] == [
        "The file says that it's empty, so the program doesn't show the lines that are in it"
    ]
    assert northcad.write(drawing) == (bytes(data), [])


def test_other_files():
    data = (DATA / "axes3.n3d").read_bytes()
    assert not northcad.accepts(b"")
    assert not northcad.accepts(data[1:])
    assert not northcad.accepts(data[:36] + b"\xff\xff" + data[38:])
