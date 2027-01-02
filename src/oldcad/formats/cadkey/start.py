"""What a part begins with: its settings, its eight views, its window and its colours."""

import itertools
import math
import struct

from oldcad.formats.cadkey import document as raw
from oldcad.formats.cadkey import tables
from oldcad.formats.cadkey.document import Record
from oldcad.model.drawing import UNITS

HEAD = (raw.PART + struct.pack("<I", raw.HEAD) + b"0M1C\x0b\0\xff").ljust(29, b"\0") + b"\xa4"
HEAD = HEAD.ljust(raw.HEAD, b"\0")
LONG = 6327  # bytes of settings
SPECIAL = 0xFFFFFC00  # what the numbers of settings begin from
# The settings that aren't 0 in a new part. Nobody knows what most of them are for.
BYTES = {
    **dict.fromkeys((4, 8, 42, 46, 58, 132, 136, 138, 176, 178, 5598, 5612, 5613, 5640), 1),
    **dict.fromkeys((5837, 6261, 6263, 6265, 6309, 6311, 6317), 1),
    140: 8, 5588: 31, 5594: 31, 5604: 3, 5610: 2, 5611: 4, 5615: 6, 5616: 22, 5638: 7, 5639: 46, 5839: 2,
    **dict.fromkeys(range(6131, 6135), 255), 6275: 2, 6315: 2,
}  # fmt: skip
NUMBERS = {
    **dict.fromkeys((60, 92, 124, 226, 234, 5578, 5641, 6189, 6245, 6253), 1.0),
    5514: 0.5, 5546: 0.05, 5554: -0.05, 5562: 0.01, 5570: -0.01, 5617: -1.0, 5625: -1.0, 5649: 0.6, 6057: 100.0,
    6157: 100.0, 6181: 100.0, 6229: 0.9, 6237: 0.5, 6301: 2.0,
}  # fmt: skip
# The ones that are lengths, in millimetres and in inches. Other units have the nearest of those, made bigger or smaller.
LENGTHS = {
    **dict.fromkeys((144, 152, 182, 190), (10.0, 0.5)), **dict.fromkeys((160, 168, 198, 206), (10.0, 0)),
    5522: (8.0, 0.125), 5530: (8.0, 0.125), 5841: (10.0, 1.0),
    5849: (25.0, 1.0), 6065: (10.0, 3.0), 6121: (0.01, 0.001), 6141: (25.0, 1.0), 6149: (2.0, 0.05),
    6197: (30.0, 1.25), 6205: (10.0, 0.5), 6213: (2.0, 0.05), 6267: (25.0, 1.0), 6277: (10.0, 0.45), 6285: (5.0, 0.1),
    6293: (2.5, 0.1), 6319: (0.01, 0.001),
}  # fmt: skip
_A, _B, _C, _D = math.sqrt(1 / 2), math.sqrt(1 / 6), math.sqrt(1 / 3), math.sqrt(2 / 3)
_E, _F = (2 + math.sqrt(2)) / 4, (2 - math.sqrt(2)) / 4
VIEWS = (
    ("Top View", (1, 0, 0), (0, 1, 0), (0, 0, 1)),
    ("Front View", (1, 0, 0), (0, 0, -1), (0, 1, 0)),
    ("Back View", (-1, 0, 0), (0, 0, 1), (0, 1, 0)),
    ("Bottom View", (1, 0, 0), (0, -1, 0), (0, 0, -1)),
    ("Right View", (0, 0, 1), (1, 0, 0), (0, 1, 0)),
    ("Left View", (0, 0, -1), (-1, 0, 0), (0, 1, 0)),
    ("Isometric View", (_A, -_B, _C), (_A, _B, -_C), (0, _D, _C)),
    ("Axonometric View", (0.5, 0.5, _A), (-_E, _F, 0.5), (_F, -_E, 0.5)),
)


def new_part(unit):
    """The records of a part with nothing in it, for the number of a unit."""
    return [
        _settings(unit),
        *(view(number, rows, name.encode()) for number, (name, *rows) in enumerate(VIEWS, 1)),
        Record.of(raw.WINDOW, _special(2, struct.pack("<2H6d", 1, 1, *[0] * 6) + _places())),
        Record.of(raw.OTHER_WINDOW, _special(3, struct.pack("<2H48xH48x", 0, 8, 8))),
        Record.of(raw.COLOURS, _special(4, bytes(4 * 256) + bytes((7, 2, 1, 3, 3, 6, 5, 0, 4, 4, 2, 6, 1, 5, 0, 0)))),
        Record.of(raw.LAST, _special(5, bytes.fromhex("fcff000f09000000"))),
    ]


def view(number, rows, name):
    """A view, which is how to turn places in it to the ones in space."""
    name += b"\0"
    body = struct.pack("<2I3H22x", number, 29, 36, 22, number)
    body = body.ljust(48, b"\0") + struct.pack("<3d9d", 219.0843, 172.3855, 1, *itertools.chain(*rows))
    return Record.of(raw.VIEW, body + struct.pack("<H", len(name)) + name)


def _special(number, data):
    return struct.pack("<I", SPECIAL + number) + data


def _places():
    """Where the window is on the screen, which is all of it, and how it's turned."""
    return struct.pack("<13d", 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1)


def _settings(unit):
    data = bytearray(LONG)
    struct.pack_into("<I", data, 0, SPECIAL + 1)
    for place, value in BYTES.items():
        data[place] = value
    data[6] = data[5633] = unit
    name = tables.UNITS[unit]
    imperial = name in ("in", "ft", "yd")
    size = UNITS["in" if imperial else "mm"] / UNITS[name]
    for place, value in NUMBERS.items():
        struct.pack_into("<d", data, place, value)
    struct.pack_into("<2d", data, 5811, *((55, 100) if imperial else (20, 35)))
    for place, values in LENGTHS.items():
        struct.pack_into("<d", data, place, values[imperial] * size)
    return Record.of(raw.SETTINGS, bytes(data))


def ending(unit, long, factor=1):
    """What comes before the measurement at the end of a dimension."""
    data = bytes((1, 0, 4, 0, 2, unit, 0, 1)).ljust(17, b"\0")
    data += struct.pack("<9d", 0.25, factor, 0.5, 1, 1, 0.01, -0.01, 0, 1)
    return data.ljust(long, b"\0")
