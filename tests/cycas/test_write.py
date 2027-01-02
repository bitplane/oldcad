"""Drawings for CYCAS that oldcad made or changed. The ones in the data were opened and saved by the program."""

import math
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats import cycas
from oldcad.formats.cycas.document import Document
from oldcad.model import buildings
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Fill, Line, Pen, Text, named
from oldcad.model.solids import Mesh
from tests.hatching import hatched, hatches

OURS = Path(__file__).parents[1] / "data" / "cycas"
RED, BLACK = Colour(rgb=(200, 0, 0)), Colour(rgb=(0, 0, 0))
PEN = Pen(width=0.35, on_paper=True, colour=RED)
SQUARE = [(0, 0), (2, 0), (2, 2), (0, 2)]
near = pytest.approx


def made(*found, layer=0, **settings):
    settings = {"unit": "m", "layers": {0: Layer(0, BLACK, "Plan", scale=100)}} | settings
    return Drawing("test", [Object(n, "thing", layer, shapes=[one]) for n, one in enumerate(found, 1)], **settings)


def again(original):
    data, notes = cycas.write(original)
    return cycas.read(data), [note.about for note in notes]


def shapes(new, kind=object):
    return [shape for item in new.objects for shape in item.shapes if isinstance(shape, kind)]


@pytest.mark.parametrize("name", ["KINDS", "HOUSE", "ADDED"])
def test_the_program_keeps_what_was_written(name):
    def values(path):
        document = Document.parse((OURS / "written" / path).read_bytes())
        return Counter((chunk.tag, repr(chunk.values)) for chunk in document.elements)

    assert values(name) == values(f"{name}-kept")


def test_shapes_come_back():
    dashed = replace(PEN, dashes=(4, 2))
    found = [
        Line([(0, 0), (4, 3)], dashed),
        Arc((5, 5), 2, 1, 2, PEN),
        Ellipse((9, 9), (3, 1), 0.5, 0, math.tau, PEN),
        Bezier([(0, 0), (1, 2), (2, -2), (3, 0)], PEN),
        Text((1, 1), "Größe", "RundProp", 3.5, 1.75, 0.3, on_paper=True, pen=PEN),
        Area([SQUARE], Fill(RED)),
        hatched([SQUARE], 0.25, 0.5, PEN),
    ]
    new, notes = again(made(*found))
    assert not notes
    line, arc, ellipse, curve, text, area, hatch = shapes(new)
    assert line.points == [(0, 0), (4, 3)] and line.pen.dashes == near((4, 2)) and line.pen.width == near(0.35)
    assert (arc.centre, arc.radius) == ((5, 5), 2) and (arc.start, arc.end) == near((1, 2))
    assert ellipse.radii == near((3, 1)) and ellipse.angle == near(0.5) and curve.points == found[3].points
    assert (text.text, text.height, text.angle) == ("Größe", near(3.5), near(0.3))
    (hatch,) = hatches([hatch])
    assert area.fill.colour.rgb == RED.rgb and (hatch.spacing, hatch.angle) == near((0.25, 0.5))


def test_walls_rooms_and_dimensions_are_its_own():
    holes = [buildings.Opening("door", 1, 1.01, 2.01), buildings.Opening("window", 3, 1, 1.2, 0.9)]
    wall = buildings.wall(1, buildings.Wall((0, 0), (5, 0), 0.3, 2.5, holes), PEN, None, layer=0)
    room = buildings.room(2, buildings.Room("Hall", SQUARE), 0.25, PEN, layer=0)
    size = Dimension(
        "linear", named(("first", "second", "line", "line end"), [(0, 0), (5, 0), (0, -1), (5, -1)]), pen=PEN
    )
    original = made()
    original.objects = [wall, room, Object(3, "dimension", 0, shapes=[size])]
    new, _ = again(original)
    assert [item.word for item in new.objects] == ["wall", "room", "text", "dimension"]
    found = new.objects[0].trade
    assert (found.start, found.end, found.height) == ((0, 0), (5, 0), 2.5)
    assert [(hole.kind, hole.along) for hole in found.openings] == [("door", near(1)), ("window", near(3))]
    assert new.objects[1].trade.name == "Hall"
    assert [text.text for text in new.objects[3].drawn if isinstance(text, Text)] == ["5.0"]


def test_solids():
    corners = [(x, y, z) for z in (0, 1) for x, y in SQUARE]
    faces = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    (found,) = shapes(again(made(Mesh(corners, faces, PEN, Fill(RED))))[0], Mesh)
    assert sorted(found.points) == sorted(corners) and len(found.faces) == 6


def test_only_the_first_layer_is_in_front():
    """The program draws on layer 0, and shows others only if they're in the background."""
    layers = {number: Layer(number, BLACK, f"L{number}", visible=number != 3, scale=50) for number in (3, 4, 5)}
    original = made(Line([(0, 0), (1, 0)], PEN), layer=4, layers=layers)
    original.objects.append(Object(2, "line", 5, shapes=[Line([(0, 1), (1, 1)], PEN)]))
    data, _ = cycas.write(original)
    found = {c.values["number"]: c.values["background"] for c in Document.parse(data).settings if c.tag == "LAYR"}
    assert found[0] == 0 and found[5] == 1
    new = cycas.read(data)
    assert [item.layer for item in new.objects] == [0, 5] and new.layers[0].name == "L4"


def test_layers_of_a_file_stay_as_they_are():
    new = oldcad.read(OURS / "300-workshop")
    new.add(Line([(0, 0), (1, 1)]))
    before = [chunk.values for chunk in new.source.settings if chunk.tag == "LAYR"]
    after = [chunk.values for chunk in Document.parse(cycas.write(new)[0]).settings if chunk.tag == "LAYR"]
    assert before == after


def test_changing_one_thing_leaves_the_rest_alone():
    new = oldcad.read(OURS / "300-workshop")
    before = [(chunk.tag, chunk.data) for chunk in new.source.elements]
    camera = next(item for item in new.objects if item.word == "room")
    new.objects.remove(camera)
    after = [(chunk.tag, chunk.data) for chunk in Document.parse(cycas.write(new)[0]).elements]
    assert len(after) == len(before) - 1 and all(one in before for one in after)


def test_more_pens_than_it_has():
    many = [Line([(0, n), (1, n)], Pen(width=0.1 * n, on_paper=True, colour=RED)) for n in range(1, 13)]
    new, notes = again(made(*many))
    # The first of its eight is always the one that it starts with.
    assert len({(line.pen.width, line.pen.colour) for line in shapes(new)}) == 7 and notes


@pytest.mark.parametrize("size", [1e-5, 1, 1e5])
def test_it_fits_on_a_sheet(size):
    new, _ = again(made(Line([(0, 0), (size, size)], PEN), layers={}))
    assert 0.02 < size / new.layers[0].scale < 0.3


def test_its_files_have_no_ending(tmp_path):
    with pytest.raises(UnknownFormat):  # as it could be anything
        oldcad.write(made(Line([(0, 0), (1, 0)], PEN)), tmp_path / "plan")
    oldcad.write(made(Line([(0, 0), (1, 0)], PEN)), tmp_path / "plan", format="cycas")
    assert oldcad.read(tmp_path / "plan").format == "cycas"


def test_nothing_and_nonsense():
    new, notes = again(made())
    assert not new.objects and not notes
    with pytest.raises(UnknownFormat):
        cycas.read(b"something else")
    data = (OURS / "300-workshop").read_bytes()
    for size in range(4, len(data), 97):
        with pytest.raises((FormatError, UnknownFormat)):
            cycas.read(data[:size])
