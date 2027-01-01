"""The parts of a JustCad 4.00 file, as they're stored.

There are four kinds of file. A drawing has its settings and then a record for each object. An associate,
which is a symbol to put in drawings, only has the records. A hatch has a shorter kind of record for what's
in one of its tiles, and a definition of multiple lines has a shorter one still for each line. None of them
say how many records there are, or what kind of file it is.

Numbers have their low byte first. There are 12 to a drawing unit, which is an inch, and y goes down.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

STEPS = 12  # to an inch
FURTHEST = 1e12
MOST_LETTERS = 1000  # in one string, where the program stops at 99 when they're typed
MOST_LAYERS = 1000  # that a file could sensibly have

DRAWING, ASSOCIATE, HATCH, LINES = "drawing", "associate", "hatch", "multiple lines"
LINE, CIRCLE, ARC, ELLIPSE, POINT, TEXT, LINEAR, RADIAL, LEADER, ANGULAR = range(1, 11)
LAYER = 25  # a record with the name of a layer
IN_ASSOCIATE = 10  # more than the same kind has in a drawing
STYLES = 5
CLOSED, OPEN, SLASH = 1, 2, 3  # kinds of arrow

SETTINGS = 86  # bytes before the two strings in a drawing
NUMBERS = 76  # bytes in a record before its colour
LOOKS = struct.Struct("<I3H")
UNKNOWN = 24  # is always at the end of the settings
TILE = 60  # bytes in a record of a hatch before its colour
STRAND = 20  # and in one of multiple lines
# How many of the numbers at the start of each kind of record have to make sense. The others can be left from anything.
USED = {LINE: 4, CIRCLE: 2, ARC: 6, ELLIPSE: 5, POINT: 2, TEXT: 5, LINEAR: 12, RADIAL: 12, LEADER: 12, ANGULAR: 13}
RADIUS = 12  # which number that is, for circles, arcs and angles
TILE_RADIUS = 10


@dataclass
class Settings:
    """How the program was set up when a drawing was saved."""

    data: bytes
    display: bytes = b""  # how it writes lengths: "2f" is feet with two places, "3i" inches, and "br" metric
    font: bytes = b"MS Sans Serif"

    def number(self, place):
        return struct.unpack_from("<f", self.data, 4 * place)[0]

    @property
    def layer(self):
        """The one that new things go on."""
        return struct.unpack_from("<H", self.data, 80)[0]

    def to_bytes(self):
        return self.data + _string(self.display) + _string(self.font)


@dataclass
class Record:
    """One object, or the name of a layer. What `data` means depends on its kind."""

    kind: int  # as it is in a drawing
    data: bytes
    colour: int = 0  # blue, green and red, in that order from the highest byte
    layer: int = 0
    style: int = 0  # of its lines, or the kind of arrow for an angle
    text: bytes = b""
    font: bytes = b""

    def numbers(self, count, start=0):
        return struct.unpack_from(f"<{count}f", self.data, 4 * start)

    def doubles(self, start, count=1):
        return struct.unpack_from(f"<{count}d", self.data, start)

    @property
    def sound(self):
        """Whether its numbers could be right."""
        if self.kind == LAYER:
            return 2 <= self.numbers(1)[0] < MOST_LAYERS + 2 and bool(self.text)
        values = [*self.numbers(USED[self.kind])]
        if self.kind in (CIRCLE, ARC):
            values += self.numbers(1, RADIUS)
        if self.kind in (ARC, TEXT, LINEAR):
            values += self.doubles(52)
        if self.kind in (ARC, ANGULAR):
            values += self.doubles(60)
        return all(abs(value) <= FURTHEST for value in values)

    def to_bytes(self, more=0):
        looks = LOOKS.pack(self.colour, self.layer, self.style, self.kind + more)
        return self.data + looks + _string(self.text) + _string(self.font)


@dataclass
class Tile:
    """Something in the tile that a hatch repeats."""

    kind: int  # a line, a circle or an arc
    data: bytes
    colour: int
    style: int
    name: bytes  # of the hatch

    numbers = Record.numbers
    doubles = Record.doubles

    @property
    def size(self):
        return self.numbers(2, 8)

    @property
    def sound(self):
        values = [*self.numbers(8 if self.kind == ARC else 4), *self.size]
        if self.kind != LINE:
            values += self.numbers(1, TILE_RADIUS)
        if self.kind == ARC:
            values += self.doubles(44, 2)
        return all(abs(value) <= FURTHEST for value in values) and min(self.size) > 0

    def to_bytes(self):
        return self.data + struct.pack("<I2H", self.colour, self.style, self.kind) + _string(self.name)


@dataclass
class Strand:
    """One of the lines that are drawn together."""

    data: bytes
    colour: int
    style: int
    name: bytes  # of all of them

    @property
    def offset(self):
        """How far it is to the right of the way that they're drawn, seen from above."""
        return struct.unpack_from("<f", self.data)[0]

    @property
    def sound(self):
        return abs(self.offset) <= FURTHEST and not any(self.data[4:])

    def to_bytes(self):
        return self.data + struct.pack("<IH", self.colour, self.style) + _string(self.name)


