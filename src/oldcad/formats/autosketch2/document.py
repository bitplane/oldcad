"""The parts of an AutoSketch 2.0 file, as they're stored.

There's a header with the settings, and then the objects one after another, where a group has a
record before what's in it and one after. The header and every record end with a check value.
Numbers are little-endian, and places and sizes are in the drawing's own unit.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"AutoSketch drawing database\r\n\x1a"
START = 0x2AA  # of the objects

# Places in the header
COUNT, EXTENT, LIMITS, STYLE_SIZE = 0x28, 0x30, 0x40, 0x50
CURRENT_LAYER, CURRENT_COLOUR, CURRENT_STYLE = 0x54, 0x58, 0x5C
TEXT_HEIGHT, SEGMENTS, FRAME = 0x6C, 0xA0, 0xA4
UNITS, DIGITS, FRACTIONS, SUFFIX = 0x18C, 0x190, 0x194, 0x198
FONT, CHECKED, VIEW, VIEW_DOT, LAYERS_SHOWN = 0x204, 0x24C, 0x272, 0x282, 0x29E

# Places in a record
BOX, LAYER, COLOUR, STYLE, FLAGS, SORT, INSIDE = 4, 20, 24, 28, 32, 36, 38
CHECK = 4  # bytes at its end
SMALLEST = INSIDE + CHECK
IN_GROUP = 4  # in the flags

POINT, LINE, PATH, END, DIMENSION, TEXT, CIRCLE, ARC, GROUP, FRAMES, FILL = 1, 2, 4, 5, 6, 7, 8, 9, 10, 16, 17
SIZES = {POINT: 50, LINE: 58, END: 42, DIMENSION: 354, CIRCLE: 54, ARC: 62, GROUP: 50, FRAMES: 90}
OPEN, CLOSED, CURVE, CLOSED_CURVE = range(4)  # the sorts of path
PATH_COUNT, PATH_POINTS = 46, 54
FILL_COUNT, FILL_POINTS = 51, 74
TEXT_LENGTH, LETTERS = 154, 158
DEEPEST = 100  # groups in groups


@dataclass
class Record:
    """An object, or a group with more of them in it."""

    kind: int
    data: bytes  # all of it, with its check value
    members: list = field(default_factory=list)
    end: bytes = b""  # the record that ends a group

    def to_bytes(self):
        return self.data + b"".join(member.to_bytes() for member in self.members) + self.end

    def number(self, place):
        return struct.unpack_from("<H", self.data, place)[0]

    def floats(self, place, count):
        found = struct.unpack_from(f"<{count}f", self.data, place)
        if not all(map(math.isfinite, found)):
            raise FormatError("An object has a place that isn't a number")
        return found

    def points(self, place, count):
        values = self.floats(place, 2 * count)
        return list(zip(values[::2], values[1::2], strict=True))

    def string(self, place, size):
        return self.data[place : place + size].split(b"\0")[0].decode("latin-1")


@dataclass
class Document:
    head: bytes
    records: list = field(default_factory=list)
    tail: bytes = b""  # anything after the last whole object
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not data.startswith(MAGIC):
            raise UnknownFormat("Not an AutoSketch 2.0 drawing")
        document = cls(data[:START])
        if len(data) < START:
            document.problem = "The file is cut short"
        else:
            if checksum(data[CHECKED : START - CHECK]) != struct.unpack_from("<I", data, START - CHECK)[0]:
                document.problem = "The header is damaged, or it's from another version of AutoSketch"
            document._read(data)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data):
        """Read the objects, where the ones after the start of a group are in it until it ends."""
        open_groups, place = [], START
        while place < len(data):
            size = _size(data, place)
            if not size:
                self.problem = self.problem or "There's something in the file that isn't an object"
                break
            if place + size > len(data):
                self.problem = self.problem or "The file is cut short"
                break
            record = Record(struct.unpack_from("<H", data, place)[0], data[place : place + size])
            if checksum(record.data[:-CHECK]) != struct.unpack("<I", record.data[-CHECK:])[0]:
                self.problem = self.problem or "An object is damaged"
            if record.kind == END:
                if not open_groups:
                    self.problem = self.problem or "A group ends that didn't start"
                    break
                open_groups.pop().end = record.data
            else:
                (open_groups[-1].members if open_groups else self.records).append(record)
                if record.kind == GROUP:
                    if len(open_groups) >= DEEPEST:
                        self.problem = self.problem or "There are too many groups in groups"
                        place += size
                        break
                    open_groups.append(record)
            place += size
        if open_groups:
            self.problem = self.problem or "A group doesn't end"
        self.tail = data[place:]

    def to_bytes(self):
        return self.head + b"".join(record.to_bytes() for record in self.records) + self.tail

    def number(self, place):
        return struct.unpack_from("<H", self.head, place)[0] if place + 2 <= len(self.head) else 0

    def float(self, place):
        value = struct.unpack_from("<f", self.head, place)[0] if place + 4 <= len(self.head) else 0
        return value if math.isfinite(value) else 0

    def double(self, place):
        """A number in the order that Acorn's processors had them, with the half that has the exponent first."""
        if place + 8 > len(self.head):
            return 0
        value = struct.unpack("<d", self.head[place + 4 : place + 8] + self.head[place : place + 4])[0]
        return value if math.isfinite(value) else 0

    @property
    def suffix(self):
        """What comes after a measurement, such as "mm"."""
        return self.head[SUFFIX : SUFFIX + 4].split(b"\0")[0].decode("latin-1").strip()


def _size(data, place):
    """How long a record is, or None if it isn't one."""
    if place + SMALLEST > len(data):
        # It's the start of one that's cut short, if it's anything.
        return SMALLEST
    kind = struct.unpack_from("<H", data, place)[0]
    if kind in SIZES:
        return SIZES[kind]
    # The ones that have a count of what's in them, how many bytes are there without that, and in each.
    where, code, size, each = {
        PATH: (PATH_COUNT, "<I", PATH_POINTS + CHECK, 8),
        FILL: (FILL_COUNT, "<B", FILL_POINTS + CHECK, 8),
        TEXT: (TEXT_LENGTH, "<I", LETTERS + CHECK, 1),
    }.get(kind, (0, "", 0, 0))
    if not code:
        return None
    if place + size > len(data):
        return size
    return size + each * struct.unpack_from(code, data, place + where)[0]


def checksum(data):
    """The check value that's after the header and each record."""
    value = 0xBEAD
    for byte in data:
        value = ((value << 1 & 0xFFFFFFFF) | (value >> 15 & 1)) ^ byte
    return value


def sealed(data):
    """A record with its check value."""
    return bytes(data) + struct.pack("<I", checksum(data))


def double(value):
    """The bytes of a number that `Document.double` reads."""
    data = struct.pack("<d", value)
    return data[4:] + data[:4]


def accepts(data):
    """Whether it could be one, from as much of the start of it as there is."""
    start = bytes(data[: len(MAGIC)])
    return len(start) >= 16 and MAGIC.startswith(start)
