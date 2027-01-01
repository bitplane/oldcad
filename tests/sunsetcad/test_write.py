"""Drawings that oldcad made or changed, saved for SunsetCAD. The program opened the ones in `written` and saved them."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import sunsetcad
from oldcad.formats.sunsetcad import document as raw
from oldcad.formats.sunsetcad import tables
from oldcad.formats.sunsetcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared import raster

MINE = Path(__file__).parents[1] / "data" / "sunsetcad"
BLACK, WHITE, RED, GREEN = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 128, 0)))
INK = Pen(colour=BLACK)
SANS, SERIF = "Liberation Sans", "Liberation Serif"
SQUARE = [(10, 10), (60, 10), (60, 50), (10, 50)]
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, layers={1: model.Layer(1, BLACK, "Parts")}, **more)


def written(drawing):
    data, notes = sunsetcad.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def read(name):
    return oldcad.read(MINE / f"{name}.SSD")


def one_of_each():
    yield Line([(5, 5), (285, 5), (285, 200), (5, 200)], INK, True)
    for row, (dots, colour) in enumerate(zip(tables.DASHES, (BLACK, RED, GREEN, BLACK, RED), strict=True)):
        yield Line([(10, 190 - 6 * row), (80, 190 - 6 * row)], Pen(dots=dots, colour=colour))
    for row, rgb in enumerate(tables.PALETTE[:15]):
        yield Line([(10, 155 - 3 * row), (80, 155 - 3 * row)], Pen(colour=Colour(rgb=rgb)))
    yield Arc((110, 170), 15, 0, math.tau, INK)
    yield Arc((150, 170), 15, 0, math.pi / 2, INK)
    yield Arc((190, 170), 15, math.pi / 2, 0, Pen(dots=(18, 6), colour=RED))
    yield Arc((230, 170), 15, math.radians(300), math.radians(390), INK)
    yield Area([Arc((110, 170), 5, 0, math.tau, INK)], Fill(RED))
    yield Area([[(130, 120), (160, 120), (160, 140), (130, 140)]], Fill(GREEN), INK)
    yield Ellipse((200, 130), (25, 12), 0.4, 0, math.tau, INK)
    yield Bezier([(240, 120), (250, 150), (260, 90), (275, 140)], INK)
    for row, align in enumerate(("left", "centre", "right")):
        yield Text((50, 95 - 10 * row), f"{align} Ag", "Arial", 5, 4, align=align, pen=INK)
    yield Text((90, 95), "Bold", "Arial", 5, 4, bold=True, pen=INK)
    yield Text((90, 85), "Slanted", "Times New Roman", 5, 4, slant=0.21, pen=INK)
    yield Text((90, 75), "Under", "Courier New", 5, 3, underlined=True, pen=Pen(colour=RED))
    for turn in range(8):
        yield Text((180, 70), f"   turn {45 * turn}", SANS, 4, 3, turn * math.pi / 4, pen=INK)
    spacing = 1 / tables.letters_of(SERIF).capital
    yield Text((10, 50), "Two lines\nof text", SERIF, 5, 4, line_spacing=spacing, pen=INK)
    yield Text((60, 50), "Three\nlines\napart", SANS, 5, 4, line_spacing=2.4, pen=INK)
    yield Text((230, 60), "50 ± 0.5°", SANS, 5, 4, length=40, pen=INK)
    yield Line([(230, 58), (270, 58)], INK)
    yield Marker("point", [(240, 40), (250, 40)])


def house():
    return made(
        Line([(0, 0), (9000, 0), (9000, 6000), (0, 6000)], INK, True),
        Arc((3000, 0), 900, 0, math.pi / 2, INK),
        Text((4500, 3000), "9.0 x 6.0 m", SANS, 300, 250, align="centre", pen=INK),
    )


def feet():
    edge = Line([(-10, -5), (20, -5), (20, 15), (-10, 15)], INK, True)
    return made(edge, Text((0, 0), "30 x 20 ft", SANS, 1, 0.8, pen=INK), unit="ft")


def changed_board():
    drawing = read("DRAINBRD")
    circle = next(item for item in drawing.objects if item.word == "circle")
    circle.shapes = [replace(circle.shapes[0], radius=circle.shapes[0].radius * 1.6)]
    line = Line([(2, 2), (9, 6.5)], Pen(colour=RED, dots=(3, 3)))
    drawing.objects.append(model.Object(900, "line", 0, 1, shapes=[line]))
    return drawing


SAVED = {"ALL": lambda: made(*one_of_each()), "HOUSE": house, "FEET": feet, "EDITED": changed_board}


@pytest.mark.parametrize(("name", "make"), SAVED.items())
def test_the_program_saved_the_same(name, make):
    """It only puts its own memory handles in."""
    ours, theirs = written(make())[0], Document.parse((MINE / "written" / f"{name}.SSD").read_bytes())
    assert (ours.header, ours.fonts, ours.page) == (theirs.header, theirs.fonts, theirs.page)
    assert (ours.groups.places, ours.strings.places) == (theirs.groups.places, theirs.strings.places)
    assert [block.items for block in ours.strings.blocks] == [block.items for block in theirs.strings.blocks]
    pairs = list(zip(ours.records, theirs.records, strict=True))
    for one, other in pairs:
        assert (one.kind, one.group, one.layer, one.style) == (other.kind, other.group, other.layer, other.style)
        # Sums can come out a little different on another computer.
        assert one.numbers[:7] == near(other.numbers[:7], rel=1e-5, abs=1e-5)


def test_only_what_changed_is_written_again():
    drawing = read("DRAINBRD")
    old = list(drawing.source.records)
    text = next(item for item in drawing.objects if item.word == "text")
    text.shapes = [replace(text.shapes[0], text="Other words")]
    new, notes = written(drawing)
    assert not notes and new.header == drawing.source.header and new.page == drawing.source.page
    assert new.fonts.names[:9] == drawing.source.fonts.names[:9]
    after = {record.numbers[:5] for record in new.records}
    assert [record.kind for record in old if record.numbers[:5] not in after] in ([raw.TEXT, raw.WORDS], [raw.WORDS])
    assert b"Other words\0" in new.strings.blocks[0].items


@pytest.mark.parametrize("name", ["TEXT", "PGENTRY", "METRIC", "MOUSELN", "fine/TTHREE", "fine/TSTRIKE", "POINT"])
def test_the_same_from_nothing(name):
    """Without the file that it came from, it's still the same drawing."""
    drawing = read(name)
    again = sunsetcad.read(sunsetcad.write(replace(drawing, source=None))[0])
    assert (again.unit, again.sheet, again.views) == (drawing.unit, drawing.sheet, drawing.views)
    ours, theirs = (raster.draw(one, (400, 400))[0].convert("L") for one in (drawing, again))
    assert sum(abs(a - b) > 90 for a, b in zip(ours.tobytes(), theirs.tobytes(), strict=True)) < 5


