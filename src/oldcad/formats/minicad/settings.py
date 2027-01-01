"""What a new MiniCAD+ file starts with, and the records that lists are in.

The program's own files also have whatever was in the Mac's memory in the gaps. Those
bytes are nothing here, and it doesn't mind, but for the places of its three lists.
"""

import struct
from dataclasses import dataclass

from oldcad.errors import FormatError
from oldcad.formats.minicad import document as raw
from oldcad.formats.minicad.document import Record, to_extended

PAGE = 576, 720  # the width and height of a page, in points
MOST_CLASSES = 256  # as an object has a byte for its class
CLASSES = ["None", "Dimension"]
NAMES = ["NoObject"]
CLASS_LETTERS, NAME_LETTERS, LAYER_LETTERS = 20, 20, 19
# What's the same in every file: how it snaps, how it shows its grid, the pen that was picked and so on.
ALWAYS = {
    0: raw.START,
    # Where three things were in memory: it only reads those that were somewhere, and in different places.
    8: b"\0\0\0\1",
    42: b"\0\0\0\2",
    46: b"\0\0\0\3",
    12: b"\0\x20",
    17: b"\1",
    55: b"\1\2\1\x0c\0",
    68: to_extended(1),
    98: to_extended(72),
    108: to_extended(72),
    120: bytes.fromhex("001a01a6027b"),
    126: to_extended(609 / 72),
    136: to_extended(422 / 72),
    148: b"\0\1\1\1\1",  # the first would show all but one layer in grey
    158: struct.pack(">2H", 72, 72),
    166: struct.pack(">2H", *PAGE[::-1]),
    290: b"\1",
    300: to_extended(1),
    522: b"\0\1",
    540: b"\0\1",
    558: b"\0\1",
    564: b"\1",
    574: struct.pack(">i", 256),
    582: b"\0\1",
    1786: bytes.fromhex("ff00ff00"),
    2064: struct.pack(">H", 0x800),
    2066: bytes.fromhex("011c2a4662"),
}


@dataclass(frozen=True)
class Unit:
    steps: int
    per_inch: float
    name: str
    marks: tuple  # after a length, and after one in feet, and between the two
    area: str
    volume: str
    finest: int = 100  # parts of a unit that lengths are shown to
    parts: int = 1  # inches in a foot, if it has them


UNITS = {
    "in": Unit(4096, 1, "Ft & Inch", ('"', "'", "-"), " sq in.", "cubic ft", 16, 12),
    "mm": Unit(10000, 25.4, "MM", ("mm", "", ""), "mm^2", "cubic mm"),
    "cm": Unit(10000, 2.54, "CM", ("cm", "", ""), "cm^2", "cc"),
    "m": Unit(10000, 0.0254, "M", ("m", "", ""), "m^2", "cubic m"),
}


def letters(text, size):
    """Some text with its length before it, filled up with nothing."""
    found = text.encode("mac_roman", "replace")[: size - 1]
    return (bytes([len(found)]) + found).ljust(size, b"\0")


def block(unit, pages=(1, 1), origin=(0, 0), axes=((1, 0, 0), (0, 1, 0), (0, 0, 1)), middle=(0, 0, 0), shown=()):
    """The settings. The origin and the middle of the view are in the file's own numbers."""
    kind = UNITS[unit]
    wide, high = (count * length for count, length in zip(pages, PAGE, strict=True))
    marks = b"".join(letters(mark, 10) if mark else bytes(10) for mark in kind.marks)
    values = ALWAYS | {
        60: struct.pack(">4h", -high // 2, -wide // 2, high // 2, wide // 2),
        292: struct.pack(">2H", *pages),
        raw.STEPS: struct.pack(">iH", kind.steps, 3 if kind.parts > 1 else 0),
        raw.PER_INCH: to_extended(kind.per_inch),
        470: letters(kind.name, 22) + marks + struct.pack(">H", kind.parts) + letters(kind.area, 16),
        542: letters(kind.volume, 16),
        560: struct.pack(">i", kind.finest),
        raw.ORIGIN: struct.pack(">2i", origin[1], origin[0]),
        raw.FACING: struct.pack(">9i", *(round(value * (1 << 30)) for axis in axes for value in axis))
        + struct.pack(">3i", *middle),
        raw.SHOWN: bytes(shown).ljust(MOST_CLASSES, b"\0"),
    }
    data = bytearray(raw.SETTINGS)
    for place, value in values.items():
        data[place : place + len(value)] = value
    return bytes(data)


def record(kind, rest, magic=raw.MAGIC):
    return struct.pack(">I", 12 + 2 + len(rest)) + magic + struct.pack(">IH", 0, kind) + rest


END = record(raw.END, bytes(8), bytes(4))
VIEW = Record(record(raw.VIEW, bytes(12)))


def class_list(names):
    if len(names) > MOST_CLASSES:
        raise FormatError(f"MiniCAD+ only has {MOST_CLASSES} classes")
    entries = b"".join(letters(name, raw.CLASS_SIZE) for name in names)
    return Record(record(raw.CLASSES, struct.pack(">3H", 0, 1, len(names) - 1) + entries))


def name_list(names):
    entries = b"".join(bytes(4) + letters(name, raw.NAME_SIZE - 4) for name in names)
    return Record(record(raw.NAMES, struct.pack(">3H", 0, 1, len(names) - 1) + entries))


def symbol_layer(symbols):
    """The layer that symbols are kept in, which isn't shown as one because it has nothing after its length."""
    found = layer("Symbol Layer", symbols, "in")
    return Record(found.data[:4] + bytes(4) + found.data[8:], children=symbols, end=END)


def layer(name, children, unit, scale=1, state=0):
    """A layer, with what the program needs to go between its points and the file's numbers."""
    kind = UNITS[unit]
    step = kind.steps * kind.per_inch * scale / 72  # for a point of the paper
    data = bytearray(196)
    data[: 14 + 2] = record(raw.LAYER, bytes(2))
    struct.pack_into(">I", data, 0, len(data))
    data[20:24] = bytes.fromhex("ff00ff00")
    struct.pack_into(">H", data, 24, 1)
    data[54:76] = letters(name, 22)
    struct.pack_into(">H", data, 76, state)
    data[78:82] = bytes.fromhex("01010100")
    struct.pack_into(">H", data, 86, 8)
    data[104:114] = to_extended(scale)
    data[114:124] = to_extended(1 / step)
    data[124:134] = to_extended(-1 / step)
    fixed = min(int(16384 / step * 65536), (1 << 31) - 1)
    struct.pack_into(">i", data, 136, fixed)
    struct.pack_into(">i", data, 142, -fixed)
    data[146:156] = to_extended(step)
    data[156:166] = to_extended(round(10 * step))
    # Where the edges of the window are, and how far it moves for its scroll bars.
    edges = (330.5, -211, 3, 304.5, -304.5, 211, -211)
    limit = (1 << 31) - 1
    struct.pack_into(">7i", data, 166, *(max(-limit, min(limit, int(edge * step))) for edge in edges))
    return Record(bytes(data), children=children, end=END)
