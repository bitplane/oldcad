"""Drawings from VersaCAD for DOS, compared with what it says about them itself."""

from pathlib import Path

import pytest

import oldcad
from oldcad.formats import versacad, versacadmac
from oldcad.formats.versacad.swap import swapped
from oldcad.model.shapes import Colour
from tests.versacadmac.listing import check, listing

DATA = Path(__file__).parents[1] / "data"
HERE = DATA / "versacad"
FINE = HERE / "fine"
LISTED = sorted(path for path in HERE.rglob("*.2D") if path.with_suffix(".TWG").exists())
LIBRARIES = sorted(HERE.rglob("*.2DL"))
near = pytest.approx


def read(name):
    return oldcad.read(FINE / f"{name}.2D")


def only(name):
    (item,) = read(name).objects
    return item, *item.shapes


@pytest.mark.parametrize("path", LISTED, ids=lambda path: path.stem)
def test_the_same_as_its_listing(path):
    made = oldcad.read(path)
    assert made.source.__class__ is versacad.Document
    text = path.with_suffix(".TWG").read_bytes().decode("cp437").replace("\r\n", "\n")
    check(made, listing(text), 1 / 64, 2e-6)


@pytest.mark.parametrize("path", sorted(HERE.rglob("*.2D*")), ids=lambda path: path.stem)
def test_turned_round_and_back(path):
    data = path.read_bytes()
    there = swapped(data, True)
    assert there != data
    assert swapped(there, False) == data
    assert versacad.accepts(data) and not versacadmac.accepts(data)


def test_colours_start_again():
    assert only("COLOR2")[1].pen.colour == Colour(2, (255, 0, 0))
    assert only("COLOR15")[1].pen.colour.rgb == (85, 0, 0)
    assert only("COLOR999")[1].pen.colour == Colour(999, (170, 85, 0))


def test_dashes_are_on_the_screen():
    assert only("STYLE2")[1].pen.dots == (4, 4)
    assert only("STYLE63")[1].pen.dots == only("STYLE7")[1].pen.dots == (1, 7)


def test_a_saved_window():
    made = read("WINSAVE")
    (view,) = made.saved_views
    assert view.name == "detail" and view.box == near((1, 1, 9.124, 7), abs=1e-3)
    assert made.last_view.box == view.box


def test_a_library():
    drawing = oldcad.read(HERE / "MYLIB.2DL")
    assert [(symbol.name, len(symbol.children)) for symbol in drawing.symbols] == [("sym1", 2), ("sym2", 3)]


def test_not_a_drawing():
    data = (HERE / "LINE1.2D").read_bytes()
    assert not versacad.accepts(b"\0\x08" + bytes(2000)) and not versacad.accepts(data[2:])
    with pytest.raises(oldcad.FormatError):
        versacad.read(data[:900])
    assert versacad.read(data[:900], tolerant=True).problem
