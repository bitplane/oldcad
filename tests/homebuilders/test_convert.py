"""The test drawings against the places that were picked for them and the numbers that the program's menus have."""

import itertools
import math
import shutil
from pathlib import Path

import pytest
from PIL import Image

import oldcad.pillow
from oldcad.errors import FormatError
from oldcad.formats import homebuilders
from oldcad.formats.homebuilders import document as raw
from oldcad.formats.homebuilders import tables
from oldcad.formats.homebuilders.document import Document
from oldcad.model.shapes import Area, Dimension, Line, Reference, Text
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "home-builders-cad"
FINE = OURS / "fine"
PROJECTS = sorted(path for path in OURS.rglob("*.COORDINATES") if path.stat().st_size)
STEP = 7  # inches, that a pick can be off by, from the dots of the screen and how walls meet
FOOT = 12


def read(name):
    return oldcad.read(FINE / f"{name}.COORDINATES")


def near(*places):
    """Places in feet from the top left, as the ones in the README are."""
    return [pytest.approx((x * FOOT, -y * FOOT), abs=STEP) for x, y in places]


def kinds(drawing):
    return [item.word for item in drawing.objects]


@pytest.mark.parametrize("path", PROJECTS, ids=lambda path: path.stem)
def test_an_unchanged_project_is_the_same(path):
    drawing = oldcad.read(path)
    assert (drawing.program, drawing.unit, drawing.problem) == ("Home Builders CAD", "in", "")
    files, notes = homebuilders.write_files(drawing)
    assert files == {ending: path.with_suffix(ending.upper()).read_bytes() for ending in raw.ENDINGS}
    assert not notes


def test_there_are_83():
    """And one more that has nothing in it."""
    assert len(PROJECTS) == 83


@pytest.mark.parametrize(
    ("name", "ends", "thick"),
    [
        ("w35", [(10, 10), (20, 10)], 3.5),
        ("w35vert", [(10, 10), (10, 20)], 3.5),
        ("w6", [(10, 10), (20, 10)], 5.25),
        ("w6vert", [(10, 10), (10, 20)], 5.25),
        ("a35", [(10, 10), (20, 20)], 3.5),
        ("a35b", [(10, 10), (20, 15)], 3.5),
        ("a35c", [(10, 20), (20, 10)], 3.5),
        ("a6", [(10, 10), (20, 20)], 5.25),
        ("found8", [(10, 10), (20, 10)], 8),
        ("found12", [(10, 10), (20, 10)], 12),
        ("found8a", [(10, 10), (20, 15)], 8),
        ("wallmoved", [(15, 14), (25, 14)], 3.5),
        ("scale90", [(20, 20), (40, 20)], 3.5),
    ],
)
def test_walls(name, ends, thick):
    (item, *_) = read(name).objects
    wall = item.trade
    assert (item.word, wall.thickness) == ("wall", thick)
    assert [wall.start, wall.end] == near(*ends)
    (area,) = item.shapes
    (edge,) = area.boundaries
    sides = sorted(math.dist(a, b) for a, b in itertools.pairwise(edge))
    assert sides[0] == pytest.approx(thick, abs=0.01)
    assert sides[-1] == pytest.approx(wall.length, abs=0.01)


def test_heights():
    assert [read(name).objects[0].trade.height for name in ("w35", "ceilh", "high")] == [97.5, 107, 97.5]
    raised = read("wallraised").objects[0].attributes
    assert (raised["bottom"].value, raised["top"].value) == (30, 127.5)
    assert read("high").objects[0].attributes["bottom"].value == 120


def test_a_level_that_the_program_does_not_show_is_hidden():
    rows = [b"10,0,0,720,0,210,-1,0,%d,%d,%d" % row for row in ((0, 5850, 0), (6600, 9000, 1), (6660, 9000, 2))]
    rows += [b"10,0,0,720,0,210,-1,0,-5850,0,3", b"10,0,0,720,0,210,-1,0,-5850,-360,4"]
    drawing = homebuilders.read(b"\n".join(rows) + b"\n")
    assert [item.layer for item in drawing.objects] == [2, 2, 3, 2, 1]
    assert [(layer.name, layer.visible) for layer in drawing.layers.values()] == [
        ("-110 to 0 in", False),
        ("0 to 110 in", True),
        ("110 to 220 in", False),
    ]
    assert [note.text[:39] for note in drawing.notes] == ["The program shows 110 inches of the hei"]
    assert read("high").layers[1].visible


