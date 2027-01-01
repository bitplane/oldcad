import inspect
import io
import subprocess
import sys
from pathlib import Path

import pytest

import oldcad
from oldcad.format import Format
from oldcad.formats import draftchoice
from oldcad.shared.fonts import PLACES
from oldcad.shared.lettering import KNOWN

DATA = Path(__file__).parent / "data"
SAMPLE = DATA / "xcad" / "small.xdr"


@pytest.mark.parametrize("source", [SAMPLE, str(SAMPLE), SAMPLE.read_bytes(), io.BytesIO(SAMPLE.read_bytes())])
def test_read(source):
    drawing = oldcad.read(source)
    assert (drawing.program, drawing.front.size, drawing.front.unit) == ("X-CAD", (2, 1), "km")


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
        ("draftchoice", ".dch", "draftchoice"),
        ("minicad-mac-1", ".mcd", "minicad"),
        ("minicad-mac-1", ".bin", "minicad"),
        ("claris-cad", ".cad.bin", "clariscad"),
        ("claris-cad", ".cst.bin", "clariscad"),
    ],
)
def test_all_of_a_programs_own_files_are_known(folder, ending, format):
    paths = [path for path in (DATA / folder).rglob("*") if path.name.lower().endswith(ending)]
    assert paths
    for path in paths:
        data = path.read_bytes()
        assert oldcad.FORMATS[format] in oldcad.identify(data), path.name
        assert oldcad.FORMATS[format].accepts(data[:16]), path.name


def test_an_old_drawing_that_starts_with_a_symbol():
    start = bytes((0, 0, 0, 0, 6, 0))
    assert draftchoice.accepts(start + b"\x06\0\x01\0\x03BOX")
    assert not draftchoice.accepts(start + b"\0\0\x01\0\x03BOX")


def test_what_is_wrong_with_a_file():
    with pytest.raises(oldcad.UnknownFormat):
        oldcad.read(b"something else")
    with pytest.raises(oldcad.DamagedFile):
        oldcad.read(SAMPLE.read_bytes()[:-4])
    with pytest.raises(oldcad.UnknownFormat, match="no format called nothing"):
        oldcad.read(SAMPLE, format="nothing")
    with pytest.raises(oldcad.UnknownFormat, match="can only be written"):
        oldcad.read(SAMPLE, format="svg")
    drawing = oldcad.read(SAMPLE, format="xcad")
    assert drawing.format == "xcad"
    with pytest.raises(oldcad.CannotWrite):
        Format("only", "Only", "Only drawing", (".only",), writes=()).write(drawing)


def test_other_files_can_come_from_anywhere():
    """A drawing in a zip has its settings in there too."""
    folder, asked = DATA / "cad-draw", []
    path = next(
        path for path in sorted(folder.rglob("*")) if path.suffix == ".mpi" and path.with_suffix(".mpg").exists()
    )
    data = path.with_suffix(".mpg").read_bytes()

    def beside(name):
        asked.append(name)
        return path.read_bytes()

    drawing = oldcad.read(data, beside=beside)
    assert asked == ["*.mpi"]
    with path.with_suffix(".mpg").open("rb") as file:
        assert drawing.front == oldcad.read(file).front != oldcad.read(data).front


def test_formats_are_only_loaded_when_they_are_needed():
    code = "import sys, oldcad; oldcad.read(sys.argv[1]); print(*sys.modules)"
    found = subprocess.run([sys.executable, "-c", code, SAMPLE], capture_output=True, text=True, check=True).stdout
    assert "oldcad.formats.xcad" in found and "oldcad.formats.minicad" not in found


def test_every_format_has_what_it_says():
    for name, format in oldcad.FORMATS.items():
        module = format.module
        assert module.__name__ == f"oldcad.formats.{name}"
        assert hasattr(module, "read") == format.reads and hasattr(module, "write") == bool(format.writes), name
        assert set(format.writes) <= set(format.extensions), name
        if format.versions and name != "gltf":
            assert list(inspect.signature(module.write).parameters)[1:] == ["version"]


def test_every_font_is_known_by_its_place():
    for format in oldcad.FORMATS.values():
        assert format.module
    assert all(name in KNOWN for name in PLACES) and set(KNOWN) == set(PLACES)
