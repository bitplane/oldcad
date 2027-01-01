"""Plans that WinRail saved, against what was drawn in them and the program's own DXF of the same plans."""

import math
import random
import struct
from itertools import pairwise
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import winrail
from oldcad.formats.winrail import document as raw
from oldcad.formats.winrail.document import Document
from oldcad.model.shapes import Arc, Area, Dimension, Line, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves

DATA = Path(__file__).parents[1] / "data" / "winrail"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix.lower() == ".ral")
SAVED = [path for path in FILES if path.stem not in ("shapes", "bridge")]
near = pytest.approx
# The program draws a line across every end of a track, and the DXF files don't have those. They have the curve of a
# turnout going on past its end, and one that starts at the other end going the wrong way.
TURNOUTS = "group-tracks", "mixed", "track-curved-turnout", "track-threeway", "track-turnout", "track-turnout-mirrored"
WITH_DXF = sorted(
    path
    for path in (*DATA.glob("fine/*.ral"), DATA / "OVERPASS.RAL", DATA / "LINEBOX.RAL")
    if path.stem not in TURNOUTS
)


def points(found):
    """Places without their rounding errors."""
    return [tuple(round(value, 6) for value in point) for point in found]


def read(name):
    return oldcad.read(DATA / name)


def kinds(drawing):
    return [item.word for item in drawing.objects]


def strokes(drawing):
    """Every line on a plan, as short straight ones."""
    found = []
    for seen in drawing.walk():
        shape = seen.shape
        if seen.place:
            shape = curves.moved(shape, seen.place, 0.01)
        if isinstance(shape, Area):
            found += [[*edge, edge[0]] for edge in curves.boundaries(shape, 0.01)]
        elif isinstance(shape, curves.STROKES):
            found += curves.strokes(shape, 0.01)
    return [[point[:2] for point in line] for line in found]


def away(point, a, b):
    """How far a point is from a line."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = dx * dx + dy * dy
    along = ((point[0] - a[0]) * dx + (point[1] - a[1]) * dy) / length if length else 0
    along = max(0, min(1, along))
    return math.hypot(point[0] - a[0] - along * dx, point[1] - a[1] - along * dy)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_reads_all_of_it(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["winrail"]]
    document = Document.parse(data)
    assert document.to_bytes() == data
    assert not any(element.problem for element in document.elements)
    assert {element.kind for element in document.elements} <= {*raw.KINDS}


@pytest.mark.parametrize("path", WITH_DXF, ids=lambda path: path.stem)
def test_is_where_the_dxf_says(path):
    other = oldcad.read(path.with_suffix(".dxf" if path.suffix == ".ral" else ".DXF"), tolerant=True)
    plan = oldcad.read(path)
    ours = [ends for line in strokes(plan) for ends in pairwise(line)]
    for line in strokes(other):
        for point in line:
            # Their curves are a few straight lines.
            assert min(away(point, *ends) for ends in ours) < 0.7


@pytest.mark.parametrize("name", ["text", "text-moved", "text-rot30", "text-rot90", "text-size48", "text-accents"])
def test_texts(name):
    """The DXF has the size of the font for a height, and the bottom of its box for a place, which doesn't turn."""
    [text] = [seen.shape for seen in read(f"fine/{name}.ral").walk()]
    [found] = read(f"fine/{name}.dxf").walk()
    other = curves.moved(found.shape, found.place, 0.01)
    assert isinstance(text, Text)
    assert text.height == near(0.716 * other.height)
    assert math.remainder(text.angle - other.angle, math.tau) == near(0, abs=1e-6)
    # The top left corner is where somebody clicked.
    up = 0.905 * other.height
    corner = text.position[0] - math.sin(text.angle) * up, text.position[1] + math.cos(text.angle) * up
    assert corner == near((other.position[0], other.position[1] + other.height), abs=0.01)
    assert text.text == ("Größe äöü éàç ß µ°" if name == "text-accents" else "Abc 123")


def test_lines():
    drawing = read("LINEBOX.RAL")
    assert kinds(drawing) == ["line", "line"]
    one, box = (item.shapes[0] for item in drawing.objects)
    assert points(one.points) == [(250, -200), (650, -200)] and not one.closed
    assert points(box.points) == [(250, -350), (650, -350), (650, -650), (250, -650)] and box.closed
    assert drawing.objects[0].attributes["colour"].value == "Black"
    # Each has the name of its colour under it.
    assert [item.shapes[1].text for item in drawing.objects] == ["Black", "Black"]
    wide, red = (read(f"fine/{name}.ral").objects[0].shapes[0].pen for name in ("line-w5", "line-red"))
    assert wide.width == 5 and red.colour.rgb == (255, 0, 0)
    [line, *pads] = read("fine/line-pad10.ral").objects[0].shapes
    assert [pad.boundaries[0].radius for pad in pads] == [20, 20]
    assert [pad.boundaries[0].centre for pad in pads] == line.points
    assert read("fine/line-height50.ral").objects[0].attributes["height"].value == 50


