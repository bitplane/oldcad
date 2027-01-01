"""Drawings that oldcad made or changed, saved for NorthCAD-3D. The program opened and saved some of them again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import northcad
from oldcad.formats.northcad import document as raw
from oldcad.formats.northcad import tables
from oldcad.formats.northcad.convert import facing
from oldcad.formats.northcad.write import MOST_LINES
from oldcad.model.drawing import Drawing, Layer, Object, View
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Lines, Marker, Pen, Place, Text
from oldcad.model.solids import Extrusion, Turned

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "northcad-3d"
FILES = sorted(MINE.rglob("*.n3d"))
WHOLE = [path for path in FILES if path.parent != MINE / "fine" and path.stem not in ("limits", "edit", "solids")]
BLACK, WHITE, RED, BLUE = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (0xFF, 0x14, 0), (0, 0, 0xFF)))
INK = Pen(colour=BLACK)
SQUARE = [(0, 0), (1000, 0), (1000, 1000), (0, 1000)]  # which is big enough to keep its size


def made(*shapes, unit="", **more):
    objects = [Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, unit, layers={0: Layer(0, BLACK)}, **more)


def written(drawing):
    data, notes = northcad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["northcad"]]
    back = northcad.read(data)
    assert not back.notes and not back.problem
    assert all(abs(value) <= raw.FURTHEST for point in back.source.points for value in point)
    return back, [note.text for note in notes]


def lines(drawing):
    """The colour and ends of each line."""
    return [(item.shapes[0].pen.colour.rgb, *item.shapes[0].points) for item in drawing.objects]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert northcad.write(northcad.read(data)) == (data, [])


@pytest.mark.parametrize("path", WHOLE, ids=lambda path: path.stem)
def test_from_the_shapes_alone(path):
    old = oldcad.read(path)
    bare = replace(old, source=None, objects=[replace(item, source=None) for item in old.objects])
    new, notes = written(bare)
    assert lines(new) == lines(old)
    if old.objects:
        assert new.views == old.views and new.paper == old.paper
    assert notes == []


def test_what_changed_is_all_that_changes():
    """The program opened this one, showed it right, and saved the same bytes."""
    drawing = oldcad.read(MINE / "shed.n3d")
    first = drawing.objects[0]
    first.shapes = [replace(first.shapes[0], pen=Pen(colour=Colour(2, drawing.palette[2])))]
    path = [(-1000, -1500, -1000), (-1000, -3000, -1000), (1000, -3000, -1000), (1000, -1500, -1000)]
    drawing.objects.append(Object(1000, "line", 0, 1, [Line(path, Pen(colour=Colour(rgb=(255, 0, 0))))]))
    drawing.views[1].turn = facing(60, 30)
    data, notes = northcad.write(drawing)
    assert data == (MINE / "written" / "edit.n3d").read_bytes()
    assert [note.text for note in notes] == ["A colour became the nearest one there is"]
    before, after = oldcad.read(MINE / "shed.n3d").source, northcad.read(data).source
    assert after.lines[1:26] == before.lines[1:]
    assert after.points[:52] == before.points


def test_solids():
    """The program opened this one too."""
    new, _ = written(oldcad.read(DATA / "designcad" / "solids.dcd"))
    theirs = oldcad.read(MINE / "written" / "solids.n3d")
    assert sorted(lines(new)) == sorted(lines(theirs))
    assert new.views == theirs.views


def test_an_erased_line_leaves_nothing_behind():
    drawing = oldcad.read(MINE / "cube12.n3d")
    del drawing.objects[10]
    data, _ = northcad.write(drawing)
    theirs = (MINE / "erased.n3d").read_bytes()
    assert data[raw.SIZE :] == theirs[raw.SIZE : -26]


def test_settings_stay():
    drawing = oldcad.read(MINE / "settings.n3d")
    before = drawing.source.settings
    drawing.objects.pop()
    drawing.objects.append(Object(9, "line", 0, 1, [Line([(0, 0, 0), (0, 0, 9000)], INK)]))
    new, notes = written(drawing)
    assert new.source.settings == before and len(new.objects) == 2
    assert notes == ["Something was too far away for the program, and was left out"]


def test_another_palette():
    drawing = oldcad.read(MINE / "cube12.n3d")
    drawing.palette = (*drawing.palette[:6], tables.COLOURS[32], *drawing.palette[7:])
    drawing.paper = (255, 255, 255)
    new, _ = written(drawing)
    assert new.objects[0].shapes[0].pen.colour == Colour(6, tables.COLOURS[32])
    assert new.paper == (255, 255, 255)
    assert new.source.lines == drawing.source.lines


@pytest.mark.parametrize(
    ("ink", "paper"), [(WHITE, (0, 0, 0)), (BLACK, (255, 255, 255)), (WHITE, (40, 40, 40)), (BLACK, (240, 240, 230))]
)
def test_a_line_can_be_seen(ink, paper):
    new, _ = written(made(Line(SQUARE[:2], Pen(colour=ink)), paper=paper))
    ((rgb, *_),) = lines(new)
    assert rgb == ink.rgb and new.paper == tables.nearest(paper) != rgb


def test_more_colours_than_there_are():
    inks = [Colour(rgb=rgb) for rgb in tables.COLOURS[1:31]]
    shapes = [Line([(x * 50, 0), (x * 50, 1000)], Pen(colour=ink)) for x, ink in enumerate(inks)]
    new, notes = written(made(*shapes, paper=(0, 0, 0)))
    assert "There are only 16 colours, so some became the nearest of those" in notes
    found = [rgb for rgb, *_ in lines(new)]
    assert len(found) == 30 and len(set(found)) == 15 and new.paper not in found


def test_flat_drawings_are_seen_from_above():
    new, notes = written(made(Line(SQUARE, INK, True)))
    assert notes == []
    assert next(ends for _, *ends in lines(new)) == [(0, 0, 0), (1000, 0, 0)]
    assert (new.source.settings.rotation, new.source.settings.tip) == (0, 90)
    assert new.source.settings.plane == raw.TOP_BOTTOM
    assert new.views[1].turn == Place()


@pytest.mark.parametrize("size", (1e-9, 0.01, 1, 33, 1e5, 1e12))
def test_any_size(size):
    far = 50 * size
    corners = [(far + x * size / 1000, far + y * size / 1000) for x, y in SQUARE]
    new, _ = written(made(Line(corners, INK, True), unit="mm"))
    xs, ys, zs = zip(*(point for _, *ends in lines(new) for point in ends), strict=True)
    across = max(xs) - min(xs)
    assert len(new.objects) == 4 and set(zs) == {0}
    assert 2000 < across == max(ys) - min(ys) <= 4800
    assert max(map(abs, xs + ys)) <= 2800


def test_curves_text_and_areas():
    shapes = (
        Arc((0, 0), 500, 0, math.tau, INK),
        Ellipse((1500, 0), (500, 200), 0.5, 0, math.tau, INK),
        Text((0, 800), "Größe ×", "", 200, 150, pen=INK),
        Area([SQUARE, [(200, 200), (400, 200), (400, 400)]], Fill(RED)),
        Area([SQUARE], Fill(WHITE)),
        Line([(-1000, 0), (-1000, 900)], Pen(width=100, colour=BLUE)),
        Line([(-1200, 0), (-1200, 900)], Pen(width=1, colour=BLUE)),
        Marker("point", [(-1500, 0)]),
    )
    new, notes = written(made(*shapes))
    found = lines(new)
    circle = [ends for _, *ends in found if all(math.dist(p, (0, 0, 0)) == pytest.approx(500, abs=1) for p in ends)]
    assert len(circle) > 30
    assert len([line for line in found if line[0] == RED.rgb]) == 7
    assert len([line for line in found if line[0] == BLUE.rgb]) == 5
    assert found.count((BLACK.rgb, (-1500, 0, 0), (-1500, 0, 0))) == 1
    for text in ("A text became lines", "An area isn't filled", "A wide line became its edges", "A wide line became a"):
        assert any(note.startswith(text) for note in notes), text


def test_things_in_space():
    shapes = (
        Arc((0, 0, 700), 500, 0, math.tau, INK),
        Area([[(0, 0, 0), (900, 0, 0), (900, 0, 900)]], Fill(RED)),
        Extrusion(Line(SQUARE, INK, True), (0, 0, 800), Pen(colour=BLUE)),
        # This one has no edges, and mustn't be lost.
        Turned(
            Arc((-1500, 0), 500, -math.pi / 2, math.pi / 2, INK), (-1500, 0, 0), (0, 1, 0), fill=Fill(WHITE), pen=INK
        ),
    )
    drawing = made(*shapes, views={1: View(turn=facing(120, 40))})
    new, _ = written(drawing)
    assert (new.source.settings.rotation, new.source.settings.tip) == (120, 40)
    found = lines(new)
    assert sum(a[2] == b[2] == 700 and rgb == BLACK.rgb for rgb, a, b in found) > 20
    assert len([line for line in found if line[0] == BLUE.rgb]) == 12
    assert [b[2] - a[2] for rgb, a, b in found if rgb == RED.rgb] == [0, 900, -900]
    assert sum(min(a[0], b[0]) < -1000 for _, a, b in found) > 100


@pytest.mark.parametrize("rotation", (0, 35, 90, 200, 340))
@pytest.mark.parametrize("tip", (0, 20, 90, 110, 200, 340))
def test_views(rotation, tip):
    pair = Lines([[(0, 0, 0), (1000, 0, 0)], [(0, 0, 0), (0, 1000, 800)]], INK)
    new, notes = written(made(pair, views={1: View(turn=facing(rotation, tip))}))
    assert (new.source.settings.rotation, new.source.settings.tip) == (rotation, tip)
    assert notes == []


def test_views_that_the_program_does_not_have():
    pair = Lines([[(0, 0, 0), (1000, 0, 0)], [(0, 0, 0), (0, 1000, 800)]], INK)
    leaning = Place(x=(0, 1, 0), y=(0, 0, 1), z=(1, 0, 0))
    _, notes = written(made(pair, views={1: View(turn=leaning)}))
    assert notes == ["It's seen from another side"]
    _, notes = written(made(pair, views={1: View(turn=replace(facing(20, 20), eye=(0, 0, 9000)))}))
    assert notes == ["The program doesn't have perspective"]


def test_too_many_lines():
    """The program goes wrong with more, and showed this many as they are."""
    up = [Line([(x, 0), (x, 1000)], INK) for x in range(MOST_LINES + 1)]
    assert len(written(made(*up[:-1]))[0].objects) == MOST_LINES
    with pytest.raises(FormatError, match="3000 lines"):
        northcad.write(made(*up))
    circles = [Arc((x * 1000, y * 1000), 400, 0, math.tau, INK) for x in range(10) for y in range(10)]
    assert 1000 < len(written(made(*circles))[0].objects) <= MOST_LINES


def test_the_same_line_twice_is_one():
    new, _ = written(made(Line(SQUARE[:2], INK), Line(SQUARE[1::-1], INK), Line(SQUARE[:2], Pen(colour=RED))))
    assert [rgb for rgb, *_ in lines(new)] == [BLACK.rgb, RED.rgb]


def test_nothing():
    new, _ = written(made())
    assert new.objects == [] and new.source.settings.has_lines == 0
    assert len(new.source.to_bytes()) == len((MINE / "empty.n3d").read_bytes())
