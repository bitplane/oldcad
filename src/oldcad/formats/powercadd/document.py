"""The parts of a Professional Power CADD file, as they're stored.

A drawing or a standard part is a header and then a list of entities. A set of symbols has
a longer header, which says where each page of it starts, and then a list of symbols. Each
entity or symbol is a header and some elements, which are lines, arcs, texts and so on.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.powercadd import tables

MAGIC = 2
NUMBER, DESCRIPTION, REVISION = slice(0x01, 0x10), slice(0x10, 0x4C), slice(0x4C, 0x4E)
UNIT = 0x5D
DRAWING, SYMBOLS = 0x9E, 0x670  # the size of the header, for each kind of file
END = b"\xff" * 4
SET_SIZES, SET_MARK = 0x60, struct.pack("<3H", 384, 0x612, 384)
PAGES, PAGE_COUNT, SLOTS = 0x70, 384, 10
NOTHING = 0xFFFFFFFF
ENTITY_HEAD, SYMBOL_HEAD, ELEMENT_HEAD = 22, 48, 12

LINE, ARC, TEXT, PORT, ELLIPSE, SPLINE = range(1, 7)
NUMBERS = {LINE: 4, ARC: 7, PORT: 2, ELLIPSE: 10}  # how many each has
TEXT_HEAD, SPLINE_HEAD = 34, 22


@dataclass
class Element:
    data: bytes

    @property
    def kind(self):
        return self.data[0]

    @property
    def layer(self):
        return self.data[1]

    @property
    def colour(self):
        return self.data[2]

    @property
    def style(self):
        return self.data[3]

    @property
    def width(self):
        return self.data[4]

    def numbers(self, start=ELEMENT_HEAD, count=None):
        """Some of its 4-byte numbers. Without a count, it's as many as this kind has."""
        count = NUMBERS[self.kind] if count is None else count
        if start + 4 * count > len(self.data):
            raise FormatError("A shape is cut short")
        values = struct.unpack_from(f"<{count}f", self.data, start)
        if not all(map(math.isfinite, values)):
            raise FormatError("A shape has a number that isn't one")
        return values

    def points(self):
        """The points that a spline goes through."""
        values = self.numbers(SPLINE_HEAD, 2 * self.word(ELEMENT_HEAD))
        return list(zip(values[::2], values[1::2], strict=True))

    def word(self, place):
        if place + 2 > len(self.data):
            raise FormatError("A shape is cut short")
        return struct.unpack_from("<H", self.data, place)[0]

    @property
    def text(self):
        return self.data[TEXT_HEAD : TEXT_HEAD + self.word(0x20)].decode("cp437")


@dataclass
class Entity:
    """Some elements that are picked up together, or that make a symbol."""

    head: bytes
    elements: list = field(default_factory=list)

    def to_bytes(self):
        return self.head + b"".join(element.data for element in self.elements)

    @property
    def page(self):
        """Where a symbol is in its set, from 1."""
        return struct.unpack_from("<H", self.head, 4)[0]

    @property
    def slot(self):
        return struct.unpack_from("<H", self.head, 6)[0]

    @property
    def name(self):
        return _string(self.head[14:30])


@dataclass
class Document:
    head: bytes
    entities: list = field(default_factory=list)
    tail: bytes = b""  # the mark at the end of a drawing, and anything after it
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Professional Power CADD file")
        symbols = _is_set(data)
        size = SYMBOLS if symbols else DRAWING
        document = cls(data[:size])
        try:
            if len(data) < size:
                raise FormatError("The file is cut short")
            document._read(data, size, symbols)
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data, place, symbols):
        least = SYMBOL_HEAD if symbols else ENTITY_HEAD
        while place < len(data) or not symbols:
            if not symbols and data[place : place + 4] == END:
                self.tail = data[place:]
                return
            if place + 2 > len(data):
                raise FormatError("The file is cut short")
            size = struct.unpack_from("<H", data, place)[0]
            if size < least:
                raise FormatError("An entity has the wrong size")
            record = data[place : place + size]
            if len(record) >= least:
                self._add(record, least)
            if len(record) < size:
                raise FormatError("The file is cut short")
            place += size

    def _add(self, record, least):
        """Add an entity. If one of its elements is damaged, the rest of the file can still be read."""
        entity = Entity(record[:least])
        self.entities.append(entity)
        place = least
        while place < len(record):
            size = struct.unpack_from("<H", record, place + 10)[0] if place + ELEMENT_HEAD <= len(record) else 0
            if size < ELEMENT_HEAD or place + size > len(record):
                self.problem = self.problem or "A shape has the wrong size"
                return
            entity.elements.append(Element(record[place : place + size]))
            place += size

    def to_bytes(self):
        return self.head + b"".join(entity.to_bytes() for entity in self.entities) + self.tail

    @property
    def is_set(self):
        """Whether it has symbols, and not a drawing."""
        return _is_set(self.head)

    @property
    def number(self):
        return _string(self.head[NUMBER])

    @property
    def description(self):
        return _string(self.head[DESCRIPTION])

    @property
    def revision(self):
        return _string(self.head[REVISION])

    @property
    def unit(self):
        """What its numbers are in."""
        return "cm" if self.head[UNIT : UNIT + 1] and self.head[UNIT] in tables.METRIC else "in"


def _string(data):
    return data.rstrip(b" \0").decode("cp437")


def _is_set(data):
    return data[SET_SIZES : SET_SIZES + len(SET_MARK)] == SET_MARK


def accepts(data):
    """Whether it could be one, from as much of the start of it as there is."""
    if len(data) < 16 or data[0] != MAGIC or any(byte < 32 and byte for byte in data[1:0x4E]):
        return False
    if len(data) < DRAWING + 4 or _is_set(data) or data[DRAWING : DRAWING + 4] == END:
        return True
    # The first entity is no smaller than its first element, and that's of a kind that there is.
    first = DRAWING + ENTITY_HEAD
    size = struct.unpack_from("<H", data, DRAWING)[0]
    return size >= ENTITY_HEAD + ELEMENT_HEAD and (len(data) <= first or LINE <= data[first] <= SPLINE)
