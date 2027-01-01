"""The records in a Claris CAD 2 file, for the Macintosh.

The data fork is a header, some tables, four heaps and then 32 bytes for each object. The
header says how long each of those is. What doesn't fit in an object's 32 bytes is a chunk
on a heap, which is found through a list of places. The tables with the names, patterns and
colours are in the resource fork, and so is the size of the drawing.
"""

import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared import macfile
from oldcad.shared.macfile import MacFile

DRAWING, STATIONERY = b"CAD2D2", b"CST2D2"
MAC_TYPES = b"CAD2", b"CST2"
CREATOR = b"CCAD"
SIZES, HEADER = 0x1A0, 0x1F4  # places in the header: how long each part is, and the end
PAGE = 18  # the size of a page in the header, in dots, after how many there are to an inch
RULERS, PENS, DASHES, ARROWS, STYLES = range(5)
LAYERS, NAMES, LIBRARY_HEAP, LIBRARY, LIBRARY_NAMES, GEOMETRY, TEXTS, UNDO = range(10, 18)
PARTS = 18
LAYER, OBJECT = 128, 32  # bytes of each
FIRST = 8  # the place of the first number in a heap's list
LEAST_LIST = 264  # bytes of a heap's list, once it has anything in it

TEXT, LINE, RECTANGLE, ROUNDED, OVAL, ARC, FREEHAND, POLYGON = range(1, 9)
WALL, POINT, START, END = 13, 14, 26, 27
IN_LIBRARY, DELETED, SELECTED, HAS_ID, UNDONE, LOCKED, HAS_CHUNK, TURNED = (1 << bit for bit in range(8))
# The high bits of the kind.
LEFTWARDS, UPWARDS = 0x20, 0x40  # for a line
CLOSED = 0x20  # for a polygon. A rounded rectangle has round ends
IN_DIMENSION = 0x80  # for a part that nobody sees
HIDDEN_LAYER, LOCKED_LAYER = 1 << 31, 1 << 30


@dataclass
class Record:
    """One object, or the start or end of a group."""

    data: bytes
    chunk: bytes = b""  # what more there is about its shape
    text: bytes = b""

    @property
    def kind(self):
        return self.data[17] & 31

    @property
    def flags(self):
        return self.data[16]

    @property
    def box(self):
        """The top, left, bottom and right in points, with half the pen outside the shape."""
        return tuple(value / 65536 for value in struct.unpack_from(">4i", self.data))

    @property
    def ruler(self):
        return self.data[18]

    @property
    def pen(self):
        return self.data[19]

    @property
    def patterns(self):
        """The numbers for the pen's and for the inside."""
        return struct.unpack_from(">2H", self.data, 20)

    @property
    def word(self):
        return struct.unpack_from(">I", self.data, 24)[0]

    @property
    def number(self):
        """The ID that the user gave it, or something else in a group or a part of one."""
        return struct.unpack_from(">I", self.data, 28)[0]

    @property
    def shape(self):
        """The chunk without how it's turned, which is after the first four bytes."""
        return self.chunk[:4] + self.chunk[32:] if self.flags & TURNED else self.chunk

    @property
    def turn(self):
        """The angle, clockwise, and the top, left, bottom and right before it was turned. Or None."""
        if not self.flags & TURNED or len(self.chunk) < 24:
            return None
        angle, *box = (value / 65536 for value in struct.unpack_from(">5i", self.chunk, 4))
        return angle, tuple(box)


@dataclass
class Layer:
    data: bytes
    name: str
    records: list = field(default_factory=list)

    @property
    def number(self):
        return struct.unpack_from(">I", self.data)[0] & 0x3FFFFFFF

    @property
    def hidden(self):
        return bool(self.data[0] & 0x80)


