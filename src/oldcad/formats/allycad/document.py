"""The records in an AllyCAD drawing for Windows, as they are in the file."""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.beside import nothing

START = b"\xac\x01\0\0\x01\0"  # the first record, which is always as long
BLOCK_END, ABOUT, OBJECT, LINE, ARC, TEXT = 0, 1, 2, 3, 4, 6
DIMENSION, ANGLE, RADIUS, ARROW, DATA = 7, 8, 9, 10, 12
TEXT_STYLE, DIMENSION_STYLE, PAPER, SCREEN, LAYER, LAYERS = 20, 21, 24, 25, 30, 31
POLYLINE, BLOCK, INSERT, LINE_TYPE, PATTERN, BITMAP = 36, 39, 40, 46, 47, 48
PREVIEW, SETTINGS_END = 1000, 0xFFFE
NAMES = {
    LINE: "line",
    ARC: "arc",
    TEXT: "text",
    DIMENSION: "dimension",
    ANGLE: "dimension",
    RADIUS: "dimension",
    ARROW: "arrow",
    DATA: "data",
    POLYLINE: "polyline",
    INSERT: "insert",
    BITMAP: "picture",
}
HEAD = 6  # bytes, for the size and type of a record
SHORTEST = {
    ABOUT: 428,
    OBJECT: 124,
    LINE: 60,
    ARC: 84,
    TEXT: 147,
    DIMENSION: 107,
    ANGLE: 121,
    RADIUS: 105,
    ARROW: 68,
    DATA: 35,
    TEXT_STYLE: 86,
    DIMENSION_STYLE: 162,
    PAPER: 272,
    SCREEN: 66,
    LAYER: 62,
    POLYLINE: 52,
    BLOCK: 510,
    INSERT: 112,
    LINE_TYPE: 80,
    PATTERN: 54,
    BITMAP: 53,
}
MILLIMETRE = 100000  # in a file, on paper
ITALIC, BOLD, UNDERLINE, STRUCK_OUT, CENTRED, RIGHT, BUBBLE = 0x100, 0x200, 0x400, 0x800, 0x1000, 0x2000, 0x8000
SHOWN, SHOWN_ONLY, LOCKED = 1, 2, 4  # flags of a layer, where the second is for one that can't be changed
EMPTY = 9.9e100  # the edges of an object with nothing in it


def accepts(data):
    """Whether it starts like a drawing. The first 6 bytes are enough. AllyCAD for DOS starts in another way."""
    return data[: len(START)] == START


@dataclass
class Record:
    data: bytes  # all of it, with its size and type

    @property
    def kind(self):
        return struct.unpack_from("<H", self.data, 4)[0]

    def get(self, layout, place):
        """One number."""
        return self.all(layout, place)[0]

    def all(self, layout, place):
        try:
            found = struct.unpack_from("<" + layout, self.data, place)
        except struct.error as error:
            raise FormatError(f"An AllyCAD record of type {self.kind} is too short") from error
        if not all(math.isfinite(value) for value in found if isinstance(value, float)):
            raise FormatError(f"An AllyCAD record of type {self.kind} has a number that isn't one")
        return found

    def text(self, place, size=None):
        data = self.data[place : place + size if size else None]
        return data.split(b"\0")[0].decode("cp1252", "replace")

    def changed(self, layout, place, *values):
        """A copy with other numbers in it."""
        data = bytearray(self.data)
        struct.pack_into("<" + layout, data, place, *values)
        return Record(bytes(data))


def record(kind, body):
    return Record(struct.pack("<IH", len(body) + HEAD, kind) + body)


@dataclass
class Style:
    """How text looks. The sizes are in tenths of a millimetre on paper."""

    pen: int = 1
    origin: int = 1  # which corner or side of it is at its place
    angle: int = 0  # in tenths of a degree
    height: float = 35
    width: float = 0  # of a letter, or 0 for what's usual
    spacing: float = 1
    font: str = "Arial"
    flags: int = 0x4000

    @classmethod
    def parse(cls, record, place=0):
        pen, origin, angle, height, width = record.all("IBiff", place + 12)
        spacing = record.get("f", place + 45)
        flags = record.get("H", place + 80)
        return cls(pen, origin, angle, height, width, spacing, record.text(place + 49, 31), flags)

    def to_bytes(self):
        numbers = struct.pack("<IBiff", self.pen, self.origin, self.angle, self.height, self.width)
        font = self.font.encode("cp1252", "replace")[:30].ljust(31, b"\0")
        head = struct.pack("<IH", 86, TEXT_STYLE) + bytes(6) + numbers + bytes(16)
        return head + struct.pack("<f", self.spacing) + font + struct.pack("<HI", self.flags, 0)


