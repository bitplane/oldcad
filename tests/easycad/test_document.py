"""The blocks of EasyCAD's files, and files that are damaged."""

import random
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import easycad
from oldcad.formats.easycad import document as raw

DATA = Path(__file__).parents[1] / "data"
FILES = sorted((DATA / "easycad").rglob("*.ECW"))


def test_same_bytes():
    assert len(FILES) > 40
    for path in FILES:
        data = path.read_bytes()
        assert raw.Document.parse(data).to_bytes() == data, path.name


def test_nothing_else_is_one():
    for path in DATA.rglob("*"):
        if path.is_file() and path not in FILES:
            with path.open("rb") as file:
                assert not raw.accepts(file.read(200)), path
    for path in FILES:
        assert oldcad.identify(path) == [oldcad.FORMATS["easycad"]], path.name


@pytest.mark.parametrize("start", [b"ECAD v2.60", b"FCAD v2.67"])
def test_the_ones_for_dos(start):
    with pytest.raises(FormatError, match="DOS"):
        oldcad.read(start.ljust(1000, b"\0"))


def test_tables():
    document = oldcad.read(DATA / "easycad" / "fine" / "DSTY.ECW").source
    last = document.dimension_styles[-1]
    assert (last.arrow, last.places, last.before, last.after) == (1, 4, "ca ", " mm")
    assert (last.height, last.arrow_height) == pytest.approx((0.3, 0.15))
    style = oldcad.read(DATA / "easycad" / "fine" / "LSTW.ECW").source.styles[-1]
    assert (style.name, style.flags, style.line, style.weight, style.length) == ("w8", 9, 10, 7, 0.5)


@pytest.mark.parametrize("name", ["SYM2", "GRP2", "MISC", "DSTY", "CURVS"])
def test_damaged(name):
    data = (DATA / "easycad" / "fine" / f"{name}.ECW").read_bytes()
    chance = random.Random(name)
    for _ in range(300):
        broken = bytearray(data)
        for _ in range(chance.randint(1, 6)):
            broken[chance.randrange(raw.START + 4, len(data))] = chance.randrange(256)
        broken = bytes(broken[: chance.choice([len(data), chance.randrange(raw.START + 4, len(data))])])
        try:
            oldcad.read(broken)
        except FormatError:
            pass
        found = oldcad.read(broken, tolerant=True)
        easycad.write(found)
        found.source = None
        try:
            easycad.write(found)
        except FormatError:
            pass


def test_a_file_that_ends_too_soon():
    data = (DATA / "easycad" / "gasket" / "GASKET.ECW").read_bytes()
    whole = oldcad.read(data)
    with pytest.raises(FormatError):
        oldcad.read(data[:-100])
    part = oldcad.read(data[:-100], tolerant=True)
    assert part.problem
    assert 0 < len(part.objects) < len(whole.objects)
    assert [item.shapes for item in part.objects] == [item.shapes for item in whole.objects][: len(part.objects)]


def test_an_unknown_object():
    """One that nobody has seen stays in the file, and the drawing says so."""
    data = (DATA / "easycad" / "fine" / "UNIT.ECW").read_bytes()
    odd = struct.pack("<HB", 20, 77) + bytes([1, 1, 0, 0, 0, 0, 0]) + b"0123456789"
    drawing = oldcad.read(data[:-2] + odd + data[-2:])
    assert any("doesn't know" in note.text for note in drawing.notes)
    drawing.objects.pop(0)
    after, _ = easycad.write(drawing)
    assert odd in after
