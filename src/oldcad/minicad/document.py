"""The records in a MiniCAD+ 1.0 file, for the Macintosh.

A file is some settings and then a list of records. A layer, a symbol, a group and a solid
each have a list of their own after them. A lot of the settings, and parts of the records,
are whatever was in the Mac's memory at the time, so all of it is kept as it was.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError

START = bytes.fromhex("0000081800000000")  # how long the settings are, and nothing
SETTINGS = 0x818
MAGIC = bytes.fromhex("05792ca4")
STEPS, PER_INCH, FACING = 454, 460, 642  # places in the settings
MAC_HEADER = 128  # bytes that hold a Macintosh file's name, type and sizes, if it has been wrapped up
MAC_TYPE = b"CAD+"
DEEPEST = 50

END = 0
LINE, RECTANGLE, OVAL, POLYGON = 2, 3, 4, 5
LABEL, FREEHAND, TEXT, GROUP = 7, 8, 10, 11
QUARTER, ROUNDED, PLACED, SYMBOL = 12, 13, 15, 16
WORKSHEET, EXTRUSION, LAYER = 18, 24, 31
SYMBOLS, SWEEP, CLASSES, MESH, LAST = 33, 34, 35, 42, 43
HAS_LIST = (GROUP, SYMBOL, EXTRUSION, LAYER, SWEEP)
SMALLEST = {
    LINE: 44,
    RECTANGLE: 42,
    OVAL: 42,
    POLYGON: 46,
    LABEL: 62,
    FREEHAND: 46,
    TEXT: 62,
    GROUP: 42,
    QUARTER: 46,
    ROUNDED: 50,
    PLACED: 98,
    SYMBOL: 57,
    WORKSHEET: 54,
    EXTRUSION: 132,
    LAYER: 156,
    SWEEP: 166,
    MESH: 32,
}


def extended(data, place=0):
    """One of the Mac's 80 bit numbers."""
    top, bits = struct.unpack_from(">HQ", data, place)
    power = (top & 0x7FFF) - 16446
    if power > 900:
        raise FormatError("A number is too big")
    return (-1 if top & 0x8000 else 1) * bits * 2.0**power


def letters(data, place):
    """Some text with its length before it."""
    return data[place + 1 : place + 1 + data[place]].decode("mac_roman")


@dataclass
class Record:
    data: bytes
    text: bytes = b""  # which comes after it, with a spare byte if its length is odd
    children: list = field(default_factory=list)
    end: bytes = b""  # the record that ends its list

    @property
    def kind(self):
        return struct.unpack_from(">H", self.data, 12)[0]

    def number(self, place, form="h"):
        return struct.unpack_from(">" + form, self.data, place)[0]

    def numbers(self, place, count):
        return struct.unpack_from(f">{count}i", self.data, place)

    @property
    def box(self):
        """The left, bottom, right and top. The file has them in another order."""
        top, left, bottom, right = self.numbers(26, 4)
        return left, bottom, right, top

    def to_bytes(self):
        return self.data + self.text + b"".join(child.to_bytes() for child in self.children) + self.end


