"""The blocks of FastCAD's files, and files that are packed or damaged."""

import random
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import fastcad
from oldcad.formats.fastcad import document as raw
from oldcad.formats.fastcad.implode import explode

DATA = Path(__file__).parents[1] / "data"
FILES = sorted(path for path in (DATA / "fastcad-32").rglob("*") if path.suffix in (".fcw", ".fsc", ".fct"))
# From the notes that its first public description came with.
IMPLODED = bytes.fromhex("00048224258f807f")


def test_unpacking():
    assert explode(IMPLODED, 100) == b"AIAIAIAIAIAIA"
    with pytest.raises(FormatError):
        explode(IMPLODED, 5)
    with pytest.raises(FormatError):
        explode(IMPLODED[:4], 100)


def test_same_bytes():
    assert len(FILES) > 190
    for path in FILES:
        data = path.read_bytes()
        assert raw.Document.parse(data).to_bytes() == data, path.name


def test_a_packed_file():
    """One where every byte of the blocks was packed as itself, which takes nine bits."""
    data = (DATA / "fastcad-32" / "all.fcw").read_bytes()
    bits = "".join("0" + f"{byte:08b}"[::-1] for byte in data[raw.START :])
    bits += "1" + "0" * 7 + "1" * 8  # the length that ends it
    packed = bytes(int(bits[at : at + 8].ljust(8, "0")[::-1], 2) for at in range(0, len(bits), 8))
    packed = data[: raw.PACKED] + b"\1" + data[raw.PACKED + 1 : raw.START] + b"\0\6" + packed
    drawing = oldcad.read(packed)
    assert [item.word for item in drawing.objects] == [item.word for item in oldcad.read(data).objects]
    assert fastcad.write(drawing) == (packed, [])


def _later(blocks):
    """The same objects as the last version has them."""
    found = b""
    for block in blocks:
        if isinstance(block, raw.Table):
            found += block.data
            continue
        flags, colour, layer, style, group, fill, width, number = struct.unpack("<BBxHHHHfI", block.head)
        head = struct.pack("<BxBx3xHHHHfI", flags, colour, layer, style, group, fill, width, number)
        found += struct.pack("<IB", 5 + len(head) + len(block.body), block.kind) + head + block.body
        if block.end:
            found += struct.pack("<IB", 5, 0) + _later(block.items) + struct.pack("<IB", 5, 1)
    return found


@pytest.mark.parametrize("name", ["all", "all2", "symnest"])
def test_the_last_version(name):
    data = (DATA / "fastcad-32" / f"{name}.fcw").read_bytes()
    before = raw.Document.parse(data)
    before.blocks = [block for block in before.blocks if not isinstance(block, raw.Table) or block.kind != raw.FONTS]
    later = data[: raw.VERSION] + b"\x18" + data[raw.VERSION + 1 : raw.START] + _later(before.blocks)
    drawing, wanted = oldcad.read(later), oldcad.read(data)
    kinds = [[(item.word, item.name) for item in one.everything()] for one in (drawing, wanted)]
    assert kinds[0] == kinds[1]
    assert fastcad.write(drawing) == (later, [])
    drawing.objects.pop()
    data, notes = fastcad.write(drawing)
    assert oldcad.read(data).source.start == 24
    assert any("older version" in note.text for note in notes)


def test_nothing_else_is_one():
    for path in DATA.rglob("*"):
        if path.is_file() and "fastcad-32" not in path.parts:
            with path.open("rb") as file:
                assert not raw.accepts(file.read(200)), path
    for path in FILES:
        assert oldcad.identify(path) == [oldcad.FORMATS["fastcad"]], path.name


@pytest.mark.parametrize("name", ["all2", "school-orchard", "dimset", "fsym", "attsym"])
def test_damaged(name):
    data = (DATA / "fastcad-32" / f"{name}.fcw").read_bytes()
    dice = random.Random(name)
    for _ in range(60):
        bad = bytearray(data[: dice.randrange(raw.START + 1, len(data))] if dice.random() < 0.3 else data)
        for _ in range(dice.randrange(1, 6)):
            bad[dice.randrange(raw.START, len(bad))] = dice.choice((0, 1, 0x7F, 0x80, 0xFF, dice.randrange(256)))
        for tolerant in (False, True):
            try:
                drawing = fastcad.read(bytes(bad), tolerant)
            except FormatError:
                continue
            list(drawing.walk())


def test_a_file_that_was_cut_short():
    data = (DATA / "fastcad-32" / "all.fcw").read_bytes()
    with pytest.raises(FormatError):
        fastcad.read(data[:-30])
    drawing = fastcad.read(data[:-30], tolerant=True)
    assert drawing.problem and len(drawing.objects) > 5
