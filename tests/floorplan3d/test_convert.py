"""FloorPlan 3D plans as general drawings. The sizes were typed into the program, or measured in it, and are in list.md."""

import csv
import math
import random
import struct
import tracemalloc
import zlib
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import floorplan3d
from oldcad.formats.floorplan3d import document as raw
from oldcad.formats.floorplan3d.document import Document
from oldcad.model.shapes import Dimension, Line, Lines, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "floorplan-3d"
FILES = sorted(OURS.rglob("*.bmf"))
near = pytest.approx


def read(name):
    return oldcad.read(OURS / f"{name}.bmf")


def things(name, *kinds):
    return [item for item in read(name).everything() if item.kind in kinds]


def only(name, kind):
    (item,) = things(name, kind)
    return item


def corners(item):
    return [point for shape in item.shapes if isinstance(shape, Mesh) for point in shape.points]


def box(points):
    """The least and the most of x, y and maybe z."""
    return [(min(values), max(values)) for values in zip(*points, strict=True)]


def size(item):
    return [high - low for low, high in box(corners(item))]


def plan(item):
    """Every place on the plan of something."""
    for shape in item.drawn:
        if isinstance(shape, Line):
            yield from (point[:2] for point in shape.points)
        elif isinstance(shape, Lines):
            yield from (point[:2] for line in shape.lines for point in line)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.unit, drawing.problem) == ("FloorPlan 3D", "mm", "")
    assert not [note.text for note in drawing.notes if "know" in note.text or "impossible" in note.text]
    assert all(record.known for storey in drawing.source.storeys for record in storey.records)
    assert floorplan3d.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["floorplan3d"]]


# Walls and storeys


@pytest.mark.parametrize(
    ("name", "start", "end", "thick", "high"),
    [
        ("02-wall", 1000, 5000, 203.2, 2438.4),
        ("03-wall-longer", 1000, 5500, 203.2, 2438.4),
        ("04-wall-6in", 1000, 5000, 152.4, 2438.4),
        ("05-wall-4in", 1000, 5000, 101.6, 2438.4),
        ("06-wall-higher", 1000, 5000, 203.2, 3000),
        ("07-wall-raised", 1000, 5000, 203.2, 2438.4),
        ("08-wall-backwards", 5000, 1000, 203.2, 2438.4),
        ("09-wall-moved", 1500, 5500, 203.2, 2438.4),
        ("17-wall-not-packed", 1000, 5000, 203.2, 2438.4),
        ("19-wall-2500", 1000, 5000, 203.2, 2438.4),
    ],
)
def test_walls(name, start, end, thick, high):
    wall = only(name, "wall")
    assert (*wall.trade.start, *wall.trade.end) == near((start, 500, end, 500))
    assert (wall.trade.thickness, wall.trade.height) == near((thick, high), abs=0.5)
    base = 250 if name == "07-wall-raised" else 0
    places = [sorted((start, end)), (500 - thick / 2, 500 + thick / 2), (base, base + high)]
    assert box(corners(wall)) == [near(place, abs=0.5) for place in places]


def test_a_plan_that_is_not_packed_is_the_same():
    one, other = read("02-wall"), read("17-wall-not-packed")
    assert [item.shapes for item in one.everything()] == [item.shapes for item in other.everything()]


def test_storeys():
    drawing = read("16-loft-added")
    levels = {item.name: item.trade.level for item in drawing.objects if item.trade}
    assert levels == {"Ground floor": 0, "Second floor": 3000, "Loft": 5500}
    shown = {layer.name: layer.visible for layer in drawing.layers.values()}
    assert shown == {"Ground floor": True, "Second floor": False, "Loft": False, "Site Location": True}
    upstairs = only("12-wall-upstairs", "wall")
    assert box(corners(upstairs))[2] == near((2743.2, 2743.2 + 2438.4))


def test_rooms():
    room = only("10-room", "room")
    assert [high - low for low, high in box(room.trade.outline)] == near([4796.8, 2796.8])
    words = [text.text for item in room.children if item.kind == "text" for text in item.shapes]
    assert words == ["Room(0)", "13415690.24 sq.mm"]
    assert 4796.8 * 2796.8 == near(13415690.24)
    assert only("11-room-named", "room").trade.name == "Den"
    walls = things("19-wall-2500-room", "wall")
    assert {round(wall.trade.height, 1) for wall in walls} == {2500}
    assert {round(wall.trade.height, 1) for wall in things("19-ceiling-2600-room", "wall")} == {2438.4}