def test_layers():
    drawing = read("fine/line-layer1-hidden.ral")
    assert drawing.objects[0].layer == 1 and not drawing.layers[1].visible
    assert not list(drawing.walk())
    assert read("fine/line-layer1-named.ral").layers[1].name != "001"
    plan = read("OVERPASS.RAL")
    assert [plan.layers[number].visible for number in (0, 1)] == [True, False]
    assert sum(item.layer == 1 for item in plan.objects) == 3


def test_tracks():
    [item] = read("TRACK.RAL").objects
    assert item.word == "track" and item.attributes["article"].value == "Fl-6101"
    sides, ends = item.shapes[:2], item.shapes[2:4]
    assert [points(line.points) for line in sides] == [[(400, -285), (600, -285)], [(400, -315), (600, -315)]]
    assert sorted(line.points[0][0] for line in ends) == near([400, 600])
    assert all(math.dist(*line.points) == near(100) for line in ends)
    [curve] = read("fine/track-curve.ral").objects
    arcs = [shape for shape in curve.shapes if isinstance(shape, Arc)]
    assert sorted(arc.radius for arc in arcs) == near([341.5, 371.5])
    assert all(arc.end - arc.start == near(math.radians(36)) for arc in arcs)


def test_easement():
    """Its curve gets tighter, from straight on to 285 mm, and the file has places all along it."""
    [item] = read("EASEMENT.RAL").objects
    course = item.source.course
    last = item.source.connectors[1]
    assert course[0] == (0, 0) and len(course) == 138
    assert all(math.dist(*ends) < 2 for ends in pairwise(course))
    assert math.dist(course[-1], last.at) < 1.5 and last.heading == near(math.radians(13.5))
    assert len(item.shapes) == 5  # both sides, a line across each end and the label


def test_joined_tracks():
    def signs(name):
        return [shape for shape in read(name).objects[1].shapes if not isinstance(shape, (Line, Text))]

    [joint] = signs("JOINED.RAL")
    assert isinstance(joint, Area) and joint.boundaries[0].centre == near((600, -300))
    [cross] = signs("INSULATE.RAL")
    assert len(cross.lines) == 2
    first, second = (signs(name)[0].boundaries[0] for name in ("ISOLA.RAL", "ISOLB.RAL"))
    assert len(first) == len(second) == 3 and first[2][1] + second[2][1] == near(-600)
    slopes = [item.attributes["heights"].value for item in read("SLOPED.RAL").objects]
    assert points(slopes) == [(0, 10), (10, 20)]
    bridge = [item for item in read("OVERPASS.RAL").objects if item.word == "track"]
    heights = [item.attributes["heights"].value for item in bridge]
    assert points(heights) == [*((7 * step, 7 * step + 7) for step in range(8)), (56, 56), (56, 56)]


def test_filled_tracks():
    def areas(name):
        return [shape for shape in read(f"fine/{name}.ral").objects[0].shapes if isinstance(shape, Area)]

    assert not areas("track-straight")
    bed, *sleepers = areas("view-filled")
    assert bed.fill.colour.rgb == (192, 192, 192) and len(sleepers) == 8
    assert all(sleeper.fill.colour.rgb == (128, 64, 0) for sleeper in sleepers)
    assert len(areas("view-no-sleepers")) == 1 and len(areas("view-no-fill")) == 8
    assert len(read("fine/view-line.ral").objects[0].shapes) == 3


@pytest.mark.parametrize(
    "name, length",
    [("dim", 401), ("dim-reversed", 402), ("dim-vertical", 404), ("dim-diagonal", 503.8), ("mixed", 1599)],
)
def test_dimensions(name, length):
    [item] = [item for item in read(f"fine/{name}.ral").objects if item.word == "dimension"]
    [shape] = item.shapes
    assert isinstance(shape, Dimension) and math.dist(*shape.points) == near(length, abs=0.05)
    assert item.drawn[1].text == f"{length:.1f} mm"