@pytest.mark.parametrize(
    ("name", "kind", "along", "size", "sill"),
    [
        ("winup", "window", 24, (24, 40), 45.5),
        ("windown", "window", 24, (24, 40), 45.5),
        ("win20x40", "window", 24, (20, 40), 45.5),
        ("windh", "window", 24, (20, 56), 29.5),
        ("doorway", "opening", 24, (36, 80), 0),
        ("doorend", "door", 24, (36, 80), 0),
        ("doorint", "door", 24, (36, 80), 0),
        ("garage-resaved", "door", 12, (96, 80), 0),
    ],
)
def test_openings(name, kind, along, size, sill):
    (item,) = read(name).objects
    (hole,) = item.trade.openings
    assert (hole.kind, hole.width, hole.height, hole.sill) == (kind, *size, sill)
    assert hole.along == pytest.approx(along, abs=0.1)
    left, right = (area.boundaries[0] for area in item.shapes)
    assert max(x for x, _ in left) == pytest.approx(120 + along, abs=0.1)
    assert min(x for x, _ in right) == pytest.approx(120 + along + size[0], abs=0.1)
    (child,) = item.children
    assert child.word == kind


def test_a_door_opens_the_right_way():
    """It's drawn from its tip to its hinge, or the other way round."""
    first, second = read("doors2").objects[0].children
    for child, hinge, tip in ((first, 15, 12.9), (second, 12, 14.1)):
        (a, b, *_) = child.shapes[1].boundaries[0]
        assert sorted([a, b], key=lambda point: point[1]) == near((hinge, 10), (tip, 7.9))


def test_the_farm_stand():
    """Its README has the sizes, from the program's own rulers and elevations."""
    drawing = oldcad.read(OURS / "farm-stand" / "FarmFinal.COORDINATES")
    walls = [item.trade for item in sorted(drawing.objects, key=lambda item: item.id) if item.word == "wall"]
    assert [round(wall.length / FOOT) for wall in walls] == [12, 8, 12, 8]
    assert [(hole.kind, hole.width, hole.height) for wall in walls for hole in wall.openings] == [
        ("door", 36, 80),
        ("window", 40, 40),
    ]
    roofs = [item.trade for item in drawing.objects if item.word == "roof"]
    for roof in roofs:
        assert (roof.length, roof.level, roof.level + roof.rise) == pytest.approx((13 * FOOT, 98, 124.4))
        assert math.tan(roof.pitch) == pytest.approx(6 / 12)
    assert sum(roof.width for roof in roofs) == pytest.approx(105.6)


@pytest.mark.parametrize(("name", "pitch", "slopes"), [("roof", 5, 2), ("pitch", 65, 2), ("roofhalf", 5, 1)])
def test_roofs(name, pitch, slopes):
    drawing = read(name)
    assert len(drawing.objects) == slopes
    for item in drawing.objects:
        ridge = item.attributes["ridge"].value
        assert ridge == near((10, 10), (20, 20))
        assert math.tan(item.trade.pitch) * 12 == pytest.approx(pitch, abs=0.01)
        # The ridge is on the left of the side that the slope starts from, as far off as it's wide.
        roof, turn = item.trade, item.trade.angle
        back = roof.corner[0] - math.sin(turn) * roof.width, roof.corner[1] + math.cos(turn) * roof.width
        assert min(math.dist(back, point) for point in ridge) < 0.1


@pytest.mark.parametrize("name", ["floorrect", "ceiling", "pavement", "pad", "deck"])
def test_boxes(name):
    (item,) = read(name).objects
    (area,) = item.shapes
    assert area.boundaries[0] == near((10, 10), (20, 10), (20, 20), (10, 20))


@pytest.mark.parametrize("name", ["floorfree", "ceilfree", "pavefree"])
def test_free_shapes(name):
    (item,) = read(name).objects
    assert item.shapes[0].boundaries[0] == near((10, 10), (20, 10), (15, 18))


def test_each_free_shape_has_its_own_corners():
    """The program was given this file, and showed a triangle and then a square."""
    rows = b"201,0,0,0,0,600,-1,1,-600,0,0\n202,720,0,720,720,600,0,0,-600,0,1\n"
    rows += b"601,1440,0,1440,0,240,-1,2,-240,0,2\n602,2160,0,2160,720,240,2,0,-240,0,3\n"
    corners = b"1,0,0,720,0,0,0,0,-600,0,4\n1,720,0,0,0,0,0,0,-600,0,5\n1,720,720,0,0,0,0,0,-600,0,5\n"
    corners += b"2,0,0,720,0,0,0,0,-240,0,4\n2,720,0,0,0,0,0,0,-240,0,5\n2,720,720,0,0,0,0,0,-240,0,5\n"
    corners += b"2,0,720,0,0,0,0,0,-240,0,5\n"
    drawing = homebuilders.convert(Document.parse(rows, beside={".custom": corners}))
    assert [len(item.shapes[0].boundaries[0]) for item in drawing.objects] == [3, 4]
    assert drawing.objects[1].shapes[0].boundaries[0] == [(24, 0), (36, 0), (36, -12), (24, -12)]


