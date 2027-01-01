"""Projects that oldcad made or changed.

What the program needs was found by opening files like these in it. The ones in `written` were opened in it, and two
of them are there again as it saved them.
"""

import math
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import arcon
from oldcad.formats.arcon import document as raw
from oldcad.formats.arcon.sections import Sections
from oldcad.model import buildings
from oldcad.model.buildings import Opening, Roof, Room, Storey, Wall
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Pen, Place, Text
from oldcad.model.solids import Mesh

DATA = Path(__file__).parents[1] / "data" / "arcon"
WRITTEN = DATA / "written"
FILES = [path for path in sorted(DATA.rglob("*.acp")) if path.parent != WRITTEN]
RED, BLUE = (Fill(Colour(rgb=rgb)) for rgb in ((200, 60, 40), (60, 90, 200)))
BOX = [(x, y, z) for z in (0, 2) for x, y in ((0, 0), (3, 0), (3, 1), (0, 1))]
SIDES = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
ROUND = [((0, 0), (8, 0)), ((8, 0), (8, 4)), ((8, 4), (0, 4)), ((0, 4), (0, 0))]
near = pytest.approx


def every(drawing, kind=None):
    def walk(items):
        for item in items:
            yield item
            yield from walk(item.children)

    return [item for item in walk(drawing.objects) if kind in (None, item.word)]


def again(drawing):
    """What's read back, and the notes."""
    data, notes = arcon.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["arcon"]]
    assert Sections(data).to_bytes() == data, "the sums are right"
    found = arcon.read(data)
    assert not found.problem
    return found, [note.text for note in notes]


def made(*shapes, **more):
    return Drawing(unit="m", objects=[Object(n, "thing", shapes=[shape]) for n, shape in enumerate(shapes, 1)], **more)


def walls(*ends, **more):
    return [buildings.wall(n, Wall(a, b, 0.3, 2.8, **more)) for n, (a, b) in enumerate(ends, 10)]


def signature(drawing):
    """What everything is, without the names of rooms."""
    found = Counter()
    for item in every(drawing):
        if item.word == "wall":
            wall = item.trade
            ends = sorted(tuple(round(value) for value in end) for end in (wall.start, wall.end))
            holes = sorted(
                (hole.kind, round(hole.along), round(hole.width), round(hole.sill)) for hole in wall.openings
            )
            found[("wall", *ends, round(wall.thickness, 1), round(wall.height), *holes)] += 1
        elif item.word not in ("room", "building", "storey"):
            for shape in item.shapes:
                places = getattr(shape, "points", None) or [getattr(shape, "position", ())]
                places = tuple(tuple(round(value, 1) + 0.0 for value in place) for place in places)
                found[item.word, type(shape).__name__, places, getattr(shape, "text", "")] += 1
    return found


def change(item, wall):
    """Give an object another wall."""
    new = buildings.wall(item.id, wall)
    item.trade, item.shapes, item.drawn, item.children = new.trade, new.shapes, new.drawn, new.children


# Files that were there


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_a_project_that_only_gets_something_new(path):
    drawing = oldcad.read(path)
    assert arcon.write(drawing) == (path.read_bytes(), [])
    before = signature(drawing)
    drawing.add(Text((0, 0), "New", "", 30, 20))
    found, notes = again(drawing)
    assert not notes
    assert not before - signature(found)
    assert [key[-1] for key in signature(found) - before] == ["New"]


def test_everything_else_keeps_its_bytes():
    drawing = oldcad.read(DATA / "16-cottage.acp")
    old = Sections(drawing.source.data)
    drawing.add(Text((0, 0), "New", "", 30, 20))
    new = Sections(arcon.write(drawing)[0])
    changed = {number >> 16 for number, section in new.places if section != old[number]}
    assert changed <= {raw.TEXTS, 56}


def test_a_moved_wall_takes_its_windows_along():
    drawing = oldcad.read(DATA / "16-cottage.acp")
    before, kinds = signature(drawing), Counter(item.word for item in every(drawing))
    item = next(item for item in every(drawing, "wall") if len(item.trade.openings) == 1)
    start, end = item.trade.start, item.trade.end
    change(item, replace(item.trade, start=(start[0] + 100, start[1]), end=(end[0] + 100, end[1])))
    found, notes = again(drawing)
    assert not notes
    assert sum((before - signature(found)).values()) == sum((signature(found) - before).values()) == 2
    assert Counter(item.word for item in every(found)) == kinds


def test_a_turned_wall_gets_new_windows():
    drawing = oldcad.read(DATA / "16-cottage.acp")
    item = next(item for item in every(drawing, "wall") if [hole.kind for hole in item.trade.openings] == ["window"])
    (x, y), long = item.trade.start, item.trade.length
    change(item, replace(item.trade, end=(x + long, y)))
    found, notes = again(drawing)
    assert notes == ["Windows are all of one plain kind, in the right sizes"]
    wall = next(wall.trade for wall in every(found, "wall") if wall.trade.end == near((x + long, y)))
    assert len(wall.openings) == 1


