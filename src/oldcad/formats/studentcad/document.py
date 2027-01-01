"""The records of a STudent-CAD2 drawing, as they're stored.

The file is nothing but records of 110 bytes, one for each object. Whole drawings, libraries and
single macros are all alike, and an empty drawing has no bytes at all. Numbers have their high byte
first, places have y before x, and y goes down from the top left corner of the sheet.
"""

import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.atari import decode

SIZE = 110
HEAD = struct.Struct(">hhIIIIH13sBHI")  # what every record starts with
LOOK = struct.Struct(">9h")
LETTERS = struct.Struct(">40s5h")
MACRO, SIMPLE = 1, 2  # types of record
MARKED, VISIBLE = 1, 2  # bits of the status
(
    BOX,
    ROUNDED,
    CIRCLE,
    ELLIPSE,
    SLICE,
    ELLIPSE_SLICE,
    ARC,
    ELLIPSE_ARC,
    LINE,
    JOINED,
    FREE,
    TEXT,
    PLAIN_BOX,
    PLAIN_ROUNDED,
    PLAIN_CIRCLE,
    PLAIN_ELLIPSE,
) = range(16)
KINDS = 18  # with two that only the maker's list has
# How many numbers a kind has of its own.
SIZES = {
    BOX: 2,
    ROUNDED: 2,
    CIRCLE: 1,
    ELLIPSE: 2,
    SLICE: 3,
    ELLIPSE_SLICE: 4,
    ARC: 3,
    ELLIPSE_ARC: 4,
    LINE: 2,
    PLAIN_BOX: 2,
    PLAIN_ROUNDED: 2,
    PLAIN_CIRCLE: 1,
    PLAIN_ELLIPSE: 2,
}
FILLED = BOX, ROUNDED, CIRCLE, ELLIPSE, SLICE, ELLIPSE_SLICE
CIRCLES = CIRCLE, SLICE, ARC, PLAIN_CIRCLE  # with one radius
BOXES = BOX, ROUNDED, PLAIN_BOX, PLAIN_ROUNDED
MOST_NAME, MOST_LETTERS = 11, 35  # letters that the program takes
MEMORY = 1 << 24  # bytes that a 68000 can have, as the numbers of objects are places in it
SOLID, OWN = 1, 4  # fillings. 0 is none, and between those are patterns and hatchings
AFTER_LETTER = re.compile("(?<=[A-Za-zäöüÄÖÜ])β")
LARGEST = (6, 99, 3, 3, 1, 255, 15, 4, KINDS - 1)  # that each part of a look can be


@dataclass
class Look:
    """How something is drawn."""

    line: int = 1
    width: int = 1  # in dots of the screen
    end: int = 3
    start: int = 3
    outlined: int = 1
    pattern: int = 8
    colour: int = 1
    filling: int = 0


