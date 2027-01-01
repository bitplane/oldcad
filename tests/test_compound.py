"""Compound files, compared with ones that Windows made."""

import random
import struct
from pathlib import Path

import pytest

from oldcad.errors import FormatError
from oldcad.shared import compound
from oldcad.shared.compound import Folder

DATA = Path(__file__).parent / "data"
LINE = DATA / "turbocad-4" / "line.tcw"


def test_reads_a_file_from_windows():
    found = compound.read(LINE.read_bytes())
    assert {name: len(data) for name, data in found.entries.items()} == {
        "Contents": 8614,
        "VersionInfo": 24,
        "\x05SummaryInformation": 384,
    }
    assert found.stream("VersionInfo") == b"00|TURBOCAD\r\n00|FILTER\r\n"
    assert found.stream("Nothing") is None


@pytest.mark.parametrize(
    "sizes", [(), (0,), (1, 64, 65, 4095), (4096, 4097, 100), (70000,) * 3, (10,) * 40, (8 << 20,)]
)
def test_what_is_written_can_be_read(sizes):
    make = random.Random(1).randbytes
    folder = Folder({f"Stream {number}": make(size) for number, size in enumerate(sizes)}, make(16))
    folder.entries["Inside"] = Folder({"One": b"1", "Contents": make(5000), "Deeper": Folder({"Two": b"2"})})
    data = compound.pack(folder)
    assert compound.read(data) == folder
    assert len(data) % 512 == 0


def test_damaged_ones():
    data = LINE.read_bytes()
    for size in (0, 7, 100, 511):
        with pytest.raises(FormatError):
            compound.read(data[:size])
    make = random.Random(2)
    for _ in range(300):
        broken = bytearray(data[: make.choice((len(data), 3000, 9000))])
        for _ in range(4):
            place = make.choice((make.randrange(30, 600), make.randrange(len(broken) - 4)))
            struct.pack_into("<I", broken, place, make.choice((0, 1, 5, 0xFFFF, 0xFFFFFFFE, make.randrange(1 << 32))))
        try:
            found = compound.read(bytes(broken))
        except FormatError:
            continue
        assert sum(len(part) for part in found.entries.values() if isinstance(part, bytes)) <= len(data)
