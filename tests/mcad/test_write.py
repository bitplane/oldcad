"""Drawings that oldcad made or changed, saved for mCAD. The limits were found by opening files in the program."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import mcad
from oldcad.formats.mcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Marker, Pen, Place, Reference, Text
from oldcad.shared import lettering
from oldcad.shared.fonts import mcad as font
from oldcad.shared.simplify import NO_UNIT

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "mcad-amiga"
FINE = OURS / "fine"
DRAWINGS = sorted(path for path in OURS.rglob("*.cad") if path.stat().st_size and path.stem != "LINEVERT")
PEN = Pen()
SLOPE = Line([(0, 0), (9, 5)], PEN)
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = mcad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["mcad"]]
    return Document.parse(data).records, [note.text for note in notes if note.text != NO_UNIT]


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_is_what_the_program_saved(path):
    """What was read is written from the shapes alone, and it's the same to the last byte."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    assert mcad.write(drawing) == (path.read_bytes(), [])


def test_only_what_changed_is_different():
    data = b"0 0 a comment\n9 0\n*C 4\n\n0 1\n9 1\n*>\n*C 3\n\n0 2\n9 2\n*>\n*C 3\n\n0 3\n9 3\n*C 3"
    drawing = oldcad.read(data)
    line, group = drawing.objects
    line.shapes[0].points[1] = (9, 5)
    after, notes = mcad.write(drawing)
    assert not notes
    assert after == b"0.00000 0.00000\n9.00000 5.00000\n*C 4\n\n" + data[data.index(b"0 1\n") :].replace(
        b"0 3\n9 3\n*C 3", b"0.00000 3.00000\n9.00000 3.00000\n*C 3\n\n"
    )
    # One that's taken out of a group leaves the others in it.
    del group.children[2]
    records, _ = written(drawing)
    assert [record.joined for record in records] == [False, True, False]
    # A group that has moved takes everything in it along.
    group.place = Place.at((100, 0))
    records, _ = written(drawing)
    assert records[1].points == [(100, 1), (109, 1)]


def test_something_after_a_file_without_an_end():
    drawing = oldcad.read(b"0 0\n9 9\n*C 4")
    drawing.objects.append(model.Object(99, "", shapes=[Line([(1, 1), (2, 2)], PEN)]))
    assert [record.points for record in written(drawing)[0]] == [[(0, 0), (9, 9)], [(1, 1), (2, 2)]]


def test_shapes():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    records, notes = written(made(Line(square, PEN, True), Arc((5, 5), 5, 0, math.tau, PEN), SLOPE))
    box, circle, line = records
    assert (box.points, box.style, box.pen) == ([*square, square[0]], 0, 4)
    assert all(math.dist(point, (5, 5)) == near(5, abs=1e-4) for point in circle.points)
    assert circle.points[0] == near(circle.points[-1]) and len(circle.points) > 36
    assert line.points == SLOPE.points
    assert notes == ["A curve became short lines"]


def test_a_long_line_is_cut_up():
    """The program would do it by itself, but it leaves a gap and the first part loses its colour."""
    points = [(place, place % 7) for place in range(600)]
    records, notes = written(made(Line(points, Pen(colour=Colour(rgb=(255, 0, 0))))))
    assert [(len(record.points), record.pen, record.joined) for record in records] == [
        (255, 3, True),
        (255, 3, True),
        (92, 3, False),
    ]
    assert records[0].points[-1] == records[1].points[0]
    assert notes == ["A line with more than 255 points was cut up"]


def test_colours():
    """It has its own paper, two blacks and a colour that's only for the grid."""
    colours = (0, 0, 0), (255, 255, 255), (250, 5, 5), (204, 187, 153)
    lines = [Line([(0, 0), (9, row)], Pen(colour=Colour(rgb=rgb))) for row, rgb in enumerate(colours)]
    records, notes = written(made(*lines))
    assert [record.pen for record in records] == [4, 0, 3, 4]
    assert "Something has another colour, because the paper does" in notes
    drawing = made(SLOPE)
    drawing.layers = {1: model.Layer(1, Colour(rgb=(0, 0, 255)))}
    assert written(drawing)[0][0].pen == 5


def test_its_own_pens_stay():
    drawing = oldcad.read(FINE / "PENS.cad")
    for item in drawing.objects:
        item.shapes[0].points[0] = (0, 0)
    assert [record.pen for record in written(drawing)[0]] == list(range(16))


def test_styles():
    dashes = (), (1, 3), (3, 2), (12, 3, 2, 3)
    lines = [Line([(0, 0), (99, row)], Pen(dashes=style, on_paper=True)) for row, style in enumerate(dashes)]
    assert [record.style for record in written(made(*lines))[0]] == [0, 1, 2, 4]


def test_wide_lines():
    thin, wide = Line([(0, 0), (100, 0)], Pen(width=0.5)), Line([(0, 50), (100, 50)], Pen(width=10))
    records, notes = written(made(thin, wide))
    assert records[0].points == thin.points
    assert {y for _, y in records[1].points} == {45, 55}
    assert notes == ["A wide line became a thin one", "A wide line became its edges"]


def test_groups():
    inner = model.Object(
        3, "group", children=[model.Object(4, "", shapes=[SLOPE]), model.Object(5, "", shapes=[SLOPE])]
    )
    drawing = made(SLOPE, SLOPE)
    drawing.objects.append(model.Object(9, "group", children=[model.Object(8, "", shapes=[SLOPE]), inner]))
    records, notes = written(drawing)
    assert [record.joined for record in records] == [False, False, True, True, False]
    assert notes == ["A group inside another one is part of that now"]


