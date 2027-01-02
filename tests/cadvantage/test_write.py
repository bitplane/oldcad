"""Drawings that oldcad made or changed, saved for CAD Vantage. The program opened the ones in `written` and saved them again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadvantage, dxf
from oldcad.formats.cadvantage import document as raw
from oldcad.formats.cadvantage import tables
from oldcad.formats.cadvantage.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Marker, Pen, Place, Text
from oldcad.shared import raster, typefaces
from oldcad.shared.ruling import ruled

MINE = Path(__file__).parents[1] / "data" / "cad-vantage"
BLACK, WHITE, RED, BLUE = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 0, 255)))
INK = Pen(colour=BLACK)
VIEW = slice(38, 70)
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, layers={1: model.Layer(1, BLACK)}, **more)


def written(drawing):
    data, notes = cadvantage.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def read(name):
    return oldcad.read(MINE / f"{name}.dwg")


def one_of_each():
    fonts = ("Arial", "Arial Bold", "Times New Roman", "Times New Roman Bold", "Courier New", "Symbol", "Wingdings")
    fonts += "Roman", "Script", "Modern", "Papyrus"
    yield Line([(0, 0), (270, 0), (270, 190), (0, 190)], INK, True)
    for row, dots in enumerate(tables.DASHES):
        yield Line([(10, 180 - 8 * row), (80, 180 - 8 * row)], Pen(dots=dots, colour=BLACK))
    for row, width in enumerate((1, 3, 6)):
        yield Line([(10, 130 - 10 * row), (80, 130 - 10 * row)], Pen(width=width, colour=RED))
    yield Line([(10, 95), (80, 95)], Pen(4, colour=BLUE))
    yield Arc((110, 160), 20, 0, math.tau, INK)
    yield Arc((160, 160), 20, 0, math.pi / 2, Pen(width=2, colour=BLUE))
    yield Arc((160, 160), 12, math.pi, math.pi / 2, INK)
    yield Ellipse((220, 160), (30, 15), 0.3, 0, math.tau, Pen(colour=RED))
    yield Bezier([(100, 100), (120, 140), (150, 60), (170, 100)], INK)
    yield Area([[(190, 90), (250, 90), (220, 130)]], Fill(RED), INK)
    yield Area([Arc((220, 100), 6, 0, math.tau, INK)], Fill(BLUE))
    yield Line([(100, 80), (100, 80)], INK)
    yield Line([(110, 80), (110, 80)], Pen(width=5, colour=BLACK))
    yield Marker("point", [(120, 80)])
    for row, font in enumerate(fonts):
        place, slant = (10 if row < 6 else 100, 70 - 11 * (row % 6)), typefaces.SLANT if row == 3 else 0
        looks = {"bold": font.endswith(" Bold"), "underlined": not row, "pen": INK}
        yield Text(place, f"Text {font} é", font.removesuffix(" Bold"), 5, 4, 0, slant, **looks)
    for angle in (30, 90, 200):
        yield Text((220, 40), f"{angle} deg", "Arial", 4, 3, math.radians(angle), pen=INK)
    for row, align in enumerate(("left", "centre", "right")):
        yield Text((220, 12 - 4 * row), f"align {align}", "Arial", 2.5, 2, align=align, pen=INK)


def changed_compass():
    drawing = read("compass")
    for item in drawing.objects:
        if item.word == "text":
            item.shapes = [replace(item.shapes[0], pen=Pen(colour=RED))]
    drawing.objects[3].shapes = [Line([(5, 5), (30, 5)], Pen(width=2, colour=BLUE, round=True))]
    drawing.objects.append(model.Object(999, "point", 1, shapes=[Arc((10, 20), 3, 0, math.tau, INK)]))
    return drawing


def letters_of_lines():
    for place, angle in enumerate((0, 30, 60, 90, 135, 180, 225, 270, 300)):
        x, y, turn = 40 + 60 * (place % 5), 100 - 60 * (place // 5), math.radians(angle)
        yield Text((x, y), "ABC", ("Roman", "Modern", "Script")[place % 3], 8, 6, turn, pen=INK)
        yield Line([(x, y), (x + 40 * math.cos(turn), y + 40 * math.sin(turn))], Pen(colour=RED))


SAVED = {
    "ALL": lambda: made(*one_of_each()),
    "COMPASS2": changed_compass,
    "LINES": lambda: made(*letters_of_lines()),
}


@pytest.mark.parametrize(("name", "make"), SAVED.items())
def test_the_program_saved_the_same(name, make):
    """It only fits the view to its window."""
    data, _ = cadvantage.write(make())
    theirs = (MINE / "written" / f"{name}.dwg").read_bytes()
    assert data[: VIEW.start] == theirs[: VIEW.start]
    # Sums can come out a little different on another computer.
    ours, theirs = Document.parse(data), Document.parse(theirs)
    assert ours.fonts == theirs.fonts and len(ours.elements) == len(theirs.elements)
    for one, other in zip(ours.elements, theirs.elements, strict=True):
        assert (one.kind, one.colour, one.text) == (other.kind, other.colour, other.text)
        assert (one.x, one.y, *one.values) == near((other.x, other.y, *other.values), abs=1e-9)


def test_an_empty_drawing():
    data, notes = cadvantage.write(made())
    assert len(data) == 120 and not notes
    assert data[:62] == (MINE / "01-empty.dwg").read_bytes()[:30] + data[30:62]


def test_only_what_changed_is_written_again():
    drawing = read("08-fonts")
    drawing.objects[3].shapes = [replace(drawing.objects[3].shapes[0], text="Other words")]
    old, (new, notes) = Document.parse((MINE / "08-fonts.dwg").read_bytes()), written(drawing)
    assert not notes and new.fonts == old.fonts and new.header == old.header
    assert [one == other for one, other in zip(old.elements, new.elements, strict=True)].count(False) == 1
    assert new.elements[3] == replace(old.elements[3], text=b"Other words\0", values=(*old.elements[3].values[:-1], 12))


def test_a_moved_text_without_a_font_still_has_none():
    drawing = read("fine/fnt2")
    shape = drawing.objects[1].shapes[0]
    drawing.objects[1].shapes = [replace(shape, position=(shape.position[0] + 5, shape.position[1] - 3))]
    element = written(drawing)[0].elements[1]
    assert (element.x, element.y, element.values[0]) == (near(25), near(17), raw.NO_FONT)


def test_points_stay_points():
    drawing = read("05-points")
    old = [element.values for element in drawing.source.elements]
    for item in drawing.objects:
        item.place = Place.at((10, 20))
    new, _ = written(drawing)
    assert {element.kind for element in new.elements} == {raw.POINT}
    assert [element.values for element in new.elements] == [near(values) for values in old]
    assert new.elements[0].x == near(drawing.source.elements[0].x + 10)


def test_another_scale_keeps_the_size_of_the_texts():
    drawing = read("09-scale-50")
    before = drawing.objects[0].shapes[0].height
    drawing.layers[1] = replace(drawing.layers[1], scale=drawing.layers[1].scale / 2)
    data, _ = cadvantage.write(drawing)
    again = cadvantage.read(data)
    assert again.source.header.scale == near(25)
    assert again.objects[0].shapes[0].height == near(before)


def test_white_on_black_still_shows():
    new, notes = written(made(Line([(0, 0), (10, 10)], Pen(colour=WHITE)), paper=(0, 0, 0)))
    assert [element.colour for element in new.elements] == [0]
    assert any("paper" in note for note in notes)


@pytest.mark.parametrize("paper", [(0, 0, 0), (255, 255, 255)])
@pytest.mark.parametrize("fill", [Fill(RED), Fill(RED, rules=ruled(((0.5, 3),))), Fill(RED, cover=0.5)])
def test_areas_show(paper, fill):
    drawing = made(Area([[(0, 0), (50, 0), (50, 40)]], fill), paper=paper)
    again = cadvantage.read(cadvantage.write(drawing)[0])
    picture = raster.draw(again, (100, 100))[0]
    assert picture.getpixel((70, 60))[1] < 255 or picture.convert("L").getextrema()[0] < 255


def test_a_solid_area_has_no_gaps():
    data, _ = cadvantage.write(made(Area([[(0, 0), (100, 0), (100, 80), (0, 80)]], Fill(RED))))
    picture, _ = raster.draw(cadvantage.read(data), (400, 400))
    inside = picture.crop((40, 40, picture.width - 40, picture.height - 40))
    assert inside.getextrema() == ((255, 255), (0, 0), (0, 0))


def test_every_layer_keeps_its_colour():
    drawing = made(Line([(0, 0), (9, 0)], Pen()), Line([(0, 5), (9, 5)], Pen()))
    drawing.objects[1].layer = 2
    drawing.layers = {1: model.Layer(1, RED, "one"), 2: model.Layer(2, BLUE, "two")}
    assert [element.colour for element in written(drawing)[0].elements] == [0xFF, 0xFF0000]


def test_nothing_has_no_size():
    """The program refuses lines and circles like that, so they're small filled circles."""
    shapes = Line([(1, 1), (1, 1)], INK), Arc((5, 5), 0, 0, math.tau, INK), Arc((5, 5), 2, 1, 1, INK)
    for element in written(made(*shapes))[0].elements:
        assert element.kind == raw.CIRCLE
        _, width, radius = element.values
        assert radius > 0 and width == near(2 * radius)


