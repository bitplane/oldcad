"""Drawings that oldcad made or changed, saved as FloorPlan 3D plans.

What the program needs was found by opening files like these in it. The ones in `written` were opened in it and saved
again, and then everything in them was still the same.
"""

import sys
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import floorplan3d
from oldcad.formats.floorplan3d import document as raw
from oldcad.formats.floorplan3d.document import Document
from oldcad.model import drawing as model
from oldcad.model.buildings import Opening, Wall, wall
from oldcad.model.shapes import Area, Colour, Fill, Line, Lines, Pen, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "floorplan-3d"
WRITTEN = OURS / "written"
BLACK, WHITE, RED, BLUE = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 0, 255)))
LAYER = {1: model.Layer(1, BLACK, "Lines")}
BOX = [(x, y, z) for z in (0, 1000) for x, y in ((0, 0), (2000, 0), (2000, 1500), (0, 1500))]
SIDES = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
near = pytest.approx


def made(*shapes, unit="mm", layers=None, **more):
    objects = [model.Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, layers=layers or LAYER, **more)


def again(drawing):
    """What's read back, and the notes."""
    data, notes = floorplan3d.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["floorplan3d"]]
    found = floorplan3d.read(data)
    assert not found.problem
    assert all(record.known for storey in found.source.storeys for record in storey.records)
    return found, [note.text for note in notes]


def everything(drawing, kind):
    return [shape for item in drawing.everything() for shape in item.shapes if isinstance(shape, kind)]


def signature(drawing):
    """All the shapes, in no order, as the program gives its records an order of its own."""
    found = []
    for item in drawing.everything():
        for shape in item.shapes:
            places = getattr(shape, "points", None) or [getattr(shape, "position", ())]
            places = [tuple(round(value, 1) + 0.0 for value in place) for place in places]
            pen = getattr(shape, "pen", None)
            found.append((type(shape).__name__, places, getattr(shape, "text", ""), pen and pen.colour.rgb))
    return sorted(map(str, found)), [(layer.name, layer.visible) for layer in drawing.layers.values()]


@pytest.mark.parametrize("name", ["lines-and-texts", "solids", "wall-text-changed", "walls"])
def test_what_the_program_saved_is_the_same(name):
    ours, theirs = (oldcad.read(WRITTEN / f"{name}{end}.bmf") for end in ("", "-saved"))
    assert signature(ours) == signature(theirs)


def test_lines():
    found, notes = again(
        made(
            Line([(0, 0), (4000, 0), (4000, 3000)], Pen(colour=RED), True),
            Line([(0.25, -7.5), (1e6, 123456.5)], Pen(colour=BLUE)),
            Line([(1, 1), (2, 2)], Pen()),
        )
    )
    first, second, third = everything(found, Line)
    assert (first.points, first.closed, first.pen.colour) == ([(0, 0), (4000, 0), (4000, 3000)], True, RED)
    assert second.points[0] == near((0.25, -7.5), abs=0.1)
    assert second.points[1] == near((1e6, 123456.5), abs=0.1)
    assert (second.pen.colour, third.pen.colour) == (BLUE, BLACK)
    assert notes == []
    assert [layer.name for layer in found.layers.values()][-1] == "Lines"


def test_units():
    found, _ = again(made(Line([(0, 0), (10, 0)], Pen()), unit="ft"))
    assert everything(found, Line)[0].points[1] == near((3048, 0), abs=0.01)


def test_colours():
    """The program has seven of them for lines, and for the rest there's the nearest."""
    found, notes = again(made(Line([(0, 0), (1, 1)], Pen(colour=Colour(rgb=(200, 30, 20))))))
    assert everything(found, Line)[0].pen.colour == RED
    assert any("nearest" in note for note in notes)


def test_a_white_line_on_black():
    drawing = made(Line([(0, 0), (3000, 1000)], Pen(colour=WHITE)), paper=(0, 0, 0))
    found, _ = again(drawing)
    assert everything(found, Line)[0].pen.colour == BLACK
    image, _ = raster.draw(found, (200, 200))
    assert len(image.convert("RGB").getcolors()) > 1


