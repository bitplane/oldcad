"""What's read from Master CAD files, against the numbers that were typed when they were drawn."""

import struct

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import mastercad
from oldcad.formats.mastercad import document as raw
from oldcad.formats.mastercad import tables
from oldcad.formats.mastercad.document import Document, Element, PrintFile
from oldcad.model.shapes import Lines
from oldcad.model.solids import Mesh
from tests.mastercad.samples import DATA

MODELS = sorted(DATA.rglob("*.OBJ"))
PRINTS = sorted(DATA.rglob("*.PRF"))
near = pytest.approx


def read(name):
    return oldcad.read(DATA / f"{name}.OBJ")


def corners(drawing):
    return {point for item in drawing.objects for shape in item.shapes for point in _points(shape)}


def _points(shape):
    return shape.points if isinstance(shape, Mesh) else [point for line in shape.lines for point in line]


def extent(drawing):
    return [(min(values), max(values)) for values in zip(*corners(drawing), strict=True)]


@pytest.mark.parametrize("path", MODELS + PRINTS, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["mastercad"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert drawing.source.to_bytes() == data
    assert mastercad.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in MODELS if path.parent.name != "written"]) == 83
    assert len([path for path in PRINTS if path.parent.name != "written"]) == 21


def test_a_line_is_a_wall():
    drawing = read("KEYLINE")
    (item,) = drawing.objects
    (wall,) = item.shapes
    assert (drawing.unit, item.word) == ("m", "walls")
    assert len(wall.faces) == 1
    assert [wall.points[place] for place in wall.faces[0]] == [(2, 3, 3), (7, 5, 3), (7, 5, 0), (2, 3, 0)]


@pytest.mark.parametrize(
    ("name", "expected"),
    {
        "BOX": [(-13, -8), (5, 7), (0, 3)],
        "BOXROT": [(-7, -5), (5, 10), (0, 3)],
        "PLANES": [(-3, 3), (-2, 3), (9.85, 12)],
        "HIONLY": [(-6, -1), (0, 3), (11, 11)],
        "fine/LINENEG": [(-4, -1), (-3, -2), (0, 3)],
        "fine/LINEBIG": [(0, 1500), (-1000, 0), (0, 3)],
        "fine/LINEIN": [(0, 3.988), (0, 0), (0, 3)],
        "fine/OVAL": [(-4, 4), (-2, 2), (0, 3)],
        "fine/PGONPROP": [(0, 8), (0, 3), (0, 3)],
        "fine/Z5TO9": [(0, 4), (0, 3), (5, 9)],
        "fine/ZNEG": [(0, 4), (0, 3), (-1, 2)],
        "fine/VFRONT": [(0, 4), (0, 0), (9, 11)],
        "fine/VBACK": [(-4, 0), (0, 0), (9, 11)],
        "fine/VLEFT": [(0, 0), (-4, 0), (9, 11)],
        "fine/VRIGHT": [(0, 0), (0, 4), (9, 11)],
        "fine/SPHERE": [(-3, 3), (-3, 3), (4, 10)],
    }.items(),
)
def test_sizes(name, expected):
    # Flat ends of an 18-sided curve are a little short of its radius.
    for found, known in zip(extent(read(name)), expected, strict=True):
        assert found == near(known, abs=0.1 if name.endswith(("OVAL", "SPHERE")) else 1e-9)


@pytest.mark.parametrize(
    ("name", "faces"),
    {"TRI": 3, "BOXCN": 16, "SPIN": 72, "SPINCCW": 20, "HICON": 5, "fine/CIRCLE": 18, "fine/CIRCHI": 19}.items(),
)
def test_faces(name, faces):
    assert sum(len(shape.faces) for item in read(name).objects for shape in item.shapes) == faces


def test_a_lid_is_a_face_with_four_corners():
    (item,) = read("HICON").objects
    (mesh,) = item.shapes
    assert item.word == "walls and faces" and sorted(map(len, mesh.faces)) == [4] * 5
    assert len(mesh.points) == 8 and len(mesh.edges) == 12


def test_the_top_of_a_cone_is_one_point():
    (item,) = read("fine/SPINCONE").objects
    (mesh,) = item.shapes
    assert item.word == "solid" and {len(face) for face in mesh.faces} == {3}
    assert len(mesh.points) == 19


def test_objects():
    assert [item.id for item in read("APPEND").objects] == [1, 2]
    (group,) = read("GROUP").objects
    assert group.id == 3
    assert [item.id for item in read("fine/LINEDEL1").objects] == [2]
    assert len(read("fine/MANY").objects) == 120


def test_lines_without_a_height():
    drawing = read("fine/DIM2")
    assert [item.word for item in drawing.objects] == ["solid", "lines"]
    lines, arrows = drawing.objects[0].shapes
    assert lines.lines == [[(0, 0, 0), (4, 0, 0)]] and len(arrows.faces) == 2


