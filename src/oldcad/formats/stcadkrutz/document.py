"""The parts of an ST-CAD file, as they're stored.

There's a head with some texts, the sheet, the layers and the settings, and then the objects, in the order that they're
drawn. Lengths are in millimetres, at their real size, and angles in radians. High bytes are first. Files of symbols,
and what's on the clipboard, have the same objects and only a short head.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

DRAWING, LIBRARY, CLIPBOARD = b"STCAD", b"ST-CAD-SYM", b"ST-CAD_SYM"
LATEST = 110
VERSIONS = range(95, LATEST + 1)  # that are laid out like this
TEXTS = 6  # the author, some keywords and four lines of notes
LINE, RULE, CIRCLE, ELLIPSE, ARC, TEXT, PART, POINT, WORDS = 1, 2, 3, 4, 5, 6, 7, 9, 10
LENGTH, RADIUS, ANGLE, ENDLESS, SOLID = 11, 12, 15, 31, 32
NUMBERS = {
    LINE: 4, RULE: 4, CIRCLE: 3, ELLIPSE: 5, ARC: 5, PART: 7, POINT: 2, LENGTH: 8, RADIUS: 8, 13: 8, 14: 8, ANGLE: 8,
    ENDLESS: 4, SOLID: 8,
}  # fmt: skip
SELECTED, OFF = 1, 0x4000
BY_LAYER, OUTLINED = 1, 128  # flags of an object
DIAMETER_SIGN, BRACKETS, NO_NUMBER, WITH_UNIT = 8, 16, 32, 4  # styles of a dimension
HEAD = struct.Struct(">4I2fI2f2Hf8H")  # from the dates to the number of the next group
LAYER = struct.Struct(">32s2H2B")
SETTINGS = struct.Struct(">f2HfH3B2f8x3f")
PENS, SWITCHES = 16, 19
OLD_LAYERS, OLD_SETTINGS = 256, 57  # of older versions


@dataclass(frozen=True)
class Record:
    """An object."""

    data: bytes
    version: int = LATEST

    @property
    def kind(self):
        return self.data[0]

    @property
    def state(self):
        return struct.unpack_from(">H", self.data, 1)[0]

    @property
    def layer(self):
        return self.data[3]

    @property
    def flags(self):
        """The flags, which an older file has together with the pen."""
        if self.version >= LATEST:
            return self.data[4]
        return self.data[4] & 0xF0 if self.kind in (LENGTH, RADIUS, ANGLE) else 0

    @property
    def pen(self):
        return self.data[5] if self.version >= LATEST else self.data[4] & 15

    @property
    def style(self):
        return self.data[self.size - 3]

    @property
    def group(self):
        return struct.unpack_from(">H", self.data, self.size - 2)[0]

    @property
    def size(self):
        """How long what comes before its numbers is."""
        return 9 if self.version >= LATEST else 8

    @property
    def numbers(self):
        return struct.unpack_from(f">{NUMBERS[self.kind]}f", self.data, self.size)

    @property
    def words(self):
        """The place of a text, its height and width in points, its font, the turn and the lean, and its letters."""
        new = self.version >= LATEST
        form = ">2f2i2Hh" if new else ">2f2h2Hh"
        x, y, high, wide, *rest = struct.unpack_from(form, self.data, self.size)
        high, wide = (value / 65536 if new else value for value in (high, wide))
        return x, y, high, wide, *rest, self.data[self.size + struct.calcsize(form) + 2 : -1]


@dataclass
class Symbol:
    """A symbol in a library, or what's on the clipboard."""

    name: bytes
    head: bytes  # the base point, and in a library also a box round everything
    records: list

    def to_bytes(self):
        count = struct.pack(">I", len(self.records))
        return b"".join((self.head[:8], count, self.head[8:], *(record.data for record in self.records)))

    @property
    def base(self):
        return struct.unpack_from(">2f", self.head)

    @property
    def box(self):
        return struct.unpack_from(">4f", self.head, 8)


