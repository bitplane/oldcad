"""Files with two forks, in MacBinary."""

from pathlib import Path

import pytest

from oldcad.shared.macfile import MacFile, pack_resources, read_resources

DATA = Path(__file__).parent / "data"
KINDS = b"CAD2", b"CST2"
RESOURCES = {(b"Dinf", 256): b"settings", (b"MENU", -4): b"", (b"MENU", 7): bytes(1000)}


def test_resources_are_the_same_after_packing():
    assert read_resources(pack_resources(RESOURCES)) == RESOURCES


def test_resources_of_a_real_file():
    file = MacFile.parse((DATA / "claris-cad" / "blank.cad.bin").read_bytes(), KINDS)
    assert (b"Dinf", 256) in file.resources
    # The first menu has its name after its number and some settings, as the system wants them.
    assert b"Font" in file.resources[b"MENU", 262]


def test_a_new_file_and_a_longer_one():
    file = MacFile.new("A name", b"CAD2", b"CCAD", b"data", RESOURCES)
    again = MacFile.parse(file.to_bytes(), KINDS)
    assert (again.data, again.resources) == (b"data", RESOURCES)
    assert again.header[1:8] == b"\x06A name"
    again.data = bytes(300)
    longer = MacFile.parse(again.to_bytes(), KINDS)
    assert (longer.data, longer.resources) == (bytes(300), RESOURCES)


@pytest.mark.parametrize("size", [0, 10, 100, 300, 1000])
def test_damaged_resources_are_left_out(size):
    assert len(read_resources(pack_resources(RESOURCES)[:size])) <= len(RESOURCES)
