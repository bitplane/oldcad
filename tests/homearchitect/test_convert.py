"""Plans against the program's own DXF exports of them, and the sizes that were typed in."""

import itertools
import math
import random
import time
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import homearchitect
from oldcad.formats.homearchitect import document as raw
from oldcad.model.buildings import Wall
from oldcad.model.shapes import Arc, Dimension, Line, Lines, Text
from oldcad.shared import curves, raster

DATA = Path(__file__).parents[1] / "data" / "3d-home-architect"
PLANS = sorted(path for path in DATA.rglob("*.PL?") if path.suffix != ".PLT")
EXPORTS = {
    path: path.with_suffix(".DXF")
    for path in sorted(DATA.rglob("*.PL1"))
    if path.with_suffix(".DXF").exists() and path.parent.name != "3d-home-architect"
}
# The lines of these dimensions stop at other places beside their numbers, as the DXF has the widths of another font.
NUMBERED = {"ALL", "WALLDIM", "XDIM", "DIMS", "changed-saved", "house-saved"}
STEP = 3  # inches between the places that are compared
near = pytest.approx


def read(name):
    return oldcad.read(DATA / name)


def sides(drawing):
    """Every straight line in a drawing, with the kind of thing it's in."""
    for found in drawing.walk(hidden=True):
        shape = curves.moved(found.shape, found.place, 0.001) if found.place else found.shape
        if isinstance(shape, Lines):
            lists = shape.lines
        elif isinstance(shape, (Line, Arc)):
            lists = [curves.flatten(shape, 0.01)]
        else:
            continue
        for points in lists:
            for one, other in itertools.pairwise(points):
                yield one[:2], other[:2], found.object.word


def away(point, one, other):
    """How far a place is from a line."""
    (x, y), (u, v) = one, other
    long = (u - x) ** 2 + (v - y) ** 2
    along = ((point[0] - x) * (u - x) + (point[1] - y) * (v - y)) / long if long else 0
    along = max(0, min(1, along))
    return math.dist(point, (x + along * (u - x), y + along * (v - y)))


def _rounded(side):
    return [(round(x, 1), round(y, 1)) for x, y in side[:2]]


def missing(ours, theirs, most=0.1):
    """The places along some lines that aren't on any of the others."""
    same = {frozenset(_rounded(side)) for side in theirs}
    for one, other, _ in ours:
        if frozenset(_rounded((one, other))) in same:
            continue
        low, high = ([side(ends) - most for ends in zip(one, other, strict=True)] for side in (min, max))
        high = [end + 2 * most for end in high]
        near_it = [
            side
            for side in theirs
            if all(min(a, b) <= high[i] and max(a, b) >= low[i] for i, (a, b) in enumerate(zip(*side[:2], strict=True)))
        ]
        steps = max(1, round(math.dist(one, other) / STEP))
        for step in range(steps + 1):
            point = [a + (b - a) * step / steps for a, b in zip(one, other, strict=True)]
            if not any(away(point, *side[:2]) < most for side in near_it):
                yield point


@pytest.mark.parametrize("path", EXPORTS, ids=lambda path: path.stem)
def test_has_the_same_lines_as_the_export(path):
    ours, theirs = list(sides(oldcad.read(path))), list(sides(oldcad.read(EXPORTS[path])))
    # It has windows and sliding doors to the nearest inch, and nothing for the arrowheads on stairs.
    loose = [side for side in ours if side[2] in ("door", "window")]
    exact = [side for side in ours if side[2] not in ("door", "window", "stairs")]
    most = 0.9 if path.stem in NUMBERED else 0.1
    assert list(missing(exact, theirs, most)) == []
    assert list(missing(loose, theirs, 0.9)) == []
    assert list(missing(theirs, ours, 0.9 if loose else most)) == []


def test_measurements():
    """What a dimension says is how far apart the things are."""
    for name, size, words in (("WALLDIM", 40, "3'4"), ("XDIM", 248, "20'8"), ("XDIM", 126, "10'6")):
        found = [item for item in read(f"fine/{name}.PL1").objects if item.word == "dimension"]
        shapes = [shape for item in found for shape in item.shapes if isinstance(shape, Dimension)]
        assert any(math.dist(*shape.points[:2]) == near(size) or shape_length(shape) == near(size) for shape in shapes)
        assert words in [shape.text for item in found for shape in item.drawn if isinstance(shape, Text)]


