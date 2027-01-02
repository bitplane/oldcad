"""ArCon's projects as general drawings. The numbers were typed into the program, or are in its own exports."""

import collections
import math
import random
import re
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import arcon
from oldcad.formats.arcon.document import Document
from oldcad.model.buildings import Room, Wall
from oldcad.model.shapes import Dimension, Guide, Line, Lines, Reference, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "arcon"
FILES = sorted(path for path in DATA.rglob("*.acp") if path.parent.name != "written")
DXF = [path for path in FILES if path.with_suffix(".dxf").exists() and path.stem not in ("01-empty", "empty")]
near = pytest.approx


def read(name):
    return oldcad.read(DATA / f"{name}.acp")


def every(drawing, kind=None):
    def walk(item):
        yield item
        for child in item.children:
            yield from walk(child)

    return [found for item in drawing.objects for found in walk(item) if kind in (None, found.word)]


def storeys(name):
    return every(read(name), "storey")


def under(item, kind):
    return [child for child in item.children if child.word == kind]


def words(item):
    return [shape.text for shape in item.picture if isinstance(shape, Text)]


def flat(item):
    for shape in item.picture:
        if isinstance(shape, Line):
            yield from shape.points
        elif isinstance(shape, Lines):
            yield from (point for line in shape.lines for point in line)
    for child in item.children:
        yield from flat(child)


def places(name):
    """Every corner in the VRML that the program made, in centimetres."""
    found = []
    for listed in re.findall(r"point\s*\[([^\]]*)\]", (DATA / f"{name}.wrl").read_text("latin1")):
        numbers = [float(number) * 100 for number in re.findall(r"-?\d+\.?\d*(?:e[-+]?\d+)?", listed, re.IGNORECASE)]
        found += [(x, -z, y) for x, y, z in zip(*[iter(numbers)] * 3, strict=True)]
    return found


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_project_reads_and_makes_a_picture(path):
    drawing = oldcad.read(path)
    assert oldcad.identify(path) == [oldcad.FORMATS["arcon"]]
    assert not drawing.problem
    assert not [note for note in drawing.notes if "couldn't be read" in note.text]
    image, missing = raster.draw(drawing, (200, 200))
    assert max(image.size) <= 200
    assert all(name == "font Arial" or name.startswith("symbol ") for name in missing)


@pytest.mark.parametrize("path", DXF, ids=lambda path: path.stem)
def test_the_plan_is_where_the_programs_own_dxf_has_it(path):
    """All the walls and openings. The program merges the layers of two buildings, so only the places are compared."""
    drawing = oldcad.read(path)
    points = [point[:2] for item in drawing.objects for point in flat(item)]
    missing = []
    for found in oldcad.read(path.with_suffix(".dxf")).walk():
        if found.layer > len(every(drawing, "storey")):
            continue  # a picture of a section
        corners = found.shape.points if isinstance(found.shape, Line) else []
        guideline = len(corners) == 2 and math.dist(*corners) == near(1800)
        for corner in [] if guideline else corners:
            if min(math.dist(corner[:2], point) for point in points) > 0.3:
                missing.append(corner[:2])
    # The ends of the walls of dormers aren't all the same, and neither are the walls of ones without upright sides.
    assert len(missing) <= {"08-dormers": 42, "bakery": 12}.get(path.stem, 0)


@pytest.mark.parametrize("name", ["03-round-walls", "05-storeys", "09-rooms", "10-wall-sizes", "14-notes"])
def test_walls_are_as_high_as_in_the_vrml(name):
    corners = places(name)
    for wall in every(read(name), "wall"):
        (solid,) = wall.shapes
        assert max(min(math.dist(point, corner) for corner in corners) for point in solid.points) < 0.1


def test_walls_stop_at_the_roof():
    corners = places("fine/roof-base")
    for wall in every(read("fine/roof-base"), "wall"):
        (solid,) = wall.shapes
        top = max(solid.points, key=lambda point: point[2])
        assert min(math.dist(top, corner) for corner in corners) < 0.1


def test_wall_sizes():
    walls = [item.trade for item in every(read("10-wall-sizes"), "wall")]
    assert sorted(wall.thickness for wall in walls) == near([12.3, 25, 44])
    (storey,) = storeys("10-wall-sizes")
    assert storey.trade.height == near(310)


def test_openings():
    """Typed in the program. The heights are the ones that it saved."""
    walls = [item.trade for item in every(read("11-openings"), "wall")]
    assert all(isinstance(wall, Wall) for wall in walls)
    found = collections.Counter(
        (hole.kind, round(hole.width), round(hole.height)) for w in walls for hole in w.openings
    )
    assert found[("door", 90, 200)] == found[("door", 120, 210)] == found[("window", 100, 120)] == 1