@dataclass
class Document:
    settings: bytes
    lists: list  # the records before the layers: the classes, the names of the symbols and one more
    layers: list  # the first of them has the symbols
    end: bytes = b""  # and anything that's after it
    wrapper: bytes = b""  # the Mac's own header, if the file has one
    extra: bytes = b""  # and what comes after the drawing
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        wrapper = extra = b""
        if is_wrapped(data):
            size = struct.unpack_from(">I", data, 83)[0]
            wrapper, extra = data[:MAC_HEADER], data[MAC_HEADER + size :]
            data = data[MAC_HEADER : MAC_HEADER + size]
        if not data.startswith(START):
            raise FormatError("Not a drawing from MiniCAD+ 1.0")
        reader = _Reader(data, tolerant)
        document = cls(data[:SETTINGS], [], [], wrapper=wrapper, extra=extra)
        if len(data) < SETTINGS:
            raise FormatError("The file is cut short, before any of the drawing")
        records, document.end = reader.records(0)
        for record in records:
            (document.layers if record.kind == LAYER else document.lists).append(record)
        document.end += data[reader.place :] if not reader.problem else b""
        document.problem = reader.problem
        return document

    @property
    def steps(self):
        """How many of the file's whole numbers there are to a unit."""
        return struct.unpack_from(">I", self.settings, STEPS)[0]

    @property
    def per_inch(self):
        return extended(self.settings, PER_INCH)

    @property
    def facing(self):
        """Where the x, y and z axes point when it's looked at."""
        rows = [struct.unpack_from(">3i", self.settings, FACING + 12 * row) for row in range(3)]
        return [tuple(value / (1 << 30) for value in row) for row in rows]

    @property
    def classes(self):
        for record in self.lists:
            if record.kind == CLASSES:
                count = record.number(18, "H") + 1
                return [
                    letters(record.data, 20 + 22 * place)
                    for place in range(count)
                    if 42 + 22 * place <= len(record.data)
                ]
        return []

    def to_bytes(self):
        records = b"".join(record.to_bytes() for record in [*self.lists, *self.layers])
        data = self.settings + records + self.end
        if not self.wrapper:
            return data
        old = struct.unpack_from(">I", self.wrapper, 83)[0]
        if old == len(data):
            return self.wrapper + data + self.extra
        header = bytearray(self.wrapper)
        struct.pack_into(">I", header, 83, len(data))
        struct.pack_into(">H", header, 124, _check(header[:124]))
        # Each part of the file starts on another 128 bytes.
        return bytes(header) + data + bytes(-len(data) % 128) + self.extra[-old % 128 :]


def _check(data):
    """The sum that the wrapper has of itself."""
    total = 0
    for byte in data:
        total ^= byte << 8
        for _ in range(8):
            total = (total << 1 ^ (0x1021 if total & 0x8000 else 0)) & 0xFFFF
    return total


def is_wrapped(data):
    return len(data) > MAC_HEADER and data[0] == 0 and data[65:69] == MAC_TYPE


def accepts(data):
    """Whether it could be one, going by its start. A short start of a wrapped one only has its name."""
    if data.startswith(START):
        return True
    if len(data) <= 65:
        name = data[2 : 2 + data[1]] if len(data) > 2 and data[0] == 0 and 0 < data[1] < 64 else b""
        return bool(name) and min(name) >= 32
    return is_wrapped(data) and data[MAC_HEADER:].startswith(START)


class _Reader:
    def __init__(self, data, tolerant):
        self.data = data
        self.tolerant = tolerant
        self.place = SETTINGS
        self.problem = ""

    def records(self, deep):
        """The records up to the end of a list, and the one that ends it."""
        found = []
        if deep > DEEPEST:
            raise FormatError("There are too many groups inside each other")
        while not self.problem:
            try:
                record = self.record()
            except FormatError as error:
                if not self.tolerant:
                    raise
                self.problem = str(error)
                break
            if record.kind == END:
                return found, record.data
            found.append(record)
            if record.kind in HAS_LIST:
                record.children, record.end = self.records(deep + 1)
        return found, b""

    def record(self):
        start = self.place
        if start + 14 > len(self.data):
            raise FormatError("The file is cut short")
        size = struct.unpack_from(">I", self.data, start)[0]
        record = Record(self.data[start : start + size])
        if size < 22 or len(record.data) < size:
            raise FormatError(f"The record at {start} has a size that can't be right")
        if size < SMALLEST.get(record.kind, 22):
            raise FormatError(f"The record at {start} is too short for what it is")
        self.place += size
        if record.kind in (LABEL, TEXT):
            size = record.number(46, "H")
            record.text = self.data[self.place : self.place + size + size % 2]
            if len(record.text) < size:
                raise FormatError("The file is cut short, in some text")
            self.place += len(record.text)
        return record
