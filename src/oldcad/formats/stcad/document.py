"""The records of an ST CAD drawing, as they're stored.

The file is plain text without a header. Each record is six lines: a letter for the kind, x, y, a
text, and another x and y. The numbers are dots of the screen, from its top left corner down.

The program always saves one record more than the drawing has. That's the next free one in its
memory: mostly it's empty, but it can be what was taken back, or something from another drawing.
"""

import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.atari import decode, encode

LINE, ON, FRAME, CIRCLE, OVAL, ARC, POINT, TEXT, EMPTY = "L", "K", "F", "C", "O", "A", "P", "X", "\0"
MOST = 800  # records that the program can open
MOST_LETTERS = 10
FURTHEST = 32767
ENDING = b"\x1a\0 \t\r\n"  # what can be after the last record
_NUMBER = rb" {0,20}(-?[0-9]{1,5})(?:\.[0-9]{0,20})? {0,20}\r\n"  # the program drops what's after a full stop
_RECORD = re.compile(rb"([LKFCOAPX\0])\r\n" + _NUMBER * 2 + rb"([^\r\n]{0,255})\r\n" + _NUMBER * 2)


@dataclass
class Record:
    kind: str = EMPTY
    x: int = 0
    y: int = 0
    text: str = ""
    x2: int = 0
    y2: int = 0
    raw: bytes = field(default=b"", repr=False, compare=False)  # as it was in the file

    def to_bytes(self):
        if self.raw:
            return self.raw
        numbers = [b"%d" % value for value in (self.x, self.y, self.x2, self.y2)]
        lines = self.kind.encode(), *numbers[:2], bytes(encode(self.text)), *numbers[2:]
        return b"".join(line + b"\r\n" for line in lines)


@dataclass
class Document:
    records: list = field(default_factory=list)  # with the one that isn't part of the drawing
    rest: bytes = b""  # after the last whole one
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not an ST CAD drawing")
        records, place = [], 0
        while found := _match(data, place):
            kind, x, y, text, x2, y2 = found.groups()
            records.append(Record(kind.decode(), int(x), int(y), decode(text), int(x2), int(y2), found[0]))
            place = found.end()
        rest = bytes(data[place:])
        problem = "The file is damaged, or it's cut short" if rest.strip(ENDING) else ""
        if problem and not tolerant:
            raise FormatError(problem)
        return cls(records, rest, problem)

    @property
    def spare(self):
        """The record that isn't part of the drawing. A file that's cut short has lost it."""
        return None if self.problem else self.records[-1]

    @property
    def objects(self):
        """The records of the drawing. There can be empty ones among them."""
        return self.records if self.problem else self.records[:-1]

    def to_bytes(self):
        return b"".join(record.to_bytes() for record in self.records) + self.rest


def _match(data, place=0):
    """One record, if there's a whole one that the program could open."""
    found = _RECORD.match(data, place)
    return found if found and all(abs(int(found[group])) <= FURTHEST for group in (2, 3, 5, 6)) else None


def accepts(data):
    """Whether it's one. Nothing in the file says so, but few others start with a record like these."""
    return bool(_match(data))
