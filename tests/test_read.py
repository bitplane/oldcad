import io
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import clariscad, draftchoice, minicad

DATA = Path(__file__).parent / "data"
SAMPLE = DATA / "xcad" / "small.xdr"


@pytest.mark.parametrize("source", [SAMPLE, str(SAMPLE), SAMPLE.read_bytes(), io.BytesIO(SAMPLE.read_bytes())])
def test_read(source):
    drawing = oldcad.read(source)
    assert (drawing.program, drawing.sheet.size, drawing.sheet.unit) == ("X-CAD", (2, 1), "km")


def test_refuses_other_files():
    with pytest.raises(oldcad.FormatError, match="any program"):
        oldcad.read(b"something else")


def test_tolerant():
    data = SAMPLE.read_bytes()[:-4]
    with pytest.raises(oldcad.FormatError):
        oldcad.read(data)
    assert oldcad.read(data, tolerant=True).problem


@pytest.mark.parametrize(
    "name",
    [
        *(f"roadeng-early/{name}.DB3" for name in ("BOXLINE", "CREEK", "TRAV1")),
        *(f"cyber-sculpt-atari/{name}" for name in ("BOXLINE.TMP", "PENTA.TMP", "ZIG.PTH")),
        "gfa-draft/RECT2.SYM",
    ],
)
def test_files_that_only_start_like_ones_from_other_programs(name):
    assert oldcad.identify(DATA / name) == []


@pytest.mark.parametrize(
    ("folder", "ending", "format"),
    [
        ("draftchoice", ".dch", draftchoice),
        ("minicad-mac-1", ".mcd", minicad),
        ("minicad-mac-1", ".bin", minicad),
        ("claris-cad", ".cad.bin", clariscad),
        ("claris-cad", ".cst.bin", clariscad),
    ],
)
def test_all_of_a_programs_own_files_are_known(folder, ending, format):
    paths = [path for path in (DATA / folder).rglob("*") if path.name.lower().endswith(ending)]
    assert paths
    for path in paths:
        data = path.read_bytes()
        assert format in oldcad.identify(data), path.name
        assert format.accepts(data[:16]), path.name


def test_an_old_drawing_that_starts_with_a_symbol():
    start = bytes((0, 0, 0, 0, 6, 0))
    assert draftchoice.accepts(start + b"\x06\0\x01\0\x03BOX")
    assert not draftchoice.accepts(start + b"\0\0\x01\0\x03BOX")
