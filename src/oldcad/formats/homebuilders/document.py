"""The parts of a Home Builders CAD project, as they're stored.

A project is four files with the same name. The one that ends in `.COORDINATES` has a row of 11 whole numbers for each
part, and is the only one that a drawing can be known by. `.CUSTOM` has rows like those for the corners of areas, `.TEXT`
has the words of the labels, and nobody knows what `.TYPES` is for, as it's always 0. Places are in sixtieths of an inch
from the top left, going right and down.
"""

import re
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.homebuilders import tables

INCH = 60  # units
COLUMNS = 11
COORDINATES, CUSTOM, TEXT, TYPES = ENDINGS = ".coordinates", ".custom", ".text", ".types"
USUAL_TYPES = b"0\n"
MOST_RECORDS = 2000  # that are read. The program only has room for 450
MOST_BYTES = 1 << 20  # of a file that goes with the drawing
FURTHEST = 10**9
ROW = re.compile(rb"[ \t]*[-+]?\d{1,10}[ \t]*(?:,[ \t]*[-+]?\d{1,10}[ \t]*){10}\r?")
LABEL = re.compile(rb"[ \t]*(-?\d{1,10}),(-?\d{1,10}),")


@dataclass(frozen=True)
class Record:
    """A row of numbers, and how it was written."""

    numbers: tuple
    row: bytes = field(default=b"", compare=False)

    code = property(lambda self: self.numbers[0])
    start = property(lambda self: self.numbers[1:3])
    end = property(lambda self: self.numbers[3:5])
    size = property(lambda self: self.numbers[5])  # mostly how thick it is
    host = property(lambda self: self.numbers[6])  # the number of what it's part of, or -1
    turn = property(lambda self: self.numbers[7])  # in degrees, or the number of an area's corners in the other file
    low = property(lambda self: self.numbers[8])
    high = property(lambda self: self.numbers[9])
    number = property(lambda self: self.numbers[10])

    def moved(self, across, down):
        if not across and not down:
            return self
        code, x, y, right, bottom, *rest = self.numbers
        return Record((code, x + across, y + down, right + across, bottom + down, *rest))

    def to_bytes(self):
        return self.row or ",".join(map(str, self.numbers)).encode() + b"\n"


@dataclass(frozen=True)
class Label:
    """The words of a label. The program counts one letter more than there are, which is the end of the line."""

    number: int  # of its record
    words: bytes
    row: bytes = field(default=b"", compare=False)

    def to_bytes(self):
        return self.row or b"%d,%d,%s\n" % (self.number, len(self.words) + 1, self.words)


@dataclass
class Document:
    records: list = field(default_factory=list)
    corners: list | None = None  # of areas, which are None if the file wasn't there
    labels: list | None = None
    types: bytes | None = None
    problem: str = ""
    rest: bytes = b""  # what couldn't be read after that

    @classmethod
    def parse(cls, data, tolerant=False, beside=None):
        """Read a project, given what's in its main file and in any of the others, by the ends of their names."""
        if not accepts(data):
            raise UnknownFormat("Not a Home Builders CAD project")
        document = cls()
        document.records, document.problem, document.rest = _records(data)
        beside = beside or {}
        document.types = beside.get(TYPES)
        problem = ""
        if CUSTOM in beside:
            document.corners, problem, _ = _records(beside[CUSTOM])
        document.problem = document.problem or problem and f"{problem}, in the file with the corners of areas"
        if TEXT in beside:
            document.labels = _labels(beside[TEXT])
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_files(self):
        """The bytes of all four files. The program doesn't open a project if one is missing, so there are always four."""
        rows = [record.to_bytes() for record in self.records]
        return {
            COORDINATES: b"".join(rows) + self.rest,
            CUSTOM: b"".join(record.to_bytes() for record in self.corners or ()),
            TEXT: b"".join(label.to_bytes() for label in self.labels or ()),
            TYPES: USUAL_TYPES if self.types is None else self.types,
        }


def _records(data):
    """The records in a file, what's wrong with it if anything is, and what's left from there on."""
    found, place = [], 0
    while place < len(data):
        end = data.find(b"\n", place) + 1 or len(data)
        row = data[place:end]
        if row.strip():
            if not ROW.fullmatch(row.removesuffix(b"\n")):
                whole = row.endswith(b"\n")
                return found, "A row isn't 11 numbers" if whole else "The file is cut short", data[place:]
            numbers = tuple(map(int, row.split(b",")))
            if max(map(abs, numbers)) > FURTHEST:
                return found, "There's a number that can't be right", data[place:]
            if len(found) >= MOST_RECORDS:
                return found, f"It has more than {MOST_RECORDS} parts", data[place:]
            found.append(Record(numbers, row))
        elif found:
            # An empty row goes with the one before it, so that it isn't lost.
            found[-1] = replace(found[-1], row=found[-1].row + row)
        place = end
    return found, "", b""


def _labels(data):
    """The labels in a file. Each says how long it is, as the program can put the end of a line in one."""
    found, place = [], 0
    while len(found) < MOST_RECORDS and (start := LABEL.match(data, place)):
        number, size = int(start[1]), int(start[2])
        end = start.end() + size - 1
        if size < 1 or data[end : end + 1] != b"\n":
            end = data.find(b"\n", start.end())
            end = len(data) if end < 0 else end
        found.append(Label(number, data[start.end() : end], data[place : end + 1]))
        place = end + 1
    return found


def accepts(data):
    """Whether it's the main file of a project: rows of 11 numbers, for parts that the program has."""
    data = bytes(data[:4096])
    rows = data.split(b"\n")
    if len(data) == 4096:
        rows = rows[:-1]
    last, found = -1, 0
    for row in rows:
        if not row.strip():
            continue
        if not ROW.fullmatch(row):
            break
        code, *_, host, turn, low, high, number = map(int, row.split(b","))
        usual = tables.is_known(code) and host >= -1 and -360 <= turn <= 1000 and low <= high
        if not usual or number <= last:
            # The program's library of parts has rows like these too, but they aren't numbered.
            return False
        last = number
        found += 1
    return found > 0
