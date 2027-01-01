"""The header and the records of a CAD project drawing, as they're stored.

Numbers have their high byte first. Places are in hundred-thousandths of a millimetre on the paper,
with y going down from the top left corner of the sheet.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEAD = struct.Struct(">68sIHBB12si")
RECORD = struct.Struct(">5i2H12s")
HEADER, SIZE = HEAD.size, RECORD.size  # bytes
SUMMED = struct.Struct(">6i")  # the part of a record that's in the checksum
UNITS = 100000  # in a millimetre
FURTHEST = (1 << 31) - 1
GROUP, PATH, WORD, TEXT, TURNED, SCREEN = 200, 201, 202, 199, 198, 300  # types of record
CORNERS, CIRCLE, ARC, ROUNDED = -201, -5, -7, -8
HOLDERS = GROUP, SCREEN, PATH, WORD  # which start with how many of the records after them belong to them
TYPES = (*HOLDERS, TEXT, TURNED, CORNERS, CIRCLE, ARC, ROUNDED)
POINT = 999  # the second number of a path that's the cross for a point
LETTERS = 12  # in one record
END = b"\xaa\xaa"  # of every record that isn't a text or a group
SMALLEST_SHEET = 5  # DIN A
POWER = 512  # the exponent of a scale from 1 up to 2. Each one more is twice as much
MOST_POWERS = 40  # more or less than that, which no drawing needs


@dataclass
class Header:
    """The sheet and its scale. `notes` are some lines that the file manager can show."""

    sheet: int = 4  # DIN A
    upright: bool = False
    scale: float = 1  # how many times smaller things are on the paper
    notes: bytes = bytes(68)
    rest: bytes = bytes(12)
    checksum: int = 0

    @classmethod
    def parse(cls, data):
        notes, fraction, power, sheet, upright, rest, checksum = HEAD.unpack_from(data)
        power -= POWER
        if abs(power) > MOST_POWERS or sheet > SMALLEST_SHEET or upright not in (0, 255) or fraction >> 31:
            raise UnknownFormat("Not a CAD project drawing")
        return cls(sheet, bool(upright), math.ldexp(1 + fraction / (1 << 31), power), notes, rest, checksum)

    def to_bytes(self):
        part, power = math.frexp(self.scale)
        fraction = round((part * 2 - 1) * (1 << 31))
        if fraction >> 31:
            fraction, power = 0, power + 1
        upright, power = 255 * self.upright, power - 1 + POWER
        return HEAD.pack(self.notes, fraction, power, self.sheet, upright, self.rest, self.checksum)


@dataclass
class Record:
    type: int
    box: tuple  # the left, top, right and bottom, or two corners of a path
    look: int = 0
    line: int = 0
    rest: bytes = bytes(12)

    @classmethod
    def parse(cls, data, place=0):
        kind, *box, look, line, rest = RECORD.unpack_from(data, place)
        return cls(kind, tuple(box), look, line, rest)

    def to_bytes(self):
        return RECORD.pack(self.type, *self.box, self.look, self.line, self.rest)

    @property
    def count(self):
        """How many of the records after it belong to it."""
        return int.from_bytes(self.rest[:4], "big") if self.type in HOLDERS else 0

    @property
    def is_point(self):
        return self.type == PATH and int.from_bytes(self.rest[4:8], "big") == POINT

    @property
    def angles(self):
        """Where an arc starts and ends, in tenths of a degree."""
        return struct.unpack_from(">2i", self.rest)


@dataclass
class Document:
    header: Header
    records: list = field(default_factory=list)
    rest: bytes = b""  # of a record that's cut short
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a CAD project drawing")
        header = Header.parse(data)
        records = [Record.parse(data, place) for place in _places(data)]
        new = cls(header, records, bytes(data[HEADER + SIZE * len(records) :]))
        if new.rest:
            new.problem = "The file is cut short"
        elif records and header.checksum != checksum(records):
            new.problem = "The file is damaged, as its checksum is wrong"
        if new.problem and not tolerant:
            raise FormatError(new.problem)
        return new

    def to_bytes(self):
        return self.header.to_bytes() + b"".join(record.to_bytes() for record in self.records) + self.rest


def _places(data):
    return range(HEADER, len(data) - SIZE + 1, SIZE)


def checksum(records):
    """What the program adds up when it saves and opens a file. It forgets the highest two bits before each number."""
    total = 0
    for record in records:
        for number in SUMMED.unpack_from(record.to_bytes()):
            total = (total & 0x3FFFFFFF) + number
    return (total + (1 << 31)) % (1 << 32) - (1 << 31)


def accepts(data):
    """Whether it's one. Nothing in the file says so, so the sheet and most of the records have to look like one."""
    if len(data) < HEADER:
        return False
    try:
        header = Header.parse(data)
    except FormatError:
        return False
    if any(0 < letter < 32 and letter not in (10, 13) for letter in header.notes):
        return False
    records = [Record.parse(data, place) for place in _places(data)]
    if not records:
        # An empty drawing is only a header, whose checksum is left over from another.
        return len(data) == HEADER
    return sum(map(_usual, records)) * 4 >= len(records) * 3


def _usual(record):
    if record.type not in TYPES:
        return False
    if record.type in (PATH, CORNERS, CIRCLE, ARC, ROUNDED):
        return record.rest[-2:] == END
    return record.type in (TEXT, TURNED) or record.count < 1 << 24