def test_walls_meet_at_corners():
    walls = things("10-room", "wall")
    everything = [point for wall in walls for point in plan(wall)]
    assert box(everything) == [near((-2101.6, 3101.6)), near((-1101.6, 2101.6))]


def test_the_list_of_materials():
    """The program's own list has the surface of the walls on both sides."""
    with (OURS / "fine" / "room-materials.csv").open(encoding="cp1252", newline="") as file:
        words = " ".join(" ".join(row) for row in csv.reader(file))
    assert "40.067" in words
    room = only("14-dimensions-shown", "room")
    around = sum(
        math.dist(a, b)
        for a, b in zip(room.trade.outline, [*room.trade.outline[1:], room.trade.outline[0]], strict=True)
    )
    assert around * 2.4384 / 1000 == near(2 * (4.7968 + 2.7968) * 2.4384)


def test_dimensions():
    found = things("14-dimensions-shown", "dimension")
    assert all(isinstance(shape, Dimension) for item in found for shape in item.shapes)
    words = sorted(shape.text for item in found for shape in item.drawn if isinstance(shape, Text))
    assert words == ["3203", "3203", "5203", "5203"]
    assert not things("10-room", "dimension")


def test_texts():
    text = only("13-text", "text").shapes[0]
    assert (text.text, text.font, text.angle, text.bold, text.slant) == ("Front door", "Arial", 0, False, 0)
    assert text.height == near(350 * 0.716)


# Doors and windows


@pytest.mark.parametrize(
    ("name", "wide", "middle", "sill"),
    [
        ("21-door-double", 1500, 2493.8, 0),
        ("22-door-right", 900, 2493.8, 0),
        ("23-door-left", 900, 2493.8, 0),
        ("24-door-moved", 900, 3516.2, 0),
        ("25-door-wider", 1000, 2493.8, 0),
        ("27-door-turned", 900, 2493.8, 0),
        ("30-window", 762, 2493.8, 812.8),
        ("31-window-sill900", 762, 2493.8, 900),
    ],
)
def test_openings(name, wide, middle, sill):
    wall = only(name, "wall")
    (hole,) = wall.trade.openings
    assert 0 <= hole.width - wide <= 2 * 38.0 + 0.5  # with its frame
    assert 1000 + hole.along + hole.width / 2 == near(middle, abs=0.1)
    assert hole.sill == near(sill, abs=0.1)
    # There's nothing of the wall in the hole.
    across = [x for x, _ in plan(wall)]
    assert not [x for x in across if abs(x - middle) < wide / 2 - 1]


def test_which_way_a_door_opens():
    right, left, turned = (
        next(iter(things(name, "door"))) for name in ("22-door-right", "23-door-left", "27-door-turned")
    )
    wall = 500 - 101.6, 500 + 101.6
    down, same, up = (box(list(plan(door)))[1] for door in (right, left, turned))
    assert down == near(same)
    assert down[0] < wall[0] - 800 or down[1] > wall[1] + 800
    assert (down[0] < wall[0] - 800) == (up[1] > wall[1] + 800)


# Roofs


def test_roofs():
    hip = only("40-roof-hip-6-12", "roof")
    (left, right), (front, back), (low, high) = box(corners(hip))
    # The edges hang over by 406.4, from the outside of the walls.
    assert (left, right) == near((-2101.6 - 406.4, 3101.6 + 406.4), abs=0.5)
    assert (front, back) == near((-1101.6 - 406.4, 2101.6 + 406.4), abs=0.5)
    assert (high - low) / ((back - front) / 2) == near(6 / 12, rel=1e-3)
    (_, _, (low, high)), (_, sides, _) = (
        box(corners(only(name, "roof"))) for name in ("41-roof-hip-8-12", "42-roof-overhang-600")
    )
    assert (high - low) / ((back - front) / 2) == near(8 / 12, rel=1e-3)
    assert sides[0] == near(-1101.6 - 600, abs=0.5)


# One object each


