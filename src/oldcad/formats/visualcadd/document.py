"""The parts of a Visual CADD file, as they're stored.

A drawing starts with the places of its sections, then has the settings, the symbols, some tables
(layers, line types and hatch patterns) and the entities. A symbol file only has one symbol. What
belongs to an entity comes after its points, as properties with a tag and a length. Numbers have
their low byte first.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

OFFSETS = struct.Struct("<20I")
VERSION, SETTINGS = 0x50, 0x70  # where they always are
TITLE = b" CADD Drawing V"
FURTHEST = 1e30  # that a number can be from 0
LINE, ARC, CIRCLE, ELLIPSE, BEZIER, POINT, INSERT, TEXT = range(1, 9)
LINEAR, ANGULAR, RADIAL, DIAMETER, FILL, HATCH, ATTRIBUTE = range(9, 16)
CURVE, ELLIPTIC, CONTOUR, CONTINUOUS, LEADER = 17, 18, 19, 20, 21
# How many points each kind has, or a function that says if a number of them is right.
POINTS = {
    LINE: 2,
    ARC: 3,
    CIRCLE: 2,
    ELLIPSE: 4,
    BEZIER: 4,
    POINT: 1,
    INSERT: 1,
    TEXT: 1,
    LINEAR: 4,
    ANGULAR: 4,
    RADIAL: 4,
    DIAMETER: 4,
    ELLIPTIC: 7,
}
VIEW = 26  # the property of the drawing with which part of it is on the screen, and which layers are hidden
MARK = 0xAAAA  # in every property
NAME = 33  # bytes for the name of a symbol or a pattern
MOST_LENGTHS = 16  # dashes and gaps in a line type
STYLE = struct.Struct(f"<{NAME}sHBH{8 * MOST_LENGTHS}s")
STROKES = struct.Struct(f"<5dH{8 * MOST_LENGTHS}s")
REAL_SIZE = 1  # the kind of a line type whose dashes are in the drawing's unit, and not on the paper
# A symbol file.
SYMBOL_START = struct.pack("<HI", 2, 0x3A)
SYMBOL_NAME = 0x5F
SYMBOL_ENTITIES = 0x84


@dataclass
class Property:
    tag: int
    index: int
    data: bytes
    extra: bytes = bytes(2)  # what's after it, such as the letters of a text

    def to_bytes(self):
        size = 4 + len(self.data) + len(self.extra)
        return struct.pack("<5H", self.tag, size, self.index, MARK, len(self.data)) + self.data + self.extra

    def unpack(self, form, place=0):
        """Some of its numbers, or zeros in place of any that an older version didn't have."""
        size = struct.calcsize(f"<{form}")
        found = struct.unpack(f"<{form}", self.data[place : place + size].ljust(size, b"\0"))
        if any(isinstance(value, float) and not abs(value) <= FURTHEST for value in found):
            raise FormatError("There's a number that can't be right")
        return found if len(found) > 1 else found[0]


@dataclass
class Entity:
    kind: int
    points: list = field(default_factory=list)
    properties: list = field(default_factory=list)
    loops: list = field(default_factory=list)  # lists of the entities around a fill or a hatch
    word: int = 1  # which depends on the kind
    count: int = 1  # what a fill has in place of the number of points
    tail: bytes = bytes(2)
    body: bytes | None = None  # all of one whose kind isn't known

    def find(self, tag):
        return next((found for found in self.properties if found.tag == tag), None)

    def to_bytes(self):
        if self.body is not None:
            return struct.pack("<2H", self.kind, len(self.body) - 2) + self.body
        filled = self.kind in (FILL, HATCH)
        parts = [struct.pack("<2H", self.word, self.count if filled else len(self.points))]
        if filled:
            parts.append(struct.pack("<H", len(self.loops)))
            for loop in self.loops:
                parts += [struct.pack("<H", len(loop)), *(side.to_bytes() for side in loop)]
        else:
            parts += [struct.pack("<2d", *point) for point in self.points]
        parts += [struct.pack("<H", len(self.properties)), *(found.to_bytes() for found in self.properties)]
        body = b"".join(parts) + self.tail
        if len(body) - 2 > 0xFFFF:
            raise FormatError("Something is too big for one Visual CADD entity")
        return struct.pack("<2H", self.kind, len(body) - 2) + body


