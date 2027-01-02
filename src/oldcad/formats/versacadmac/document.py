"""The records in a file from VersaCAD for the Macintosh.

Every record is 128 bytes, and has a code in its first word that says what it is. A drawing
starts with 7 records of settings, and then its windows and plotter settings if it has any. After
them are the objects, the symbols that it uses, and what's in those. A library has one record, a
slot for each of its symbols, and what's in them.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.versacadmac import tables
from oldcad.shared.macfile import MacFile, is_wrapped

SIZE = 128
SETTINGS = 7  # records at the start of a drawing
LIBRARY_START = 4  # where the slots of a library are
MAC_DRAWING, MAC_LIBRARY, MAC_CREATOR = b"2D  ", b"2DL ", b"VCAD"
MAC_TYPES = MAC_DRAWING, MAC_LIBRARY
VERSIONS = 52, 53, 54  # 1.x and VersaLINK write 52, and 2.1 writes 54
SMALL = 60  # the first that has the sizes of texts in fewer bytes
STATUS, VALID, TEMPLATE, FIRST, IN_SYMBOL = 0x1F, 0x20, 0x80, 0x40, 0x100  # bits of the first word
NOTE, WINDOW, PLOTTER, SYMBOL, OBJECT = range(8, 13)  # what a record can be, after the settings
LINE, RECTANGLE, ROUND, TEXT, LINEAR, BEZIER, POINT, PLACED, ANGULAR = range(1, 10)  # what an object can be
CLOCKWISE, POLYGON = 2, 1  # bits of something round
MOST_OBJECTS = 0xFFFF
FURTHEST = 1e100
PREFIX = 16  # bytes that Pillow has of a file when it asks what it is

# Where the settings are.
VERSION, TOTALS, COLUMNS, TIME = 2, 4, 6, 14
WINDOW_NOW, WINDOW_BASE = 0x82, 0xA2
UNIT, SWITCHES, LEVELS = 0x14A, 0x182, 0x184
ARROW, DASHES, WIDTH_STEP, MARKS = 0x1B0, 0x1C0, 0x1C8, 0x1D8
SHOW_WORDS, UPRIGHT, SHOW_TEMPLATES, SHOW_MARKS = 0x1000, 0x800, 2, 1
ALL_LEVELS = 1


@dataclass
class Record:
    """An object, or something else in the list of them."""

    data: bytes
    note: bytes = b""  # the record after it, if its text needed one
    codec: str = tables.CODEC

    @property
    def flags(self):
        return self.number(0)

    @property
    def shown(self):
        """Whether it's an object. The program can leave other things between them."""
        return self.flags & STATUS == OBJECT and bool(self.flags & VALID)

    @property
    def kind(self):
        return self.data[0x4E] >> 4

    @property
    def colour(self):
        return self.number(0x4E) & 0xFFF

    def number(self, place, form="H"):
        return struct.unpack_from(">" + form, self.data, place)[0]

    def reals(self, place, count, form="d"):
        """Some of its numbers, which a damaged file can have anything in."""
        values = struct.unpack_from(f">{count}{form}", self.data, place)
        if not all(abs(value) < FURTHEST for value in values):
            raise FormatError("There's a number that can't be right")
        return values

    @property
    def place(self):
        return self.reals(0x1C, 2)

    @property
    def rotation(self):
        return math.remainder(*self.reals(0x3C, 1), math.tau)

    @property
    def group(self):
        return letters(self.data[0x44:0x4C], self.codec)

    @property
    def text(self):
        size = self.data[0x61] >> 1
        return letters(self.note[2 : 2 + size] if self.data[0x61] & 1 else self.data[0x62 : 0x62 + size], self.codec)

    def to_bytes(self):
        return self.data + self.note