@dataclass
class Document:
    start: bytes  # the name of the format, with its version
    texts: list = field(default_factory=list)
    head: bytes = b""
    layers: list = field(default_factory=list)  # a record for each, or only a name in an older version
    settings: bytes = b""  # everything else before the objects
    records: list = field(default_factory=list)
    symbols: list = field(default_factory=list)
    rest: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not an ST-CAD drawing")
        new, reader = cls(bytes(data[: _start(data)])), _Reader(bytes(data), _start(data))
        try:
            if new.start.startswith(DRAWING):
                new.read_drawing(reader)
            else:
                new.read_symbols(reader)
        except _Damaged as error:
            new.problem = str(error)
        new.rest = reader.data[reader.place :]
        if new.rest and not new.problem:
            new.problem = "There's something after the last object"
        if new.problem and not tolerant or not new.settings and new.start.startswith(DRAWING):
            raise FormatError(new.problem)
        return new

    @property
    def version(self):
        return int(self.start[-4:])

    def read_drawing(self, reader):
        self.texts = [reader.text() for _ in range(TEXTS)]
        self.head = reader.take(HEAD.size)
        if self.version >= LATEST:
            count = struct.unpack(">H", reader.take(2))[0]
            self.layers = [reader.take(LAYER.size) for _ in range(count)]
            self.settings = reader.take(SETTINGS.size + 4 * PENS + SWITCHES)
        else:
            self.layers = [reader.text() for _ in range(OLD_LAYERS)]
            self.settings = reader.take(OLD_SETTINGS + OLD_LAYERS)
        self.read_records(reader, self.values[3], self.records)

    def read_symbols(self, reader):
        if self.start.startswith(CLIPBOARD):
            base = reader.take(8)
            symbol = Symbol(b"", base, [])
            self.symbols.append(symbol)
            self.read_records(reader, struct.unpack(">I", reader.take(4))[0], symbol.records)
            return
        self.texts = [reader.text() for _ in range(TEXTS)]
        self.head = reader.take(8)
        while reader.place < len(reader.data):
            name, base = reader.text(), reader.take(8)
            count = struct.unpack(">I", reader.take(4))[0]
            symbol = Symbol(name, base + reader.take(16), [])
            self.symbols.append(symbol)
            self.read_records(reader, count, symbol.records)

    def read_records(self, reader, count, records):
        for _ in range(count):
            records.append(reader.record(self.version))

    def to_bytes(self):
        if self.start.startswith(DRAWING):
            new = self.version >= LATEST
            layers = [struct.pack(">H", len(self.layers)), *self.layers] if new else _ended(self.layers)
            parts = *_ended(self.texts), self.head, *layers, self.settings, *(record.data for record in self.records)
        else:
            named = self.start.startswith(LIBRARY)
            symbols = [b"".join((symbol.name + b"\0" if named else b"", symbol.to_bytes())) for symbol in self.symbols]
            parts = *_ended(self.texts), self.head, *symbols
        return b"".join((self.start, *parts, self.rest))

    @property
    def values(self):
        """The dates, the number of objects, the origin, how many are selected, the sheet and the units."""
        return HEAD.unpack(self.head)

    @property
    def looks(self):
        """The settings of dimensions and points, and of the drawing aids."""
        return SETTINGS.unpack_from(self.settings)

    @property
    def widths(self):
        """How wide each pen is, in thousandths of a millimetre, or nothing if the file doesn't say."""
        if self.version < LATEST:
            return ()
        return [struct.unpack_from(">H", self.settings, SETTINGS.size + 4 * pen)[0] for pen in range(PENS)]


class _Damaged(Exception):
    pass


class _Reader:
    def __init__(self, data, place):
        self.data, self.place = data, place

    def take(self, size):
        found = self.data[self.place : self.place + size]
        if len(found) < size:
            raise _Damaged("The file is cut short")
        self.place += size
        return found

    def text(self):
        end = self.data.find(b"\0", self.place)
        if end < 0:
            raise _Damaged("The file is cut short")
        found, self.place = self.data[self.place : end], end + 1
        return found

    def record(self, version):
        start, kind = self.place, self.data[self.place : self.place + 1]
        head = 9 if version >= LATEST else 8
        if kind and kind[0] in (TEXT, WORDS):
            end = self.data.find(b"\0", start + head + (24 if version >= LATEST else 20)) + 1
            if not end:
                raise _Damaged("The file is cut short")
        elif not kind or kind[0] in NUMBERS:
            end = start + head + 4 * NUMBERS[kind[0]] if kind else start + 1
        else:
            raise _Damaged(f"There's something of a kind that isn't known, {kind[0]}")
        return Record(self.take(end - start), version)


def _ended(texts):
    return [text + b"\0" for text in texts]


def _start(data):
    return len(DRAWING if data.startswith(DRAWING) else LIBRARY) + 4


def accepts(data):
    if not data.startswith((DRAWING, LIBRARY, CLIPBOARD)):
        return False
    number = data[_start(data) - 4 : _start(data)]
    return len(number) == 4 and number.isdigit() and int(number) in VERSIONS
