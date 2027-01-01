"""Files from the old Macintosh, which had two parts and a type.

The data fork is the file as others know it. The resource fork is a small collection of
things with a type and a number each. MacBinary is the usual way to keep both of them,
and the name and type, in one plain file: a header, and then each fork padded to a
multiple of 128 bytes.
"""

import struct
from dataclasses import dataclass

HEADER = 128  # bytes, and each part of the file starts on a multiple of it
START = 16  # bytes, which is all that Pillow has when it asks what a file is
MOST_RESOURCES = 10000


@dataclass
class MacFile:
    data: bytes
    header: bytes = b""  # it's empty if the file only had a data fork
    rest: bytes = b""  # everything after the data

    @classmethod
    def parse(cls, content, kinds):
        """Take a file out of its wrapper, if it has one and is of one of these types."""
        if not is_wrapped(content, kinds):
            return cls(content)
        start, size = HEADER + _more(content), struct.unpack_from(">I", content, 83)[0]
        return cls(content[start : start + size], content[:start], content[start + size :])

    @classmethod
    def new(cls, name, kind, creator, data, resources=None):
        """A wrapped file, with resources by type and number."""
        fork = pack_resources(resources) if resources else b""
        letters = name.encode("mac_roman", "replace")[:63]
        header = bytearray(HEADER)
        header[1 : 2 + len(letters)] = bytes([len(letters)]) + letters
        header[65:73] = kind + creator
        header[73] = 1  # the Finder has seen it
        struct.pack_into(">II", header, 83, len(data), len(fork))
        header[122:124] = b"\x81\x81"  # version 2
        _seal(header)
        return cls(data, bytes(header), bytes(-len(data) % HEADER) + fork + bytes(-len(fork) % HEADER))

    @property
    def resources(self):
        """What's in the resource fork, by type and number. It's empty if there isn't one, or it's damaged."""
        if not self.header:
            return {}
        start = -len(self.data) % HEADER
        size = struct.unpack_from(">I", self.header, 87)[0]
        return read_resources(self.rest[start : start + size])

    def to_bytes(self):
        if not self.header:
            return self.data + self.rest
        old = struct.unpack_from(">I", self.header, 83)[0]
        if old == len(self.data):
            return self.header + self.data + self.rest
        header = bytearray(self.header)
        struct.pack_into(">I", header, 83, len(self.data))
        _seal(header)
        return bytes(header) + self.data + bytes(-len(self.data) % HEADER) + self.rest[-old % HEADER :]


def is_wrapped(content, kinds):
    return len(content) > HEADER and content[0] == 0 and content[65:69] in kinds


def accepts(content, kinds, starts):
    """Whether it could be one of these types, going by how the data fork starts.

    The start of a file only has its name, and a file that's shorter than its header isn't one of them.
    """
    if content.startswith(starts):
        return True
    if len(content) < START:
        return False  # as that's all of it
    if len(content) == START:
        name = content[2 : 2 + content[1]] if len(content) > 2 and content[0] == 0 and 0 < content[1] < 64 else b""
        return bool(name) and min(name) >= 32
    return is_wrapped(content, kinds) and content[HEADER + _more(content) :].startswith(starts)


def _more(content):
    """How long a second header is, which hardly any file has."""
    size = struct.unpack_from(">H", content, 120)[0]
    return size + -size % HEADER


def _seal(header):
    struct.pack_into(">H", header, 124, checksum(header[:124]))


def checksum(data):
    """The sum that a header has of itself."""
    total = 0
    for byte in data:
        total ^= byte << 8
        for _ in range(8):
            total = (total << 1 ^ (0x1021 if total & 0x8000 else 0)) & 0xFFFF
    return total


def read_resources(fork):
    found = {}
    try:
        start, table = struct.unpack_from(">2I", fork)
        types = table + struct.unpack_from(">H", fork, table + 24)[0]
        for number in range((struct.unpack_from(">H", fork, types)[0] + 1) & 0xFFFF):
            kind, count, place = struct.unpack_from(">4sHH", fork, types + 2 + 8 * number)
            for item in range(count + 1):
                if len(found) >= MOST_RESOURCES:
                    return found
                name, _, where = struct.unpack_from(">hHI", fork, types + place + 12 * item)
                where = start + (where & 0xFFFFFF)
                size = struct.unpack_from(">I", fork, where)[0]
                found[kind, name] = fork[where + 4 : where + 4 + size]
    except struct.error:
        pass
    return found


def pack_resources(resources):
    """A resource fork, from the contents by type and number."""
    kinds = {}
    for (kind, number), content in resources.items():
        kinds.setdefault(kind, []).append((number, content))
    data, types, items = b"", b"", b""
    for kind, several in kinds.items():
        types += struct.pack(">4sHH", kind, len(several) - 1, 2 + 8 * len(kinds) + len(items))
        for number, content in several:
            items += struct.pack(">hHII", number, 0xFFFF, len(data), 0)
            data += struct.pack(">I", len(content)) + content
    table = struct.pack(">HHH", 0, 28, 30 + len(types) + len(items)) + struct.pack(">H", len(kinds) - 1) + types + items
    sizes = struct.pack(">4I", 256, 256 + len(data), len(data), 22 + len(table))
    return sizes + bytes(240) + data + sizes + bytes(6) + table
