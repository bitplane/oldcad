"""Turns a file from DOS round into what the same records are on a Macintosh, and back.

Both programs save the same structures from the memory of the computer. A PC has the low byte of a number first, and
fills a word with bits from the lowest. A Macintosh has the high byte first, and starts from the highest bit. It also
keeps some numbers at even places.
"""

import struct

from oldcad.formats.versacadmac import document as raw

OWN, TEXT_SIZES = (11, 5), (4, 2, 2)  # bits in the first word, and in the byte with the marks of an object
FIRST_WORD = 2, 5, 1, 1, 1, 1, 5  # of an object
CLASS = 4, 12
# The numbers in each kind of record, as their places with how they're packed. The tuples are bits in a word.
SETTINGS = {
    1: {0x02: "6H", 0x0E: "I"},
    2: {0x02: "8d"},
    3: {0x02: "2dH", 0x14: "2dH", 0x26: "4d4Hd"},
    4: {
        0x02: (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1),
        0x04: "16H",
        0x24: "dH",
        0x2E: (2, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 3),
        0x30: "10d",
    },
    5: {0x02: "8H2f4d", 0x42: "16H"},
    6: {
        0x02: "3d3H",
        0x20: "10d2H",
        0x74: (1, 1, 4, 4, 3, 3),
        0x76: (1, 1, 8, 2, 1, 1, 1, 1),
        0x78: (1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1),
        0x7A: (1, 8, 1, 3, 3),
        0x7C: (1, 5, 1, 3, 3, 3),
    },
    7: {0x02: "2H7d"},
    raw.WINDOW: {0x02: "4d"},
    raw.PLOTTER: {0x02: "8d"},
    raw.SYMBOL: {0x14: "3H4d6Hd"},
}
OBJECT = {0x08: "3I2f5d", 0x4C: "H"}
OBJECTS = {
    raw.LINE: {0x50: "2dH", 0x62: (15, 1)},
    raw.RECTANGLE: {0x50: "2d"},
    raw.ROUND: {0x50: "4dH", 0x72: (14, 1, 1)},
    raw.TEXT: {0x50: "2d"},
    raw.LINEAR: {0x50: "5d", 0x78: (6, 4, 1, 1, 1, 1, 1, 1)},
    raw.BEZIER: {0x50: "6d"},
    raw.ANGULAR: {0x50: "4d3f", 0x7C: (8, 1, 3, 1, 1, 1, 1)},
}
TEXT_LENGTH = 0x61
NAMES_END, NUMBERS, LAST = 0x5B, "4dH", 0x7D  # where a copy of a symbol has its sizes here, which are later there


def _turned(value, bits):
    """A word with its parts in the other order. They're from the lowest here."""
    found = 0
    for size in bits:
        found = found << size | value & (1 << size) - 1
        value >>= size
    return found


def _numbers(data, places, before, after):
    for place, form in places.items():
        if isinstance(form, tuple):
            (value,) = struct.unpack_from(before + "H", data, place)
            turned = _turned(value, form if before == "<" else form[::-1])
            struct.pack_into(after + "H", data, place, turned)
        else:
            # Any bytes there are stay the same, even if they aren't a number.
            for size in _sizes(form):
                data[place : place + size] = data[place : place + size][::-1]
                place += size


def _sizes(form):
    count = ""
    for letter in form:
        if letter.isdigit():
            count += letter
        else:
            yield from [struct.calcsize("<" + letter)] * int(count or 1)
            count = ""


def _record(record, to_mac):
    """One record the other way round."""
    data, (before, after) = bytearray(record), "<>" if to_mac else "><"
    status = data[1] >> 3 if to_mac else data[1] & raw.STATUS
    if status != raw.OBJECT:
        _numbers(data, {0: OWN, **SETTINGS.get(status, {})}, before, after)
        return bytes(data)
    kind = data[0x4E] & 15 if to_mac else data[0x4E] >> 4
    _numbers(data, {0: FIRST_WORD, **OBJECT, 0x4E: CLASS, **OBJECTS.get(kind, {})}, before, after)
    data[3] = _turned(data[3], TEXT_SIZES if to_mac else TEXT_SIZES[::-1])
    if kind == raw.TEXT:
        bits = (7, 1) if to_mac else (1, 7)
        data[TEXT_LENGTH] = _turned(data[TEXT_LENGTH], bits)
    elif kind == raw.PLACED:
        _numbers(data, {0x59: (1, 15)}, before, after)
        if to_mac:
            # The byte that's moved is never used.
            data[NAMES_END : LAST + 1] = data[LAST : LAST + 1] + data[NAMES_END:LAST]
            _numbers(data, {NAMES_END + 1: NUMBERS}, before, after)
        else:
            _numbers(data, {NAMES_END + 1: NUMBERS}, before, after)
            data[NAMES_END : LAST + 1] = data[NAMES_END + 1 : LAST + 1] + data[NAMES_END : NAMES_END + 1]
    return bytes(data)


def swapped(data, to_mac):
    """All of a file, but for a part of a record at its end."""
    whole = len(data) // raw.SIZE * raw.SIZE
    records = (_record(data[place : place + raw.SIZE], to_mac) for place in range(0, whole, raw.SIZE))
    return b"".join(records) + data[whole:]