def test_only_new_projects_are_moved_to_the_page():
    far = again(made(Text((0, 0), "Old", "", 0.3, 0.2)))[0]
    far.add(Text((900000, 0), "Far", "", 30, 20))
    found, notes = again(far)
    assert not any("moved" in note for note in notes)
    places = [item.shapes[0].position[0] for item in every(found, "text")]
    assert max(places) > 890000


def test_walls_that_changed_stay_in_order():
    """The program didn't show walls whose sides named the wrong ones."""
    drawing = oldcad.read(DATA / "16-cottage.acp")
    places = [item.trade.start for item in every(drawing, "wall")]
    for item in every(drawing, "wall")[:2]:
        change(item, replace(item.trade, openings=[]))
    found, _ = again(drawing)
    assert [item.trade.start for item in every(found, "wall")] == [near(place) for place in places]
    for storey in found.source.buildings[0].storeys[:1]:
        for wall in storey.walls:
            assert [end for _, end in wall.sides] == [start for start, _ in wall.sides[1:]] + [wall.sides[0][0]]


def test_dormers_without_their_roof():
    drawing = oldcad.read(DATA / "16-cottage.acp")
    for item in every(drawing):
        item.children = [child for child in item.children if child.word != "roof"]
    found, notes = again(drawing)
    assert any("made again" in note for note in notes)
    assert len(every(found, "wall")) == 10
    drawing = oldcad.read(DATA / "16-cottage.acp")
    for item in every(drawing):
        item.children = [child for child in item.children if child.word not in ("roof", "dormer", "window")]
    found, notes = again(drawing)
    assert not notes
    assert len(every(found, "stairs")) == 1
    assert not every(found, "roof")


# New ones


def test_a_house():
    rooms = [Room("Left", [(0.15, 0.15), (2.85, 0.15), (2.85, 3.85), (0.15, 3.85)])]
    rooms.append(Room("Right", [(3.15, 0.15), (7.85, 0.15), (7.85, 3.85), (3.15, 3.85)]))
    holes = [Opening("window", 1, 1.2, 1, 0.9), Opening("door", 5, 0.9, 2.1)]
    inside = [*walls(*ROUND, openings=holes), *walls(((3, 0), (3, 4)))]
    inside = [replace(item, id=number) for number, item in enumerate(inside, 10)]
    inside += [buildings.room(number, room, 0.2) for number, room in enumerate(rooms, 50)]
    inside.append(buildings.roof(60, Roof("gable", (0, 0), 8, 4, math.radians(40), 0, 2.8), fill=RED))
    upper = buildings.storey(2, Storey("Top", 2.8, 2.5), [])
    drawing = Drawing(unit="m", objects=[buildings.storey(1, Storey("Ground", 0, 2.8), inside), upper])
    found, notes = again(drawing)
    assert not any("place" in note or "moved" in note for note in notes)
    ground, top = (item.trade for item in every(found, "storey"))
    assert (ground.name, ground.level, ground.height) == ("Ground", 0, near(280))
    assert (top.name, top.level, top.height) == ("Top", near(280), near(250))
    wall = every(found, "wall")[0].trade
    assert (wall.start, wall.end, wall.thickness) == (near((0, 0)), near((800, 0)), near(30))
    sizes = sorted((hole.along, hole.width, hole.sill, hole.height) for hole in wall.openings)
    assert sizes == [near((100, 120, 90, 100)), near((500, 90, 0, 210))]
    roof = every(found, "roof")[0].trade
    assert (roof.kind, roof.length, roof.width) == ("gable", near(800), near(400))
    assert (roof.pitch, roof.level) == (near(math.radians(40)), near(280, abs=0.1))
    # The sides by a room say which one it is, as the program forgets its name otherwise.
    records = found.source.buildings[0].found[raw.ROOMS]
    data, ids = found.source.data, [record.number(8) for record in records]
    assert len(ids) == 2
    for wall in found.source.buildings[0].storeys[0].walls:
        beside = [int.from_bytes(data[place : place + 4], "little") for place in (wall.at + 159 + 8 + 241 * 2,)]
        assert beside[0]


@pytest.mark.parametrize("kind", ["lean-to", "gable", "hip"])
def test_roofs(kind):
    roof = Roof(kind, (1, 1), 6, 5, math.radians(25), 0.3, 2.6)
    storey = buildings.storey(1, Storey("Ground", 0, 2.6), [buildings.roof(2, roof, fill=RED)])
    found, notes = again(Drawing(unit="m", objects=[storey]))
    assert not notes
    new = every(found, "roof")[0].trade
    assert (new.kind, new.corner, new.length, new.width) == (kind, near((100, 100)), near(600), near(500))
    assert (new.pitch, new.angle, new.level) == (near(roof.pitch), near(0.3), near(260, abs=0.1))


