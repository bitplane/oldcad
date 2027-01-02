"""The parts of a file from Campus CAD and its relatives, as they're stored.

A drawing has a short head with the scale and the size of the sheet, and then a block for each layer, with a record for
each element on it. A plot file has the same records without the layers, and a library has a head for each symbol with
its records after it. The records of what's in a hatching or a symbol come after its own, which says how many bytes they
have.

Numbers have their high byte first. The ones with a fraction are in Motorola's Fast Floating Point, which has 24 bits
for the number, one for its sign and 7 for the power of two. Places are in millimetres on the sheet, with y going up,
and angles in degrees.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

START = bytes((0, 0, 0, 0, 0, 0, 0, 16))
HEAD = struct.Struct(">8s2H4s4s4s")  # which program it's from, and then the scale and the sheet
PLOT, DRAFT, CAD, DRAFTER = 99, 101, 120, 200
KINDS = PLOT, DRAFT, CAD, DRAFTER
LAYER = struct.Struct(">4B2I4s4s8x4s4s4s")  # its size comes third, then its bytes, its number, the origin and the sheet
LAYER_TAG = 30
HIDDEN, VISIBLE, ACTIVE = range(3)
SYMBOL_HEAD = struct.Struct(">2B4sI16s16s8x14s")  # of one in a library
NORMAL, FIXED, NAMED = 1, 2, 31  # kinds of symbol. The Drafter only has the last
DELETED = 254, 255
LINE, ARC, HATCH, TEXT, LENGTH, ANGLE, PLAIN_ANGLE, ROUND, POINTS, SYMBOL = 2, 3, 10, 12, 13, 14, 15, 16, 17, 20
GROUPS = HATCH, SYMBOL
DIMENSIONS = LENGTH, ANGLE, PLAIN_ANGLE, ROUND, POINTS
# How many numbers there are after the head of a record, or after the looks of a dimension.
NUMBERS = {LINE: 4, ARC: 7, LENGTH: 12, ANGLE: 13, PLAIN_ANGLE: 5, ROUND: 10, POINTS: 4}
LEAST = {HATCH: 24, TEXT: 25, SYMBOL: 25}
LETTERS = struct.Struct(">4s4s4s4s2H")  # where a text is, its angle and height, the angle of its letters and its looks
WORDS = 24  # where the letters of a text start
ENDS = 24  # and what's at the ends of a dimension
PLACES = 26  # and its numbers
BOX, NAME = 8, 24  # of a hatching or a symbol, and the name of that
UPRIGHT, UNDERLINED = 90, 1
LIMITED, BESIDE = 2, 4  # in the looks of a dimension that has two limits after its number, or that number past its end
LONGEST = 254  # bytes in a record, as they're always even
DEEPEST = 10
FURTHEST = 1e9


def number(data):
    """A number from 4 bytes, with no more figures than it takes to get the same one back."""
    value = exact(data)
    if not value:
        return 0.0
    off = math.ldexp(1, (data[3] & 127) - 88)  # as the programs don't always round
    for figures in range(3, 10):
        found = float(f"{value:.{figures}g}")
        if abs(found - value) <= off:
            return found
    return value


def exact(data):
    value = math.ldexp(int.from_bytes(data[:3], "big"), (data[3] & 127) - 88)
    return -value if data[3] & 128 else value


def packed(value):
    """The 4 bytes for a number."""
    size, power = math.frexp(abs(value))
    size = round(size * 2**24)
    if size == 2**24:
        size, power = 2**23, power + 1
    if not math.isfinite(value) or power > 63:
        raise FormatError("The drawing is too big for Campus CAD")
    if not size or power < -64:
        return bytes(4)
    return size.to_bytes(3, "big") + bytes((power + 64 | 128 * (value < 0),))


def numbers(data):
    return [number(data[place : place + 4]) for place in range(0, len(data) - 3, 4)]


def packed_all(values):
    return b"".join(map(packed, values))


@dataclass
class Record:
    """One element. What's in it depends on its kind."""

    data: bytes
    members: list = field(default_factory=list)  # in a group

    @property
    def kind(self):
        return self.data[0]

    @property
    def pen(self):
        return self.data[3] >> 3

    @property
    def style(self):
        return self.data[3] & 7

    @property
    def numbers(self):
        start = PLACES if self.kind in DIMENSIONS else 4
        return numbers(self.data[start : start + 4 * NUMBERS.get(self.kind, 0)])

    @property
    def letters(self):
        """Where its text is, its angle and height, and the angle and looks of its letters."""
        *places, lean, look = LETTERS.unpack_from(self.data, 4)
        return *map(number, places), lean, look

    @property
    def text(self):
        return cut(self.data[WORDS:])

    @property
    def texts(self):
        """The number of a dimension, and then what it may be more and less."""
        place, found = PLACES + 4 * NUMBERS[self.kind], []
        while place < len(self.data) and len(found) < 3:
            found.append(cut(self.data[place:]))
            place += len(found[-1]) + 1
            place += place % 2
        return found if self.letters[-1] & LIMITED else found[:1]

    @property
    def name(self):
        """What a symbol is called. The Drafter's own kind has its box there again, and no name."""
        return b"" if self.data[1] == NAMED else cut(self.data[NAME:])

    @property
    def sound(self):
        """Whether it's as long as it has to be, and its numbers could be right."""
        places = PLACES if self.kind in DIMENSIONS else 4
        least = LEAST.get(self.kind, places + 4 * NUMBERS.get(self.kind, 0))
        if len(self.data) < least:
            return False
        found = self.numbers
        if self.kind in (TEXT, *DIMENSIONS):
            found += self.letters[:4]
        return all(abs(value) < FURTHEST for value in found)

    def to_bytes(self):
        inner = b"".join(member.to_bytes() for member in self.members)
        if self.kind in GROUPS:
            return self.data[:4] + struct.pack(">I", len(inner)) + self.data[8:] + inner
        return self.data