@pytest.mark.parametrize(
    ("name", "words", "place"),
    [
        ("text", "PLAN 1", (12, 12)),
        ("text-resaved", "PLAN 1", (12, 12)),
        ("textlong", "THE QUICK BROWN FOX ", (10, 12)),
        ("textnum", "0123456789 .,;:!?()+", (12, 12)),
    ],
)
def test_labels(name, words, place):
    (item,) = read(name).objects
    (text,) = item.shapes
    assert isinstance(text, Text) and text.text == words
    assert [text.position] == near(place)
    # Each letter is 8 inches across, when a project opens.
    assert text.length == pytest.approx(len(words) * 8, abs=3)


@pytest.mark.parametrize(
    ("name", "kind", "place", "turn"),
    [
        ("toilet", "toilet", (15, 15), 0),
        ("toiletrot", "toilet", (15, 15), 90),
        ("stove", "stove", (15, 15), 0),
        ("tree", "tree", (15, 15), 0),
        ("stairs", "13 steps", (15, 15), 0),
        ("light", "cheap light", (15, 15), 0),
    ],
)
def test_parts(name, kind, place, turn):
    drawing = read(name)
    (item,) = drawing.objects
    (copy,) = item.shapes
    assert isinstance(copy, Reference) and copy.name == item.name == kind
    assert [copy.place.origin[:2]] == near(place)
    assert math.degrees(copy.place.angle) == pytest.approx(turn)
    assert [note.text for note in drawing.notes] == [
        "The parts from the program's library are plain shapes of about the same size"
    ]


def test_many():
    drawing = read("many")
    assert len(drawing.objects) == 160 and len(drawing.symbols) == 1


def test_everything():
    drawing = read("everything")
    drawing.objects.sort(key=lambda item: item.id)
    assert kinds(drawing) == ["wall"] * 4 + ["fixture"] * 2 + ["tree", "text", "dimension", "line"]
    assert [item.children[0].word for item in drawing.objects if item.children] == ["door", "window"]
    (dimension,) = drawing.objects[-2].shapes
    assert isinstance(dimension, Dimension) and math.dist(*dimension.places) == 240
    lines, text = drawing.objects[-2].drawn
    assert text.text == " 20 ft 0 in."
    assert len(lines.lines) == 2


def test_lines():
    (item,) = read("line2").objects
    assert isinstance(item.shapes[0], Line) and item.shapes[0].points == near((10, 10), (20, 15))
    assert [item.shapes[0].pen.colour.rgb for item in read("wiring").objects] == [tables.ORANGE]


def test_a_dimension_whose_line_is_lost_keeps_its_number():
    (item,) = read("dim").objects
    assert [shape.text for shape in item.shapes if isinstance(shape, Text)] == [" 10 ft 0 in."]


def test_coverings():
    _, brick = read("wall-brick").objects
    assert (brick.word, brick.name) == ("covering", "brick") and brick.source[0].host == 0
    floor, carpet = read("floorcarpet").objects
    assert floor.shapes[0].boundaries == carpet.shapes[0].boundaries


def test_a_hole_hides_the_lines_through_it():
    """The program was given this file. It showed the counter over the hole, and not the line."""
    rows = b"1,1440,900,1440,2700,100,-1,0,0,0,0\n10,360,1440,14400,1440,600,-1,0,0,5850,1\n"
    rows += b"30000,480,1440,13000,1440,600,1,0,1000,5000,2\n11005,7920,900,7920,2700,60,-1,0,0,5850,3\n"
    rows += b"1,8640,900,8640,2700,100,-1,0,0,0,4\n"
    assert kinds(homebuilders.read(rows)) == ["line", "line", "wall", "counter"]


# The other files.


def test_the_main_file_alone():
    """Without a path, nobody knows where the others are."""
    drawing = oldcad.read((FINE / "text.COORDINATES").read_bytes())
    assert [note.text for note in drawing.notes] == [
        "The words of a label aren't in the .TEXT file, which isn't beside it"
    ]
    drawing = oldcad.read((FINE / "floorfree.COORDINATES").read_bytes())
    assert [note.text for note in drawing.notes] == [
        "The corners of an area aren't in the .CUSTOM file, which isn't beside it"
    ]


