"""What the reader makes of drawings that ST CAD saved, against the numbers they were drawn with."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad import FormatError
from oldcad.formats import stcad
from oldcad.model.shapes import Arc, Ellipse, Line, Marker, Text

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "st-cad-kidron"
FILES = sorted(MINE.rglob("*.cad"))
END = "\0\r\n0\r\n0\r\n\r\n0\r\n0\r\n"
LINE = "L\r\n100\r\n100\r\n\r\n200\r\n100\r\n"


def shapes(name):
    return [shape for item in oldcad.read(MINE / f"{name}.cad").objects for shape in item.shapes]


def test_every_kind():
    line, on, frame, circle, oval, arc, point, text = shapes("kinds")
    assert isinstance(line, Line) and line.points == [(40, -330), (140, -360)]
    assert on.points == [(140, -360), (170, -320)]
    assert frame.closed and frame.points == [(220, -310), (300, -310), (300, -365), (220, -365)]
    assert isinstance(circle, Arc) and (circle.centre, circle.radius) == ((100, -100), 40)
    assert isinstance(oval, Ellipse) and (oval.centre, oval.radii) == ((300, -120), (60, 30))
    assert (arc.centre, arc.radii, arc.start, arc.end) == ((120, -250), (50, 40), 0, math.pi)
    assert isinstance(point, Marker) and point.points == [(420, -250)]
    assert isinstance(text, Text) and (text.text, text.length) == ("Oak 45 mm", 72)


@pytest.mark.parametrize(
    ("name", "kinds", "notes"),
    [
        ("empty", [], 0),
        ("undone", ["line", "line"], 1),
        ("fine/undo1", [], 1),
        ("fine/again", ["line"], 0),
        ("fine/midempty", ["line", "line"], 0),
        ("fine/loadover", ["line"], 1),
        ("fine/undonew", ["line", "frame"], 0),
        ("fine/arc1", ["arc"], 1),
    ],
)
def test_what_is_in_the_drawing(name, kinds, notes):
    drawing = oldcad.read(MINE / f"{name}.cad")
    assert [item.word for item in drawing.objects] == kinds
    assert len(drawing.notes) == notes


@pytest.mark.parametrize(
    ("name", "start"),
    [("kfirst", (0, 0)), ("kundo", (200, -200)), ("kreset", (200, -100)), ("kload", (200, -100))],
)
def test_a_line_on_starts_where_it_says(name, start):
    """That's often not where anything in the file ends."""
    assert shapes(f"fine/{name}")[-1].points[0] == start


@pytest.mark.parametrize(
    ("name", "said"),
    [("text10", "ABCDEFGHIJ"), ("textsp", "  a  b "), ("textum", "äöü ÄÖÜ §")],
)
def test_letters(name, said):
    assert shapes(f"fine/{name}")[0].text == said


def test_only_its_own_files():
    """It has no header, and other programs use the same ending."""
    assert all(oldcad.identify(path) == [oldcad.FORMATS["stcad"]] for path in FILES)
    others = [path for path in DATA.rglob("*") if path.suffix.lower() in (".cad", ".txt", ".asc", ".dxf", ".drw")]
    others = [path for path in others if MINE not in path.parents]
    assert len(others) > 20
    assert not [path for path in others if stcad.accepts(path.read_bytes())]


@pytest.mark.parametrize(
    "text", ["", "L\r\n", LINE.replace("\r", ""), LINE.replace("L", "Q"), LINE.replace("200", "x")]
)
def test_not_a_drawing(text):
    assert not stcad.accepts(text.encode())
    with pytest.raises(FormatError):
        stcad.read(text.encode(), tolerant=True)


def test_cut_short():
    """The program does that itself, when there are more than 800 things. Then the last one is part of the drawing."""
    data = (LINE * 3)[:-10].encode()
    with pytest.raises(FormatError):
        stcad.read(data)
    drawing = stcad.read(data, tolerant=True)
    assert len(drawing.objects) == 2 and drawing.problem
    assert stcad.write(drawing) == (data, [])


@pytest.mark.parametrize("number", ["40000", "99999", "+50", "", "9" * 5000])
def test_numbers_that_the_program_refuses(number):
    data = (LINE + LINE.replace("200", number) + END).encode()
    assert len(stcad.read(data, tolerant=True).objects) == 1


def test_written_by_hand():
    """The program takes all of these: spaces, parts of a dot, a long text, and more after the end."""
    text = "X\r\n 50.7 \r\n-60\r\n" + "A" * 20 + "\r\n0\r\n0\r\n"
    data = (text + END + "\x1a").encode()
    drawing = stcad.read(data)
    (shape,) = drawing.objects[0].shapes
    assert shape.text == "A" * 10 and shape.position[0] == 50 and len(drawing.notes) == 1
    assert stcad.write(drawing) == (data, [])
