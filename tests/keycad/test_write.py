"""Drawings written for Key CAD Complete, which opened them in its own window and saved some again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import keycad
from oldcad.formats.keycad import letters, tables
from oldcad.formats.keycad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import raster
from oldcad.shared.ruling import pairs
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "keycad"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix in (".KCF", ".LIB"))
WRITTEN = OURS / "written"  # ours, saved again by the program
# Their second font is one that somebody has to load, so they are written in the first one, which is wider.
SECOND = "DIAL", "TEXTF2"
WHITE = Colour(number=None, rgb=(255, 255, 255))
SQUARE = [(0, 0), (4, 0), (4, 4), (0, 4)]


def made(*shapes, unit="ft", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = keycad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["keycad"]]
    return keycad.read(data), [note.text for note in notes]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def seen(drawing):
    """Everything in a drawing as it's drawn, without what it was made from."""
    for item in drawing.everything():
        item.source = None
    return [(item.layer, item.shapes) for item in drawing.everything() if item.word != "sheet"]


def picture(drawing):
    return raster.draw(drawing, (400, 400))[0]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_nothing_changes_by_itself(path):
    data = path.read_bytes()
    assert keycad.write(oldcad.read(path)) == (data, [])


@pytest.mark.parametrize(
    "path", [path for path in FILES if path.suffix == ".KCF" and path.stem not in SECOND], ids=lambda path: path.stem
)
def test_written_from_the_shapes_alone(path):
    drawing = forgotten(path)
    after, _ = written(drawing)
    before = oldcad.read(path)
    one, other = (edges(drawing) for drawing in (before, after))
    assert one == pytest.approx(other, abs=1e-4, rel=1e-4)


def edges(drawing):
    """The edges of everything that's in a drawing but its sheet."""
    drawing.objects = [item for item in drawing.objects if item.word != "sheet"]
    if not any(item.shapes for item in drawing.objects):
        return []
    return raster.frame(drawing).box


def test_a_change_leaves_the_rest_alone():
    path = OURS / "fine" / "EVERY.KCF"
    before, drawing = Document.parse(path.read_bytes()), oldcad.read(path)
    place, item = next((place, item) for place, item in enumerate(drawing.objects) if item.word == "arc")
    item.shapes = [replace(item.shapes[0], radius=item.shapes[0].radius * 2)]
    data, notes = keycad.write(drawing)
    after = Document.parse(data)
    assert not notes
    assert [record.data for record in after.settings] == [record.data for record in before.settings]
    changed = [
        number
        for number, pair in enumerate(zip(before.objects, after.objects, strict=True))
        if pair[0].data != pair[1].data
    ]
    assert changed == [place]
    assert keycad.read(data).objects[place].shapes[0].radius == pytest.approx(item.shapes[0].radius)


def test_a_white_line_from_black_paper():
    drawing = made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), unit="mm", paper=(0, 0, 0))
    after, _ = written(drawing)
    line = after.objects[-1].shapes[0]
    assert after.layers[after.objects[-1].layer].colour.rgb != tables.PAPER
    assert line.points == [(0, 0), pytest.approx((0.1, 0.05))]
    assert len(picture(after).convert("RGB").getcolors(100000)) > 1


def test_shapes():
    after, notes = written(
        made(
            Arc((2, 2), 1, 0.3, 4, Pen()),
            Ellipse((5, 5), (2, 1), 0.5, 0, math.tau, Pen(3)),
            Area([SQUARE, [(1, 1), (2, 1), (2, 2)]], Fill()),
            Text((1, 2), "Café 12°", "x", 0.5, 0.4, 0.2, align="left"),
        )
    )
    shapes = [item.shapes[0] for item in after.objects if item.word != "sheet"]
    assert [type(shape) for shape in shapes][:2] == [Arc, Ellipse]
    assert shapes[0].radius == pytest.approx(0.3048)
    assert shapes[1].pen.weight == 3
    assert any(isinstance(shape, Area) for shape in shapes)
    assert shapes[-1].text == "Café 12°" and shapes[-1].angle == pytest.approx(0.2)
    assert shapes[-1].font != letters.SECOND  # which the program doesn't show until somebody loads it
    assert notes is not None


def test_symbols():
    symbol = model.Object(
        50, "symbol", name="CROSS", children=[model.Object(51, "", None, shapes=[Line(SQUARE, Pen())])]
    )
    drawing = made(Reference("CROSS", Place.at((3, 1), (-1, 1), 0), 50), symbols=[symbol])
    after, _ = written(drawing)
    ((name, children),) = ((symbol.name, symbol.children) for symbol in after.symbols)
    assert name == "CROSS" and len(children) == 1
    use = after.objects[-1].shapes[0]
    assert isinstance(use, Reference) and use.place.mirrored


def test_layers():
    layers = {
        number: model.Layer(number, Colour(None, tables.COLOURS[number % 15 + 1]), f"L{number}")
        for number in range(1, 121)
    }
    lines = [model.Object(n, "", n, shapes=[Line([(n, 0), (n, 9)], Pen())]) for n in layers]
    after, _ = written(model.Drawing("test", lines, "m", layers=layers))
    assert len(after.layers) == 120 and after.layers[120].name == "L120"
    assert {item.layer for item in after.objects} >= set(range(1, 121))


def test_patterns_that_it_shows_white_become_hatches():
    after, notes = written(made(Area([SQUARE], Fill(cover=0.5), None)))
    assert pairs(after.objects[-1].shapes[0].fill)
    assert "A pattern became a hatch, as they can only have black behind them" in notes


def test_a_hatch_needs_a_line_around_it():
    """In the program an area with a hatch and no line was empty."""
    after, notes = written(made(Area([SQUARE], tables.HATCHES[69])))
    assert pairs(after.objects[-1].shapes[0].fill) and after.objects[-1].shapes[0].pen
    assert "A hatched area got a line around it, because the hatch is drawn with the same pen" in notes


def test_too_far_away():
    with pytest.raises(FormatError):
        keycad.write(made(Line([(0, 0), (1e30, 0)], Pen())))


@pytest.mark.parametrize(
    "name", ["draftchoice/wagon.dch", "draftchoice/testsheet.dch", "turbocad-4/workshop.tcw", "home-plan-pro/cabin.pln"]
)
def test_other_programs_drawings(name):
    after, _ = written(oldcad.read(DATA / name))
    assert not after.notes and not after.problem
    colours = picture(after).convert("RGB").getcolors(1000000)
    assert len(colours) > 3


def _said(item):
    return " ".join(part.text for part in item.drawn or () if isinstance(part, Text))


@pytest.mark.parametrize(("name", "origin"), [("SHED", "draftchoice/shed.dch"), ("HALL", "student-cad2/hall.zei")])
def test_what_the_program_saved_again(name, origin):
    """It wrote the same shapes back that it had read from our file, whose dimensions in millimetres were still lines."""
    drawing = oldcad.read(DATA / origin)
    for item in drawing.everything():
        if any(isinstance(shape, Dimension) and "MM" in _said(item) for shape in item.shapes):
            item.shapes, item.drawn = item.drawn, None
    ours, _ = written(drawing)
    theirs = oldcad.read(WRITTEN / f"{name}.KCF")
    assert not theirs.notes
    assert seen(theirs) == seen(ours)


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    """It has none for circles, and always works out what to write."""
    data, notes = keycad.write(sheet(drawn=drawn))
    assert [text for _, text in found(keycad.read(data))] == ["100 MM", "80 MM", "100 MM", "85.2925 MM", "60.2551"]
    assert "A dimension became lines and text" in [note.text for note in notes]
