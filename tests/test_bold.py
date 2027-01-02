"""Bold text, in pictures and in every format that's written."""

from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import dxf, gltf, svg
from oldcad.formats.dxf.text import paragraphs
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Colour, Line, Pen, Text
from oldcad.shared import lettering, raster

DATA = Path(__file__).parent / "data"
LOST = "A bold text became an ordinary one"
BLACK = Colour(0, (0, 0, 0))
# For a format that only has bold letters in a font of its own, which are 12 dots high.
OWN = {"minidraft": {"font": "Atari 8x16", "height": 1.2, "width": 0.8}}
WRITERS = {format.name: format for format in oldcad.FORMATS.values() if format.reads and format.writes}
BOLD = [
    "allycad",
    "anim8or",
    "beckercad",
    "cadkey",
    "cadprofessional",
    "cadvantage",
    "clariscad",
    "deltacad",
    "designcad",
    "dxf",
    "easycad",
    "epanet",
    "fastcad",
    "floorplan3d",
    "floorplanplus",
    "gem",
    "gfadraft",
    "homeplan",
    "macdraft",
    "malzkassner",
    "minicad",
    "minidraft",
    "ocad",
    "powercadd",
    "studentcad",
    "sunsetcad",
    "supercad",
    "technobox",
    "turbocad",
    "winrail",
]
ALWAYS = ["landdesigner", "landscape"]  # they only have bold texts, which their own tests check


def drawing(text):
    line = Line([(0, 0), (100, 0), (100, 60), (0, 60)], Pen(colour=BLACK), True)
    return Drawing("Test", [Object(1, "line", 1, shapes=[line]), Object(2, "text", 1, shapes=[text])], "mm",
                   layers={1: Layer(1, BLACK)}, paper=(255, 255, 255))  # fmt: skip


def texts(found):
    return [shape for item in found.everything() for shape in item.shapes if isinstance(shape, Text)]


@pytest.mark.parametrize("name", BOLD)
@pytest.mark.parametrize("bold", [True, False])
def test_it_comes_back(name, bold):
    text = Text((10, 10), "Gate", "Arial", 5, 4, bold=bold, pen=Pen(colour=BLACK))
    text = replace(text, **OWN.get(name, {}))
    data, notes = WRITERS[name].write(drawing(text))
    assert LOST not in [note.text for note in notes]
    assert [found.bold for found in texts(oldcad.read(data))] == [bold]


@pytest.mark.parametrize("name", sorted(WRITERS.keys() - {*BOLD, *ALWAYS, "quikgrid"}))  # which only has surfaces
def test_it_is_noted_where_there_is_none(name):
    text = Text((10, 10), "Gate", "Arial", 5, 4, bold=True, pen=Pen(colour=BLACK))
    data, notes = WRITERS[name].write(drawing(text))
    assert LOST in [note.text for note in notes]
    assert not any(found.bold for found in texts(oldcad.read(data)))


def ink(text):
    return sum(raster.draw(drawing(text), (600, 400))[0].convert("L").histogram()[:128])


@pytest.mark.parametrize("font", ["", "Made up"])
def test_pictures(font, monkeypatch):
    corner = lettering.Lettering({"L": [[(0, 6), (0, 0), (4, 0)]]}, 6, 4, 6, 2, 1)
    monkeypatch.setitem(lettering.KNOWN, "Made up", corner)
    text = Text((10, 10), "LLL", font, 30, 20, pen=Pen(colour=BLACK), length=60)
    assert ink(replace(text, bold=True)) > 1.3 * ink(text)


def test_svg():
    text = Text((10, 10), "Gate", "Arial", 5, 4)
    assert b"font-weight" not in svg.write(drawing(text))[0]
    assert b'font-weight="bold"' in svg.write(drawing(replace(text, bold=True)))[0]


def test_gltf():
    """The letters are lines there, and bold ones are wide enough to be faces."""
    text = Text((10, 10), "Gate", "", 5, 4)
    plain, bold = (gltf.write(drawing(one), "gltf")[0] for one in (text, replace(text, bold=True)))
    assert len(bold) > 1.5 * len(plain)


def test_what_dxf_says():
    """Home Plan wrote these, whose texts are in a font that's named inside them."""
    for name in ("text-r14", "text-2000"):
        found = {text.text: text.bold for text in texts(oldcad.read(DATA / "home-plan-pro" / f"{name}.dxf"))}
        assert found["Bold"] and found["Bold big"] and not found["Plain 8"] and not found["Right"]
    assert not paragraphs(r"Plain {\fArial|b1|i0;heavy}").bold


def test_a_dxf_has_a_style_for_each_look():
    words = [("", False), ("", True), ("TAHOMA", True), ("TAHOMA", False)]
    shapes = [Text((10, 10 * row), f"Row {row}", font, 5, 4, bold=bold) for row, (font, bold) in enumerate(words)]
    original = drawing(shapes[0])
    original.objects += [Object(row, "text", 1, shapes=[shape]) for row, shape in enumerate(shapes[1:], 3)]
    for version in dxf.VERSIONS:
        found = [(text.font, text.bold) for text in texts(oldcad.read(dxf.write(original, version)[0]))]
        assert found == [("", False), ("Arial", True), ("TAHOMA", True), ("TAHOMA", False)]


@pytest.mark.parametrize("name", ["cadvantage", "fastcad", "easycad"])
def test_a_font_can_say_that_it_is_italic(name):
    text = Text((10, 10), "Gate", "Arial Italic", 5, 4, bold=True, pen=Pen(colour=BLACK))
    data, notes = WRITERS[name].write(drawing(text))
    [found] = texts(oldcad.read(data))
    assert (found.font, found.bold, found.slant > 0) == ("Arial", True, True)
    assert "A text has another font" not in [note.text for note in notes]