def test_stairs():
    (left, right), (front, back), (low, high) = box(corners(only("50-stairs-straight", "stairs")))
    assert (right - left, back - front) == near((5880, 914.4), abs=30)
    assert high == near(3962.4, abs=200)
    assert low >= -60
    assert len(things("63-stairs-L", "stairs")) == 2
    lines = next(shape.lines for shape in only("62-stairs-round", "stairs").drawn if isinstance(shape, Lines))
    assert math.dist(*lines[0]) == near(4 * 304.8)  # as the name of its type says


def test_columns():
    assert size(only("51-column", "column"))[:2] == near([304.8, 304.8])
    assert size(only("51-flat-column", "column")) == near([1525, 1525, 5], abs=10)


@pytest.mark.parametrize(
    ("name", "turn", "up"),
    [
        ("52-plain-box", 0, 0),
        ("fine/box-control", 0, 0),
        ("fine/box-rotated-30", 30, 0),
        ("fine/box-raised-700", 0, 700),
    ],
)
def test_our_own_box(name, turn, up):
    found = corners(only(name, "furniture"))
    data = (OURS / "52-plain-box.3ds").read_bytes()
    place = data.index(struct.pack("<HIH", 0x4110, 8 + 8 * 12, 8)) + 8
    source = list(struct.iter_unpack("<3f", data[place : place + 8 * 12]))
    assert [high - low for low, high in box(source)] == near([600, 400, 450])
    source = [(x - 300, y - 200, z) for x, y, z in source]  # as the program puts its middle in the place
    cos, sin = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    wanted = {(round(1000 + x * cos - y * sin), round(500 + x * sin + y * cos), round(z + up)) for x, y, z in source}
    assert {tuple(map(round, point)) for point in found} == wanted


def test_slabs():
    for name, low, high in (("56-slab", 0, 304.8), ("56-slab-250", 0, 250), ("56-slab-upstairs", 2743.2, 3048)):
        found = [item for item in things(name, "slab")]
        assert box(corners(found[0])) == [near((1000, 4000)), near((-1500, 500)), near((low, high))]


def test_a_bathroom():
    """Its sizes are from the film's plan, and the sheet covers what it was made to."""
    walls = [point for wall in things("92-bathroom-checked", "wall") for point in plan(wall)]
    assert box(walls) == [near((-50.8, 3652), abs=0.1), near((-50.8, 2502), abs=0.1)]
    sheet = box(corners(only("92-bathroom-checked", "furniture")))
    assert sheet == [near((51.8, 1471.8), abs=0.1), near((50.8, 1575.8), abs=0.1), near((700, 705), abs=0.1)]
    circle = box(corners(only("92-bathroom-checked", "column")))
    assert [sum(ends) / 2 for ends in circle[:2]] == near([1800, 900], abs=0.1)


def test_a_lot():
    lot = only("65-lot", "lot")
    outline = [point[:2] for line in lot.shapes[0].lines for point in line]
    (left, right), (front, back) = box(outline)
    assert (right - left, back - front) == near((15240, 15240), abs=5)
    assert right == near(1000, abs=5)
    assert front == near(500, abs=5)


def test_a_driveway():
    """The program draws its outline in orange on the plan."""
    drive = only("60-driveway", "driveway")
    (outline,) = drive.drawn
    assert outline.pen.colour.rgb == (255, 160, 64)
    (left, right), (front, back) = box(list(plan(drive)))
    assert (left, right, front, back) == near((1000, 4000, 0, 1000), abs=20)
    assert box(corners(drive))[:2] == [near((left, right)), near((front, back))]
    picture, _ = raster.draw(read("60-driveway"), (200, 200))
    assert len(picture.getcolors()) > 1


def test_a_driveway_with_a_bend():
    """The corners are where the program's own plan has them, to a dot of 25 mm."""
    drive = only("60-driveway-bent", "driveway")
    places = [(0, 500), (3747, 500), (5594, 3270), (6426, 2715), (4283, -500), (0, -500)]
    assert list(plan(drive)) == [near(place, abs=1) for place in places]
    (shape,) = drive.shapes
    assert len(shape.faces) == 2
    assert {point[2] for point in shape.points} == {0}


# Lines from a DXF