@dataclass
class Layer:
    name: str
    visible: bool
    locked: bool
    magnification: float
    pen: int
    line_type: int


@dataclass
class Item:
    """An object, with everything that's in it."""

    record: Record
    parts: list = field(default_factory=list)

    @property
    def visible(self):
        return bool(self.record.data[11] & 1)

    @property
    def grouped(self):
        return bool(self.record.data[10] & 8)


@dataclass
class Block:
    record: Record
    items: list = field(default_factory=list)


@dataclass
class Document:
    records: list = field(default_factory=list)
    rest: bytes = b""  # what couldn't be read, at the end
    problem: str = ""
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the files of its pictures

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data) or len(data) < SHORTEST[ABOUT]:
            raise UnknownFormat("Not an AllyCAD drawing")
        document = cls()
        place = 0
        while place < len(data):
            size, kind = struct.unpack_from("<IH", data, place) if place + HEAD <= len(data) else (0, 0)
            if size < HEAD or place + size > len(data):
                document.problem = f"The AllyCAD drawing is damaged or cut short at byte {place}"
            elif size < SHORTEST.get(kind, HEAD):
                document.problem = f"An AllyCAD record at byte {place} is too short"
            if document.problem:
                document.rest = data[place:]
                break
            document.records.append(Record(data[place : place + size]))
            place += size
        if not document.problem and not any(record.kind == SETTINGS_END for record in document.records):
            document.problem = "The AllyCAD drawing ends before anything is drawn"
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        if document.one(PAPER) is None:
            raise FormatError("The AllyCAD drawing doesn't say what scale it's at")
        return document

    def to_bytes(self):
        return b"".join([*(record.data for record in self.records), self.rest])

    @property
    def settings(self):
        """The records before the drawing itself."""
        kinds = [record.kind for record in self.records]
        return self.records[: kinds.index(SETTINGS_END)] if SETTINGS_END in kinds else self.records

    def one(self, kind):
        return next((record for record in self.records if record.kind == kind), None)

    def tree(self):
        """The blocks and the objects, with what's in them."""
        blocks, items = [], []
        inside = items
        for record in self.records[len(self.settings) + 1 :]:
            if record.kind == BLOCK:
                blocks.append(Block(record))
                inside = blocks[-1].items
            elif record.kind == BLOCK_END:
                inside = items
            elif record.kind == OBJECT:
                inside.append(Item(record))
            elif inside:
                inside[-1].parts.append(record)
        return blocks, items

    @property
    def layers(self):
        found = []
        for record in self.settings:
            if record.kind == LAYER:
                flags, zoom, _, pen, line_type = record.all("HffII", 10)
                layer = Layer(
                    record.text(30, 32), bool(flags & (SHOWN | SHOWN_ONLY)), bool(flags & LOCKED), zoom, pen, line_type
                )
                found.append(layer)
        return found

    @property
    def scale(self):
        """How many times smaller it is on paper."""
        scale = self.one(PAPER).get("d", 14)
        if not 1e-9 < scale < 1e12:
            raise FormatError("The AllyCAD drawing has an impossible scale")
        return scale

    @property
    def unit(self):
        """How many millimetres there are in what lengths are measured in."""
        size = self.one(PAPER).get("d", 238) / MILLIMETRE
        if not 1e-9 < size < 1e12:
            raise FormatError("The AllyCAD drawing has an impossible unit")
        return size

    @property
    def negated(self):
        """Whether the program shows places with their signs changed, for a surveyor in the southern hemisphere.

        What's here goes the way that it's drawn, with y up.
        """
        paper = self.one(PAPER)
        return not paper.data[22] and bool(paper.data[50])

    @property
    def paper(self):
        """The left, bottom, right and top of the paper, in millimetres from the middle of the drawing."""
        return tuple(edge / 40 for edge in self.one(PAPER).all("4d", 192))