def test_structures():
    drawing = read("SHED.RAL")
    [shed] = drawing.objects
    assert shed.word == "structure" and shed.name == "Shed" and shed.attributes["in a pack"].value == 2
    assert shed.attributes["price"].value == near(12.5)
    assert read("PRICE.RAL").objects[0].attributes["price"].value == near(14.5)
    [box] = [shape for shape in shed.shapes if isinstance(shape, Mesh)]
    assert {point[2] for point in box.points} == {0, 80}
    assert {point[:2] for point in box.points} == {(x, y) for x in (469, 629) for y in (-524, -424)}
    assert len(box.faces) == 6 and box.fill.colour.rgb == (192, 192, 192)
    assert not any(isinstance(seen.shape, Mesh) for seen in drawing.walk())


def test_ground():
    grounds = [item for item in read("TERR2.RAL").objects if item.word == "ground"]
    [ground] = grounds
    corners = {point for shape in ground.shapes for point in shape.points}
    assert {(680, -550, 120), (1200, -550, 60)} <= corners
    assert len([point for point in corners if point[2]]) == 2
    assert not any(item.word == "ground" for item in read("TRACK.RAL").objects)


def test_flat_parts():
    """Everything that a part can have on the plan, which is in flat.bdf beside it."""
    [item] = read("solids/flat.ral").objects
    fills = [shape.fill.colour.rgb for shape in item.shapes if isinstance(shape, Area)]
    assert fills[:2] == [(200, 100, 50), (50, 100, 200)] and len(fills) == 6
    arcs = [shape for shape in item.shapes if isinstance(shape, Arc)]
    assert sorted(arc.radius for arc in arcs) == [20, 21, 50]
    assert all(isinstance(shape, (Line, Arc, Text)) for shape in item.drawn)  # as the plan isn't shown filled


def test_round_solids():
    """From disks.bdf and round.bdf, before they're turned."""
    [item] = read("solids/round.ral").objects
    meshes = [shape for shape in item.shapes if isinstance(shape, Mesh)]
    at = Document.parse((DATA / "solids/round.ral").read_bytes()).elements[0].at
    ball, egg, *_ = meshes
    centre = at[0] + 101, at[1] + 102, 53
    assert len(ball.faces) == 14 * 15 and len(meshes) == 4
    assert all(math.dist(point, centre) == near(50) for point in ball.points)
    assert egg.fill is not None or egg.pen.colour.rgb == (4, 5, 6)


def test_turned_part():
    """The program turned it by 90 degrees itself, and it's the same one."""
    one, other = ([shape for shape in read(f"solids/{name}.ral").objects[0].shapes if isinstance(shape, Mesh)]
                  for name in ("disks", "disks-turned"))  # fmt: skip
    for a, b in zip(one, other, strict=True):
        # Both are measured from their first point.
        moves = [
            (p[0] - a.points[0][0], p[1] - a.points[0][1], q[0] - b.points[0][0], q[1] - b.points[0][1])
            for p, q in zip(a.points, b.points, strict=True)
        ]
        assert all((-y, x) == near((right, up), abs=1e-3) for x, y, right, up in moves)


def test_numbers():
    for value in (0, 1, -1, 0.1, 285.0, -1e-9, 1e30, math.pi):
        assert raw.extended(raw.packed(value)) == value


def test_other_versions():
    data = bytearray((DATA / "LINE.RAL").read_bytes())
    data[5:8] = b"300"
    assert winrail.accepts(bytes(data))
    with pytest.raises(oldcad.FormatError, match="version"):
        winrail.read(bytes(data))


@pytest.mark.parametrize("name", ["OVERPASS.RAL", "EASEMENT.RAL", "solids/round.ral", "fine/mixed.ral"])
def test_damaged(name):
    data = (DATA / name).read_bytes()
    for size in range(0, len(data), 1 + len(data) // 60):
        with pytest.raises(oldcad.FormatError):
            winrail.read(data[:size])
        if size > 0x193 + 256 * 7:
            assert winrail.read(data[:size], tolerant=True).problem
    chance = random.Random(name)
    for _ in range(150):
        broken = bytearray(data)
        for _ in range(chance.randint(1, 4)):
            place = chance.randrange(0x193, len(data) - 4)
            broken[place : place + 4] = struct.pack(
                "<I", chance.choice([0, 1, 255, 0xFFFFFFFF, chance.getrandbits(32)])
            )
        try:
            drawing = winrail.read(bytes(broken), tolerant=True)
            list(drawing.walk())
            winrail.write(drawing)
        except oldcad.FormatError:
            pass


def test_a_picture():
    (item,) = (item for item in read("fine/graphic-bmp.ral").objects if item.word == "picture")
    (picture,) = item.shapes
    assert picture.corners == [(501, -1518), (2140, -1518), (2140, -397), (501, -397)]
    assert picture.name == "C:\\DRAW\\mixed.BMP"
    assert picture.data.startswith(b"BM")
