"""Gardens from 3D Landscape against the numbers that were typed for them, and what's on the program's screen."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import landscape
from oldcad.formats.landscape.document import MOST_ITEMS, Document, plain
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Ellipse, Line, Lines, Outline, Text

OURS = Path(__file__).parents[1] / "data" / "landscape-3d-btw"
FILES = sorted(path for path in OURS.rglob("*.lnd") if path.parent.name != "written")
near = pytest.approx


def read(name):
    return oldcad.read(OURS / f"{name}.lnd")


def only(drawing):
    """The one item on a plot."""
    plot, item = drawing.objects
    assert plot.word == "plot"
    return item


def extent(points):
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def test_there_are_files():
    assert len(FILES) == 111


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["landscape"]]
    assert Document.parse(data).to_bytes() == data
    drawing = oldcad.read(path)
    assert not drawing.problem
    assert all(item.picture for item in drawing.everything())
    assert not [note for note in drawing.notes if "know" in note.text or "damaged" in note.text]


def test_numbers_are_written_as_the_program_does():
    """Halves of the last digit go either way in its own files."""
    data = (OURS / "house.lnd").read_text()
    for text in re.findall(r"(?<=[<\t ])-?\d+\.\d+", data.partition("\n")[2]):
        assert plain(float(text)) == text


# What was typed or dragged, from the README. A dot of the screen is 0.19 feet.


@pytest.mark.parametrize(
    "name", ["patio1", "lawn1", "gcover1", "road1", "deck1", "shed1", "raised1", "stairs1", "pond1"]
)
def test_areas(name):
    boxes = {
        "patio1": (20, 20, 40, 40),
        "road1": (10, 10, 90, 25),
        "lawn1": (20, 20, 50, 50),
        "gcover1": (20, 20, 50, 50),
    }
    item = only(read(f"fine/{name}"))
    points = [point for shape in item.shapes for point in shape.boundaries[0]]
    assert extent(points) == near(boxes.get(name, (30, 30, 50, 50)), abs=0.2)
    assert len(item.shapes) == 1 or item.word == "Shed"


def test_a_split_side_has_one_more_corner():
    (area,) = only(read("fine/pat-spl")).shapes
    assert len(area.boundaries[0]) == 5
    assert (50, 30) in [near(point, abs=0.2) for point in area.boundaries[0]]


@pytest.mark.parametrize("name", ["fence1", "gate1", "wall1", "retwall1", "edging1", "over1"])
def test_strips(name):
    (line,) = only(read(f"fine/{name}")).shapes
    assert line.points == [near((10, 40), abs=0.2), near((50, 40), abs=0.2)]


def test_heights():
    def height(name):
        return only(read(f"fine/{name}")).attributes["height"].value

    assert [height(name) for name in ("fence1", "fence-h6", "house1", "hous-h12")] == [4, 6, 8, 12]
    assert (height("tree1"), height("tree-h30"), height("boulder1")) == (14, 30, 1)


def test_what_is_written_about_an_item():
    def about(name):
        return {key: value.value for key, value in only(read(f"fine/{name}")).attributes.items()}

    assert about("hous-nt")["notes"] == "North wall needs paint"
    assert about("tree-prc")["price"] == 123.45
    assert about("tree-age")["age"] == 5
    assert about("tree-lk")["locked"] and "locked" not in about("tree1")
    assert about("hous-ex")["existing"] and "existing" not in about("house1")


def test_plants():
    (area,) = only(read("fine/tree1")).shapes
    circle = area.boundaries[0]
    assert isinstance(circle, Arc)
    assert circle.radius == 7
    assert circle.centre == near((50, 40), abs=0.3)
    (area,) = only(read("fine/tree-w20")).shapes
    assert area.boundaries[0].radius == 10
    names = [item.name for item in read("trees").objects[1:]]
    assert sorted(name.partition(" ")[0] for name in names) == sorted(
        ("Round", "Pyramidal", "Oval", "Irregular", "Weeping", "Broad-spreading", "Vase", "Columnar")
    )


def test_hedge():
    """Plants 4 feet across, every 3 feet."""
    circles = [area.boundaries[0] for area in only(read("fine/hedge1")).shapes]
    assert len(circles) == 14
    assert {circle.radius for circle in circles} == {2}
    assert circles[1].centre[0] - circles[0].centre[0] == near(3)


def test_sprinklers():
    edge = only(read("fine/spr-r25")).shapes[0].boundaries[0]
    assert (edge.radius, edge.centre) == (25, near((50, 40), abs=0.3))
    edge = only(read("fine/spr-half")).shapes[0].boundaries[0]
    assert isinstance(edge, Outline)
    arc = edge.parts[1]
    assert math.degrees(arc.end - arc.start) == near(268, abs=1)


def test_roof():
    """Each side has the colour that was chosen, and the ridge is along the middle."""
    sides = only(read("fine/hous-rc")).shapes
    assert all(side.fill.colour.rgb[:2] == (0, 0) and side.fill.colour.rgb[2] > 200 for side in sides)
    points = [point for side in sides for point in side.boundaries[0]]
    assert extent(points) == near((20, 30, 60, 60), abs=0.2)
    assert near((35, 45), abs=0.2) in points and near((45, 45), abs=0.2) in points
    assert [len(side.boundaries[0]) for side in sides] == [3, 4, 4, 3]


@pytest.mark.parametrize(
    "name, place", [("hdoorl", (20, 45)), ("hdoort", (40, 60)), ("hdoorr", (60, 45)), ("hdoorb", (40, 30))]
)
def test_doors(name, place):
    (door,) = only(read(f"fine/{name}")).children
    left, low, right, high = extent(door.shapes[0].boundaries[0])
    assert door.word == "Door"
    assert ((left + right) / 2, (low + high) / 2) == near(place, abs=1.6)
    assert {round(right - left, 1), round(high - low, 1)} == {3, 0.5}


def test_writing():
    (text,) = only(read("fine/note1")).shapes
    assert (type(text), text.text, text.font, text.bold) == (Text, "Test note one", "Arial", True)
    assert only(read("fine/note-acc")).shapes[0].text == "Café 20°"
    (line,) = only(read("fine/arrow1")).shapes
    assert line.points == [near((20, 30), abs=0.2), near((50, 50), abs=0.2)]
    assert line.ends == ("", "arrow")
    (bubble,) = only(read("fine/bubble1")).shapes
    assert isinstance(bubble, Ellipse)
    assert (bubble.centre, bubble.radii) == (near((35, 30), abs=0.2), near((15, 10), abs=0.2))


def test_grid():
    grid = read("fine/grid10").objects[1]
    (lines,) = grid.shapes
    assert isinstance(lines, Lines)
    assert len(lines.lines) == 9 + 7


def test_plot():
    drawing = read("fine/size6040")
    assert drawing.unit == "ft"
    (line,) = drawing.objects[0].shapes
    assert isinstance(line, Line)
    assert extent(line.points) == (0, 0, 60, 40)


def test_what_the_view_menu_hides():
    data = (OURS / "utility.lnd").read_bytes()
    drawing = oldcad.read(data.replace(b"PAINTMASK:\t65471", b"PAINTMASK:\t65463"))
    hidden = {item.word for item in drawing.objects if not item.visible}
    assert hidden == {"Overhead Utility", "Underground Utility", "Drain", "WaterMeter"}
    drawing = oldcad.read(data.replace(b"PAINTMASK:\t65471", b"PAINTMASK:\t65343"))
    (head,) = (item for item in drawing.objects if item.word == "Sprinkler Head")
    assert len(head.shapes) == 1


def test_ground():
    assert [note.text for note in read("fill1").notes] == ["The ground isn't flat, and that isn't drawn"]


# Files that aren't as they should be.


def test_damage():
    data = (OURS / "house.lnd").read_bytes()
    for size in range(20, len(data) - 2, 97):
        cut = data[:size]
        if not landscape.accepts(cut):
            continue
        with pytest.raises(FormatError):
            landscape.read(cut)
        assert landscape.read(cut, tolerant=True).problem
    assert len(landscape.read(data[:-40], tolerant=True).objects) == 3


@pytest.mark.parametrize("bad", ["9" * 400, "nan", "1e999", "-5", "", "7\t7\t7\t7"])
@pytest.mark.parametrize("name", ["house", "plants", "utility", "other", "tools", "project"])
def test_bad_numbers(name, bad):
    """Every number on a line in turn."""
    text = (OURS / f"{name}.lnd").read_text("cp1252")
    for key in sorted(set(re.findall(r"\t([A-Z]+):\t", text))):
        changed = re.sub(rf"\t{key}:\t.*", lambda _, key=key: f"\t{key}:\t{bad}", text)
        drawing = landscape.read(changed.encode("cp1252"))
        assert len(list(drawing.walk())) < 10000


def test_deep_and_long_files():
    start = (OURS / "empty.lnd").read_bytes()
    with pytest.raises(FormatError):
        landscape.read(start + b"0\tHouse\n<\n" * 50)
    with pytest.raises(FormatError):
        landscape.read(start + b"0\tPlant\n<\n>\n" * (MOST_ITEMS + 1))


def test_an_unknown_item_is_a_box():
    data = (OURS / "fine" / "boulder1.lnd").read_bytes().replace(b"0\tBoulder", b"0\tSundial")
    drawing = oldcad.read(data)
    assert isinstance(only(drawing).shapes[0], Line)
    assert drawing.notes == [model.Note("object-lost: An item that oldcad doesn't know is only a box")]


def test_other_files():
    for data in (b"", b"Landscape 1.0", b"Landscape 1.0\n", b"Landscape 2.0\n<\n\tPAINTMASK:\t1\n"):
        assert not landscape.accepts(data)
