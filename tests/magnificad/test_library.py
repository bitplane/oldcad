"""Symbols, which are in files of their own."""

import shutil

import pytest
from PIL import Image

import oldcad
import oldcad.pillow
from oldcad.formats import magnificad
from oldcad.formats.magnificad import library
from oldcad.model.shapes import Line, Reference
from oldcad.shared.beside import beside
from tests.magnificad.test_convert import FINE, OURS

FLAG = [(0, 0), (60, 0), (60, 20), (0, 20)], [(0, 20), (20, 20), (20, 40), (0, 40)]
MOVED = FINE / "symbol-moved.cd2"


def corners(drawing):
    return [
        sorted(found.place.point(point)[:2] for point in found.shape.points)
        for found in drawing.walk()
        if isinstance(found.shape, Line)
    ]


def test_a_symbol_beside_the_drawing():
    drawing = oldcad.read(MOVED)
    assert corners(drawing) == [sorted((x + 200, y + 150) for x, y in part) for part in FLAG]
    assert not drawing.notes
    assert oldcad.read(FINE / "symbol-twice.cd2").symbols[0].name == "Standard/flag.symbol"
    assert len(corners(oldcad.read(OURS / "triangle-placement.cd2"))) == 1


def test_the_same_with_pillow():
    with Image.OPEN["MAGNIFICAD"][0](MOVED) as image:
        assert len(corners(image.drawing)) == 2


def test_a_symbol_that_is_not_there_has_a_note(tmp_path):
    alone = shutil.copy(MOVED, tmp_path)
    for drawing in (oldcad.read(MOVED.read_bytes()), oldcad.read(alone)):
        assert [note.text for note in drawing.notes] == [
            "The symbol Standard/flag.symbol is in a file of its own, which wasn't found"
        ]
        assert not corners(drawing)


def test_its_drawer_can_be_beside_the_one_with_the_drawing(tmp_path):
    for folder in ("Drawings", "SYMBOLS/standard"):
        (tmp_path / folder).mkdir(parents=True)
    shutil.copy(FINE / "Symbols" / "Standard" / "flag.symbol", tmp_path / "SYMBOLS" / "standard" / "Flag.symbol")
    assert len(corners(oldcad.read(shutil.copy(MOVED, tmp_path / "Drawings")))) == 2


@pytest.mark.parametrize("name", ["../secret", "/secret", "a/../../secret", "..\\secret", "", "Symbols/", "secret\0"])
def test_a_name_cannot_lead_anywhere_else(tmp_path, name):
    inside = tmp_path / "in"
    inside.mkdir()
    shutil.copy(FINE / "Symbols" / "Standard" / "flag.symbol", tmp_path / "secret")
    assert library.load(beside(inside / "it.cd2"), name) is None


def test_a_symbol_with_itself_inside(tmp_path):
    insert = b"8\n0.000000\n0.000000\n13\n65535\n1\n0\n%s\n5.000000\n5.000000\n"
    data = MOVED.read_bytes()
    start = data.index(b"8\n1.000000\n")
    for name, other in ((b"a", b"b"), (b"b", b"a")):
        (tmp_path / name.decode()).write_bytes(b"MCAD1\n2D_SYMBOL\n" + insert % other + b"EOF\n")
    (tmp_path / "it.cd2").write_bytes(data[:start] + insert % b"a" + b"EOF\n")
    drawing = oldcad.read(tmp_path / "it.cd2")
    assert [symbol.name for symbol in drawing.symbols] == ["a", "b"]
    assert any("itself" in note.text for note in drawing.notes)
    assert len(list(drawing.walk())) == 1


def test_it_is_still_only_a_name_when_it_is_saved():
    drawing = oldcad.read(MOVED)
    assert magnificad.write(drawing) == (MOVED.read_bytes(), [])
    drawing.objects[0].shapes[0].place = drawing.objects[0].shapes[0].place.at((10, 20))
    data, notes = magnificad.write(drawing)
    (item,) = magnificad.read(data).objects
    assert isinstance(item.shapes[0], Reference)
    assert item.shapes[0].place.origin == (10, 20, 0)
    assert not notes


def test_other_formats_get_its_lines(tmp_path):
    oldcad.write(oldcad.read(MOVED), tmp_path / "it.dxf")
    again = oldcad.read(tmp_path / "it.dxf")
    assert len(again.symbols) == 1
    assert len(corners(again)) == 2