def test_an_open_door():
    """The program's plan shows the cottage's inner door from its lower end into Room 2, which is on the left."""
    doors = {item.name: item for item in every(read("16-cottage"), "door")}
    hinge, end = doors["aztr02.aco"].drawn[-1].points
    assert math.dist(hinge, end) == near(88.4, abs=0.1)
    assert end[0] < hinge[0] and end[1] > hinge[1]
    assert math.degrees(math.atan2(end[1] - hinge[1], hinge[0] - end[0])) == near(30, abs=0.1)
    assert len(doors["Fahrstt.aco"].drawn) == 1, "the door of a lift is only a frame"


def test_rooms():
    rooms = {item.name: item for item in every(read("09-rooms"), "room")}
    assert set(rooms) == {"Kitchen", "Study", "Store"}
    assert rooms["Kitchen"].trade.area / 10000 == near(36.37, abs=0.03)
    assert rooms["Store"].trade.area / 10000 == near(18.42, abs=0.03)
    assert "Note for the kitchen" in rooms["Kitchen"].attributes["note"].value


def test_bakery():
    ground, upstairs = storeys("bakery")
    assert (ground.trade.level, upstairs.trade.level) == near((0, 280))
    assert (ground.trade.height, upstairs.trade.height) == near((280, 500))
    sizes = {
        "Ground": {"Shop": 26.97, "Bakehouse": 26.97, "Hall": 24.68},
        "Flat": {"Bedroom": 26.97, "Kitchen": 26.97, "Hall": 18.31, "Bath": 5.78},
    }
    for storey, expected in zip((ground, upstairs), sizes.values(), strict=True):
        found = {item.name: item for item in under(storey, "room")}
        assert all(isinstance(item.trade, Room) for item in found.values())
        # The program takes the corners to the nearest centimetre before it works out an area.
        assert {name: item.trade.area / 10000 for name, item in found.items()} == near(expected, abs=0.03)
        assert all(words(item) == [name, f"{expected[name]:.2f} m²"] for name, item in found.items())
    drawing = read("bakery")
    assert [layer.name for layer in drawing.layers.values() if layer.visible] == ["Flat"]
    references = [shape for item in every(drawing, "object") for shape in item.shapes]
    assert all(isinstance(shape, Reference) for shape in references)
    assert sorted(shape.name for shape in references) == ["bett1140.aco", "klei1200.aco"]
    assert any("bett1140.aco" in note.text for note in drawing.notes)
    blocks = every(drawing, "block")
    heights = sorted(
        round(max(p[2] for p in b.shapes[0].points) - min(p[2] for p in b.shapes[0].points)) for b in blocks
    )
    assert heights == [100, 170]


def test_stairs():
    found = [
        tuple(item.attributes[name].value for name in ("steps", "rise", "tread", "height"))
        for item in every(read("06-stairs"), "stairs")
    ]
    typed = [
        (15, 18, 34.29, 270),
        (16, 17.5, 29.87, 280),
        (15, 18.67, 28, 280),
        (19, 14.74, 36.25, 280),
        (15, 18.67, 27.38, 280),
        (14, 20, 20.94, 280),
        (0, 0, 0, 280),
        (20, 14, 34.88, 280),
    ]
    assert len(found) == len(typed)
    for one, other in zip(found, typed, strict=True):
        assert one == near(other, abs=0.01)


def test_steps_are_where_the_vrml_has_them():
    """Its steps have an edge that hangs over the one below, and some have a lining."""
    corners = places("06-stairs")
    for item in every(read("06-stairs"), "stairs"):
        (solid,) = item.shapes
        assert max(min(math.dist(point, corner) for corner in corners) for point in solid.points) < 20


def test_roofs_are_where_the_vrml_has_them():
    corners = places("07-roofs")
    roofs = every(read("07-roofs"), "roof")
    assert [roof.name for roof in roofs] == [
        "gable",
        "pent",
        "hipped",
        "part-hipped",
        "mansard gable",
        "mansard hipped",
        "barrel",
        "free",
    ]
    for roof in roofs[:-1]:
        (solid,) = roof.shapes
        assert max(min(math.dist(point, corner) for corner in corners) for point in solid.points) < 0.1
    # The last is cut up into more pieces, but the ends of its ridges, hips and valleys are the same.
    (solid,) = roofs[-1].shapes
    ends = collections.Counter(
        tuple(round(value, 1) for value in point) for line in solid.edges for point in (line[0], line[-1])
    )
    ends = [point for point, count in ends.items() if count > 2]
    assert len(ends) >= 4
    assert max(min(math.dist(point, corner) for corner in corners) for point in ends) < 0.2


