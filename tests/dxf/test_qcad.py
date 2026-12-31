"""The DXF files of QCad 1.4.7, which are its own drawings and have a few things that no other program writes."""

from pathlib import Path

import pytest


import oldcad
from oldcad.dxf import Document
from oldcad.shapes import Text

DATA = Path(__file__).parent.parent / "data"
QCAD = DATA / "qcad-1"
FINE = QCAD / "fine"


def shapes(path, kind):
    return [found.shape for found in oldcad.read(path).walk() if isinstance(found.shape, kind)]


def test_only_its_own_files_are_taken_for_its():
    found = {path for path in DATA.rglob("*.dxf") if Document(path.read_bytes()).from_qcad}
    assert found == set(QCAD.rglob("*.dxf"))


def test_letters_with_accents():
    (text,) = shapes(FINE / "text-special.dxf", Text)
    assert text.text == "äöü ß é % # \\ ° {x}"
    names = [layer.name for layer in oldcad.read(FINE / "layer-names.dxf").layers.values()]
    assert "Höhe ø" in names


def said(path):
    """The texts of the dimensions as they're drawn, and what each has in place of its number."""
    items = [item for item in oldcad.read(path).objects if item.drawn]
    return [([shape.text for shape in item.drawn if isinstance(shape, Text)], item.shapes[0].text) for item in items]


@pytest.mark.parametrize(
    ("name", "drawn", "text"),
    [
        ("dim-hor", ["60"], ""),
        ("dim-aligned", ["84.85"], ""),
        ("dim-angle", ["90°"], ""),
        ("dim-diametersign", ["Ø60"], "Ø60"),
        ("dim-label", ["L1"], "L1"),
        ("dim-tolerance", ["60", "+0.1", "-0.2"], "60 +0.1/-0.2"),
    ],
)
def test_what_a_dimension_says(name, drawn, text):
    assert said(FINE / f"{name}.dxf") == [(drawn, text)]


def test_a_dimension_with_only_one_tolerance():
    assert (["Ø100", "+0.1"], "Ø100 +0.1") in said(QCAD / "dims.dxf")


def test_a_radius_is_that_of_its_circle_and_not_how_far_away_its_text_is():
    assert said(QCAD / "dim-radius.dxf") == [(["R20"], "")]
    (shape,) = (item.shapes[0] for item in oldcad.read(QCAD / "dim-radius.dxf").objects if item.drawn)
    assert shape.radius == pytest.approx(20)
    assert (["R8.5"], "") in said(QCAD / "tongs.dxf")