@dataclass
class Symbol:
    data: bytes
    number: int  # of its own record, which its copies have
    records: list = field(default_factory=list)
    look: tuple = ()  # what a copy gives to everything in it, if that isn't nothing
    codec: str = tables.CODEC

    @property
    def library(self):
        return letters(self.data[2:11], self.codec)

    @property
    def name(self):
        return letters(self.data[11:20], self.codec)

    @property
    def cell(self):
        """Its place in the library, from 0."""
        return struct.unpack_from(">H", self.data, 0x14)[0]


@dataclass
class Document:
    """A file. The one from DOS has the same in it, and its own tables."""

    tables = tables
    file: MacFile
    head: bytes  # the settings, windows and so on
    records: list = field(default_factory=list)
    symbols: list = field(default_factory=list)
    slots: int = 0  # how many symbols a library has room for, or 0 if it's a drawing
    problem: str = ""

    @classmethod
    def parse(cls, content, tolerant=False):
        document = cls(cls.opened(content), b"")
        try:
            document._read(document.file.data)
        except FormatError as error:
            document.problem = str(error)
            if not tolerant:
                raise
        return document

    @staticmethod
    def opened(content):
        if not accepts(content):
            raise UnknownFormat("Not a VersaCAD drawing")
        file = MacFile.parse(content, MAC_TYPES)
        if not _starts_right(file.data):
            raise FormatError("There's too little of the file")
        return file

    def _read(self, data):
        start, count, symbols, _, slots = struct.unpack_from(">5H", data, TOTALS)
        records = [data[place : place + SIZE] for place in range(0, len(data) - SIZE + 1, SIZE)]
        self.left = len(records)  # nothing is in two symbols
        if len(records) < max(start if data[SIZE : SIZE + 2] == b"\0\2" else 0, LIBRARY_START):
            raise FormatError("The file is cut short")
        if data[SIZE : SIZE + 2] == b"\0\2":
            self.head = data[: start * SIZE]
            self.records = self._objects(records, start, count)
            places = range(start + count, start + count + symbols)
        else:
            self.slots, self.head = slots, data[: LIBRARY_START * SIZE]
            places = range(LIBRARY_START, LIBRARY_START + slots)
        for place in places:
            if place >= len(records):
                raise FormatError("The file is cut short")
            if records[place][1] & STATUS == SYMBOL:
                symbol = Symbol(records[place], place, codec=self.tables.CODEC)
                self.symbols.append(symbol)
                symbol.records = self._objects(records, *struct.unpack_from(">2H", symbol.data, 0x16))

    def _objects(self, records, start, count):
        self.left -= count
        if start + count > len(records) or self.left < 0:
            raise FormatError("The file is cut short")
        found, place = [], start
        while place < start + count:
            record = Record(records[place], codec=self.tables.CODEC)
            place += 1
            linked = record.shown and record.kind == TEXT and record.data[0x61] & 1
            if linked and place < start + count and records[place][1] & STATUS == NOTE:
                record.note = records[place]
                place += 1
            found.append(record)
        return found

    @property
    def library(self):
        return bool(self.slots)

    def setting(self, place, form="H"):
        return struct.unpack_from(">" + form, self.head, place)[0]

    @property
    def switches(self):
        return self.setting(SWITCHES) if not self.library else SHOW_WORDS | UPRIGHT | SHOW_TEMPLATES | SHOW_MARKS

    @property
    def unit(self):
        """The program's number for it. In a library, each symbol has its own."""
        if self.library:
            return struct.unpack_from(">H", self.symbols[0].data, 0x42)[0] if self.symbols else 0
        return self.setting(UNIT)

    @property
    def small_sizes(self):
        """Whether texts have their sizes in fewer bytes, and another one between the width and the height."""
        return self.setting(VERSION) >= SMALL

    def hides(self, level):
        if self.library or self.setting(LEVELS) & ALL_LEVELS or not 0 < level < 256:
            return False
        return not self.setting(LEVELS + level // 16 * 2) >> level % 16 & 1

    def to_bytes(self):
        """The whole file, with everything after each other."""
        inside = [record.to_bytes() for symbol in self.symbols for record in symbol.records]
        head = bytearray(self.head)
        listed = b"".join(record.to_bytes() for record in self.records)
        total = (len(head) + len(listed)) // SIZE + max(self.slots, len(self.symbols)) + sum(map(len, inside)) // SIZE
        if total > MOST_OBJECTS:
            raise FormatError("There's more in the drawing than VersaCAD has room for")
        before = len(head) + len(listed)
        if self.library:
            slots = {symbol.number: symbol for symbol in self.symbols}
            places = range(LIBRARY_START, LIBRARY_START + self.slots)
            begin = LIBRARY_START + self.slots
            total = begin + sum(map(len, inside)) // SIZE
            free = max(slots, default=LIBRARY_START - 1) + 1
            struct.pack_into(">3H", head, TOTALS + 4, free, total, self.slots)
        else:
            slots = {before // SIZE + place: symbol for place, symbol in enumerate(self.symbols)}
            places = slots
            begin = before // SIZE + len(slots)
            total = begin + sum(map(len, inside)) // SIZE
            struct.pack_into(">4H", head, TOTALS, len(head) // SIZE, len(listed) // SIZE, len(slots), total - begin)
        moved = {symbol.number: place for place, symbol in slots.items()}

        def pack(records):
            for record in records:
                if record.shown and record.kind == PLACED:
                    number = record.number(0x7C)
                    place = struct.pack(">H", moved.get(number, number))
                    yield record.data[:0x7C] + place + record.data[0x7E:]
                else:
                    yield record.to_bytes()

        found = [bytes(head), *pack(self.records)]
        starts = {}
        for symbol in self.symbols:
            length = sum(len(record.to_bytes()) for record in symbol.records) // SIZE
            starts[symbol.number] = begin, length
            begin += length
        for place in places:
            if place in slots:
                data = slots[place].data
                found.append(data[:0x16] + struct.pack(">2H", *starts[slots[place].number]) + data[0x1A:])
            else:
                found.append(bytes(SIZE))
        for symbol in self.symbols:
            found += pack(symbol.records)
        return b"".join(found)


def letters(data, codec):
    """A name or a text, which ends at the first zero."""
    return data.split(b"\0")[0].decode(codec)


def accepts(content):
    """Whether it could be one. Nothing in it says VersaCAD, so it's told by the codes of its first records."""
    if is_wrapped(content, MAC_TYPES):
        return content[69:73] == MAC_CREATOR and _starts_right(MacFile.parse(content, MAC_TYPES).data)
    if len(content) == PREFIX and content[0] == 0 and 0 < content[1] < 64:
        name = content[2 : 2 + content[1]]  # there's only the start of a wrapper so far
        if min(name) >= 32:
            return True
    return _starts_right(content)


def _starts_right(data):
    if len(data) < TOTALS + 10:
        return False
    first, version, start, _, symbols, records, slots = struct.unpack_from(">7H", data)
    if first != 1 or version not in VERSIONS or not start:
        return False
    if len(data) <= SIZE + 2:
        return True
    if data[SIZE : SIZE + 2] == b"\0\2":
        return start >= SETTINGS and _codes(data) == list(range(2, SETTINGS + 1))
    # A library's first record says how long the file is, and there's nothing after its numbers.
    after = data[LIBRARY_START * SIZE :][:2]
    return (
        LIBRARY_START + slots <= records
        and 0 < slots
        and symbols <= records
        and LIBRARY_START * SIZE + 2 <= len(data) <= records * SIZE
        and not any(data[TIME + 4 : LIBRARY_START * SIZE])
        and (after == b"\0\0" or after[1] & STATUS == SYMBOL)
    )


def _codes(data):
    return [
        struct.unpack_from(">H", data, place)[0] for place in range(SIZE, min(len(data), SETTINGS * SIZE) - 1, SIZE)
    ]