def test_white_on_black_still_shows():
    line = Line([(10, 10), (90, 60)], Pen(colour=WHITE))
    new, notes = written(made(line, paper=(0, 0, 0)))
    (record,) = new.records
    assert new.header.colours[record.layer] == 0 and any("another colour" in note for note in notes)
    picture = raster.draw(sunsetcad.read(new.to_bytes()), (300, 300))[0].convert("L")
    assert picture.getextrema()[0] < 50


@pytest.mark.parametrize("shape", [Line(SQUARE, Pen(), True), Line(SQUARE[:2], Pen(width=3)), Area([SQUARE], Fill())])
@pytest.mark.parametrize("paper", [(0, 0, 0), (255, 255, 255)])
def test_something_always_shows(shape, paper):
    drawing = made(shape, paper=paper)
    drawing.layers = {1: model.Layer(1, WHITE if paper == (0, 0, 0) else BLACK)}
    again = sunsetcad.read(sunsetcad.write(drawing)[0])
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[0] < 100


def test_points_and_discs():
    new, _ = written(made(Area([Arc((50, 50), 5, 0, math.tau, INK)], Fill(RED)), Marker("point", [(20, 20)])))
    disc, point = new.records
    assert (disc.kind, disc.numbers[:7]) == (raw.POINT, near((45, 45, 55, 55, 50, 50, 5)))
    assert point.kind == raw.POINT and 0 < point.numbers[6] < 1


def test_styles_are_split_over_layers():
    new, notes = written(made(*(Line([(0, y), (9, y)], Pen(dots=dots)) for y, dots in enumerate(tables.DASHES))))
    assert [new.header.styles[record.layer] for record in new.records] == list(range(raw.STYLES))
    assert len({record.layer for record in new.records}) == raw.STYLES
    assert any("line style" in note for note in notes)


def test_scales_and_papers():
    page = written(house())[0].page
    assert (page.scale, page.paper, page.unit) == (50, 5, raw.MILLIMETRES)
    page = written(feet())[0].page
    assert (page.paper, page.unit, page.scale) == (0, raw.INCHES, 50)
    small = written(made(Line([(0, 0), (5, 5)], INK)))[0].page
    assert (small.scale, small.origin) == (1, (0, 0))


def test_many_lines_and_texts():
    lines = [
        Line([(x, y), (x + 3, y + 3), (x + 5, y), (x + 1, y), (x, y + 2)], INK)
        for x in range(0, 280, 7)
        for y in range(0, 200, 5)
    ]
    texts = [Text((5, 5 + number % 190), f"Text {number:04} of many", SANS, 2, 2, pen=INK) for number in range(1400)]
    new, notes = written(made(*lines, *texts))
    assert len(new.blocks) > 4 and all(len(block.items) <= raw.MOST_RECORDS for block in new.blocks)
    assert all(block.items[0].kind != raw.WORDS for block in new.blocks)
    assert {
        "Some lines aren't in a group, as there are too many",
        "SunsetCAD has no room for some of the texts",
    } == set(notes)
    with pytest.raises(FormatError):
        written(made(Line([(number % 200, number % 7) for number in range(70000)], INK)))


def test_an_empty_drawing():
    new, notes = written(made())
    assert not list(new.records) and not notes and sunsetcad.read(new.to_bytes()).objects == []