@dataclass
class Document:
    kind: str = DRAWING
    settings: Settings | None = None  # which only a drawing has
    records: list = field(default_factory=list)
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        document = _find(data)
        if document is None:
            raise UnknownFormat("Not a JustCad file")
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        found = [self.settings.to_bytes()] if self.kind == DRAWING else []
        for record in self.records:
            found.append(record.to_bytes(IN_ASSOCIATE) if self.kind == ASSOCIATE else record.to_bytes())
        return b"".join(found)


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
        return struct.unpack(form, self.take(struct.calcsize(form)))

    def string(self):
        (size,) = self.unpack("<H")
        if size > MOST_LETTERS:
            raise FormatError("There's a text that's too long")
        found = self.take(size)
        if any(letter < 32 for letter in found):
            raise FormatError("There's a text that isn't one")
        return found

    def settings(self):
        data = self.take(SETTINGS)
        sizes, zeros = struct.unpack_from("<7f", data), data[28:76]
        colour, layer, style, last = LOOKS.unpack_from(data, NUMBERS)
        good = (
            all(0 <= value <= FURTHEST for value in sizes)
            and sizes[2] in (CLOSED, OPEN, SLASH)
            and sizes[3] in (0, 1, 2)
            and not any(zeros)
            and last == UNKNOWN
        )
        if not good or not _looks_right(colour, style, layer):
            raise FormatError("The settings are damaged")
        return Settings(data, self.string(), self.string())

    def record(self, more=0):
        data = self.take(NUMBERS)
        colour, layer, style, kind = LOOKS.unpack(self.take(LOOKS.size))
        kind -= more
        if kind not in USED and (kind != LAYER or more) or not _looks_right(colour, style, layer):
            raise FormatError("There's a kind of object that oldcad doesn't know")
        return self.checked(Record(kind, data, colour, layer, style, self.string(), self.string()))

    def tile(self):
        data = self.take(TILE)
        colour, style, kind = self.unpack("<I2H")
        if kind not in (LINE, CIRCLE, ARC) or not _looks_right(colour, style):
            raise FormatError("There's something in the hatch that oldcad doesn't know")
        return self.checked(Tile(kind, data, colour, style, self.string()))

    def strand(self):
        data = self.take(STRAND)
        colour, style = self.unpack("<IH")
        if not _looks_right(colour, style):
            raise FormatError("There's a line that oldcad doesn't know")
        return self.checked(Strand(data, colour, style, self.string()))

    def checked(self, record):
        if not record.sound:
            raise FormatError("There's a number that can't be right")
        return record


def _looks_right(colour, style, layer=0):
    return colour < 1 << 24 and style < STYLES and layer < MOST_LAYERS


def _string(text):
    return struct.pack("<H", len(text)) + text


def _find(data):
    """What's in a file, up to where it goes wrong, or None if it isn't one of these.

    Only a drawing has enough at its start to tell it by. The others need a whole record before anything goes wrong.
    """
    start = _Bytes(data)
    try:
        return _records(Document(DRAWING, start.settings()), start, start.record)
    except FormatError:
        pass
    for kind in (ASSOCIATE, HATCH, LINES):
        start = _Bytes(data)
        take = {ASSOCIATE: lambda start=start: start.record(IN_ASSOCIATE), HATCH: start.tile, LINES: start.strand}[kind]
        found = _records(Document(kind), start, take)
        if not found.records or found.problem and found.problem != CUT:
            continue
        if kind == ASSOCIATE or found.records[0].name and len({record.name for record in found.records}) == 1:
            return found
    return None


CUT = "The file is cut short"


def _records(document, start, take):
    try:
        while start.place < len(start.whole):
            document.records.append(take())
    except FormatError as error:
        document.problem = str(error)
    return document


def accepts(data):
    """Whether it could be one. Nothing in it says so, so all of it has to make sense."""
    return _find(data) is not None
