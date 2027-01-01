"""Drawings that oldcad made or changed, saved for 3D Landscape."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import landscape
from oldcad.formats.landscape.document import Document
from oldcad.model import drawing as model
from oldcad.model.buildings import Opening, Wall, wall
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Place, Text
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "landscape-3d-btw"
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="ft", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = landscape.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["landscape"]]
    return Document.parse(data), [note.text for note in notes]


def box(x, y, wide, high):
    return [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)]


def area(rgb, x=10):
    return Area([box(x, 10, 5, 5)], Fill(Colour(rgb=rgb)))


@pytest.mark.parametrize("path", sorted(OURS.rglob("*.lnd")), ids=lambda path: path.stem)
def test_an_unchanged_file_is_the_same(path):
    data, notes = landscape.write(oldcad.read(path))
    assert data == path.read_bytes()
    assert not notes


def test_moving_an_item():
    drawing = oldcad.read(OURS / "house.lnd")
    drawing.objects[1].place = Place((5, -3, 0))
    after, notes = written(drawing)
    before = Document.parse((OURS / "house.lnd").read_bytes())
    assert not notes
    assert after.items[1] == before.items[1]
    for old, new in zip(
        [before.items[0], *before.items[0].items], [after.items[0], *after.items[0].items], strict=True
    ):
        for name in ("POSITION", "BOUNDSPOLYGON", "POLYGON"):
            moved = [(x + 5, y - 3) for x, y in old.points(name)]
            assert new.points(name) == [near(point, abs=2e-6) for point in moved]
        assert [line for line in new.lines if "PO" not in line[0]] == [
            line for line in old.lines if "PO" not in line[0]
        ]


def test_taking_things_away():
    """The ones that are left are numbered again."""
    drawing = oldcad.read(OURS / "house.lnd")
    del drawing.objects[1].children[1]
    after, notes = written(drawing)
    assert not notes
    house, garage = after.items
    assert [item.kind for item in house.items] == ["Door", "Steps", "Downspout"]
    assert house.words("NUMATTACHMENTS") == "3"
    assert [house.number, *(item.number for item in house.items), garage.number] == [0, 1, 2, 3, 4]


def test_adding_to_a_file():
    drawing = oldcad.read(OURS / "house.lnd")
    drawing.objects.append(model.Object(99, "", 1, shapes=[Line([(1, 2), (30, 2)], PEN)]))
    after, _ = written(drawing)
    before = Document.parse((OURS / "house.lnd").read_bytes())
    assert after.items[:2] == before.items
    assert after.settings == before.settings
    assert after.items[2].kind == "Edging"
    assert after.items[2].points("POLYLINE") == [(1, 2), (15.5, 2), (30, 2)]


def test_lines():
    (item,) = written(made(Line(box(10, 10, 20, 8), PEN, True)))[0].items
    assert item.points("POLYLINE")[::2] == [*box(10, 10, 20, 8), (10, 10)]
    (item,) = written(made(Line([(10, 10), (30, 10)], Pen(width=1.5))))[0].items
    assert item.number_of("WIDTH") == 1.5
    assert item.points("BOUNDSPOLYGON")[0] == (10, 10.75)


def test_areas_have_the_nearest_ground():
    colours = {"Road": (10, 10, 10), "Lawn": (0, 128, 0), "Pond": (0, 0, 200), "Pool": (0, 255, 255)}
    after, notes = written(made(*(area(rgb, 10 * at) for at, rgb in enumerate(colours.values(), 1))))
    assert [item.kind for item in after.items] == list(colours)
    assert any("nearest colour" in note for note in notes)


def test_white_areas_are_only_their_edge():
    after, notes = written(made(area((255, 255, 255)), Area([box(1, 1, 5, 5)], Fill(Colour(rgb=(255, 255, 255))), PEN)))
    assert [item.kind for item in after.items] == ["Edging"]
    assert "White areas don't hide what's behind them" in notes


def test_circles():
    items = written(made(Arc((20, 20), 5, 0, math.tau, PEN), Ellipse((40, 20), (3, 6), math.pi / 2, 0, math.tau, PEN)))
    first, second = items[0].items
    assert (first.kind, first.words("CIRCULAR")) == ("Bubble", "1")
    assert (first.numbers("POSITION"), first.numbers("SIZE")[:2]) == ([15, 25], [10, 10])
    assert (second.numbers("POSITION"), second.numbers("SIZE")[:2]) == ([34, 23], [12, 6])


def test_text():
    after, notes = written(made(Text((10, 10), "one\ntwo °", "Arial", 2, 1.5), Line([(0, 0), (80, 60)], PEN)))
    assert [item.words("STRING") for item in after.items[:2]] == ["one", "two °"]
    assert any(note.startswith("Texts are notes") for note in notes)


@pytest.mark.parametrize("bold", [True, False])
def test_every_text_is_bold(bold):
    data, notes = landscape.write(made(Text((10, 10), "Gate", "Arial", 2, 1.5, bold=bold)))
    assert landscape.read(data).objects[1].shapes[0].bold
    assert "Texts are notes, which are black and bold and have one size on the screen" in [note.text for note in notes]


def test_what_is_in_front():
    """The program draws by the number of the layer first, so what's added has to be as high as what's below it."""
    drawing = oldcad.read(OURS / "house.lnd")
    drawing.objects.append(model.Object(99, "", 1, shapes=[area((0, 170, 85))]))
    after, _ = written(drawing)
    assert after.items[2].kind == "Lawn"
    assert after.items[2].number_of("LAYER") == after.items[1].number_of("LAYER") == 15


def test_walls():
    """A wall is still one, with a gap for its door but not for its window."""
    trade = Wall((10, 10), (30, 10), 0.5, 8, [Opening("door", 5, 3, 7), Opening("window", 12, 3, 3, 3)])
    after, _ = written(model.Drawing("test", [wall(1, trade)], "ft"))
    assert [item.kind for item in after.items] == ["Garden Wall"] * 2
    assert [(item.number_of("HEIGHT"), item.number_of("WIDTH")) for item in after.items] == [(8, 0.5)] * 2
    assert [item.points("POLYLINE")[::2] for item in after.items] == [[(10, 10), (15, 10)], [(18, 10), (30, 10)]]


def test_units_and_the_plot():
    after, notes = written(made(Line([(-3048, 0), (3048, 1524)], PEN), unit="mm"))
    left, low, right, high = after.settings[1].numbers("BOUNDS", 4)
    (start, _, end) = after.items[0].points("POLYLINE")
    assert (end[0] - start[0], end[1] - start[1]) == (20, 5)
    assert left == low == 0
    assert left < start[0] and end[0] < right and end[1] < high
    assert "Everything was moved to the corner of a plot" in notes


def test_white_on_black():
    line = Line([(0, 0), (80, 60)], Pen(colour=Colour(rgb=(255, 255, 255))))
    drawing = made(line, Area([box(5, 5, 10, 10)], Fill(Colour(rgb=(255, 255, 255)))), paper=(0, 0, 0))
    after, _ = written(drawing)
    assert [item.kind for item in after.items] == ["Edging", "Road"]


def test_nothing():
    after, _ = written(made())
    assert not after.items
    assert after.settings[1].numbers("BOUNDS", 4) == [0, 0, 100, 80]


def test_forgotten_drawings_can_still_be_seen():
    drawing = oldcad.read(OURS / "supper.lnd")
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after, _ = written(drawing)
    assert after.settings[1].numbers("BOUNDS", 4) == [0, 0, 80, 60]
    picture, _ = raster.draw(landscape.read(after.to_bytes()), (160, 120))
    assert len(picture.convert("RGB").getcolors(100000)) > 5


def test_the_program_kept_what_was_written():
    """It opened a file of ours and saved it again."""
    ours, theirs = (Document.parse((OURS / "written" / name).read_bytes()) for name in ("mixed.lnd", "mixed-saved.lnd"))
    assert [item.kind for item in ours.items] == [item.kind for item in theirs.items]
    for one, other in zip([*ours.settings, *ours.items], [*theirs.settings, *theirs.items], strict=True):
        assert [name for name, _ in one.lines] == [name for name, _ in other.lines]
        for name, _ in one.lines:
            assert one.numbers(name) == near(other.numbers(name), abs=1e-3)
        assert one.words("STRING") == other.words("STRING")