def test_long_texts_are_cut_up():
    new, notes = written(made(Text((0, 0), "abcdefghi " * 30, "Arial", 5, 4, pen=INK)))
    assert b"".join(element.text[:-1] for element in new.elements) == b"abcdefghi " * 30
    assert all(len(element.text) <= 128 for element in new.elements) and notes


def test_letters_of_lines_follow_their_line():
    """Windows turns them by quarters, unless the orientation takes the angle away."""
    data, _ = cadvantage.write(made(Text((0, 0), "ABC", "Roman", 5, 4, 2, pen=INK)))
    (item,) = cadvantage.read(data).objects
    assert item.shapes[0].angle == near(2) and item.drawn is None
    assert item.shapes[0].position == near((0, 0), abs=1e-9)


def test_a_size_comes_back():
    text = Text((3, 4), "Hello", "Times New Roman", 5, 4, 1, align="right", bold=True, pen=INK)
    data, _ = cadvantage.write(made(text))
    (again,) = cadvantage.read(data).objects[0].shapes
    assert (again.font, again.bold, again.align, again.text) == (text.font, True, text.align, text.text)
    assert (again.position, again.height, again.angle) == (near((3, 4)), near(5), near(1))


def test_too_much():
    lines = [Line([(x, 0), (x, 1)], INK) for x in range(50001)]
    with pytest.raises(FormatError, match="50000"):
        cadvantage.write(made(*lines))


def test_by_way_of_dxf():
    """Another program's lines and circles come out with the same numbers."""
    drawing = read("fine/sel0")
    again = dxf.read(dxf.write(drawing)[0])
    new, _ = written(again)
    assert [element.kind for element in new.elements].count(raw.ARC) == 1
    assert any(element.kind == raw.CIRCLE and element.values[2] == near(10) for element in new.elements)


def test_its_name_has_to_be_given():
    """AutoCAD and others have .dwg files too."""
    with pytest.raises(FormatError, match="cadvantage"):
        oldcad.writer("plan.dwg")
    assert oldcad.writer("plan.dwg", "cadvantage") is oldcad.FORMATS["cadvantage"]