def test_a_symbol_is_a_group():
    symbol = model.Object(50, "symbol", shapes=[SLOPE, Line([(0, 5), (9, 0)], PEN)])
    drawing = made(SLOPE, Reference("", Place.at((100, 0)), 50), symbols=[symbol])
    records, notes = written(drawing)
    assert [(record.points[0], record.joined) for record in records] == [
        ((0, 0), False),
        ((100, 0), True),
        ((100, 5), False),
    ]
    assert notes == ["A copy of a symbol became loose shapes"]


def test_a_text_is_a_group_of_letters():
    records, notes = written(made(Text((10, 20), "Aé\nT", "Arial", 8, 4), SLOPE))
    assert [record.joined for record in records[:-1]] == [True, True, False]
    assert records[0].points == [(10, 20), (12, 28), (14, 20), (13.5, 22), (10.5, 22)]
    assert min(x for x, _ in records[1].points) == 10 + font.STEP
    assert "Some of the letters became the nearest ones that there are" in notes
    assert "A text became lines, as mCAD has no others" in notes


def test_the_letters_are_the_programs():
    """All but the few that it draws with a line too many, and the ones that it doesn't have."""
    letters = lettering.KNOWN[font.FONT].letters
    saved = [item.shapes[0] for item in oldcad.read(FINE / "FONT.cad").objects]
    for letter, line in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789", saved, strict=False):
        points = [*line.points, line.points[0]] if line.closed else line.points
        (ours,) = letters[letter]
        left, low = (min(values) for values in zip(*points, strict=True))
        start = [min(values) for values in zip(*ours, strict=True)]
        places = [((x - left) / 3.75587 + start[0], (y - low) / 4.62545 + start[1]) for x, y in points]
        assert ours == [near(place, abs=0.01) for place in places], letter
    assert set(map(chr, range(33, 127))) <= set(letters)


def test_marks_and_areas():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    records, notes = written(made(Marker("cross", [(1, 1)]), Area([square], Fill(Colour(rgb=(255, 0, 0)))), SLOPE))
    assert {"A mark for the screen was left out", "A filled area became lines"} == set(notes) & {
        "A mark for the screen was left out",
        "A filled area became lines",
    }
    # All of an area is one group.
    assert [record.joined for record in records[-2:]] == [False, False] and all(r.joined for r in records[:-2])


def test_a_point_of_its_own_stays():
    drawing = mcad.read(b"5 5\n*C 3\n\n0 0\n1 0\n*C 1\n\n")
    drawing.objects[1].shapes[0].points[0] = (0, 1)
    records, _ = written(drawing)
    assert [(record.points, record.pen) for record in records] == [([(5, 5)], 3), ([(0, 1), (1, 0)], 1)]


def test_a_drawing_without_a_width():
    """The program divides by it when it opens one, and stops."""
    records, notes = written(made(Line([(400, 200), (400, 600)], PEN)))
    assert records[0].points == [(400, 200), (400.4, 600)]
    assert notes == ["A line leans a little, as mCAD stops when it opens a drawing without any width"]
    assert written(made(Line([(400, 200), (400, 600)], PEN), SLOPE))[0][0].points[1] == (400, 600)
    records, _ = written(made(Line([(400, 200), (400, 200)], PEN)))
    assert records[0].points[1][0] > 400


def test_an_empty_drawing():
    data, notes = mcad.write(made())
    assert data == b""
    assert [note.text for note in notes] == ["mCAD can save an empty drawing, but it stops when it opens one"]


def test_limits():
    with pytest.raises(FormatError, match="too far away"):
        mcad.write(made(Line([(0, 0), (1e7, 0)], PEN)))
    many = [Line([(0, 0), (1, place)], PEN) for place in range(mcad.write.__globals__["MOST_RECORDS"] + 1)]
    with pytest.raises(FormatError, match="objects"):
        mcad.write(made(*many))
    _, notes = written(made(Line([(1e6, 1e6), (1e6 + 9, 1e6 + 9)], PEN)))
    assert notes == ["The program's numbers aren't exact enough for something so small or far away"]


def test_a_name_that_other_programs_use(tmp_path):
    drawing = made(SLOPE)
    with pytest.raises(FormatError):
        oldcad.write(drawing, tmp_path / "out.cad")
    assert [note.text for note in oldcad.write(drawing, tmp_path / "out.cad", format="mcad")] == [NO_UNIT]
    assert oldcad.read(tmp_path / "out.cad").program == "mCAD"


@pytest.mark.parametrize("folder", ["deltacad", "claris-cad", "justcad", "minicad-mac-1", "draftchoice", "introcad"])
def test_drawings_from_other_programs(folder):
    done = 0
    for path in [path for path in sorted((DATA / folder).iterdir()) if path.is_file()][:40]:
        if oldcad.identify(path.read_bytes()):
            drawing = oldcad.read(path, tolerant=True)
            data, _ = mcad.write(drawing)
            records = Document.parse(data).records
            assert all(0 < len(record.points) <= 255 and 0 <= record.pen < 16 for record in records)
            assert not records or not records[-1].joined
            done += 1
    assert done


def test_the_original_is_left_alone():
    drawing = oldcad.read(OURS / "vane" / "VANE.cad")
    written(replace(drawing, objects=drawing.objects[1:]))
    assert drawing == oldcad.read(OURS / "vane" / "VANE.cad")