@dataclass
class Symbol:
    name: bytes  # with what the program left after it
    entities: list = field(default_factory=list)

    def to_bytes(self):
        return self.name + struct.pack("<I", len(self.entities)) + _join(self.entities)


@dataclass
class Layer:
    name: bytes = b""
    used: int = 0
    shown: int = 1

    def to_bytes(self):
        return struct.pack("<H", len(self.name)) + self.name + struct.pack("<2H", self.used, self.shown)


@dataclass
class LineType:
    name: bytes  # with what the program left after it, as in the lengths
    number: int
    kind: int
    count: int
    lengths: bytes

    @property
    def dashes(self):
        """How long its dashes are, and its gaps, which are less than 0. They're in inches."""
        return _finite(struct.unpack_from(f"<{min(self.count, MOST_LENGTHS)}d", self.lengths))

    def to_bytes(self):
        return STYLE.pack(self.name, self.number, self.kind, self.count, self.lengths)


@dataclass
class Strokes:
    """Lines that are all over a hatch: where they start, how far it is to the next one, and their dashes."""

    angle: float
    start: tuple
    step: tuple  # along the line, and across it
    count: int = 0
    lengths: bytes = bytes(8 * MOST_LENGTHS)

    @property
    def dashes(self):
        return _finite(struct.unpack_from(f"<{min(self.count, MOST_LENGTHS)}d", self.lengths))

    def to_bytes(self):
        return STROKES.pack(self.angle, *self.start, *self.step, self.count, self.lengths)


@dataclass
class Pattern:
    name: bytes
    strokes: list = field(default_factory=list)

    def to_bytes(self):
        return self.name + struct.pack("<H", len(self.strokes)) + _join(self.strokes)


@dataclass
class Document:
    offsets: tuple = (0,) * 20  # as they were in the file
    version: bytes = b""
    settings: list = field(default_factory=list)  # properties
    symbols: list = field(default_factory=list)
    layers: list = field(default_factory=list)
    line_types: list = field(default_factory=list)
    patterns: list = field(default_factory=list)
    rest: bytes = b""  # attributes and more tables, which oldcad only keeps
    entities: list = field(default_factory=list)
    after: bytes = b""
    header: bytes = b""  # of a symbol file, which has nothing else than that and one symbol
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Visual CADD drawing")
        document = cls()
        reader = _Bytes(data)
        try:
            document._symbol_file(reader) if data.startswith(SYMBOL_START) else document._drawing(reader)
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _symbol_file(self, data):
        end = struct.unpack_from("<I", data.whole, 6)[0]
        self.header = data.take(SYMBOL_NAME)
        self.after = data.whole[end:]
        symbol = Symbol(data.take(NAME))
        self.symbols.append(symbol)
        data.entities(symbol.entities, end, data.unpack("I")[0])
        if data.place != end:
            raise FormatError("There's more in the symbol than there should be")

    def _drawing(self, data):
        self.offsets = data.unpack("20I")
        self.version = data.take(SETTINGS - VERSION)
        symbols, tables, start, end = self.offsets[4:8]
        try:
            while data.place < symbols:
                self.settings.append(data.property(symbols))
            while data.place < tables:
                symbol = Symbol(data.take(NAME))
                self.symbols.append(symbol)
                data.entities(symbol.entities, tables, data.unpack("I")[0])
            self._tables(data, start)
        except FormatError as error:
            self.problem = str(error)
        # The entities can still be read if something before them can't.
        data.place = start
        data.entities(self.entities, end)
        self.after = data.whole[end:]

    def _tables(self, data, end):
        for _ in range(data.unpack("H")[0]):
            self.layers.append(Layer(data.take(data.unpack("H")[0], end), *data.unpack("2H")))
        for _ in range(data.unpack("H")[0]):
            self.line_types.append(LineType(*STYLE.unpack(data.take(STYLE.size, end))))
        for _ in range(data.unpack("H")[0]):
            pattern = Pattern(data.take(NAME, end))
            self.patterns.append(pattern)
            for _ in range(data.unpack("H")[0]):
                angle, x, y, along, across, count, lengths = STROKES.unpack(data.take(STROKES.size, end))
                _finite((angle, x, y, along, across))
                pattern.strokes.append(Strokes(angle, (x, y), (along, across), count, lengths))
        self.rest = data.take(end - data.place, end)

    def setting(self, tag):
        return next((found for found in self.settings if found.tag == tag), None)

    def to_bytes(self):
        if self.header:
            return self._symbol_bytes()
        settings, symbols, entities = _join(self.settings), _join(self.symbols), _join(self.entities)
        tables = b"".join(
            struct.pack("<H", len(table)) + _join(table) for table in (self.layers, self.line_types, self.patterns)
        )
        old = self.offsets
        first = SETTINGS + len(settings)
        second = first + len(symbols)
        start = second + len(tables) + len(self.rest)
        end = start + len(entities)
        # What's in the last part of the tables moves together with the end of them.
        places = {0: 0, VERSION: VERSION, SETTINGS: SETTINGS, old[5]: second, old[7]: end, old[6]: start}
        offsets = [places.get(place, place - old[6] + start) for place in old]
        offsets[3:8] = first, first, second, start, end
        head = OFFSETS.pack(*offsets) + self.version
        return b"".join((head, settings, symbols, tables, self.rest, entities, self.after))

    def _symbol_bytes(self):
        body = self.symbols[0].to_bytes()
        end = SYMBOL_NAME + len(body)
        sizes = struct.pack("<3I", end, end, end + len(self.after))
        return b"".join((self.header[:6], sizes, self.header[18:], body, self.after))


