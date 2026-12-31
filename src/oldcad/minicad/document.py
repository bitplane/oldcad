"""The records in a MiniCAD+ 1.0 file, for the Macintosh.

A file is some settings and then a list of records. A layer, a symbol, a group and a solid
each have a list of their own after them. A lot of the settings, and parts of the records,
are whatever was in the Mac's memory at the time, so all of it is kept as it was.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError
from oldcad.minicad import resources

START = bytes.fromhex("0000081800000000")  # how long the settings are, and nothing
SETTINGS = 0x818
MAGIC = bytes.fromhex("05792ca4")
STEPS, PER_INCH, ORIGIN, FACING, SHOWN = 454, 460, 566, 642, 1806  # places in the settings
MAC_TYPE = b"CAD+"
CLASS_SIZE, NAME_SIZE = 22, 26  # bytes for each one in their lists
NOT_FILLED, HIDDEN = 1, 255  # how what's in a class is shown, if not as it is
SMOOTH = 0xC0  # the bits of a polygon that's a curve through its points. With only the upper one, it's pulled to them
DEEPEST = 50

END = 0
LINE, RECTANGLE, OVAL, POLYGON, ARC = 2, 3, 4, 5, 6
LABEL, FREEHAND, TEXT, GROUP = 7, 8, 10, 11
QUARTER, ROUNDED, PLACED, SYMBOL = 12, 13, 15, 16
LOCUS, WORKSHEET, PICTURE = 17, 18, 22
EXTRUSION, POLYGON_3D, LAYER = 24, 25, 31
NAMES, SWEEP, CLASSES = 33, 34, 35
SEVERAL, MESH, FACE = 38, 40, 41  # several outlines that were pushed together, and a mesh with its faces
WIRES, VIEW = 42, 43  # the points that the program worked out for a solid, and a view that was saved
HAS_LIST = (GROUP, SYMBOL, EXTRUSION, LAYER, SWEEP, MESH)
SMALLEST = {
    LINE: 44,
    RECTANGLE: 42,
    OVAL: 42,
    POLYGON: 46,
    ARC: 48,
    LABEL: 62,
    FREEHAND: 46,
    TEXT: 62,
    GROUP: 42,
    QUARTER: 46,
    ROUNDED: 50,
    PLACED: 98,
    SYMBOL: 57,
    LOCUS: 34,
    WORKSHEET: 54,
    PICTURE: 42,
    EXTRUSION: 132,
    POLYGON_3D: 74,
    LAYER: 156,
    SWEEP: 166,
    SEVERAL: 132,
    MESH: 76,
    FACE: 74,
    WIRES: 32,
}


def extended(data, place=0):
    """One of the Mac's 80 bit numbers."""
    top, bits = struct.unpack_from(">HQ", data, place)
    if not bits:
        return 0.0
    power = (top & 0x7FFF) - 16446
    if power > 900:
        raise FormatError("A number is too big")
    return (-1 if top & 0x8000 else 1) * bits * 2.0**power


def to_extended(number):
    if not number:
        return bytes(10)
    share, power = math.frexp(abs(number))
    return struct.pack(">HQ", power + 16382 | (0x8000 if number < 0 else 0), round(share * (1 << 64)))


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
    lists: list  # the records before the layers: the classes, the names and the views
    layers: list  # the first of them has the symbols
    end: bytes = b""  # and anything that's after it
    wrapper: bytes = b""  # the Mac's own header, if the file has one
    extra: bytes = b""  # and what comes after the drawing
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        wrapper = extra = b""
        if is_wrapped(data):
            wrapper, data, extra = resources.unwrap(data)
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
    def origin(self):
        """The x and y that are shown as 0, in the file's own numbers. What's stored doesn't move with it."""
        return struct.unpack_from(">2i", self.settings, ORIGIN)[::-1]

    @property
    def facing(self):
        """Where the x, y and z axes point when it's looked at, and where 0 goes."""
        rows = [struct.unpack_from(">3i", self.settings, FACING + 12 * row) for row in range(4)]
        return [tuple(value / (1 << 30) for value in row) for row in rows[:3]], rows[3]

    def _list(self, kind, start, size):
        for record in self.lists:
            if record.kind == kind and len(record.data) >= 20:
                count = min(record.number(18, "H") + 1, (len(record.data) - 20) // size)
                return [letters(record.data[: 20 + size * (place + 1)], start + size * place) for place in range(count)]
        return []

    @property
    def classes(self):
        return self._list(CLASSES, 20, CLASS_SIZE)

    @property
    def names(self):
        """What objects and symbols are called. They have the numbers of these, and the first is for nothing."""
        return self._list(NAMES, 24, NAME_SIZE)

    def shown(self, number):
        """Whether what's in a class is shown: 0 if it is, 1 if it has no fill then, or 255 if it isn't."""
        return self.settings[SHOWN + number]

    @property
    def patterns(self):
        """The dots of the patterns that are in the file, by number."""
        return resources.patterns(self.extra[-self._size % resources.BLOCK :]) if self.wrapper else {}

    @property
    def _size(self):
        return struct.unpack_from(">I", self.wrapper, resources.SIZES)[0]

    def to_bytes(self):
        records = b"".join(record.to_bytes() for record in [*self.lists, *self.layers])
        data = self.settings + records + self.end
        if not self.wrapper:
            return data
        if self._size == len(data):
            return self.wrapper + data + self.extra
        # Each part of the file starts on another 128 bytes.
        rest = self.extra[-self._size % resources.BLOCK :]
        return resources.resized(self.wrapper, len(data)) + data + bytes(-len(data) % resources.BLOCK) + rest


def is_wrapped(data):
    return len(data) > resources.BLOCK and data[0] == 0 and data[65:69] == MAC_TYPE


def accepts(data):
    """Whether it could be one, going by its start. A short start of a wrapped one only has its name."""
    if data.startswith(START):
        return True
    if len(data) <= 65:
        name = data[2 : 2 + data[1]] if len(data) > 2 and data[0] == 0 and 0 < data[1] < 64 else b""
        return bool(name) and min(name) >= 32
    return is_wrapped(data) and data[resources.BLOCK :].startswith(START)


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
            elif record.kind == SEVERAL and self.data[self.place + 12 : self.place + 14] == bytes([0, WIRES]):
                # The program forgets to end this list, and then it can't open the file again itself.
                record.children = [self.record()]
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
