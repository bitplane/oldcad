"""Drawings that oldcad made or changed, saved for 3D Studio."""

import math

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cobra
from oldcad.formats.cobra.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Lines, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from oldcad.shared.simplify import NO_UNIT
from tests.cobra.samples import BLACK, DATA, INK, SAVED, WHITE, box, made, plate

OBLIQUE = oldcad.read(DATA / "CUBE.OBJ").views[1].turn
ROOM = 5000


def written(drawing):
    data, notes = cobra.write(drawing)
    assert cobra.accepts(data) and len(data) % 128 == 0
    return Document.parse(data), [note.text for note in notes if note.text != NO_UNIT]


def places(found):
    return [point.place for point in found.points]


def used(found):
    points, edges, faces, corners = found.maxima
    return 18 * points + 38 * edges + 24 * faces + 2 * faces * corners


@pytest.mark.parametrize("make", SAVED.values(), ids=SAVED)
def test_everything_fits(make):
    """The program can open a little more than this, but not draw it."""
    found, _ = written(make())
    assert min(found.maxima) >= 4  # or the program stops with an error
    assert max(found.maxima[:3]) <= 99 and used(found) <= ROOM and found.edges
    assert len({point.name for point in found.points}) == len(found.points)
    picture, _ = raster.draw(cobra.read(found.to_bytes()), (200, 200))
    assert picture.convert("L").getextrema()[0] < 60


@pytest.mark.parametrize("path", sorted((DATA / "written").glob("*.OBJ")), ids=lambda path: path.stem)
def test_the_program_saved_the_same(path):
    """Sums can come out a little different on another computer."""
    found, _ = written(SAVED[path.stem]())
    theirs = Document.parse(path.read_bytes())
    assert (found.edges, found.faces, found.maxima) == (theirs.edges, theirs.faces, theirs.maxima)
    for one, other in zip(found.points, theirs.points, strict=True):
        assert one.name == other.name and one.place == pytest.approx(other.place, abs=1e-7)


def test_a_box_is_like_the_programs_own():
    found, notes = written(made(box(2, 3, 4)))
    assert found.counts == (8, 12, 6, 4) and not notes
    assert places(found)[:3] == [(0, 0, 0), (0, 3, 0), (2, 3, 0)] and found.maxima == (30, 40, 20, 8)


def test_the_same_square():
    """Apart from its maxima and what's left over, it has the bytes that the program saved."""
    square = Mesh([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [[0, 1, 2, 3]], INK)
    drawing = made(square, views={1: model.View(turn=OBLIQUE)})
    found, _ = written(drawing)
    assert (DATA / "fine" / "face-square.OBJ").read_bytes().startswith(found.to_text())


def test_something_flat_stands_up():
    found, notes = written(made(Line([(0, 0), (5, 0), (5, 3)], INK)))
    assert places(found) == [(0, 0, 0), (0, 5, 0), (0, 5, 3)] and any("stands up" in note for note in notes)


def test_what_sums_leave_over_is_0():
    found, _ = written(made(Line([(0, 10 * math.cos(math.pi / 2)), (5, 10 * math.sin(math.pi))], INK)))
    assert places(found) == [(0, 0, 0), (0, 5, 0)]


def test_y_can_be_up():
    found, _ = written(made(Line([(0, 0, 0), (1, 2, 3)], INK), up="y"))
    assert places(found) == [(0, 0, 0), (3, 1, 2)]


def test_only_what_changed_is_written_again():
    drawing = oldcad.read(DATA / "fine" / "point-names.OBJ")
    drawing.objects.append(model.Object(5, "", 1, 1, shapes=[Line([(0, 0, 1), (0, 0, 2)], INK)]))
    found, _ = written(drawing)
    assert [point.name for point in found.points] == ["a", "A", "1", "9", "b"]
    assert found.edges == [(1, 2), (1, 3), (1, 4), (4, 5)]
    drawing.objects[0].place = Place((1, 0, 0))
    assert (1, 0, 0) in places(written(drawing)[0])


def test_hidden_sides():
    sides = [[place < 2] * 4 for place in range(6)]  # of the bottom and the top
    found, _ = written(made(box(1, 1, 1, hidden=sides)))
    assert len(found.faces) == 6 and len(found.edges) == 12
    sides[2:] = [[True, False, True, False]] * 4  # and of what goes up from them
    assert len(written(made(box(1, 1, 1, hidden=sides)))[0].edges) == 4
    bare = box(1, 1, 1)
    bare.pen = None
    assert len(written(made(bare))[0].edges) == 12


def test_curves_get_rougher_until_they_fit():
    rings = [Arc((5 * number, 0), 2, 0, math.tau, INK) for number in range(6)]
    found, notes = written(made(*rings))
    assert 36 <= len(found.edges) <= 90 and any("curve" in note for note in notes)


def test_faces_go_if_only_the_edges_fit():
    squares = [[y * 8 + x, y * 8 + x + 1, y * 8 + x + 9, y * 8 + x + 8] for y in range(5) for x in range(7)]
    strip = Mesh([(x, y, x % 2) for y in range(6) for x in range(8)], squares, INK)
    found, notes = written(made(strip))
    assert len(found.edges) == 82 and not found.faces and any("faces were left out" in note for note in notes)


def test_too_much_has_a_note():
    found, notes = written(made(Lines([[(x, 0), (x, 1)] for x in range(300)], INK)))
    assert len(found.edges) == 300 and any("only has room for about 80" in note for note in notes)


def test_white_lines_on_black_paper():
    """The program only has black lines."""
    line = Line([(0, 0), (5, 5)], Pen(colour=WHITE))
    assert len(written(made(line, paper=(0, 0, 0)))[0].edges) == 1
    both = made(line, Line([(0, 0), (9, 0)], INK), paper=(0, 0, 0))
    both.layers[1].colour = WHITE
    found, notes = written(both)
    assert len(found.edges) == 1 and any("colour of the paper" in note for note in notes)


def test_areas():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    found, notes = written(made(Area([square], Fill(Colour(rgb=(200, 0, 0))), None)))
    assert found.counts == (4, 4, 1, 4) and any("Fills" in note for note in notes)
    found, _ = written(made(Area([square, [(1, 1), (2, 1), (2, 2)]], Fill(BLACK), INK)))
    assert found.counts == (7, 7, 0, 0)


def test_texts_are_lines():
    _, notes = written(plate())
    assert any("text became lines" in note for note in notes)
    with pytest.raises(FormatError, match="nothing to draw"):
        cobra.write(made(Text((0, 0), " ", "Arial", 1, 1, pen=INK)))


def test_an_animation_that_changed():
    drawing = oldcad.read(DATA / "CUBE.ANI")
    drawing.objects[0].place = Place((5, 0, 0))
    found, notes = written(drawing)
    assert found.edges and any("animation" in note for note in notes)


@pytest.mark.parametrize("value", [math.nan, math.inf, 1e39])
def test_places_that_cant_be_written(value):
    with pytest.raises(FormatError):
        cobra.write(made(Line([(0, 0, 1), (value, 0, 1)], INK)))


def test_an_empty_drawing():
    with pytest.raises(FormatError, match="empty"):
        cobra.write(made())
