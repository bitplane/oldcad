"""Drawings for CYCAS on the Amiga that oldcad made. The ones in the data were opened and saved by the program."""

import math
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import cycasamiga
from oldcad.formats.cycasamiga.document import Document
from oldcad.model import buildings
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Pen, Text, named
from oldcad.model.solids import Mesh
from tests.hatching import hatched, hatches

OURS = Path(__file__).parents[1] / "data" / "cycas-amiga"
RED, BLACK, DARK_RED = Colour(rgb=(200, 0, 0)), Colour(rgb=(0, 0, 0)), (136, 17, 17)
PEN = Pen(width=0.35, on_paper=True, colour=RED)
SQUARE = [(0, 0), (2, 0), (2, 2), (0, 2)]
near = pytest.approx


def made(*found, layer=0, **settings):
    settings = {"unit": "m", "layers": {0: Layer(0, BLACK, "Plan", scale=100)}} | settings
    return Drawing("test", [Object(n, "thing", layer, shapes=[one]) for n, one in enumerate(found, 1)], **settings)


def again(original):
    data, notes = cycasamiga.write(original)
    return cycasamiga.read(data), [note.about for note in notes]


def shapes(new, kind=object):
    return [shape for item in new.objects for shape in item.shapes if isinstance(shape, kind)]


@pytest.mark.parametrize("name", ["KINDS", "HOUSE", "ADDED"])
def test_the_program_keeps_what_was_written(name):
    def values(path):
        document = Document.parse((OURS / "written" / path).read_bytes())
        # The variant is whatever was in its memory.
        found = ((chunk.tag, chunk.values | {"variant": 0}) for chunk in document.elements)
        return Counter((tag, repr(values)) for tag, values in found), document.tail

    assert values(f"{name}.cyc") == values(f"{name}-kept.cyc")


def test_lines_get_the_nearest_of_four_pens():
    dashed = replace(PEN, dashes=(2.8, 1.4), width=0.5, colour=Colour(rgb=(0, 0, 200)))
    new, notes = again(made(Line([(0, 0), (4, 3)], PEN), Arc((5, 5), 2, 1, 2, dashed)))
    line, arc = shapes(new)
    assert line.pen.colour.rgb == DARK_RED and line.pen.width == near(0.3528, abs=1e-3)
    assert arc.pen.colour.rgb == (17, 17, 170) and len(arc.pen.dashes) == 2
    assert (arc.centre, arc.radius) == ((5, 5), 2) and (arc.start, arc.end) == near((1, 2))
    assert set(notes) == {"colour", "dash"}


def test_texts_keep_their_fonts():
    fonts = "Simpel", "Freihand", "Rund", "SimpelProp", "RundProp", "Outline"
    texts = [Text((1, n), "Größe", font, 3.5, 1.75, 0.3, on_paper=True, pen=PEN) for n, font in enumerate(fonts)]
    new, _ = again(made(*texts, Text((0, 0), "45°", "Arial", 3.5, 1.75, on_paper=True, pen=PEN)))
    assert [text.font for text in shapes(new, Text)] == [*fonts, "RundProp"]
    assert {text.text for text in shapes(new, Text)[:-1]} == {"Größe"} and "°" not in shapes(new, Text)[-1].text


def test_areas_become_close_lines():
    white = (255, 255, 255)
    new, notes = again(made(Area([SQUARE], Fill(RED)), Area([SQUARE], Fill(Colour(rgb=white))), paper=white))
    (lines,) = hatches(shapes(new, Area))
    assert lines.spacing / 0.1 <= lines.pen.width * 1.001 and lines.pen.colour.rgb == DARK_RED
    assert notes.count("fill") == 2


def test_walls_rooms_and_dimensions_are_its_own():
    holes = [buildings.Opening("door", 1, 1.01, 2.01), buildings.Opening("window", 3, 1, 1.2, 0.9)]
    wall = buildings.wall(1, buildings.Wall((0, 0), (5, 0), 0.3, 2.5, holes), PEN, None, layer=0)
    room = buildings.room(2, buildings.Room("Hall", SQUARE), 0.25, PEN, layer=0)
    roles = ("first", "second", "line", "line end")
    size = Dimension("linear", named(roles, [(0, 0), (5, 0), (0, -1), (5, -1)]), pen=PEN)
    round_one = Dimension("radius", named(("centre", "edge"), [(9, 9), (10, 9)]), pen=PEN)
    original = made()
    original.objects = [
        wall,
        room,
        *(Object(n, "dimension", 0, shapes=[one]) for n, one in ((3, size), (4, round_one))),
    ]
    new, notes = again(original)
    words = [item.word for item in new.objects]
    assert words[:4] == ["wall", "room", "text", "dimension"] and words.count("dimension") == 1
    found = new.objects[0].trade
    assert [(hole.kind, hole.along) for hole in found.openings] == [("door", near(1)), ("window", near(3))]
    assert new.objects[1].trade.name == "Hall" and "dimension" in notes


def test_solids():
    corners = [(x, y, z) for z in (0, 1) for x, y in SQUARE]
    faces = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    (found,) = shapes(again(made(Mesh(corners, faces, PEN, Fill(RED))))[0], Mesh)
    assert sorted(found.points) == sorted(corners) and len(found.faces) == 6


def test_it_starts_on_the_layer_with_the_most_on_it():
    layers = {number: Layer(number, BLACK, f"L{number}", scale=50) for number in (0, 1, 2)}
    lines = [Line([(0, n), (1, n)], PEN) for n in range(3)]
    data, _ = cycasamiga.write(made(*lines, layer=2, layers=layers))
    assert Document.parse(data).tail[12:16] == bytes([0, 0, 0, 2])
    assert {layer.scale for layer in cycasamiga.read(data).layers.values()} == {50}


@pytest.mark.parametrize("name", ["pump-shed/Pump-Shed.CYC", "02-circle.sym"])
def test_changing_one_thing_leaves_the_rest_alone(name):
    new = oldcad.read(OURS / name)
    before = new.source
    new.objects.pop()
    after = Document.parse(cycasamiga.write(new)[0])
    assert [one.data for one in after.elements] == [one.data for one in before.elements[:-1]]
    assert (after.kind, after.tail) == (before.kind, before.tail)


def test_a_corner_at_the_origin_does_not_end_an_outline():
    (found,) = hatches(shapes(again(made(hatched([[(-1, -1), (0, 0), (-1, 1)]], 0.25, math.pi / 4, PEN)))[0], Area))
    assert [len(edge) for edge in found.boundaries] == [3]