class _Bytes:
    """Takes a file apart from its start."""

    def __init__(self, whole):
        self.whole = whole
        self.place = 0

    def take(self, size, end=None):
        found = self.whole[self.place : self.place + size]
        if size < 0 or len(found) < size or end is not None and self.place + size > end:
            raise FormatError("The file is cut short")
        self.place += size
        return found

    def unpack(self, form):
        return struct.unpack(f"<{form}", self.take(struct.calcsize(f"<{form}")))

    def property(self, end):
        tag, size, index, mark, inner = self.unpack("5H")
        if mark != MARK or inner > size - 4:
            raise FormatError("One of the properties is damaged")
        data = self.take(inner, end)
        return Property(tag, index, data, self.take(size - 4 - inner, end))

    def entities(self, found, end, count=None):
        while self.place < end and (count is None or len(found) < count):
            found.append(self.entity(end))
        if count is not None and len(found) < count:
            raise FormatError("The file is cut short")

    def entity(self, end, inside=False):
        kind, size = self.unpack("2H")
        body = self.place
        end_here = body + size + 2
        if end_here > end:
            raise FormatError("The file is cut short")
        word, count = self.unpack("2H")
        entity = Entity(kind, word=word)
        try:
            if kind in (FILL, HATCH):
                if inside:
                    raise FormatError("There's a filled area inside the edge of another")
                entity.count = count
                for _ in range(self.unpack("H")[0]):
                    loop = []
                    entity.loops.append(loop)
                    for _ in range(self.unpack("H")[0]):
                        loop.append(self.entity(end_here, inside=True))
            else:
                if POINTS.get(kind, count) != count:
                    raise FormatError("Something has the wrong number of points")
                values = _finite(struct.unpack(f"<{2 * count}d", self.take(16 * count, end_here)))
                entity.points = list(zip(values[::2], values[1::2], strict=True))
            for _ in range(self.unpack("H")[0]):
                entity.properties.append(self.property(end_here))
            entity.tail = self.take(end_here - self.place, end_here)
        except FormatError:
            if kind in POINTS or CURVE <= kind <= LEADER or kind in (FILL, HATCH):
                raise
            self.place = body
            return Entity(kind, body=self.take(size + 2))
        return entity


def _join(parts):
    return b"".join(part.to_bytes() for part in parts)


def _finite(values):
    if not all(math.isfinite(value) and abs(value) <= FURTHEST for value in values):
        raise FormatError("There's a number that can't be right")
    return values


def accepts(data):
    """Whether it could be one, from the start of it."""
    if data[: len(SYMBOL_START)] == SYMBOL_START:
        if len(data) < SYMBOL_ENTITIES or any(data[18 : SYMBOL_START[2]]):
            return False
        end, again, size = struct.unpack_from("<3I", data, 6)
        return end == again == size - 2 and end >= SYMBOL_ENTITIES
    if len(data) < SETTINGS or TITLE not in data[VERSION:SETTINGS]:
        return False
    offsets = OFFSETS.unpack_from(data)
    return offsets[:2] == (VERSION, SETTINGS) and list(offsets[2:8]) == sorted(offsets[2:8])
