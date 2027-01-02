"""The records of a Generic CADD file, as they're stored.

A drawing has a header with the settings that it was saved with, and then rows of 10 bytes. Each thing has a row that
says what it is, and how many more there are to it. Most of those have their own number, and a point. Components,
fonts and the drawings of Level 3 have the same rows, with nothing before them.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

POINT, LINE, CIRCLE, ARC, ELLIPSE, CURVE, BEZIER = 1, 2, 10, 11, 12, 13, 14
LETTER, LETTER_END, PLACED_LETTER, TEXT = 20, 21, 22, 24
COMPONENT, COMPONENT_END, PLACED_COMPONENT = 30, 31, 32
FILL, FILL_END, PLACED_FILL = 40, 41, 42
HATCH, HATCH_END, PLACED_HATCH, DASHES = 50, 51, 52, 53
LINEAR, ANGLE, RADIUS, DIAMETER, LEADER = 62, 63, 64, 65, 66
ATTRIBUTE, ATTRIBUTE_END, PLACED_ATTRIBUTE, INNER_ATTRIBUTE = 70, 71, 72, 73
VIEW, LAYER = 100, 102

ROW = 10
END = b"\xff\xff" + bytes(8)
DOS_END = b"\x1a"  # a file with only settings has this, and no rows
MAKER = b"GENERIC CADD"
VERSIONS = 1, 3  # what the first byte is in version 5 and in version 6
OLD = 1
# The fewest rows that there are to each after the first.
ROWS = {
    POINT: 1, LINE: 2, CIRCLE: 2, ARC: 3, ELLIPSE: 4, CURVE: 2, BEZIER: 4,
    LETTER: 3, LETTER_END: 1, PLACED_LETTER: 5, TEXT: 8,
    COMPONENT: 3, COMPONENT_END: 1, PLACED_COMPONENT: 5,
    FILL: 2, FILL_END: 1, PLACED_FILL: 4, HATCH: 2, HATCH_END: 1, PLACED_HATCH: 4, DASHES: 3,
    LINEAR: 17, ANGLE: 17, RADIUS: 17, DIAMETER: 17, LEADER: 8,
    ATTRIBUTE: 8, ATTRIBUTE_END: 1, PLACED_ATTRIBUTE: 8, INNER_ATTRIBUTE: 8,
    VIEW: 3, LAYER: 1,
}  # fmt: skip
SHAPES = POINT, LINE, CIRCLE, ARC, ELLIPSE, CURVE, BEZIER
STARTS = {
    LETTER: LETTER_END,
    COMPONENT: COMPONENT_END,
    FILL: FILL_END,
    HATCH: HATCH_END,
    ATTRIBUTE: ATTRIBUTE_END,
}
# Version 5 says that these have two more rows than they do.
TOO_MANY = {PLACED_COMPONENT: 7, PLACED_FILL: 6, PLACED_HATCH: 6}
MOST_ROWS = 0xFFFF
FURTHEST = 1e30  # that a number can be from 0
CUT = "The file is cut short"

# Where the settings are in the header.
COUNT, BOX, UNIT, PER_UNIT, SCREEN, METRIC, SIGN = 0x42, 0x46, 0x64, 0x66, 0x78, 0x88, 0x90
LAYER_NOW, LINE_SCALE, FONT, UNIT_AGAIN = 0xB0, 0x140, 0x158, 0x1AF
LEAST_HEADER = 0x1B0


@dataclass
class Record:
    """One thing in the file, or the start or end of a definition."""

    head: bytes  # its first row
    rows: list  # and the others

    @property
    def kind(self):
        return self.head[2]

    @property
    def layer(self):
        return self.head[3]

    @property
    def inside(self):
        """The number of the component that it's in, or 0."""
        return self.head[4]

    @property
    def colour(self):
        return self.head[5]

    @property
    def style(self):
        return self.head[6]

    @property
    def width(self):
        """How wide its lines are, or the number of a component."""
        return self.head[7]

    def numbers(self, row):
        """The two numbers in a row, which are mostly a point."""
        return struct.unpack_from("<2f", self.rows[row], 2)

    def points(self, count=None):
        return [self.numbers(row) for row in range(len(self.rows) if count is None else count)]

    def name(self, row):
        """Some letters after how many there are. They go on past the end of the row if there's no room."""
        data = b"".join(self.rows[row:])
        return data[1 : 1 + data[0]]