def test_white_wires_and_solids():
    for fill in (None, Fill(WHITE), Fill(Colour(rgb=(220, 220, 220)))):
        drawing = made(Mesh(BOX, SIDES, Pen(colour=WHITE), fill), paper=(0, 0, 0))
        image, _ = raster.draw(again(drawing)[0], (200, 200))
        assert len(image.convert("RGB").getcolors()) > 1


def test_texts():
    plain = Text((100, 200), "Straight", "Arial", 200, 140, pen=Pen(colour=RED))
    turned = Text((-300, 50), "Turned \u00e9", "Arial", 200, 140, 0.5, pen=Pen(colour=Colour(rgb=(1, 2, 3))))
    fancy = Text((0, 900), "Fancy", "Arial", 200, 140, slant=0.2126, bold=True, pen=Pen(colour=BLACK))
    found, _ = again(made(plain, turned, fancy))
    texts = {text.text: text for text in everything(found, Text)}
    for text in (plain, turned, fancy):
        other = texts[text.text]
        assert other.position[:2] == near(text.position, abs=1)
        assert other.angle == near(text.angle)
        assert other.height == near(200, rel=0.01)
        assert (other.pen.colour, other.bold, bool(other.slant)) == (text.pen.colour, text.bold, bool(text.slant))


def test_texts_keep_their_other_side():
    right = Text((1000, 0), "Right side", "Arial", 200, 140, align="right", pen=Pen())
    (text,) = everything(again(made(right))[0], Text)
    assert text.align == "left"
    assert text.position[0] + text.length == near(1000, abs=1)


def test_hidden_layers():
    layers = {1: model.Layer(1, BLACK, "Shown"), 2: model.Layer(2, BLACK, "Not shown", False, False)}
    drawing = made(Line([(0, 0), (1000, 0)], Pen()), layers=layers)
    drawing.objects.append(model.Object(2, "line", 2, shapes=[Line([(0, 10), (1000, 10)], Pen())]))
    found, _ = again(drawing)
    shown = {layer.name: layer.visible for layer in found.layers.values()}
    assert (shown["Shown"], shown["Not shown"]) == (True, False)
    drawing.objects.append(model.Object(3, "box", 2, shapes=[Mesh(BOX, SIDES, Pen(), Fill(RED))]))
    drawing.objects.append(model.Object(4, "line", 1, shapes=[Line([(0, 0, 0), (0, 0, 10)], Pen())]))
    found, notes = again(drawing)
    assert any("second floor" in note for note in notes)
    (box,) = [item for item in found.everything() if item.word == "furniture"]
    upstairs = next(item for item in found.objects if box in item.children)
    assert not found.layers[upstairs.layer].visible
    assert sorted(z for *_, z in box.shapes[0].points) == near(sorted(z for *_, z in BOX))


def test_solids():
    drawing = made(Mesh(BOX, SIDES, Pen(), Fill(RED)))
    drawing.objects[0].name = "Big box"
    found, notes = again(drawing)
    (box,) = [item for item in found.everything() if item.word == "furniture"]
    assert box.name == "Big box"
    (mesh,) = box.shapes
    assert sorted(mesh.points) == sorted(BOX)
    assert (len(mesh.faces), mesh.fill.colour) == (12, RED)
    # Only the lines that were there show on it, and not the ones that cut its faces.
    assert sum(left_out for face in mesh.hidden for left_out in face) == 12
    assert len(notes) == 1


def test_a_hole_in_a_model():
    ring = Area(
        [[(0, 0, 5), (100, 0, 5), (100, 100, 5), (0, 100, 5)], [(40, 40, 5), (40, 60, 5), (60, 60, 5), (60, 40, 5)]],
        Fill(BLUE),
    )
    (mesh,) = everything(again(made(ring))[0], Mesh)
    size = 0
    for a, b, c in ([mesh.points[corner] for corner in face] for face in mesh.faces):
        size += abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
    assert size == near(100 * 100 - 20 * 20)


