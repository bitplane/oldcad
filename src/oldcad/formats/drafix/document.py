"""The parts of a Drafix 1 file, as they're stored.

A drawing has a long header with its settings, the names of its layers, its symbols, and then
three lists of items: the ordinary ones, the ones in the working group and the hidden ones. A
symbol file only has one symbol. Numbers have their high byte first.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"Drafix-II gpsi/lgp"
VERSION = 100
HEADER = 0x35E  # bytes before the names
MARK = b"Gdbg\0"  # between the names and the symbols
LINE, ARC, MARKER, NOTE, POLY, INSERT, SYMBOL = 1, 2, 4, 8, 0x10, 0x20, 0x40
NUMBERS = {LINE: 4, ARC: 5, MARKER: 4, NOTE: 4, POLY: 0, INSERT: 4}  # that every item of a kind has
START = struct.Struct(">H4B")
LISTS = "items", "group", "hidden"
UNITS = 4  # to an inch, in every drawing so far
FURTHEST = 1e30
# Where the settings are in the header.
UNIT, SHEET, MARGINS, SCALE, AREA = 0x22, 0x2A, 0x32, 0x42, 0x4E
FIELDS, FIELD = 0x5E, 32
MEASURE, CORNER = 0x1E2, 0x2C6
PROJECT = "title", "project", "company", "number", "revision", "draftsman"
OPEN_SYMBOL = struct.pack(">HHI", 0, SYMBOL, 0)  # how a symbol file starts
NAMED, LONGEST = 0x24, 64  # where the name in one is, and how many bytes it can have


@dataclass
class Item:
    """One thing in the drawing. What `style` and `numbers` mean depends on its kind."""

    kind: int
    layer: int
    pen: int
    style: int  # of its line, or which marker or font it is
    flags: int
    numbers: tuple = ()
    codes: tuple = (0, 0, 0)  # of a poly: two for the command that made it, and some bits
    text: bytes = b""  # of a note, or the name of a symbol
    memory: bytes = b""  # leftovers of the program's own memory

    @property
    def points(self):
        return list(zip(self.numbers[::2], self.numbers[1::2], strict=True))

    def to_bytes(self):
        found = START.pack(self.kind, self.layer, self.pen, self.style, self.flags)
        values = struct.pack(f">{len(self.numbers)}f", *self.numbers)
        if self.kind == POLY:
            return found + struct.pack(">4H", *self.codes, len(self.numbers) // 2) + self.memory + values
        if self.kind == NOTE:
            return found + values + struct.pack(">H", len(self.text)) + self.memory + self.text + b"\0"
        if self.kind == INSERT:
            return found + values + self.memory[:12] + self.text + b"\0" + self.memory[12:]
        return found + values


@dataclass
class Symbol:
    name: bytes
    box: tuple  # the left, bottom, right and top of what's in it
    items: list = field(default_factory=list)
    uses: int = 0  # how many copies of it are seen, with the ones in each copy of another symbol
    memory: bytes = bytes(12)

    def to_bytes(self):
        start = struct.pack(">HI4f", SYMBOL, self.uses, *self.box) + self.memory + self.name + b"\0"
        return start + _list(self.items)


@dataclass
class Document:
    header: bytes = b""  # which is empty in a symbol file
    ranges: dict = field(default_factory=dict)  # the names of each 16 layers
    names: dict = field(default_factory=dict)  # of layers, as they're stored, up to and with a 0
    symbols: list = field(default_factory=list)
    items: list = field(default_factory=list)
    group: list = field(default_factory=list)
    hidden: list = field(default_factory=list)
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Drafix drawing")
        document = cls()
        try:
            document._read(_Bytes(data))
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data):
        if data.whole.startswith(OPEN_SYMBOL):
            data.place = 2
            data.symbol(self.symbols)
        else:
            self.header = data.take(HEADER)
            data.names(self.ranges)
            data.names(self.names)
            if data.take(len(MARK)) != MARK:
                raise FormatError("The names of the layers are damaged")
            while data.kind() == SYMBOL:
                data.symbol(self.symbols)
            data.unpack("H")
            for name in LISTS:
                data.items(getattr(self, name))
        if data.place != len(data.whole):
            raise FormatError("There's more in the file than there should be")

    def number(self, place, count=1):
        """Some of the numbers in the header."""
        values = struct.unpack_from(f">{count}f", self.header, place)
        if not all(math.isfinite(value) for value in values):
            raise FormatError("One of the settings isn't a number")
        return values if count > 1 else values[0]

    @property
    def unit(self):
        """How many of its numbers there are to an inch."""
        return self.number(UNIT) if self.header else UNITS

    @property
    def scale(self):
        """How many times smaller the drawing is on paper."""
        size = self.number(SCALE)
        return self.unit / size if size > 0 else 0

    @property
    def project(self):
        """What the title block says. A name that's been changed can have the end of the old one after it."""
        places = range(FIELDS, FIELDS + len(PROJECT) * FIELD, FIELD)
        found = (self.header[place : place + FIELD].split(b"\0")[0] for place in places)
        return dict(zip(PROJECT, (text.decode("latin-1") for text in found), strict=True))

    def to_bytes(self):
        if not self.header:
            return bytes(2) + self.symbols[0].to_bytes()
        found = [self.header]
        for names in (self.ranges, self.names):
            found += [struct.pack(">HBH", 1, number, len(name)) + name for number, name in names.items()]
            found.append(bytes(2))
        found += [MARK, *(symbol.to_bytes() for symbol in self.symbols), bytes(2)]
        return b"".join(found) + b"".join(_list(getattr(self, name)) for name in LISTS)