@dataclass
class Record:
    x: int
    y: int
    id: int  # where it was in the program's memory. Only those of macros matter
    parent: int = 0  # the id of the macro that it's in
    before: int = 0  # the ids of the objects next to it, which can be left over from another drawing
    after: int = 0
    status: int = VISIBLE
    name: bytes = bytes(13)
    zero: int = 0
    type: int = SIMPLE
    unused: int = 0
    rest: bytes = bytes(SIZE - HEAD.size)

    @classmethod
    def parse(cls, data):
        y, x, *more = HEAD.unpack_from(data)
        return cls(x, y, *more, rest=bytes(data[HEAD.size :]))

    @classmethod
    def macro(cls, id, name, box, **more):
        left, top, right, bottom = box
        rest = bytes(12) + struct.pack(">hh", bottom, right)
        name = name[:MOST_NAME].ljust(12) + b"\0"
        return cls(left, top, id, name=name, type=MACRO, rest=rest.ljust(SIZE - HEAD.size, b"\0"), **more)

    @classmethod
    def simple(cls, id, place, kind, look, own, **more):
        """An object with its own numbers, or the 50 bytes for a text."""
        looks = look.line, look.width, look.end, look.start, look.outlined, look.pattern, look.colour, look.filling
        own = own if isinstance(own, bytes) else struct.pack(f">{len(own)}h", *own)
        return cls(*place, id, rest=(LOOK.pack(*looks, kind) + own).ljust(SIZE - HEAD.size, b"\0"), **more)

    def to_bytes(self):
        head = self.y, self.x, self.id, self.parent, self.before, self.after, self.status, self.name, self.zero
        return HEAD.pack(*head, self.type, self.unused) + self.rest

    @property
    def title(self):
        return letters(self.name)

    @property
    def visible(self):
        return bool(self.status & VISIBLE)

    @property
    def kind(self):
        return LOOK.unpack_from(self.rest)[-1]

    @property
    def look(self):
        return Look(*LOOK.unpack_from(self.rest)[:-1])

    @property
    def own(self):
        """The numbers that its kind has."""
        return struct.unpack_from(f">{SIZES.get(self.kind, 0)}h", self.rest, LOOK.size)

    @property
    def corner(self):
        """The other corner of a box, or the other end of a line."""
        y, x = self.own
        return x, y

    @property
    def radii(self):
        """How far something round goes across and up."""
        *_, up, across = 0, *self.own
        return (abs(across),) * 2 if self.kind in CIRCLES else (abs(across), abs(up))

    @property
    def reach(self):
        """The left, top, right and bottom, with the whole circle for part of one, but only the place of a text."""
        if self.type == MACRO or self.kind not in SIZES:
            return self.x, self.y, self.x, self.y
        if self.kind in (*BOXES, LINE):
            x, y = self.corner
            return min(x, self.x), min(y, self.y), max(x, self.x), max(y, self.y)
        across, up = self.radii
        return self.x - across, self.y - up, self.x + across, self.y + up

    @property
    def text(self):
        """What a text says, its angle, its style, two numbers that don't do anything, and its size."""
        said, angle, style, setting, size, wide = LETTERS.unpack_from(self.rest, LOOK.size)
        return letters(said), angle, style, setting, size, wide

    @property
    def usual(self):
        """Whether everything about it is something that the program could have put there."""
        name = self.name.partition(b"\0")[0]
        head = 0 < self.id < MEMORY and max(self.parent, self.before, self.after) < MEMORY
        head = head and not (self.id | self.parent | self.before | self.after) % 2
        head = head and self.status <= MARKED | VISIBLE and not self.zero and not self.unused
        if not head or self.name[-1] or any(letter < 32 for letter in name):
            return False
        if self.type != SIMPLE:
            return self.type == MACRO
        looks = zip(LOOK.unpack_from(self.rest), LARGEST, strict=True)
        return all(0 <= value <= most for value, most in looks)


@dataclass
class Document:
    records: list = field(default_factory=list)
    rest: bytes = b""  # of a record that's cut short
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if data and not accepts(data):
            raise UnknownFormat("Not a STudent-CAD2 drawing")
        whole = len(data) // SIZE * SIZE
        problem = "The file is cut short" if whole < len(data) else ""
        if problem and not tolerant:
            raise FormatError(problem)
        records = [Record.parse(data[place : place + SIZE]) for place in range(0, whole, SIZE)]
        return cls(records, bytes(data[whole:]), problem)

    def to_bytes(self):
        return b"".join(record.to_bytes() for record in self.records) + self.rest


def accepts(data):
    """Whether it's one. Nothing in the file says so, so every record has to look like one."""
    whole = range(0, len(data) - SIZE + 1, SIZE)
    return bool(whole) and all(Record.parse(data[place : place + SIZE]).usual for place in whole)


def letters(data):
    """Some of the Atari's letters, up to the first 0. A sharp s can also be the Greek letter that looks like it."""
    return AFTER_LETTER.sub("ß", decode(data.partition(b"\0")[0])).rstrip()
