"""Which way doors open, from what the files say, what's drawn, and what each program is given."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import arcon, cycas, cycasamiga, floorplan3d, homearchitect, homebuilders
from oldcad.model.buildings import Opening, Swing, Wall, wall
from oldcad.model.drawing import UNITS, Drawing, Object
from oldcad.model.shapes import Arc, Area, Line, Lines, Pen, Place
from oldcad.shared import curves
from oldcad.shared.walls import find, swing

DATA = Path(__file__).parent / "data"
HALF = math.sqrt(0.5)
NEAR, FAR, BOTH = (False,), (True,), (False, True)
WAYS = [(right, hinges) for hinges in (NEAR, FAR, BOTH) for right in (False, True)]
ENDS = [
    ((0, 0), (9500, 0)),
    ((9500, 4000), (0, 4000)),
    ((12000, 0), (12000, 9500)),
    ((16000, 9500), (16000, 0)),
    ((0, 7000), (9500 * HALF, 7000 + 9500 * HALF)),
]
WRITTEN = {
    "floorplan-3d": ("doors.bmf", "doors-saved.bmf"),
    "3d-home-architect": ("doors.PL1", "doors-saved.PL1"),
    "cycas": ("DOORS", "DOORS-kept"),
    "cycas-amiga": ("DOORS.cyc", "DOORS-kept.cyc"),
}


def holes(ways=WAYS):
    """A row of doors, one for each way."""
    found, along = [], 400
    for right, hinges in ways:
        wide = 1500 if hinges == BOTH else 900
        found.append(Opening("door", along, wide, 2050, 0, "hinged", Swing(right, hinges)))
        along += wide + 450
    return found


def plan(ways=WAYS):
    return Drawing("test", [wall(n, Wall(*ends, 200, 2400, holes(ways))) for n, ends in enumerate(ENDS, 1)], "mm")


def walls_of(drawing):
    return [item.trade for item in drawing.everything() if isinstance(item.trade, Wall)]


def places(drawing):
    """Where the hinges of each door are and a place on the side that it opens to, whichever way its wall was drawn.

    They're from the corner of them all, as some programs move a drawing onto their page.
    """
    size, found = UNITS[drawing.unit], []
    for one in walls_of(drawing):
        way = [(b - a) / one.length for a, b in zip(one.start[:2], one.end[:2], strict=True)]
        for hole in one.openings:
            side = -1 if hole.swing.right else 1
            for far in hole.swing.hinges:
                along = hole.along + hole.width * far
                hinge = [a + along * b for a, b in zip(one.start[:2], way, strict=True)]
                to = -way[1] * side, way[0] * side
                found.append((*(value * size for value in hinge), *(round(value, 1) + 0.0 for value in to)))
    low = [min(row[axis] for row in found) for axis in (0, 1)]
    return sorted((round((x - low[0]) / 100), round((y - low[1]) / 100), *to) for x, y, *to in found)


def same(one, other):
    """Whether both have the same doors, to within what a program rounds the place to."""
    left = list(other)
    for x, y, *to in one:
        found = next((row for row in left if abs(row[0] - x) < 3 and abs(row[1] - y) < 3 and list(row[2:]) == to), None)
        if not found:
            return False
        left.remove(found)
    return not left


def drawn_only(drawing):
    """The drawing with walls that say nothing about how their doors open."""

    def plain(item):
        trade = item.trade
        if isinstance(trade, Wall):
            trade = replace(trade, openings=[replace(hole, opens="", swing=None) for hole in trade.openings])
        return replace(item, trade=trade, children=[plain(child) for child in item.children])

    return replace(drawing, objects=[plain(item) for item in drawing.objects])


def test_a_wall_from_its_other_end():
    one = Wall((0, 0), (5000, 0), 200, 2400, [Opening("door", 1000, 900, 2000, 0, "hinged", Swing(True, NEAR, 1.2))])
    other = one.reversed
    assert (other.start, other.end) == ((5000, 0), (0, 0))
    assert other.openings == [Opening("door", 3100, 900, 2000, 0, "hinged", Swing(False, FAR, 1.2))]
    assert other.reversed == one
    assert Swing(True, BOTH).reversed == Swing(False, BOTH)


@pytest.mark.parametrize(
    "place",
    [
        Place.at((100, 50), angle=math.pi / 2),
        Place.at((10, 0), mirrored=True),
        Place.at((0, 0), (2, 2), 0.7, mirrored=True),
    ],
    ids=["turned", "mirrored", "mirrored and twice the size"],
)
def test_a_wall_in_another_place_keeps_its_doors_where_they_were(place):
    for right, hinges in WAYS:
        hole = Opening("door", 1000, 900, 2000, 0, "hinged", Swing(right, hinges))
        one = Wall((0, 0), (5000, 0), 200, 2400, [hole])
        two = one.moved(place)
        size = place.scale[0]
        # A leaf that's drawn open in the first, and moved as any line is, opens the other the same way.
        leaves = [[(1000 + 900 * far, 0), (1000 + 900 * far, -800 if right else 800)] for far in hinges]
        moved = [[place.point(point) for point in leaf] for leaf in leaves]
        assert swing(one, hole, leaves) == hole.swing
        assert swing(two, two.openings[0], moved) == two.openings[0].swing
        assert (two.thickness, two.openings[0].width) == (200 * size, 900 * size)


def test_a_wall_that_would_not_stand_up_is_not_moved():
    one = Wall((0, 0), (5000, 0), 200, 2400)
    with pytest.raises(ValueError, match="upright"):
        one.moved(Place(y=(0, 0, 1), z=(0, -1, 0)))


@pytest.mark.parametrize(
    "name", [floorplan3d, homearchitect, cycas, cycasamiga, homebuilders], ids=lambda m: m.__name__
)
def test_doors_come_back_the_way_they_open(name):
    data, _ = name.write(plan())
    assert same(places(name.read(data)), places(plan()))


def test_doors_with_one_leaf_come_back_from_arcon():
    data, _ = arcon.write(plan(WAYS[:4]))
    assert same(places(arcon.read(data)), places(plan(WAYS[:4])))


@pytest.mark.parametrize("name", [floorplan3d, homearchitect, cycas, arcon, homebuilders], ids=lambda m: m.__name__)
def test_doors_that_are_only_drawn(name):
    """A file from a program that says nothing of them has them from what's on the plan."""
    ways = WAYS[:4]
    signs, number = [], 10
    for one in walls_of(plan(ways)):
        way = [(b - a) / one.length for a, b in zip(one.start, one.end, strict=True)]
        for hole in one.openings:
            side, far = -1 if hole.swing.right else 1, hole.swing.hinges[0]
            x, y = (a + b * (hole.along + hole.width * far) for a, b in zip(one.start, way, strict=True))
            to = x - way[1] * hole.width * side, y + way[0] * hole.width * side
            signs.append(Object(number, "door", shapes=[Line([(x, y), to], Pen())]))
            number += 1
    drawing = drawn_only(plan(ways))
    drawing.objects += signs
    data, _ = name.write(drawing)
    assert same(places(name.read(data)), places(plan(ways)))