class _Bytes:
    """Takes a file apart from its start."""

    def __init__(self, whole):
        self.whole = whole
        self.place = 0

    def take(self, size):
        found = self.whole[self.place : self.place + size]
        if len(found) < size:
            raise FormatError("The file is cut short")
        self.place += size
        return found

    def unpack(self, form):
        return struct.unpack(f">{form}", self.take(struct.calcsize(f">{form}")))

    def kind(self):
        return int.from_bytes(self.whole[self.place : self.place + 2], "big")

    def text(self):
        """Up to the next 0, which is left out."""
        end = self.whole.find(b"\0", self.place)
        if end < 0:
            raise FormatError("The file is cut short")
        found = self.whole[self.place : end]
        self.place = end + 1
        return found

    def numbers(self, count):
        values = self.unpack(f"{count}f")
        if not all(abs(value) <= FURTHEST for value in values):
            raise FormatError("There's a number that can't be right")
        return values

    def names(self, found):
        while (more := self.unpack("H")[0]) == 1:
            number, size = self.unpack("BH")
            found[number] = self.take(size)
        if more:
            raise FormatError("The names of the layers are damaged")

    def items(self, found):
        while (kind := self.unpack("H")[0]) != 0:
            found.append(self.item(kind))

    def item(self, kind):
        if kind not in NUMBERS:
            raise FormatError("There's a kind of item that oldcad doesn't know")
        item = Item(kind, *self.unpack("4B"), self.numbers(NUMBERS[kind]))
        if kind == POLY:
            *codes, count = self.unpack("4H")
            item.codes, item.memory = tuple(codes), self.take(4)
            item.numbers = self.numbers(2 * count)
        elif kind == NOTE:
            size = self.unpack("H")[0]
            item.memory, item.text = self.take(4), self.take(size)
            if self.take(1) != b"\0":
                raise FormatError("A note doesn't end where it should")
        elif kind == INSERT:
            before, item.text = self.take(12), self.text()
            start = self.place
            self.text()  # the same name again
            item.memory = before + self.whole[start : self.place]
        return item

    def symbol(self, found):
        self.take(2)
        uses, box = self.unpack("I")[0], self.numbers(4)
        memory = self.take(12)
        symbol = Symbol(self.text(), box, uses=uses, memory=memory)
        found.append(symbol)
        self.items(symbol.items)


def _list(items):
    return b"".join(item.to_bytes() for item in items) + bytes(2)


def accepts(data):
    """Whether it could be one, from the start of it."""
    if data.startswith(MAGIC):
        return len(data) >= HEADER and int.from_bytes(data[0x20:0x22], "big") == VERSION
    if not data.startswith(OPEN_SYMBOL) or len(data) < NAMED:
        return False
    # A symbol file has no name in it to tell it by.
    left, bottom, right, top = struct.unpack_from(">4f", data, len(OPEN_SYMBOL))
    if not (-FURTHEST <= left <= right <= FURTHEST and -FURTHEST <= bottom <= top <= FURTHEST):
        return False
    end = data.find(b"\0", NAMED, NAMED + LONGEST)
    return end > NAMED and int.from_bytes(data[end + 1 : end + 3], "big") in NUMBERS and data.endswith(bytes(2))
