"""What's in a ZPCAD file, as it's stored.

A drawing has 256 bytes of settings, and then it's a detail itself: a frame and a list of records, the newest
first, up to an empty one. A detail in the drawing is another of the same. Whole numbers have their high byte
first. Places are in the drawing's units with y going up, and angles are in radians, anticlockwise.
"""

import math
import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"\xda\xda\xda\xda\x01\x02c\0"
SETTINGS = 256  # bytes
WINDOW, WINDOW_SET, PLOT_SCALE = 126, 182, 184  # where in them the part to plot and its scale are
SCREEN = 1.568306011  # how much wider it is than high
AREA = 158  # and the left, bottom and height of what the screen shows
LINE, ARC, TEXT, HATCHING, DETAIL, POINT = "letSdp"
END = 0
# Everything in a group but the last thing in the file has the next or the last letter in place of its own.
LINKED = {LINE: "m", ARC: "f", TEXT: "s", HATCHING: "T", DETAIL: "c"}
_KINDS = {ord(kind): (kind, False) for kind in (*LINKED, POINT)} | {ord(k): (kind, True) for kind, k in LINKED.items()}
COUNTS = {LINE: 4, ARC: 7, TEXT: 6, POINT: 2, DETAIL: 4}  # how many numbers each has
_NUMBER = 8  # bytes
_LOOK = struct.Struct(">3H")
LAYERS = 24
HATCHINGS = 20  # the first of the 4 layers that are for hatching
RASTER = 0, 0, 10, 10  # where the points of the grid start, and how far apart they are
DEEPEST = 50  # details in details
_HIDDEN = 1 << 55  # the first bit of a number, which is always set and so not in the file
_LEAST, _MOST = 1, 255  # powers of 2, counted from 128 less


def numbers(data):
    """The values of numbers in the file. They have 56 bits, which is 3 more than Python's do."""
    return tuple(_number(int.from_bytes(data[at : at + _NUMBER], "big")) for at in range(0, len(data), _NUMBER))


def _number(bits):
    power = bits >> 55 & 255
    if not power:
        return 0.0
    size = math.ldexp(_HIDDEN | bits & (_HIDDEN - 1), power - 128 - 56)
    return -size if bits >> 63 else size


def pack(*values):
    """The bytes of some numbers."""
    return b"".join(map(_packed, values))


def _packed(value):
    part, power = math.frexp(abs(value))
    power += 128
    if not part or power < _LEAST:
        return bytes(_NUMBER)
    if power > _MOST:
        raise FormatError("A number is too big for ZPCAD")
    return ((value < 0) << 63 | power << 55 | int(math.ldexp(part, 56)) - _HIDDEN).to_bytes(_NUMBER, "big")


@dataclass
class Record:
    kind: str
    data: bytes = b""  # its numbers, or all the ends of a hatching's lines
    layer: int = 0
    spare: int = 0
    look: int = 0
    linked: bool = False  # it's in a group with the next one in the file
    font: int = 0
    text: bytes = b""  # with the 0 that ends it
    inside: "Detail | None" = None

    @property
    def numbers(self):
        return numbers(self.data)

    @property
    def pen(self):
        return self.look & 15

    @property
    def style(self):
        return self.look >> 4 & 15

    def to_bytes(self):
        start = struct.pack(">H", ord(LINKED[self.kind] if self.linked else self.kind))
        if self.kind == POINT:
            return start + self.data
        start += _LOOK.pack(self.layer, self.spare, self.look)
        if self.kind == HATCHING:
            return start + struct.pack(">H", len(self.data) // (4 * _NUMBER)) + self.data
        if self.kind == TEXT:
            return start + self.data + struct.pack(">2H", self.font, len(self.text)) + self.text
        return start + self.data + (self.inside.to_bytes() if self.inside else b"")


@dataclass
class Detail:
    """What's in a detail, or in the whole drawing."""

    layer: int = 0  # for new things
    used: int = 0  # a bit for each layer with something on it
    raster: bytes = field(default_factory=lambda: pack(*RASTER))
    frame: bytes = b""  # the points that it was made from
    records: list = field(default_factory=list)  # the newest first
    whole: bool = True

    @property
    def corners(self):
        places = numbers(self.frame)
        return list(zip(places[::2], places[1::2], strict=True))

    def counted(self):
        """The same with the right bits for its layers."""
        used = 0
        for record in self.records:
            if record.kind != POINT:
                used |= 1 << record.layer
        return replace(self, used=used)

    def to_bytes(self):
        start = struct.pack(">HI", self.layer, self.used) + self.raster
        start += struct.pack(">H", len(self.frame) // (2 * _NUMBER)) + self.frame
        return start + b"".join(record.to_bytes() for record in self.records) + (b"\0\0" if self.whole else b"")


@dataclass
class Document:
    settings: bytes
    drawing: Record
    problem: str = ""
    rest: bytes = b""  # what couldn't be read after that, or came after the end

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a ZPCAD drawing")
        data = bytes(data)
        reader = _Reader(data)
        drawing = reader.record()
        if reader.problem and not tolerant or not drawing or not drawing.inside:
            raise FormatError(reader.problem or "There's no drawing in the file")
        return cls(data[:SETTINGS], drawing, reader.problem, data[reader.place :])

    def to_bytes(self):
        return self.settings + self.drawing.to_bytes() + self.rest

    def setting(self, place, count=1):
        return numbers(self.settings[place : place + count * _NUMBER])

    @property
    def scale(self):
        """How many millimetres there are on paper to each unit."""
        return self.setting(PLOT_SCALE)[0]


class _Reader:
    def __init__(self, data):
        self.data, self.place = data, SETTINGS
        self.problem = ""

    def take(self, size):
        found = self.data[self.place : self.place + size]
        if len(found) < size:
            raise FormatError("The file is cut short")
        self.place += size
        return found

    def count(self):
        return int.from_bytes(self.take(2), "big")

    def record(self, deep=0):
        """The next record, or None if it's the end of a detail or can't be read. The problem says which."""
        start = self.place
        try:
            code = self.count()
            if code == END:
                return None
            if code not in _KINDS:
                raise FormatError("There's a kind of record that oldcad doesn't know")
            kind, linked = _KINDS[code]
            if kind == POINT:
                return Record(kind, self.take(COUNTS[kind] * _NUMBER))
            layer, spare, look = _LOOK.unpack(self.take(_LOOK.size))
            if layer >= LAYERS:
                raise FormatError("Something is on a layer that there isn't")
            record = Record(kind, b"", layer, spare, look, linked)
            if kind == HATCHING:
                record.data = self.take(self.count() * 4 * _NUMBER)
                return record
            record.data = self.take(COUNTS[kind] * _NUMBER)
            if kind == TEXT:
                record.font = self.count()
                record.text = self.take(self.count())
            elif kind == DETAIL:
                if deep >= DEEPEST:
                    raise FormatError("The details are too deep")
                record.inside = self.detail(deep)
            return record
        except FormatError as error:
            self.problem, self.place = str(error), start
            return None

    def detail(self, deep):
        """What's in a detail, as far as it can be read."""
        layer, used = self.count(), int.from_bytes(self.take(4), "big")
        found = Detail(layer, used, self.take(4 * _NUMBER))
        found.frame = self.take(self.count() * 2 * _NUMBER)
        while record := self.record(deep + 1):
            found.records.append(record)
            if self.problem:
                break
        found.whole = not self.problem
        return found


def accepts(data):
    """Whether it's one of its drawings, from how it starts."""
    return bytes(data[:8]) == MAGIC and bytes(data[SETTINGS : SETTINGS + 2]) == b"\0d"