@pytest.mark.parametrize("name", [floorplan3d, cycas], ids=lambda m: m.__name__)
def test_a_mirrored_plan(name):
    """The leaves are on the other side, as they'd be in a mirror."""
    drawing = plan()
    for item in drawing.objects:
        item.place = Place.at((0, 0), mirrored=True)
    wanted = replace(drawing, objects=[wall(i.id, i.trade.moved(i.place)) for i in drawing.objects])
    data, _ = name.write(drawing)
    assert same(places(name.read(data)), places(wanted))


@pytest.mark.parametrize("name", [floorplan3d, homearchitect], ids=lambda m: m.__name__)
def test_every_kind_of_door(name):
    kinds = [
        ("sliding", 1800, None),
        ("folding", 900, Swing(True, NEAR)),
        ("folding", 900, Swing(False, FAR)),
        ("folding", 1500, Swing(True, BOTH)),
        ("garage", 2400, Swing(True)),
        ("garage", 2400, Swing(False)),
        ("hinged", 900, Swing(False, FAR)),
    ]
    row, along = [], 300
    for opens, wide, way in kinds:
        row.append(Opening("door", along, wide, 2050, 0, opens, way))
        along += wide + 400
    drawing = Drawing("test", [wall(1, Wall((0, 0), (along, 0), 200, 2400, row))], "mm")
    (found,) = walls_of(name.read(name.write(drawing)[0]))
    found = found if found.end[0] > found.start[0] else found.reversed
    got = [(hole.opens, hole.swing and replace(hole.swing, opened=None)) for hole in found.openings]
    assert got == [(opens, way) for opens, _, way in kinds]


