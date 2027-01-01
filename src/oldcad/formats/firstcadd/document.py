"""The records of a First CADD 1.0 file, as they're stored.

Drawings, components and fonts are all the same: rows of 10 bytes, with nothing before them. Each thing has a row that
says what it is, and then its points, or the name of what it's a copy of. Definitions of components and letters come
first, between a row that starts them and one that ends them.

On the Atari, numbers have the high byte first, and fractions are in Motorola's Fast Floating Point. The converter that
comes with the program turns those into the PC's own numbers, for Generic CADD.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

POINT, LINE, RECTANGLE, POLYGON, CIRCLE, ARC, ELLIPSE, CURVE = 1, 2, 3, 4, 10, 11, 12, 13
LETTER, LETTER_END, PLACED_LETTER = 20, 21, 22
COMPONENT, COMPONENT_END, PLACED_COMPONENT = 30, 31, 32

ROW = 10
END = b"\xff\xff" + bytes(8)
# How many rows of points there are in each, and then of a name.
SHAPES = {POINT: 1, LINE: 2, RECTANGLE: 4, POLYGON: 2, CIRCLE: 2, ARC: 3, ELLIPSE: 4}
STARTS = {LETTER: LETTER_END, COMPONENT: COMPONENT_END}
PLACED = PLACED_LETTER, PLACED_COMPONENT
POINTS = SHAPES | dict.fromkeys(STARTS, 1) | dict.fromkeys(STARTS.values(), 1) | dict.fromkeys(PLACED, 3)
NAMED = *STARTS, *PLACED
NAME_ROWS = 2
LONGEST_NAME = 12  # bytes
MOST_ROWS = 0xFFFF
FURTHEST = 2.0**62  # that a number can be from 0 on both computers
NOTHING = 2.0**-65  # what the converter turns 0 into
CUT = "The file is cut short"


def unpack_float(data):
    """A number in Motorola's Fast Floating Point: 24 bits after the point, then a sign and a power of two."""
    size = int.from_bytes(data[:3], "big")
    return math.ldexp(-size if data[3] & 0x80 else size, (data[3] & 0x7F) - 64 - 24)


def pack_float(value):
    """The nearest number that there is to this one."""
    part, power = math.frexp(abs(value))
    size = round(part * (1 << 24))
    if size == 1 << 24:
        size, power = size >> 1, power + 1
    if not size or power < -64:
        return bytes(4)
    if power > 63:
        raise FormatError("A number is too big for First CADD")
    return size.to_bytes(3, "big") + bytes([power + 64 | (0x80 if value < 0 else 0)])


@dataclass
class Record:
    """One thing in the file, or the start or end of a definition."""

    kind: int
    layer: int = 0
    component: int = 0  # the number of the one that it starts, is in, or is a copy of. The program goes by the names
    colour: int = 1
    style: int = 0
    detail: int = 0  # how many sides a polygon has, or which letter it is. Otherwise it's left from something before
    points: list = field(default_factory=list)  # for a copy: where it goes, its two scales, and its angle and a 0
    name: bytes = b""
    rows: bytes | None = field(default=None, repr=False, compare=False)  # just as they were in the file


@dataclass
class Document:
    records: list = field(default_factory=list)
    for_pc: bool = False  # it's been through the converter
    end: bytes = END
    problem: str = field(default="", compare=False)

    @property
    def is_font(self):
        """Whether it only has letters. Those files don't have the last row."""
        kinds = [record.kind for record in self.records if record.kind in POINTS and record.kind not in SHAPES]
        return bool(kinds) and self.records[-1].kind == LETTER_END and {*kinds} == {LETTER, LETTER_END}

    @property
    def is_converted(self):
        """Whether the converter made it from one for the PC, going by how it writes 0. It leaves out the last row."""
        rows = (row for record in self.records if record.rows for row in _point_rows(record))
        return any(pack_float(NOTHING) in (row[2:6], row[6:]) for row in rows)

    @classmethod
    def parse(cls, data, tolerant=False):
        for_pc = _is_for_pc(data)
        if for_pc is None:
            raise UnknownFormat("Not a First CADD file")
        document = cls(for_pc=for_pc, end=b"")
        place = 0
        while place < len(data):
            if data[place : place + 2] == END[:2] and not for_pc:
                document.end = data[place:]
                break
            try:
                record, place = _record(data, place, for_pc)
            except FormatError as error:
                if not tolerant:
                    raise
                document.problem = str(error)
                break
            document.records.append(record)
        else:
            if not for_pc and not document.is_font and not document.is_converted:
                document.problem = CUT
        if not document.problem:
            document.problem = _unbalanced(document.records)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        return b"".join(_packed(record, self.for_pc) for record in self.records) + self.end


def accepts(data):
    """Whether it's a drawing, a component or a font from First CADD.

    There's nothing at the start that says so. The first thing in it has to be right in every way, and so does the
    start of the next. Generic CADD has the same records on the PC, but always with a last row that converted files
    don't have, and its own way to write 0.
    """
    return _is_for_pc(data) is not None


