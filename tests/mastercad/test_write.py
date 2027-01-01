"""Drawings that oldcad made or changed, saved for Master CAD. The program opened the ones in `written` and saved them again."""

import math
from dataclasses import replace

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import mastercad
from oldcad.formats.mastercad import document as raw
from oldcad.formats.mastercad.document import Document, PrintFile
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Fill, Line, Pen, Place, Text
from oldcad.model.solids import Extrusion, Mesh
from oldcad.shared import raster
from tests.mastercad.samples import BLACK, DATA, GREY, INK, RED, SAVED, WHITE, box, changed_print, made

near = pytest.approx


def written(drawing):
    data, notes = mastercad.write(drawing)
    return Document.parse(data), [note.text for note in notes]


@pytest.mark.parametrize(("name", "make"), SAVED.items())
def test_the_program_saved_the_same(name, make):
    """Sums can come out a step different on another computer."""
    ours, _ = written(make())
    theirs = Document.parse((DATA / "written" / f"{name}.OBJ").read_bytes())
    assert len(ours.elements) == len(theirs.elements)
    for one, other in zip(ours.elements, theirs.elements, strict=True):
        assert (one.kind, one.shade, one.object) == (other.kind, other.shade, other.object)
        assert len(one.points) == len(other.points)
        for here, there in zip(one.points, other.points, strict=True):
            assert here == near(there, abs=1)


def test_an_empty_drawing():
    assert mastercad.write(made()) == ((DATA / "fine" / "EMPTY.OBJ").read_bytes(), [])


def test_a_wall_is_like_the_programs_own():
    """It was drawn from the same numbers in the program."""
    wall = Extrusion(Line([(2, 3), (7, 5)], INK), (0, 0, 3), INK)
    assert mastercad.write(made(wall))[0] == (DATA / "KEYLINE.OBJ").read_bytes()
    upside_down = Extrusion(Line([(2, 3, 3), (7, 5, 3)], INK), (0, 0, -3), INK)
    assert mastercad.write(made(upside_down))[0] == (DATA / "KEYLINE.OBJ").read_bytes()


def test_units():
    (line,) = written(made(Line([(0, 0), (4000, 1000)], INK), unit="mm"))[0].elements
    assert line.points == [(0, 0, 0), (8000, 2000, 0)] and line.kind == raw.FLAT


def test_only_what_changed_is_written_again():
    drawing = oldcad.read(DATA / "TOOLS.OBJ")
    old = drawing.source.elements
    drawing.objects[2].place = Place((1, 0, 0))
    new, _ = written(drawing)
    changed = [one for one, other in zip(old, new.elements, strict=True) if one != other]
    assert changed == drawing.objects[2].source
    moved = [element for element in new.elements if element.object == 2]
    assert [[(x - 2000, y, z) for x, y, z in element.points] for element in moved] == [one.points for one in changed]


def test_a_changed_face_keeps_its_shade():
    drawing = oldcad.read(DATA / "fine" / "TEX5.OBJ")
    drawing.objects[0].place = Place((1, 0, 0))
    new, notes = written(drawing)
    assert {element.shade for element in new.elements} == {-5} and not notes


def test_new_objects_get_new_numbers():
    drawing = oldcad.read(DATA / "fine" / "LINEDEL1.OBJ")
    drawing.objects += [model.Object(number, "", 1, 1, shapes=[Line([(0, 5), (4, 5)], INK)]) for number in (70, 80)]
    assert [element.object for element in written(drawing)[0].elements] == [1, 2, 3]


@pytest.mark.parametrize(
    ("fill", "shade"),
    [(Fill(WHITE), -9), (Fill(BLACK), -1), (Fill(GREY), -5), (Fill(BLACK, cover=0.25, back=WHITE), -3), (None, 0)],
)
def test_shades(fill, shade):
    assert {element.shade for element in written(made(box(0, 0, 4, 4, 0, 4, fill)))[0].elements} == {shade}


def test_boxes_have_walls():
    new, _ = written(made(box(0, 0, 4, 4, 0, 4, None)))
    assert sorted(element.kind for element in new.elements) == [raw.WALL] * 4 + [raw.FLAT] * 2


def test_a_group_is_one_object():
    group = model.Object(
        1,
        "group",
        1,
        children=[model.Object(number, "", shapes=[Line([(0, number), (5, number)], INK)]) for number in (2, 3)],
    )
    new, _ = written(model.Drawing("test", [group], "m", layers={1: model.Layer(1, BLACK)}))
    assert [element.object for element in new.elements] == [0, 0]