def test_a_solid_with_a_lot_of_corners():
    """Each part of a type can only have 65,535 of them."""
    count = 40000
    points = [(x, y, x % 7 + 1) for x in range(count) for y in (0, 10)]
    faces = [[2 * x, 2 * x + 2, 2 * x + 3, 2 * x + 1] for x in range(count - 1)]
    found, _ = again(made(Mesh(points, faces, None, Fill(RED))))
    parts = everything(found, Mesh)
    assert len(parts) == 2
    assert sum(len(part.faces) for part in parts) == 2 * len(faces)


def test_wires_in_space():
    line = Line([(0, 0, 0), (100, 0, 2500)], Pen(colour=BLUE))
    found, _ = again(made(line))
    assert everything(found, Line)[0].points == [(0, 0, 0), (100, 0, 2500)]


def test_nothing():
    found, notes = again(model.Drawing("test", [], "mm"))
    assert notes == []
    assert not [item for item in found.everything() if item.shapes]


# Plans that the program made, with something changed


def storey(drawing, name="Ground floor"):
    return next(item for item in drawing.objects if item.name == name)


def test_a_wall_stays_one_when_something_is_added():
    drawing = oldcad.read(OURS / "92-bathroom-checked.bmf")
    before = drawing.source
    line = model.Object(900, "line", shapes=[Line([(0, -900), (3000, -900)], Pen(colour=RED))])
    box = model.Object(901, "box", shapes=[Mesh(BOX, SIDES, Pen(), Fill(BLUE))])
    storey(drawing).children += [line, box]
    found, _ = again(drawing)
    kinds = [item.word for item in found.everything()]
    assert kinds.count("wall") == len([record for record in before.storeys[0].records if record.kind == raw.WALL])
    assert kinds.count("furniture") == 2
    assert kinds.count("line") == 1
    assert kinds.count("door") == 1
    numbers = [record.number for each in found.source.storeys for record in (each, *each.records)] + list(
        found.source.types
    )
    assert len(numbers) == len(set(numbers))
    assert max(numbers) < found.source.free


def test_something_taken_away():
    drawing = oldcad.read(OURS / "92-bathroom-checked.bmf")
    floor = storey(drawing)
    floor.children = [item for item in floor.children if item.word != "furniture"]
    found, notes = again(drawing)
    left = [item for item in found.everything() if item.shapes]
    assert notes == []
    assert "furniture" not in {item.word for item in left}
    assert sum(item.word == "wall" for item in left) == sum(item.word == "wall" for item in floor.children)


def test_another_text():
    drawing = oldcad.read(OURS / "13-text.bmf")
    floor = storey(drawing)
    (old,) = [item for item in floor.children if item.word == "text"]
    new = replace(old, shapes=[replace(old.shapes[0], text="Back door", angle=1)])
    floor.children = [new if item is old else item for item in floor.children]
    found, _ = again(drawing)
    (text,) = everything(found, Text)
    assert (text.text, text.angle) == ("Back door", near(1))
    assert [item.word for item in found.everything()].count("wall") == 1


def test_lines_of_a_traced_drawing():
    drawing = oldcad.read(OURS / "18-dxf-traced.bmf")
    count = len(everything(drawing, Line))
    layer = storey(drawing, "WALLS")
    layer.children = [*layer.children, model.Object(900, "line", shapes=[Line([(0, 0), (500, 0)], Pen(colour=BLUE))])]
    found, _ = again(drawing)
    assert len(everything(found, Line)) == count + 1
    assert sorted(item.name for item in found.objects) == sorted(item.name for item in drawing.objects)


def walls_of(drawing):
    return [item.trade for item in drawing.everything() if isinstance(item.trade, Wall)]


def pieces(drawing):
    """Each part of a wall, and where its two sides start and end."""
    records = [record for storey in drawing.source.storeys for record in storey.records if record.kind == raw.WALL]
    return sorted(
        tuple(round(value, 1) + 0.0 for value in (*record.place, *one.starts, *one.ends, one.bottom, one.top))
        for record in records
        for one in record.pieces
    )


def test_a_wall_taken_away_leaves_the_others():
    drawing = oldcad.read(OURS / "10-room.bmf")
    floor = storey(drawing)
    floor.children.remove(next(item for item in floor.children if item.word == "wall"))
    found, notes = again(drawing)
    assert any("walls were made again" in note for note in notes)
    assert len(walls_of(found)) == 3


