"""The command line, and files that have been through a lot."""

import random
import sys
from pathlib import Path
from types import ModuleType

import pytest
from PIL import Image

import oldcad
from oldcad.__main__ import main
from oldcad.format import Format
from oldcad.shared import raster

DATA = Path(__file__).parent / "data"
SAMPLE = DATA / "xcad" / "symbols.xdr"
# One of each format, which between them have most kinds of object.
WILD = [
    DATA / "minicad-mac-1" / "classes.mcd",
    DATA / "minicad-mac-1" / "sweep.bin",
    DATA / "minicad-mac-1" / "sheet.mcd",
    DATA / "draftchoice" / "wagon.dch",
    DATA / "draftchoice" / "testsheet.dch",
    DATA / "allycad" / "fine" / "everything.drg",
    SAMPLE,
    DATA / "xcad" / "plain" / "fills.xdr",
]


def test_a_picture(tmp_path, capsys):
    out = tmp_path / "out.png"
    assert main([str(SAMPLE), str(out), "--size", "300", "300", "--info"]) == 0
    with Image.open(out) as image:
        assert max(image.size) == 300
    assert "Program: X-CAD" in capsys.readouterr().out


@pytest.fixture
def unwritten(monkeypatch):
    """A format that's only read."""
    monkeypatch.setitem(oldcad.FORMATS, "only", Format("only", "Only", "Only drawing", (".only",), writes=()))


def test_another_kind_of_drawing(tmp_path, capsys, unwritten):
    out = tmp_path / "out.dch"
    assert main([str(SAMPLE.with_name("text.xdr")), str(out)]) == 0
    assert "A text lost its slant" in capsys.readouterr().err
    assert oldcad.read(out).program == "DraftChoice"
    with pytest.raises(oldcad.FormatError, match="nothing here that writes .only"):
        oldcad.write(oldcad.read(out), tmp_path / "out.only")


def test_a_drawing_with_the_name_of_its_format(tmp_path, capsys, unwritten):
    out = tmp_path / "out.dat"
    text = SAMPLE.with_name("text.xdr")
    assert main([str(text), str(out), "--format", "DraftChoice"]) == 0
    assert oldcad.read(out).program == "DraftChoice"
    capsys.readouterr()
    for wrong in ([str(text), str(out), "--format", "only"], [str(text), "--info", "--format", "draftchoice"]):
        with pytest.raises(SystemExit) as error:
            main(wrong)
        assert error.value.code == 2
    message = capsys.readouterr().err
    assert "no format called only here. There's " in message
    assert "draftchoice" in message


@pytest.mark.parametrize(
    ("extensions", "message"),
    [
        ([".cad"], "Several programs use .cad, so it needs the name of the format: first$"),
        ([".abc", ".abc"], "Several programs use .abc, so it needs the name of the format: first or second$"),
    ],
)
def test_an_extension_that_several_programs_use(tmp_path, monkeypatch, capsys, extensions, message):
    formats = {"xcad": oldcad.FORMATS["xcad"]}
    for name, extension in zip(("first", "second"), extensions, strict=False):
        module = ModuleType(f"oldcad.formats.{name}")
        module.write = lambda drawing, name=name: (name.encode(), [])
        monkeypatch.setitem(sys.modules, module.__name__, module)
        formats[name] = oldcad.Format(name, name, name, (extension,), reads=False)
    monkeypatch.setattr(oldcad, "FORMATS", formats)
    drawing, out = oldcad.read(SAMPLE), tmp_path / f"out{extensions[0]}"
    with pytest.raises(oldcad.FormatError, match=message):
        oldcad.write(drawing, out)
    with pytest.raises(SystemExit) as error:
        main([str(SAMPLE), str(out)])
    assert error.value.code == 2
    assert "Several programs use" in capsys.readouterr().err
    assert not out.exists()
    assert oldcad.write(drawing, out, format="first") == []
    assert out.read_bytes() == b"first"


def test_ways_to_fail(tmp_path, capsys):
    out = str(tmp_path / "out.png")
    junk, cut = tmp_path / "junk", tmp_path / "cut.xdr"
    junk.write_bytes(b"not a drawing")
    cut.write_bytes(SAMPLE.read_bytes()[:-9])
    assert main([str(junk), out]) == 1
    assert main([str(cut), out]) == 3
    assert "cut short" in capsys.readouterr().err
    assert main([str(tmp_path / "nothing"), out]) == 4
    assert main([str(SAMPLE), str(tmp_path / "out.nothing")]) == 4
    for wrong in ([str(SAMPLE)], [str(SAMPLE), out, "--size", "0", "5"]):
        with pytest.raises(SystemExit) as error:
            main(wrong)
        assert error.value.code == 2


@pytest.mark.parametrize("path", WILD, ids=lambda path: path.name)
def test_damaged_files_do_not_crash(path):
    """What could be read is drawn, or it says why not. The seed is fixed, so it's the same every time."""
    whole = path.read_bytes()
    chance = random.Random(path.name)
    copies = [whole[: chance.randrange(len(whole))] for _ in range(15)]
    for _ in range(40):
        copy = bytearray(whole)
        for _ in range(chance.choice((1, 5, 50))):
            copy[chance.randrange(len(copy))] = chance.choice((0, 255, chance.randrange(256)))
        copies.append(bytes(copy))
    drawn = 0
    for copy in copies:
        try:
            raster.draw(oldcad.read(copy, tolerant=True), size=(64, 64))
            drawn += 1
        except oldcad.FormatError:
            pass
    assert drawn
