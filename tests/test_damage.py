"""Whatever is wrong with a file, a reader says so with a FormatError, and nothing else."""

import random

import pytest

import oldcad
from oldcad.errors import FormatError
from tests.test_pillow import DATA, SAMPLES

TIMES = 150
READERS = [format for format in oldcad.FORMATS.values() if format.reads]


def samples(reader):
    """Three different files of a format that aren't too big."""
    folder = DATA.parent / SAMPLES[reader.name]
    found = []
    for path in sorted(folder.rglob("*")):
        if len(found) < 30 and path.is_file() and 20 < path.stat().st_size < 100000:
            data = path.read_bytes()
            found += [data] if reader.accepts(data) else []
    return found[:: max(1, len(found) // 3)][:3]


def damaged(data, chance):
    if chance.random() < 0.3:
        return data[: chance.randrange(len(data))]
    data = bytearray(data)
    for _ in range(chance.choice((1, 3, 10))):
        data[chance.randrange(len(data))] = chance.choice((0, 127, 128, 255, chance.randrange(256)))
    return bytes(data)


@pytest.mark.parametrize("reader", READERS, ids=lambda reader: reader.name)
def test_damaged_files(reader):
    chance = random.Random(1)
    files = samples(reader)
    assert files
    for _ in range(TIMES):
        data = damaged(chance.choice(files), chance)
        try:
            list(reader.read(data, tolerant=chance.random() < 0.5).walk())
        except FormatError:
            pass