@pytest.mark.parametrize(
    "name",
    ["02-wall", "04-wall-6in", "06-wall-higher", "07-wall-raised", "08-wall-backwards", "10-room"]
    + ["22-door-right", "30-window", "92-bathroom-checked"],
)
def test_walls_meet_like_the_program_has_them(name):
    """The same walls in a new plan, which only knows where the middle of each one goes."""
    drawing = oldcad.read(OURS / f"{name}.bmf")
    found, _ = again(replace(drawing, source=None))
    assert pieces(found) == pieces(drawing)
    for ours, theirs in zip(walls_of(found), walls_of(drawing), strict=True):
        assert (ours.thickness, ours.height) == near((theirs.thickness, theirs.height))
        for one, other in zip(ours.openings, theirs.openings, strict=True):
            assert one.kind == other.kind
            assert (one.along, one.width, one.height, one.sill) == near(
                (other.along, other.width, other.height, other.sill), abs=0.1
            )


def test_every_kind_of_corner():
    """What the program made of them is the same, and it was looked at there."""
    ours, theirs = (oldcad.read(WRITTEN / f"walls{end}.bmf") for end in ("", "-saved"))
    assert pieces(ours) == pieces(theirs)
    assert len(pieces(ours)) == 18  # two in each of the six walls of the house, and six others
    kinds = [hole.kind for wall in walls_of(theirs) for hole in wall.openings]
    assert sorted(kinds) == ["door", "door", "door", "opening", "window", "window"]


def test_walls_without_a_height():
    wall = Wall((0, 0), (200, 0), 6, 0, [Opening("window", 50, 30, 0)])
    item = model.Object(1, "wall", 1, shapes=[Line([(0, 0), (200, 0)], Pen())], trade=wall)
    found, notes = again(model.Drawing("test", [item], "in", layers=LAYER))
    (wall,) = walls_of(found)
    (hole,) = wall.openings
    assert (wall.length, wall.thickness, wall.height) == near((5080, 152.4, 2438.4))
    assert (hole.along, hole.width, hole.height, hole.sill) == near((1270, 762, 1219.2, 800))
    assert any("without a height" in note for note in notes)
    assert not any(isinstance(shape, Line) for item in found.everything() for shape in item.shapes)


def test_walls_from_another_program():
    """Its doors and windows take the place of the symbols that were drawn for them."""
    house = oldcad.read(OURS.parent / "3d-home-architect" / "written" / "house.PL1")
    found, _ = again(house)
    assert len(walls_of(found)) == len(walls_of(house)) == 4
    kinds = sorted(hole.kind for wall in walls_of(found) for hole in wall.openings)
    assert kinds == ["door", "window"]
    assert sorted(item.word for item in found.everything() if item.word in ("door", "window")) == kinds


def test_a_wall_added_to_a_plan():
    drawing = oldcad.read(OURS / "02-wall.bmf")
    new = wall(900, Wall((0, 0), (0, 3000), 100, 2000), fill=Fill(BLUE))
    storey(drawing).children.append(new)
    found, notes = again(drawing)
    assert sorted((one.thickness, one.height) for one in walls_of(found)) == [near((100, 2000)), near((203.2, 2438.4))]
    assert not notes


def test_too_much_for_one_layer(monkeypatch):
    monkeypatch.setattr(sys.modules["oldcad.formats.floorplan3d.write"], "MOST_COMMANDS", 10)
    with pytest.raises(FormatError, match="too much"):
        floorplan3d.write(made(Line([(x, x * x) for x in range(20)], Pen())))


def test_a_written_file_stays_the_same():
    data, _ = floorplan3d.write(made(Line([(0, 0), (10, 10)], Pen())))
    assert floorplan3d.write(floorplan3d.read(data)) == (data, [])
    assert Document.parse(data).body


def test_lines_of_a_group_of_lines():
    found, _ = again(made(Lines([[(0, 0), (10, 0)], [(0, 5), (10, 5)]], Pen(colour=RED))))
    assert len(everything(found, Line)) == 2