def test_roof_of_the_shared_model():
    trades = [item.trade for item in every(read("07-roofs"), "roof")]
    assert trades[2].kind == "hip"
    assert math.degrees(trades[2].pitch) == near(45)
    assert (trades[2].length, trades[2].width) == near((500, 400))
    assert trades[-1] is None


def test_dormers():
    drawing = read("08-dormers")
    dormers = every(drawing, "dormer")
    assert sorted(item.name for item in dormers) == sorted(
        ["flat", "pitched", "triangular", "trapezium", "hipped", "barrel", "bat", "terrace"]
    )
    assert {item.name for item in dormers if not any(isinstance(s, Mesh) for s in item.shapes)} == {"bat", "terrace"}
    assert any("dormers are only a line" in note.text for note in drawing.notes)


def test_notes_and_dimensions():
    drawing = read("14-notes")
    (dimension,) = every(drawing, "dimension")
    (shape,) = dimension.shapes
    assert isinstance(shape, Dimension)
    assert math.dist(shape.points["first"], shape.points["second"]) == near(818.25)
    assert words(dimension) == ["8.18", "5"]
    assert [words(item) for item in every(drawing, "text")] == [["Test note"]]
    guides = [item.shapes[0] for item in every(drawing, "guideline")]
    assert sorted(guide.points[0][0] for guide in guides) == near([-1050, -550])
    assert all(isinstance(guide, Guide) for guide in guides)
    (section,) = every(drawing, "section")
    assert section.name == "Section A--A"
    assert math.dist(*section.shapes[0].points) == near(600, abs=5)


def test_buildings_and_the_plot():
    drawing = read("12-buildings")
    assert [item.name for item in every(drawing, "building")] == ["House", "Garage"]
    assert len(every(drawing, "plot")) == 2
    (point,) = every(drawing, "high point")
    assert point.attributes["height"].value == near(40)
    assert all(drawing.layers[item.layer].visible for item in every(drawing, "storey"))


def test_parts():
    drawing = read("13-parts")
    assert len(every(drawing, "support")) == 2
    assert len(every(drawing, "chimney")) == 2
    assert len(every(drawing, "ceiling cutout")) == 1
    beams = {item.word: item.shapes[0].points for item in every(drawing) if item.word.endswith("beam")}
    assert set(beams) == {"upper beam", "lower beam"}
    for points in beams.values():
        assert max(z for *_, z in points) - min(z for *_, z in points) == near(30)
    first, second = (item.shapes[0].points for item in every(drawing, "block"))
    assert sorted(round(max(z for *_, z in points)) for points in (first, second)) == [40, 80]


def test_it_can_be_saved_as_a_plan(tmp_path):
    drawing = read("bakery")
    notes = oldcad.write(drawing, tmp_path / "bakery.dxf")
    assert not any("solid" in note.text for note in notes)
    again = oldcad.read(tmp_path / "bakery.dxf")
    assert all(len(point) == 2 or not point[2] for item in again.objects for point in flat(item))


def test_cut_short():
    data = (DATA / "bakery.acp").read_bytes()
    for size in [*range(0, 2000, 97), *range(2000, len(data), len(data) // 40)]:
        with pytest.raises(FormatError):
            oldcad.read(data[:size])
        try:
            drawing = arcon.read(data[:size], tolerant=True)
        except FormatError:
            continue
        assert drawing.problem


@pytest.mark.parametrize("name", ["bakery", "06-stairs", "07-roofs", "08-dormers", "13-parts", "14-notes"])
def test_damage_gives_what_can_be_read_or_an_error(name):
    data = (DATA / f"{name}.acp").read_bytes()
    chance = random.Random(name)
    for _ in range(60):
        damaged = bytearray(data)
        for _ in range(chance.choice((1, 5, 50, 500))):
            damaged[chance.randrange(len(damaged))] = chance.choice((0, 1, 0x7F, 0xFF, chance.randrange(256)))
        try:
            drawing = arcon.read(bytes(damaged), tolerant=True)
        except FormatError:
            continue
        raster.draw(drawing, (60, 60))


def test_memory():
    data = max(FILES, key=lambda path: path.stat().st_size).read_bytes()
    tracemalloc.start()
    try:
        arcon.read(data, tolerant=True)
        assert tracemalloc.get_traced_memory()[1] < 50_000_000
    finally:
        tracemalloc.stop()


def test_other_data_isnt_a_project():
    data = (DATA / "bakery.acp").read_bytes()
    for other in (b"", data[:20], data[4:], bytes(5000), b"\xff" * 5000):
        assert not arcon.accepts(other)
        with pytest.raises(FormatError):
            Document.parse(other)