def cut(data):
    """Text up to the 0 that ends it, as whatever's after that was left from something else."""
    return data.partition(b"\0")[0]


@dataclass
class Layer:
    number: int
    state: int
    head: bytes  # as it was, though the number of bytes in it isn't always right
    records: list = field(default_factory=list)

    @property
    def origin(self):
        return numbers(self.head[12:20])

    @property
    def scale(self):
        return number(self.head[36:40])

    def to_bytes(self):
        inner = b"".join(record.to_bytes() for record in self.records)
        size = struct.pack(">I", len(inner))
        return bytes((LAYER_TAG, self.state, LAYER.size, self.head[3])) + size + self.head[8:] + inner


@dataclass
class Symbol:
    """One in a library."""

    head: bytes
    records: list = field(default_factory=list)

    @property
    def deleted(self):
        return self.head[0] in DELETED

    @property
    def name(self):
        return cut(self.head[50:])

    @property
    def points(self):
        """The two that go where somebody puts it."""
        found = numbers(self.head[26:42])
        return found[:2], found[2:]

    def to_bytes(self):
        inner = b"".join(record.to_bytes() for record in self.records)
        return self.head[:6] + struct.pack(">I", len(inner)) + self.head[10:] + inner


@dataclass
class Document:
    head: bytes = b""  # or nothing for a library
    layers: list = field(default_factory=list)
    records: list = field(default_factory=list)  # of a plot file
    symbols: list = field(default_factory=list)
    data: bytes = field(default=b"", repr=False)  # the whole file, as some of it can't be made again
    problem: str = ""

    @property
    def kind(self):
        """Which program it's from, or that it's a plot file. A library doesn't say."""
        return struct.unpack_from(">H", self.head, 8)[0] if self.head else 0

    @property
    def scale(self):
        return number(self.head[12:16])

    @property
    def sheet(self):
        return tuple(numbers(self.head[16:24]))

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a drawing from Campus CAD")
        reader, document = _Reader(data), cls(data=data)
        try:
            if not data.startswith(START):
                while reader.place < len(data):
                    symbol = Symbol(reader.take(SYMBOL_HEAD.size))
                    document.symbols.append(symbol)
                    end = reader.place + SYMBOL_HEAD.unpack(symbol.head)[3]
                    reader.records(symbol.records, end)
                return document
            document.head = reader.take(HEAD.size)
            if document.kind == PLOT:
                reader.records(document.records, len(data))
            while reader.place < len(data):
                head = reader.take(LAYER.size)
                if head[0] != LAYER_TAG or head[2] != LAYER.size:
                    raise _Damaged("There's something else where a layer should be")
                layer = Layer(struct.unpack_from(">I", head, 8)[0], head[1], head)
                document.layers.append(layer)
                # The Drafter doesn't always say the right number of bytes, so a layer goes on until the next one.
                reader.records(layer.records, None)
        except _Damaged as problem:
            document.problem = str(problem)
            if not tolerant:
                raise FormatError(document.problem) from problem
        return document

    def to_bytes(self):
        return b"".join((self.head, *(part.to_bytes() for part in (*self.layers, *self.records, *self.symbols))))


class _Damaged(Exception):
    pass


class _Reader:
    def __init__(self, data):
        self.data, self.place = data, 0

    def take(self, size):
        found = self.data[self.place : self.place + size]
        if len(found) < size:
            raise _Damaged("The file is cut short")
        self.place += size
        return found

    def records(self, found, end, deep=0):
        """Adds the records up to a place in the file, or up to the next layer."""
        stop = len(self.data) if end is None else end
        while self.place < stop and not (end is None and self.data[self.place] == LAYER_TAG):
            size = self.data[self.place + 2] if self.place + 2 < len(self.data) else 0
            if self.place + size > len(self.data) or self.place + 3 > len(self.data):
                raise _Damaged("The file is cut short")
            if size < 4 or self.place + size > stop:
                raise _Damaged("The size of an element is wrong")
            record = Record(self.take(size))
            if not record.sound:
                raise _Damaged("There's a number that can't be right")
            found.append(record)
            if record.kind in GROUPS:
                inner = self.place + struct.unpack_from(">I", record.data, 4)[0]
                if inner > stop or deep == DEEPEST:
                    short = inner > len(self.data)
                    raise _Damaged("The file is cut short" if short else "The size of a group is wrong")
                self.records(record.members, inner, deep + 1)


def _is_size(data):
    """Whether 4 bytes are a number that's more than 0, and not too big for a sheet or a scale."""
    return bool(data[0] & 128) and 40 < data[3] < 90


def accepts(data):
    """Whether it's one of these. A library doesn't start with anything of its own, so all of it has to be right."""
    if data.startswith(START):
        if len(data) < HEAD.size:
            return False
        _, kind, zero, *sizes = HEAD.unpack_from(data)
        return kind in KINDS and not zero and all(map(_is_size, sizes))
    place, count = 0, 0
    while place + SYMBOL_HEAD.size <= len(data):
        kind, head, scale, size, _, _, name = SYMBOL_HEAD.unpack_from(data, place)
        known = kind in (NORMAL, FIXED, NAMED, *DELETED) and head == SYMBOL_HEAD.size
        if not known or not _is_size(scale) or not cut(name) or any(data[place + 42 : place + 50]):
            return False
        place, count = place + SYMBOL_HEAD.size + size, count + 1
    return count > 0 and place == len(data)