def test_shades():
    fills = [read(f"fine/TEX{number}").objects[0].shapes[0].fill for number in range(1, 9)]
    covers = [0 if fill.colour == tables.WHITE else fill.cover for fill in fills]
    assert covers == [0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 1]
    assert read("fine/TEXM").objects[0].shapes == read("fine/RECT").objects[0].shapes


def test_faces_are_only_wires_when_its_opened():
    (item,) = read("SQUARE").objects
    (wires,) = item.picture
    assert isinstance(wires, Lines) and len(wires.lines) == 12 and item.worked_out


@pytest.mark.parametrize(
    "path",
    [path for path in PRINTS if path.parent.name == "fine" and path.stem != "RECTZ50"],
    ids=lambda path: path.stem,
)
def test_print_files_have_the_lines_of_the_model(path):
    """The program worked them out itself, with (0, 0) in the middle of the screen."""
    printed = oldcad.read(path)
    middle = (65500 - 32750) / 2500, (50000 - 25000) / 2500
    if path.stem == "VFRONT":
        # From the front, 0 is 7 metres below the middle of the screen.
        model = {(x, z - 7) for x, _, z in corners(read("fine/VFRONT"))}
    else:
        model = {point[:2] for point in corners(read(f"fine/{path.stem}"))}
    ends = {
        (round(x - middle[0], 3), round(y - middle[1], 3)) for item in printed.objects for x, y in item.shapes[0].points
    }
    assert len(ends) >= 2
    for end in ends:
        assert min(abs(end[0] - x) + abs(end[1] - y) for x, y in model) < 0.002
    for x, y in model:
        assert min(abs(end[0] - x) + abs(end[1] - y) for end in ends) < 0.002


def test_print_files_say_their_scale():
    drawing = oldcad.read(DATA / "TOOLS.PRF")
    assert (
        drawing.views[1].scale == 100
        and {item.view for item in drawing.objects} == {1}
        and drawing.millimetres == (262, 200)
    )
    bigger = oldcad.read(DATA / "fine" / "RECTZ50.PRF")
    assert bigger.views[1].scale == 50 and bigger.millimetres == (262, 200)
    xs, ys = zip(*(point for item in bigger.objects for point in item.shapes[0].points), strict=True)
    assert (min(xs), max(xs) - min(xs), max(ys) - min(ys)) == near((6.55, 4, 3))


# Damage.


def test_a_file_that_was_cut_off():
    data = (DATA / "TOOLS.OBJ").read_bytes()
    for size in (len(data) - 1, len(data) - 1000):
        with pytest.raises(FormatError, match="too early"):
            mastercad.read(data[:size])
        drawing = oldcad.read(data[:size], tolerant=True)
        assert drawing.problem and drawing.objects
        assert mastercad.read(mastercad.write(drawing)[0]).objects == drawing.objects
    with pytest.raises(FormatError):
        oldcad.read(data[:2000], tolerant=True)


def test_a_print_file_that_was_cut_off():
    data = (DATA / "TOOLS.PRF").read_bytes()
    for size in (len(data) - 16, len(data) - 5, 1000):
        with pytest.raises(FormatError, match="too early"):
            mastercad.read(data[:size])
        drawing = oldcad.read(data[:size], tolerant=True)
        assert drawing.problem and len(drawing.objects) == min(149, (size - 8) // 16)


def test_numbers_that_cant_be_right():
    good = (DATA / "SQUARE.OBJ").read_bytes()
    start = 8 + 12 * 16
    for place, value in ((0, 2**31 - 1), (4, -1), (start, 5), (start + 4, 99), (start + 8, 7), (start + 12, 12)):
        bad = good[:place] + struct.pack(">i", value) + good[place + 4 :]
        assert not mastercad.accepts(bad)
        with pytest.raises(FormatError):
            mastercad.read(bad, tolerant=True)
    assert not mastercad.accepts(good + b"\0")


@pytest.mark.parametrize("data", [b"", b"\0", b"\0" * 9, b"\0" * 4096, b"v 0 0 0\nv 1 0 0\nv 1 1 0\nf 1 2 3\n"])
def test_not_one(data):
    """Wavefront's files have the same ending."""
    assert not mastercad.accepts(data)


def test_points_that_are_all_the_same():
    spot = [(2000, 4000, 0)] * 4
    drawing = mastercad.read(Document([Element(spot), Element(spot[:1], raw.FLAT)]).to_bytes())
    assert drawing.objects[0].shapes[0].lines == [[(1, 2, 0), (1, 2, 0)]] * 2


def test_an_empty_print_file():
    data = PrintFile(50).to_bytes()
    assert mastercad.accepts(data) and not mastercad.read(data).objects