def record(kind, rows, layer=0, inside=0, colour=0, style=0, width=0):
    """A new one, from its rows."""
    if len(rows) > MOST_ROWS:
        raise FormatError("Something has too many points for Generic CADD")
    head = bytes([0, 0, kind, layer, inside, colour, style, width]) + len(rows).to_bytes(2, "little")
    return Record(head, rows)


def row(number, *values):
    """A row with its number, and up to two others."""
    return struct.pack("<H2f", number, *(*values, 0, 0)[:2])


@dataclass
class Document:
    head: bytes = b""  # all that's before the rows
    records: list = field(default_factory=list)
    end: bytes = END
    problem: str = field(default="", compare=False)

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Generic CADD file")
        start = struct.unpack_from("<I", data, 1)[0] if _has_header(data) else 0
        document = cls(bytes(data[:start]), end=b"")
        for place, found in _records(data, start, document.version == OLD):
            if isinstance(found, str):
                document.problem = found
                if not tolerant:
                    raise FormatError(found)
            elif found is None:
                document.end = bytes(data[place:])
            else:
                document.records.append(found)
        return document

    def to_bytes(self):
        """The file. Version 5's rows are counted as it does."""
        return self.head + b"".join(part for one in self.records for part in (one.head, *one.rows)) + self.end

    @property
    def version(self):
        return self.head[0] if self.head else None

    def setting(self, place, kind="f"):
        """One of the settings in the header, or None if there's no header."""
        return struct.unpack_from("<" + kind, self.head, place)[0] if self.head else None

    def word(self, place):
        return self.head[place + 1 : place + 1 + self.head[place]] if self.head else b""


def accepts(data):
    """Whether it's a drawing, or a component, a font or a drawing of Level 3, which don't say what they are.

    All of their rows have to be right. First CADD's files for the PC have rows like these, but never the last one.
    """
    if _has_header(data):
        return True
    if data[:2] != bytes(2) or data[2:3] in (b"", b"\0") or len(data) % ROW or data[-ROW : -ROW + 2] != END[:2]:
        return False
    return all(found is None or isinstance(found, Record) and _is_sound(found) for _, found in _records(data, 0, False))


def _has_header(data):
    if data[:1] not in (bytes([version]) for version in VERSIONS) or data[6 : 6 + len(MAKER)] != MAKER:
        return False
    start = struct.unpack_from("<I", data, 1)[0] if len(data) > ROW else 0
    return LEAST_HEADER <= start <= len(data)


def _is_sound(one):
    """Whether its points are numbered, and can be in a drawing."""
    if one.kind not in SHAPES:
        return True
    numbers = [value for point in one.points() for value in point]
    return all(int.from_bytes(row[:2], "little") == number for number, row in enumerate(one.rows, 1)) and all(
        not value or 1e-20 < abs(value) < 1e15 for value in numbers
    )


def _records(data, place, old):
    """Each record with its place. The last is None for the end of them, or words that say what's wrong."""
    while True:
        head = bytes(data[place : place + ROW])
        if head[:2] == END[:2] or head[:1] == DOS_END:
            yield place, None
            return
        if len(head) < ROW:
            yield place, CUT
            return
        kind, count = head[2], int.from_bytes(head[8:], "little")
        if head[:2] != bytes(2) or kind not in ROWS or count < ROWS[kind]:
            yield place, f"There's something unknown at {place}"
            return
        if old and TOO_MANY.get(kind) == count:
            count -= 2
        rows = [bytes(data[at : at + ROW]) for at in range(place + ROW, place + ROW * (count + 1), ROW)]
        if len(rows) < count or rows and len(rows[-1]) < ROW:
            yield place, CUT
            return
        found = Record(head, rows)
        if kind in SHAPES and not all(map(math.isfinite, (value for point in found.points() for value in point))):
            yield place, f"A number is damaged at {place}"
            return
        yield place, found
        place += ROW * (count + 1)