@pytest.mark.parametrize("names", [("plan.Coordinates", "PLAN.text"), ("PLAN.coordinates", "Plan.TEXT")])
def test_any_capitals(tmp_path, names):
    for name, ending in zip(names, ("COORDINATES", "TEXT"), strict=True):
        shutil.copyfile(FINE / f"text.{ending}", tmp_path / name)
    shutil.copyfile(FINE / "texttwo.TEXT", tmp_path / "plan2.TEXT")
    assert oldcad.read(tmp_path / names[0]).objects[0].shapes[0].text == "PLAN 1"
    with Image.open(tmp_path / names[0]) as image:
        assert image.format == "HOMEBUILDERS"
        assert image.drawing.objects[0].shapes[0].text == "PLAN 1"


# What's such a file, and damage.


def test_what_is_one():
    assert homebuilders.accepts(b"10,0,0,720,0,210,-1,0,0,5850,0\n")
    for wrong in (
        b"",
        b"\n",
        b"1,2,3\n",
        b"10,0,0,720,0,210,-1,0,0,5850\n",  # a number short
        b"10,0,0,720,0,210,-1,0,0,5850,0,0\n",
        b"9,0,0,720,0,210,-1,0,0,5850,0\n",  # no such part
        b"10,0,0,720,0,210,-1,0,5850,0,0\n",  # upside down
        b"10,0,0,720,0,210,-1,0,0,5850,1\n10,0,0,720,0,210,-1,0,0,5850,1\n",  # the same number twice
        b"10,0,0,720,0,2.5,-1,0,0,5850,0\n",
    ):
        assert not homebuilders.accepts(wrong), wrong
    for ending in (".CUSTOM", ".TEXT", ".TYPES"):
        for path in OURS.rglob(f"*{ending}"):
            assert not homebuilders.accepts(path.read_bytes())


def test_damage(tmp_path):
    data = (FINE / "everything.COORDINATES").read_bytes()
    cut = data[:-20]
    with pytest.raises(FormatError, match="cut short"):
        homebuilders.read(cut)
    drawing = homebuilders.read(cut, tolerant=True)
    assert drawing.problem == "The file is cut short" and len(drawing.source.records) == 14
    assert homebuilders.write_files(drawing)[0][".coordinates"] == cut
    with pytest.raises(FormatError, match="11 numbers"):
        homebuilders.read(data.replace(b"\n50000,", b"\nx,"))
    path = tmp_path / "x.COORDINATES"
    path.write_bytes((FINE / "floorfree.COORDINATES").read_bytes())
    path.with_suffix(".CUSTOM").write_bytes(b"1,0,0,7200\n")
    with pytest.raises(FormatError, match="corners"):
        oldcad.read(path)
    assert oldcad.read(path, tolerant=True).problem


def test_too_much():
    row = b"1,0,0,720,0,100,-1,0,0,0,%d\n"
    data = b"".join(row % number for number in range(raw.MOST_RECORDS + 1))
    with pytest.raises(FormatError, match="more than"):
        homebuilders.read(data)
    assert len(homebuilders.read(data, tolerant=True).objects) == raw.MOST_RECORDS
    with pytest.raises(FormatError, match="can't be right"):
        homebuilders.read(b"1,0,0,9999999999,0,100,-1,0,0,0,0\n")


def test_labels_with_odd_lengths():
    data = (FINE / "texttwo.COORDINATES").read_bytes()
    for labels in (b"0,99,ONE\n1,4,TWO\n", b"0,-5,ONE\n1,4,TWO", b"0,4,ONE\n1,4,TWO\n"):
        drawing = homebuilders.convert(Document.parse(data, beside={".text": labels}))
        assert [item.shapes[0].text for item in drawing.objects] == ["ONE", "TWO"]
        assert homebuilders.write_files(drawing)[0][".text"] == labels


def test_odd_sizes():
    """Things without a length, and a wall of no thickness."""
    codes = (10, 20, 80, 200, 210, 310, 400, 820, 11000, 30000, 30003, 2, 500, 176, 410)
    rows = [f"{code},5,5,5,5,0,-1,0,0,0,{number}" for number, code in enumerate(codes)]
    drawing = homebuilders.read("\n".join(rows).encode())
    assert len(drawing.objects) == len(codes) - 1  # as a door belongs with the opening before it
    homebuilders.write(drawing)
    for item in drawing.objects:
        for shape in item.shapes:
            assert not isinstance(shape, Area) or shape.boundaries


def test_letters_with_accents():
    """The program shows these, and there's a letter under each accent."""
    plain, accented = (raster.lettering.lines(Text((0, 0), word, "Topaz 8", 13.7, 6)).lines for word in ("e", "\u00e9"))
    assert accented[: len(plain)] == plain and len(accented) == len(plain) + 1