def shape_length(shape):
    return math.dist(*shape.points[2:4])


def test_a_plan_with_typed_sizes():
    drawing = read("SHELL.PL1")
    assert drawing.unit == "in"
    walls = [item.trade for item in drawing.objects if isinstance(item.trade, Wall)]
    assert sorted(round(wall.length) for wall in walls) == [82, 82, 123, 123]
    door, window = (next(hole for wall in walls for hole in wall.openings if hole.kind == kind) for kind in KINDS)
    assert (door.width, door.height, door.sill) == (36, 80, 0)
    assert (window.width, window.height, window.sill) == (36, 36, 44)


KINDS = "door", "window"


@pytest.mark.parametrize(("name", "thick"), [("WALL4.PL1", 4), ("WALL6.PL1", 6), ("fine/W12.PL1", 12)])
def test_thickness(name, thick):
    assert read(name).objects[0].trade.thickness == thick


def test_rooms():
    (inside, outside) = (item for item in read("fine/ROOMNAME.PL1").objects if item.word == "room")
    assert inside.attributes["area"].value == near(244 * 122)
    assert outside.attributes["area"].value == near(244 * 122)
    (room, *_) = (item for item in read("fine/ROOMCEIL.PL1").objects if item.word == "room")
    assert room.attributes["ceiling height"].value == 103.5


def test_what_the_program_writes_by_itself():
    words = {
        shape.text
        for item in read("summer-kitchen/SUMMER.PL1").objects
        for shape in (*item.shapes, *(item.drawn or []))
        if isinstance(shape, Text)
    }
    assert {"3030", "3068", "225 sq ft", "LIVING AREA", "KITCHEN", "19'5", "11'7"} <= words


def test_what_is_hidden():
    everything = raw.Document.parse((DATA / "fine" / "ALL.PL1").read_bytes())
    for place, bit, name in (
        (raw.SHOWN, raw.AUTOMATIC_SIZES, "Automatic dimensions"),
        (raw.SHOWN, raw.TEXTS, "Text"),
        (raw.SHOWN, raw.DOORS, "Doors"),
        (raw.SHOWN, raw.CABINETS, "Cabinets"),
        (raw.SHOWN, raw.FIXTURES, "Fixtures"),
        (raw.SHOWN_TOO, raw.SOME_FURNITURE, "Furniture"),
        (raw.SHOWN_TOO, raw.SOME_ELECTRICAL, "Electrical"),
    ):
        settings = bytearray(everything.settings)
        seen = [
            next(layer.visible for layer in drawing.layers.values() if layer.name == name)
            for settings[place] in (settings[place] | bit, settings[place] & ~bit)
            for drawing in [oldcad.read(bytes(settings) + everything.to_bytes()[raw.START :])]
        ]
        assert seen == [True, False]


@pytest.mark.parametrize("path", PLANS, ids=lambda path: f"{path.stem}-{path.suffix[1:]}")
def test_every_plan(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["homearchitect"]]
    assert raw.Document.parse(data).to_bytes() == data
    drawing = oldcad.read(data)
    assert not [note for note in drawing.notes if "impossible" in note.text]
    assert homearchitect.write(drawing) == (data, [])


def test_damaged():
    data = (DATA / "fine" / "ALL.PL1").read_bytes()
    for end in range(0, len(data), 97):
        cut = data[:end]
        with pytest.raises(FormatError):
            raw.Document.parse(cut)
        if homearchitect.accepts(cut):
            assert oldcad.read(cut, tolerant=True).problem
    chance = random.Random(1)
    started = time.monotonic()
    for _ in range(300):
        broken = bytearray(data)
        for _ in range(chance.choice((1, 5, 50))):
            broken[chance.randrange(raw.START, len(data))] = chance.choice((0, 1, 127, 128, 255, chance.randrange(256)))
        try:
            drawing = oldcad.read(broken, tolerant=True)
            raster.draw(drawing, (100, 100))
            homearchitect.write(drawing)
        except FormatError:
            pass
    assert time.monotonic() - started < 120


def test_a_file_that_is_too_big():
    """The program keeps how long a plan is in 16 bits, so there's no reason to read any more."""
    data = (DATA / "fine" / "EMPTY.PL1").read_bytes()
    with pytest.raises(FormatError, match="too much"):
        oldcad.read(data + bytes(0x10000))
    assert oldcad.read(data + bytes(0x10000), tolerant=True).objects == []
