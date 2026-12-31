"""The DXF files of QCad 1.4.7, which are its own drawings and have a few things that no other program writes."""

from pathlib import Path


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
