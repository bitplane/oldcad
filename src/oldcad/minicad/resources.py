"""The parts of a Macintosh file that aren't its data: a header with its name and type, and its resources.

MiniCAD+ won't open a drawing without the resources, which are the patterns that you can
change. MacBinary puts all of it in one file, as other computers can only have the data.
"""

import struct

from oldcad.errors import FormatError

BLOCK = 128  # bytes in the header, and what every part is filled up to
SIZES = 83  # where the header has the sizes of the data and the resources
CHECK = 124
FIRST_NUMBER = 2000  # the resource for a pattern has a number that's this much higher than its own
FIRST, LAST = 36, 71  # the patterns that are in a file, and not in the program
KIND = b"ppat"
FORK = struct.Struct(">4I")  # where the resources and the list of them start, and their sizes
MAP_START = 256


def unwrap(data):
    """The header, the data, and what's after it."""
    size = struct.unpack_from(">I", data, SIZES)[0]
    return data[:BLOCK], data[BLOCK : BLOCK + size], data[BLOCK + size :]


def _filled(data):
    return data + bytes(-len(data) % BLOCK)


def wrap(data, fork, name, kind, creator):
    """One file with everything in it."""
    title = name.encode("mac_roman", "replace")[:63]
    header = bytearray(BLOCK)
    header[1 : 2 + len(title)] = bytes([len(title)]) + title
    header[65:73] = kind + creator
    struct.pack_into(">2I", header, SIZES, len(data), len(fork))
    header[122:124] = b"\x81\x81"  # the versions of MacBinary
    return _checked(header) + _filled(data) + _filled(fork)


def resized(header, size):
    """The header for data of another size."""
    header = bytearray(header)
    struct.pack_into(">I", header, SIZES, size)
    return _checked(header)


def _checked(header):
    struct.pack_into(">H", header, CHECK, check(header[:CHECK]))
    return bytes(header)


def check(data):
    """The sum that the header has of itself."""
    total = 0
    for byte in data:
        total ^= byte << 8
        for _ in range(8):
            total = (total << 1 ^ (0x1021 if total & 0x8000 else 0)) & 0xFFFF
    return total


def patterns(fork):
    """The eight rows of dots of each pattern in some resources, by number. There are none if they make no sense."""
    try:
        start, index, _, _ = FORK.unpack_from(fork)
        kinds = index + struct.unpack_from(">H", fork, index + 24)[0]
        found = {}
        for place in range(struct.unpack_from(">H", fork, kinds)[0] + 1):
            kind, count, where = struct.unpack_from(">4sHH", fork, kinds + 2 + 8 * place)
            if kind != KIND:
                continue
            for entry in range(count + 1):
                number, _, at = struct.unpack_from(">hHI", fork, kinds + where + 12 * entry)
                dots = start + (at & 0xFFFFFF) + 4 + 20
                if FIRST <= number - FIRST_NUMBER <= LAST and dots + 8 <= len(fork):
                    found[number - FIRST_NUMBER] = fork[dots : dots + 8]
        return found
    except struct.error:
        return {}


def fork(dots):
    """The resources for a new file, given the dots of all of its patterns by number."""
    data, entries = b"", b""
    for number in range(FIRST, LAST + 1):
        rows = bytes(dots[number])
        if len(rows) != 8:
            raise FormatError("A pattern needs 8 rows of 8 dots")
        entries += struct.pack(">hHII", FIRST_NUMBER + number, 0xFFFF, 0x20 << 24 | len(data), 0)
        pattern = struct.pack(">H3IhI", 1, 28, 78, 0, -1, 0) + rows
        # A picture of 8 by 8 dots, at 72 to an inch, whose colours are after its dots.
        pattern += struct.pack(">IH4h2H3I", 0, 0x8001, 0, 0, 8, 8, 0, 0, 8, 72, 72)
        pattern += struct.pack(">4H3I", 0, 1, 1, 1, 0, 86, 0) + rows
        pattern += struct.pack(">I2H", 1024 + number, 0, 1) + struct.pack(">8H", 0, *[0xFFFF] * 3, 1, 0, 0, 0)
        data += struct.pack(">I", len(pattern)) + pattern
    listed = struct.pack(">HHH4sHH", 28, 28 + 10 + len(entries), 0, KIND, LAST - FIRST, 10) + entries
    size = 24 + len(listed)
    head = FORK.pack(MAP_START, MAP_START + len(data), len(data), size)
    return head + bytes(MAP_START - len(head)) + data + head + bytes(8) + listed