def test_several_buildings():
    both = []
    for number, x in ((1, 0), (2, 6)):
        ends = [((x + a[0] / 2, a[1]), (x + b[0] / 2, b[1])) for a, b in ROUND]
        inside = [replace(item, id=item.id + 100 * number) for item in walls(*ends)]
        storey = buildings.storey(number, Storey("Ground", 0, 2.8), inside)
        both.append(Object(number + 10, "building", name=f"House {number}", children=[storey]))
    both[1].children[0].children.append(
        Object(99, "block", shapes=[Mesh([(x + 7, y, z) for x, y, z in BOX], SIDES, None, BLUE)])
    )
    found, notes = again(Drawing(unit="m", objects=both))
    assert not notes
    assert [item.name for item in every(found, "building")] == ["House 1", "House 2"]
    assert [len(every(Drawing(objects=[item]), "wall")) for item in every(found, "building")] == [4, 4]
    assert len(every(found, "block")) == 1


def test_walls_without_storeys_get_some():
    upper = [buildings.wall(n, Wall(a, b, 0.3, 2.5), place=Place((0, 0, 2.8))) for n, (a, b) in enumerate(ROUND, 30)]
    found, _ = again(Drawing(unit="m", objects=[*walls(*ROUND), *upper]))
    assert [(item.trade.name, item.trade.level) for item in every(found, "storey")] == [
        ("Ground floor", 0),
        ("Floor 1", near(280)),
    ]


def test_lines_are_blocks_without_any_width():
    found, notes = again(made(Line([(0, 0), (2, 0), (2, 1)], Pen()), Line([(2, 0), (0, 0)], Pen()), Arc((0, 0), 1)))
    assert any("without any width" in note for note in notes)
    lines = [[point[:2] for point in item.shapes[0].points] for item in every(found, "line")]
    assert lines[:2] == [[near((0, 0)), near((200, 0))], [near((200, 0)), near((200, 100))]]
    assert all(len(line) == 2 for line in lines)


def test_solids_and_areas():
    sloping = [(x / (1 + z), y, z) for x, y, z in BOX]
    area = Area([[(0, 3), (1, 3), (1, 4)]], RED)
    found, notes = again(made(Mesh(BOX, SIDES, None, BLUE), area))
    (block,), (flat,) = every(found, "block"), every(found, "area")
    assert block.shapes[0].fill.colour.rgb == (60, 90, 200)
    assert found.extent()[1][:2] == near((300, 400))
    assert any("without any height" in note for note in notes)
    assert flat.shapes
    found, notes = again(made(Mesh(sloping, SIDES, None, BLUE)))
    assert any("lines of their edges" in note for note in notes)
    assert len(every(found, "line")) == 10, "all but the two that are upright"


def test_texts_and_dimensions():
    line = Dimension("linear", [(0, 0), (5, 0), (2, -1)], roles=("first", "second", "line"))
    found, notes = again(made(Text((1, 2), "Turned", "", 0.3, 0.2, angle=1), line))
    assert "A text was made level" in notes
    assert every(found, "text")[0].shapes[0].text == "Turned"
    found, _ = again(made(replace(line, pen=Pen(width=0.1, on_paper=False))))
    dimension = every(found, "dimension")[0]
    assert "5.00" in [shape.text for shape in dimension.picture if isinstance(shape, Text)]


def test_what_is_too_small_for_the_program():
    """The smallest text and the marks of a dimension would hide everything else in a drawing of 20 cm."""
    line = Dimension("linear", [(0, 0), (0.1, 0), (0.05, -0.02)], roles=("first", "second", "line"))
    found, notes = again(made(Text((0, 0), "TINY", "", 0.005, 0.004), line))
    assert "A text became the lines of its letters" in notes
    assert {item.word for item in every(found)} <= {"building", "storey", "line", "area"}
    assert all(size < 20 for size in found.extent()[1][:2])


def test_what_is_far_away_comes_to_the_page():
    found, notes = again(made(Line([(100, 50), (104, 50)], Pen())))
    assert any("moved by -102 m along and -50 m up" in note for note in notes)
    assert [point[:2] for point in every(found, "line")[0].shapes[0].points] == [near((-200, 0)), near((200, 0))]


def test_hidden_layers_are_left_out():
    drawing = made(Line([(0, 0), (1, 0)], Pen()), layers={3: Layer(3, Colour(rgb=(0, 0, 0)), "No", visible=False)})
    drawing.objects.append(Object(9, "thing", 3, shapes=[Line([(0, 1), (1, 1)], Pen())]))
    found, notes = again(drawing)
    assert len(every(found, "line")) == 1
    assert any("hidden" in note for note in notes)


def test_an_empty_drawing():
    found, notes = again(Drawing(unit="m"))
    assert not notes
    assert [item.word for item in every(found)][:2] == ["building", "storey"]


@pytest.mark.parametrize("name", ["house", "cottage-changed"])
def test_the_program_saves_the_same(name):
    ours, its = (signature(oldcad.read(WRITTEN / f"{name}{more}.acp")) for more in ("", "-again"))
    assert ours == its
    assert sum(ours.values()) > 20


@pytest.mark.parametrize("path", sorted(WRITTEN.glob("*.acp")), ids=lambda path: path.stem)
def test_written_ones(path):
    drawing = oldcad.read(path)
    assert arcon.write(drawing) == (path.read_bytes(), [])
    drawing.source = None
    assert again(drawing)[0]