def test_small_things_get_bigger():
    new, notes = written(SAVED["SMALL"]())
    assert max(point[0] for element in new.elements for point in element.points) == 2000
    assert any("10 times bigger" in note for note in notes)


def test_far_things_get_nearer():
    """The program ends at anything that's too far off its screen."""
    new, notes = written(SAVED["FAR"]())
    reach = max(abs(value) for element in new.elements for point in element.points for value in point)
    assert reach == 45 * 2000 and any("middle" in note for note in notes)
    new, notes = written(made(Line([(0, 0), (40000, 0)], INK)))
    assert new.elements[0].points[1] == (400 * 2000, 0, 0) and any("100 times smaller" in note for note in notes)
    drawing = oldcad.read(DATA / "BOX.OBJ")
    drawing.objects.append(model.Object(9, "", 1, 1, shapes=[Line([(0, 0), (1e6, 0)], INK)]))
    with pytest.raises(FormatError, match="far away"):
        mastercad.write(drawing)


def test_places_that_arent_numbers():
    with pytest.raises(FormatError):
        mastercad.write(made(Line([(0, 0), (math.nan, 0)], INK)))


def test_too_much_has_a_note():
    lines = [Line([(x, 0), (x, 1)], INK) for x in range(3000)]
    _, notes = written(made(*lines))
    assert any("only opens about 2900" in note for note in notes)


def test_many_corners():
    ring = [(9 * math.cos(turn / 200), 9 * math.sin(turn / 200), 1) for turn in range(1256)]
    new, notes = written(made(Mesh(ring, [list(range(len(ring)))], INK)))
    assert len(new.elements) > 1 and max(len(element.points) for element in new.elements) <= 1000
    assert any("cut up" in note for note in notes)


@pytest.mark.parametrize("paper", [(0, 0, 0), (255, 255, 255)])
@pytest.mark.parametrize(
    "shape",
    [
        Line([(0, 0), (10, 10)], Pen(colour=WHITE)),
        Line([(0, 0), (10, 10)], INK),
        Area([[(0, 0), (9, 0), (9, 9)]], Fill(RED)),
        Arc((0, 0), 5, 0, 3, INK),
        Text((0, 0), "ABC", "Arial", 5, 4, pen=INK),
        box(0, 0, 4, 4, 0, 4, None),
        box(0, 0, 4, 4, 0, 4, Fill(WHITE)),
    ],
    ids=["white", "black", "area", "arc", "text", "wires", "solid"],
)
def test_everything_shows(paper, shape):
    again = mastercad.read(mastercad.write(made(shape, paper=paper))[0])
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[0] < 128


# Print files.


def test_a_changed_print_file():
    """The program for printing opened this one, and showed it on its page."""
    drawing = changed_print()
    data, notes = mastercad.write(drawing)
    assert data == (DATA / "written" / "TOOLS2.PRF").read_bytes()
    new, old = PrintFile.parse(data), PrintFile.parse((DATA / "TOOLS.PRF").read_bytes())
    assert new.lines[: len(old.lines) - 10] == old.lines[10:]
    assert new.lines[-1] == (65500 - 50000, 50000 - 25000, 0, 50000 - 25000)
    assert any("page" in note.text for note in notes)


def test_what_isnt_on_the_page():
    drawing = oldcad.read(DATA / "fine" / "LINE.PRF")
    line = drawing.objects[0]
    line.shapes = [replace(line.shapes[0], points=[(30, 0), (40, 0)])]
    data, notes = mastercad.write(drawing)
    assert len(PrintFile.parse(data).lines) == len(drawing.objects) - 1 and notes


def test_its_name_has_to_be_given():
    """Many programs have .obj files."""
    with pytest.raises(FormatError, match="mastercad"):
        oldcad.writer("house.obj")
    assert oldcad.writer("house.obj", "mastercad") is oldcad.FORMATS["mastercad"]


def test_many_curves_are_rougher():
    """The program would leave out what's too much for it."""
    circles = [Arc((x, y), 0.4, 0, math.tau, INK) for x in range(15) for y in range(15)]
    new, notes = written(made(*circles))
    assert 225 * 5 < len(new.elements) <= 2900 and not any("only opens" in note for note in notes)