def _is_for_pc(data):
    """Whether it's the PC's kind of file, or None if it's neither."""
    if data[:ROW] == END and len(data) == ROW:
        return False
    if _starts(data, False):
        return False
    return True if _starts(data, True) and _is_converted(data) else None


def _starts(data, for_pc):
    try:
        record, place = _record(data, 0, for_pc)
        following = data[place : place + ROW]
        if record.kind in (*STARTS.values(), *PLACED) or not all(map(_is_likely, _numbers(record))):
            return False
        return len(following) < ROW or following == END or _kind(following, for_pc) is not None
    except FormatError:
        return False


def _is_likely(number):
    """Whether it can be a place in a drawing, where a file from somewhere else could have anything."""
    return not number or 1e-20 < abs(number) < 1e15


def _numbers(record):
    return [value for point in record.points for value in point]


def _is_converted(data):
    """Whether all of a file for the PC is as the converter leaves it."""
    place = 0
    while place < len(data):
        try:
            record, place = _record(data, place, True)
        except FormatError:
            return False
        if bytes(4) in (row[at : at + 4] for row in _point_rows(record) for at in (2, 6)):
            return False
    return bool(data)


def _point_rows(record):
    count = len(record.points)
    return [record.rows[ROW * number : ROW * (number + 1)] for number in range(count)]


def _kind(row, for_pc):
    """What a row starts and how many more there are to it, or None if it can't be the first of anything."""
    order = "little" if for_pc else "big"
    kind, count = row[2], int.from_bytes(row[8:10], order)
    if row[:2] != bytes(2):
        return None
    if kind == CURVE:
        return (kind, count) if count > 1 else None
    expected = POINTS.get(kind, 0) + (NAME_ROWS if kind in NAMED else 0)
    return (kind, count) if expected and count == expected else None


def _record(data, place, for_pc):
    head = data[place : place + ROW]
    if len(head) < ROW:
        raise FormatError(CUT)
    found = _kind(head, for_pc)
    if not found:
        raise FormatError(f"There's something unknown at {place}")
    kind, count = found
    start, place = place + ROW, place + ROW * (count + 1)
    rows = bytes(data[start:place])
    if len(rows) < ROW * count:
        raise FormatError(CUT)
    record = Record(kind, *head[3:8], rows=rows)
    points = count if kind == CURVE else POINTS[kind]
    order = "little" if for_pc else "big"
    for number in range(points):
        row = rows[ROW * number : ROW * (number + 1)]
        if int.from_bytes(row[:2], order) != number + 1:
            raise FormatError(f"A point is out of order at {start + ROW * number}")
        if for_pc:
            point = struct.unpack("<2f", row[2:])
            if not all(map(math.isfinite, point)):
                raise FormatError(f"A number is damaged at {start + ROW * number}")
        else:
            point = unpack_float(row[2:6]), unpack_float(row[6:])
        record.points.append(tuple(0.0 if abs(value) <= NOTHING else value for value in point))
    if kind in NAMED:
        name = rows[ROW * points :]
        record.name = name[1 : 1 + name[0]] if for_pc else name.partition(b"\0")[0]
    return record, place


def _packed(record, for_pc):
    rows = record.rows
    if rows is None:
        rows = b"".join(_row(number, point, for_pc) for number, point in enumerate(record.points, 1))
        if record.kind in NAMED:
            rows += _name_rows(record.name[:LONGEST_NAME], for_pc)
    count = len(rows) // ROW
    if count > MOST_ROWS:
        raise FormatError("A curve has too many points for First CADD")
    head = bytes([0, 0, record.kind, record.layer, record.component, record.colour, record.style, record.detail])
    return head + count.to_bytes(2, "little" if for_pc else "big") + rows


def _name_rows(name, for_pc):
    """The rows of a name. Neither can start with a 0, as the program takes that for the start of something else."""
    name = bytes([len(name)]) + name if for_pc else name + b"\0"
    rows = bytearray(name.ljust(ROW * NAME_ROWS, b"\0"))
    if len(name) <= ROW + 1:
        rows[ROW + 1] = ord(" ")
    return bytes(rows)


def _row(number, point, for_pc):
    if for_pc:
        return struct.pack("<H2f", number, *(value or NOTHING for value in point))
    return number.to_bytes(2, "big") + b"".join(map(pack_float, point))


def _unbalanced(records):
    """What's wrong with the starts and ends of the definitions, if anything is."""
    ends = []
    for record in records:
        if record.kind in STARTS:
            if ends:
                return "There's a definition inside another one"
            ends.append(STARTS[record.kind])
        elif record.kind in STARTS.values() and (not ends or ends.pop() != record.kind):
            return "A definition ends that never started"
    return "A definition never ends" if ends else ""