def test_imported_lines():
    """They're where the DXF has them, except for how the program put them in the middle."""
    drawing = read("93-dxf-colours")
    lines = [item.shapes[0] for item in drawing.everything() if item.kind == "line"]
    colours = [line.pen.colour.rgb for line in lines]
    assert {(0, 255, 0), (255, 0, 0), (0, 0, 255)} == set(colours)
    first, red, blue = lines[:3]
    assert [math.dist(line.points[0][:2], line.points[1][:2]) for line in (first, red, blue)] == near(
        [4000, 2000, 2000]
    )
    texts = {item.shapes[0].text: item.shapes[0] for item in drawing.everything() if item.kind == "text"}
    assert set(texts) == {"Hello world", "Up"}
    assert texts["Up"].height / texts["Hello world"].height == near(1.5)
    assert texts["Up"].pen.colour.rgb == (255, 0, 0)
    assert {layer.name: layer.visible for layer in drawing.layers.values()}["NOTES"]


def test_a_drawing_that_was_traced():
    other = oldcad.read(OURS / "18-dxf-source.dxf")
    assert other.objects
    ring = [item for item in read("18-dxf-traced").everything() if item.kind == "line"]
    sizes = [[high - low for low, high in box([point[:2] for point in item.shapes[0].points])] for item in ring]
    assert any(found == near([1200, 1200], rel=0.01) for found in sizes)


# Damage


def test_short_files():
    data = (OURS / "92-bathroom-checked.bmf").read_bytes()
    whole = len(list(oldcad.read(data).everything()))
    for length in range(0, len(data), 611):
        with pytest.raises(FormatError):
            floorplan3d.read(data[:length])
        if length > 11000:
            drawing = floorplan3d.read(data[:length], tolerant=True)
            assert drawing.problem
            assert len(list(drawing.everything())) <= whole


@pytest.mark.parametrize(
    "name", ["92-bathroom-checked", "63-stairs-L", "93-dxf-colours", "65-lot", "40-roof-hip-6-12", "52-plain-box"]
)
def test_wrong_bytes(name):
    """Whatever is in it, it's read, or there's a FormatError."""
    source = Document.parse((OURS / f"{name}.bmf").read_bytes())
    some = random.Random(5)
    for _ in range(25):
        body = bytearray(source.body)
        for _ in range(some.choice((1, 4, 20))):
            place = some.randrange(source.settings, len(body))
            body[place] = some.choice((0, 1, 127, 255, some.randrange(256)))
        for tolerant in (False, True):
            try:
                drawing = floorplan3d.read(source.with_body(bytes(body)), tolerant)
            except FormatError:
                continue
            raster.draw(drawing, (60, 60))


def test_a_file_that_unpacks_to_too_much(monkeypatch):
    monkeypatch.setattr(raw, "MOST_BYTES", 1 << 20)
    source = Document.parse((OURS / "01-empty.bmf").read_bytes())
    data = source.head + zlib.compress(source.body + bytes(1 << 26))
    tracemalloc.start()
    try:
        with pytest.raises(FormatError, match="too much"):
            floorplan3d.read(data)
        assert tracemalloc.get_traced_memory()[1] < 1 << 24
    finally:
        tracemalloc.stop()


def test_counts_that_are_too_big():
    source = Document.parse((OURS / "93-dxf-colours.bmf").read_bytes())
    (place,) = [record.start for storey in source.storeys for record in storey.records if record.kind == raw.IMPORT][:1]
    body = bytearray(source.body)
    for at in range(place + 12, place + 130):
        body[at : at + 4] = struct.pack("<I", 0xFFFFFFF0)
        try:
            floorplan3d.read(source.with_body(bytes(body)))
        except FormatError:
            pass
        body[at : at + 4] = source.body[at : at + 4]


def test_a_shape_with_corners_that_are_no_numbers():
    source = Document.parse((OURS / "52-plain-box.bmf").read_bytes())
    place = source.body.index(struct.pack("<3f", -300, -200, 0))
    for value in (math.nan, math.inf, 1e30):
        body = source.body[:place] + struct.pack("<f", value) + source.body[place + 4 :]
        drawing = floorplan3d.read(source.with_body(body))
        assert not [point for item in drawing.everything() for point in corners(item)]
        floorplan3d.write(replace(drawing, source=None))


def test_a_picture():
    image, _ = raster.draw(read("92-bathroom-checked"), (400, 400))
    colours = {colour for _, colour in image.convert("RGB").getcolors(100000)}
    assert {(220, 220, 220), (0, 0, 0)} <= colours
    assert any(blue > 200 and red < 50 and green < 50 for red, green, blue in colours)
    assert isinstance(only("13-text", "text").shapes[0], Text)
