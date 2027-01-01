"""Walls and roofs. No format with them has a reader yet, so these only check them against sums by hand."""

import itertools
import math
from collections import Counter

import pytest

import oldcad
from oldcad.model import buildings
from oldcad.model.buildings import Opening, Roof, Room, Storey, Wall
from oldcad.model.drawing import Drawing, View
from oldcad.model.shapes import Colour, Fill, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from oldcad.shared.facing import three_quarter

DOOR = Opening("door", 500, 900, 2100)
WINDOW = Opening("window", 2000, 1200, 1000, 900)


def volume(mesh):
    """Which is below 0 if the faces are inside out."""
    total = 0
    for face in mesh.faces:
        a, *rest = (mesh.points[place] for place in face)
        for b, c in itertools.pairwise(rest):
            total += a[0] * (b[1] * c[2] - b[2] * c[1])
            total += a[1] * (b[2] * c[0] - b[0] * c[2])
            total += a[2] * (b[0] * c[1] - b[1] * c[0])
    return total / 6


def is_closed(mesh):
    """Whether there's a face on both sides of every edge, going the other way along it."""
    edges = Counter(edge for face in mesh.faces for edge in zip(face, [*face[1:], face[0]], strict=True))
    return all(count == edges[b, a] for (a, b), count in edges.items())


def drawn(mesh):
    """The length of all the edges that the pen draws."""
    edges = {}
    for face, sides in zip(mesh.faces, mesh.sides(), strict=True):
        for a, b, side in zip(face, [*face[1:], face[0]], sides, strict=True):
            if side:
                edges[min(a, b), max(a, b)] = math.dist(mesh.points[a], mesh.points[b])
    return sum(edges.values())


def shed(turned=False):
    fill = Fill(Colour(rgb=(255, 255, 255)))
    corners = [(0, 0), (4000, 0), (4000, 3000), (0, 3000)]
    walls = [
        buildings.wall(number, Wall(a, b, 100, 2400, [DOOR, WINDOW] if not number else []), fill=fill)
        for number, (a, b) in enumerate(zip(corners, [*corners[1:], corners[0]], strict=True))
    ]
    inside = [(50, 50), (3950, 50), (3950, 2950), (50, 2950)]
    room = buildings.room(4, Room("Shed", inside), 200)
    roof = buildings.roof(6, Roof("gable", (-200, -200), 4400, 3400, math.radians(30), level=2400), fill=fill)
    floor = buildings.storey(5, Storey("Ground", 150, 2400), [*walls, room, roof], view=0 if turned else None)
    views = {0: View(scale=50, turn=three_quarter())} if turned else {}
    return Drawing("", [floor], "mm", views=views)


@pytest.mark.parametrize("end", [(4000, 0), (0, 4000), (-2400, 3200)])
def test_a_wall_has_holes_for_its_openings(end):
    item = buildings.wall(1, Wall((0, 0), end, 100, 2400, [DOOR, WINDOW]))
    [mesh] = item.shapes
    assert volume(mesh) == pytest.approx(100 * (4000 * 2400 - 900 * 2100 - 1200 * 1000))
    assert is_closed(mesh)
    assert item.trade.openings == [DOOR, WINDOW]


def test_a_wall_has_no_seams():
    [mesh] = buildings.wall(1, Wall((0, 0), (4000, 0), 100, 2400, [DOOR, WINDOW])).shapes
    # Both faces have an outline that goes round the door, and a window.
    face = 2 * (4000 + 2400) + 2 * 2100 + 2 * (1200 + 1000)
    assert drawn(mesh) == pytest.approx(2 * face + 100 * 12)
    assert sum(math.dist(*edge) for edge in mesh.edges) == pytest.approx(2 * face + 100 * 12)


def test_openings_can_be_side_by_side_or_stick_out():
    openings = [Opening("window", -100, 600, 1000, 900), Opening("window", 500, 500, 9999, 900)]
    [mesh] = buildings.wall(1, Wall((0, 0), (4000, 0), 100, 2400, openings)).shapes
    assert volume(mesh) == pytest.approx(100 * (4000 * 2400 - 500 * 1000 - 500 * 1500))
    assert is_closed(mesh)


def test_a_wall_without_a_length():
    with pytest.raises(ValueError, match="two different ends"):
        buildings.wall(1, Wall((1, 1), (1, 1), 100, 2400))


@pytest.mark.parametrize(
    ("kind", "size", "expected"),
    [
        ("lean-to", (6, 4), 6 * 4 * 4 / 2),
        ("gable", (6, 4), 6 * 4 * 2 / 2),
        ("hip", (6, 4), 2 * 4 * 2 / 2 + 4 * 4 * 2 / 3),
        ("hip", (4, 4), 4 * 4 * 2 / 3),
    ],
)
def test_roofs(kind, size, expected):
    """With slopes of 45 degrees, a roof goes up as much as it goes across."""
    item = buildings.roof(1, Roof(kind, (7, 8), *size, math.pi / 4, angle=0.3, level=3))
    [mesh] = item.shapes
    assert volume(mesh) == pytest.approx(expected)
    assert is_closed(mesh)
    assert max(point[2] for point in mesh.points) == pytest.approx(3 + item.trade.rise)


def test_roofs_that_cannot_be():
    with pytest.raises(ValueError, match="longer side"):
        buildings.roof(1, Roof("hip", (0, 0), 3, 4, 1))
    with pytest.raises(ValueError, match="no thatched roof"):
        buildings.roof(1, Roof("thatched", (0, 0), 5, 4, 1))


def test_the_size_of_a_room():
    assert Room("", [(0, 0), (4, 0), (4, 1), (2, 1), (2, 3), (0, 3)]).area == 8


def test_a_storey_lifts_what_is_in_it():
    heights = [
        found.place.point(point)[2]
        for found in shed().walk()
        if isinstance(found.shape, Mesh) and found.object.word == "wall"
        for point in found.shape.points
    ]
    assert (min(heights), max(heights)) == (150, 2550)


def test_nothing_else_needs_to_know(tmp_path):
    """Buildings are drawn the same without what they are in the trade, and a flat format gets their lines."""
    pictures = []
    for known in (True, False):
        drawing = shed(turned=True)
        if not known:
            for item in drawing.everything():
                item.trade = None
        pictures.append(raster.draw(drawing, (400, 400))[0].tobytes())
    assert pictures[0] == pictures[1]
    notes = oldcad.write(shed(), tmp_path / "shed.dch")
    assert any("solid" in str(note) for note in notes)
    texts = [
        shape.text
        for item in oldcad.read(tmp_path / "shed.dch").everything()
        for shape in item.shapes
        if isinstance(shape, Text)
    ]
    assert texts == ["Shed"]


def test_a_roof_hides_the_walls():
    drawing = shed()
    [floor] = drawing.objects
    floor.children = [item for item in floor.children if item.word != "room"]
    both, _ = raster.draw(drawing, (400, 400))
    floor.children = [item for item in floor.children if item.word == "roof"]
    assert both.tobytes() == raster.draw(drawing, (400, 400))[0].tobytes()