@pytest.mark.parametrize("folder", WRITTEN)
def test_the_programs_keep_them(folder):
    """Each opened ours, showed every door as it's drawn here, and saved it."""
    ours, its = (oldcad.read(DATA / folder / "written" / name) for name in WRITTEN[folder])
    assert len(places(ours)) == 48
    assert same(places(ours), places(its))


def test_home_builders_cad_keeps_them():
    """It saved the same bytes."""
    ours = oldcad.read(DATA / "home-builders-cad" / "written" / "doors.COORDINATES")
    assert same(places(ours), places(oldcad.read(DATA / "floorplan-3d" / "written" / "doors.bmf")))


@pytest.mark.parametrize(("folder", "ending"), [("floorplan-3d", "bmf"), ("3d-home-architect", "PL1")])
def test_the_programs_keep_every_kind(folder, ending):
    def kinds(name):
        found = walls_of(oldcad.read(DATA / folder / "written" / f"{name}.{ending}"))
        return [[(hole.kind, round(hole.along), hole.opens, hole.swing) for hole in one.openings] for one in found]

    assert kinds("door-kinds") == kinds("door-kinds-saved")
    assert {hole[2] for one in kinds("door-kinds") for hole in one} == {"", "hinged", "sliding", "folding", "garage"}


# What's in the file and what's on the plan


def own_strokes(item, hole, size):
    """What's drawn of a door in the picture of its wall."""
    one = item.trade
    way = [(b - a) / one.length for a, b in zip(one.start[:2], one.end[:2], strict=True)]
    for shape in item.drawn or item.shapes:
        for line in curves.strokes(shape, 10 / size) if isinstance(shape, (Line, Lines, Arc, Area)) else ():
            along = [(x - one.start[0]) * way[0] + (y - one.start[1]) * way[1] for x, y, *_ in line]
            if all(-0.01 * hole.width <= place - hole.along <= 1.01 * hole.width for place in along):
                yield line


def compared(drawing, in_wall):
    """For each hinged door, which way the file says that it opens, and which way it's drawn."""
    size = UNITS.get(drawing.unit, 1)
    planned = {} if in_wall else find(drawn_only(drawing), lambda note: None)[0]
    for item in drawing.everything():
        if not isinstance(item.trade, Wall):
            continue
        for place, hole in enumerate(item.trade.openings):
            if hole.opens != "hinged" or not hole.swing:
                continue
            if in_wall:
                seen = swing(item.trade, hole, list(own_strokes(item, hole, size)))
            else:
                seen = planned[item.id].wall.openings[place].swing if item.id in planned else None
            if seen:
                yield replace(hole.swing, opened=None), seen


@pytest.mark.parametrize(
    ("folder", "pattern", "least"),
    [
        ("floorplan-3d", "*.bmf", 80),
        ("3d-home-architect", "*.PL*", 80),
        ("arcon", "*.acp", 90),
        ("home-plan-pro", "*.pln", 4),
        ("home-plan-dos", "*.pln", 2),
        ("cycas", "*", 20),
        ("cycas-amiga", "*.cyc", 20),
    ],
)
def test_the_file_and_the_plan_agree(folder, pattern, least):
    count = 0
    for path in sorted((DATA / folder).rglob(pattern)):
        if path.is_dir() or path.suffix in (".eps", ".pov", ".ps", ".md", ".png"):
            continue
        if path.name == "21-door-double.bmf":
            continue  # its leaves aren't equally wide, and the longer one hides the other from the sum
        for said, seen in compared(oldcad.read(path), folder.startswith("cycas")):
            assert said == seen, path.name
            count += 1
    assert count >= least