@dataclass
class Document:
    header: bytes
    parts: list  # the bytes of each table and heap
    layers: list
    end: bytes = b""  # what's left over from when the file was longer
    file: MacFile = field(default_factory=lambda: MacFile(b""))  # that it was in
    problem: str = ""

    @classmethod
    def parse(cls, content, tolerant=False):
        file = MacFile.parse(content, MAC_TYPES)
        data = file.data
        if not data.startswith((DRAWING, STATIONERY)):
            raise UnknownFormat("Not a drawing from Claris CAD 2")
        if len(data) < HEADER:
            raise FormatError("The file is cut short, before any of the drawing")
        parts, place = [], HEADER
        for size in struct.unpack_from(f">{PARTS}I", data, SIZES):
            parts.append(data[place : place + size])
            place += size
        if not parts[LAYERS] or place > len(data):
            raise FormatError("The file is cut short, or the sizes of its parts are wrong")
        document = cls(data[:HEADER], parts, [], file=file)
        try:
            document.layers, place = document._layers(data, place, tolerant)
        except (struct.error, IndexError) as error:
            raise FormatError(f"Can't make sense of the layers: {error}") from error
        document.end = data[place:]
        return document

    def _layers(self, data, place, tolerant):
        names = pascal_strings(self.parts[NAMES])
        geometry, texts = Heap(self.parts[GEOMETRY]), Heap(self.parts[TEXTS])
        layers = []
        for number in range(len(self.parts[LAYERS]) // LAYER):
            about = self.parts[LAYERS][number * LAYER : (number + 1) * LAYER]
            size, which = struct.unpack_from(">2I", about, 120)
            which = (which - FIRST) // 4
            layer = Layer(about, names[which] if 0 <= which < len(names) else "")
            layers.append(layer)
            if place + size > len(data):
                if not tolerant:
                    raise FormatError("The file is cut short, in the objects")
                self.problem = "The file is cut short, in the objects"
                size = (len(data) - place) // OBJECT * OBJECT
            for start in range(place, place + size, OBJECT):
                layer.records.append(self._record(data[start : start + OBJECT], geometry, texts, tolerant))
            place += size
        return layers, place

    def _record(self, data, geometry, texts, tolerant):
        record = Record(data)
        if record.kind in (START, END) or not record.flags & HAS_CHUNK:
            return record
        try:
            record.chunk = geometry.chunk(record.word)
            if record.kind == TEXT:
                record.text = texts.chunk(struct.unpack_from(">I", record.chunk)[0])
        except (FormatError, struct.error) as error:
            if not tolerant and not record.flags & DELETED:
                raise FormatError(f"Something is missing from an object: {error}") from error
            if not record.flags & DELETED:
                self.problem = f"Something is missing from an object: {error}"
        return record

    def to_bytes(self):
        """The bytes of the file, with its tables and heaps just as they are here."""
        objects = b"".join(record.data for layer in self.layers for record in layer.records)
        data = self.header + b"".join(self.parts) + objects + self.end
        return replace(self.file, data=data).to_bytes()

    def rows(self, part, size):
        """The rows of one of the tables."""
        data = self.parts[part]
        return [data[start : start + size] for start in range(0, len(data) - size + 1, size)]


def accepts(content):
    """Whether it could be one, going by its start. The program's pictures start the same, but have no sizes."""
    if not macfile.accepts(content, MAC_TYPES, (DRAWING, STATIONERY)):
        return False
    data = MacFile.parse(content, MAC_TYPES).data if len(content) > macfile.HEADER else content
    return len(data) < HEADER or any(data[SIZES + 4 * LAYERS : SIZES + 4 * LAYERS + 4])


def pascal_strings(data):
    """Some texts that each have their length before them."""
    found, place = [], 0
    while place < len(data):
        found.append(data[place + 1 : place + 1 + data[place]].decode("mac_roman"))
        place += 1 + data[place]
    return found


class Heap:
    """A list of places, and the chunks that are at them."""

    def __init__(self, data):
        self.data = data
        self.start = struct.unpack_from(">I", data)[0] if len(data) >= 4 else 0

    def chunk(self, handle):
        if not FIRST <= handle <= self.start - 4 or self.start > len(self.data):
            raise FormatError("its number isn't in the list")
        place = self.start + struct.unpack_from(">I", self.data, handle)[0]
        size = struct.unpack_from(">I", self.data, place + 4)[0]
        if place == self.start or size < 8 or place + size > len(self.data):
            raise FormatError("it's outside the heap")
        return self.data[place + 8 : place + size]


def pack_heap(chunks):
    """A heap with some chunks, whose numbers in it are 8 and then every fourth one."""
    if not chunks:
        return struct.pack(">3I", 8, 8, 4)
    used = FIRST + 4 * len(chunks)
    size = max(LEAST_LIST, used)
    places, data = [], b""
    for chunk in chunks:
        chunk += bytes(-len(chunk) % 4)
        places.append(4 + len(data))
        data += struct.pack(">2I", 1, len(chunk) + 8) + chunk
    table = struct.pack(f">2I{len(places)}I", size, used, *places)
    return table.ljust(size, b"\0") + struct.pack(">I", len(data) + 4) + data
