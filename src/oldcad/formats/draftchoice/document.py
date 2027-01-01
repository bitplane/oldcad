"""The records in a DraftChoice drawing, as they are in the file."""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

BANNER = b"\x12DRAFT CHOICE 2.15\x1a"
NAMED_VIEW = 12
END, WINDOW, SIZES, SYMBOL, OLD_LAYERS, OLD_WINDOW, LAYER, NEW_SIZES, CHOICES = 1, 2, 4, 6, 8, 9, 11, 13, 14
LINE, ARROW, CIRCLE, TEXT, BOX, BEZIER, ARC, POLYGON, USE = range(17, 26)
DIMENSION, PICTURE, POLYLINE, MARK, SPLINE, COORDINATE, ANGLE = 28, 29, 30, 31, 33, 34, 35
LEADER, TAPE, BALLOON, RADIUS = 38, 40, 41, 42
LABELS = {DIMENSION, COORDINATE, ANGLE, LEADER, BALLOON, RADIUS}
OBJECTS = {
    LINE: "line",
    ARROW: "arrow",
    CIRCLE: "circle",
    TEXT: "text",
    BOX: "box",
    BEZIER: "Bézier curve",
    ARC: "arc",
    POLYGON: "polygon",
    USE: "symbol",
    DIMENSION: "dimension",
    PICTURE: "picture",
    POLYLINE: "polyline",
    MARK: "mark",
    SPLINE: "spline",
    COORDINATE: "coordinate label",
    ANGLE: "angle",
    LEADER: "leader",
    TAPE: "tape",
    BALLOON: "balloon",
    RADIUS: "radius",
}
SETTINGS = {WINDOW, 3, SIZES, 5, SYMBOL, OLD_LAYERS, OLD_WINDOW, 10, LAYER, 12, NEW_SIZES, CHOICES, 15, 245}
FIXED = {WINDOW: 48, 3: 2, OLD_LAYERS: 22, LAYER: 17}  # how long some of them have to be
VERSIONS = {131, 141, 153, 155, 157, 200, 201, 202, 204, 2150, 2151}


def accepts(data):
    """Whether it starts like a drawing or a library of symbols. The first 16 bytes are enough."""
    if data.startswith(BANNER[: len(data)]) and len(data) >= 12:
        return True
    if len(data) < 6 or data[:2] != b"\0\0":
        return False
    version, kind = struct.unpack_from("<HH", data, 2)
    if version not in VERSIONS and version:
        return False
    # A symbol has at least how many objects are in it, and how long its name is.
    return kind == SYMBOL and int.from_bytes(data[6:8], "little") >= 3 or data[4:8] == b"\x02\0\x30\0"


def real(data, start=0):
    """A number in 6 bytes."""
    if not data[start]:
        return 0.0
    bits = int.from_bytes(data[start + 1 : start + 6], "little")
    size = math.ldexp(1 + (bits & ((1 << 39) - 1)) / (1 << 39), data[start] - 129)
    return -size if bits >> 39 else size


def pack_real(value):
    if not abs(value) < 1.7e38:
        raise FormatError(f"{value:g} is too big for DraftChoice")
    part, exponent = math.frexp(abs(value))
    bits = round((part * 2 - 1) * (1 << 39)) if part else 0
    if bits == 1 << 39:
        bits, exponent = 0, exponent + 1
    exponent += 128
    if not value or exponent < 1:
        return bytes(6)
    return bytes([exponent]) + (bits | (value < 0) << 39).to_bytes(5, "little")


@dataclass
class Record:
    kind: int
    data: bytes

    def reals(self, start, count):
        """Some numbers one after another. The ones that aren't there raise an error."""
        if start + 6 * count > len(self.data):
            raise FormatError(f"A DraftChoice record of type {self.kind} is too short")
        return [real(self.data, start + 6 * place) for place in range(count)]

    def word(self, start):
        if start + 2 > len(self.data):
            raise FormatError(f"A DraftChoice record of type {self.kind} is too short")
        return struct.unpack_from("<H", self.data, start)[0]


@dataclass
class Look:
    """What every object starts with."""

    style: int = 0
    width: int = 0
    font: int = 0  # or the type of an arrow
    fill: int = 0
    layer: int = 1
    spacing: float = 0

    @property
    def details(self):
        """The two bytes for the width and the font, where they're used as one number."""
        return self.width | self.font << 8


@dataclass
class Layer:
    number: int
    name: str
    visible: bool
    protected: bool
    colour: int


@dataclass
class Document:
    version: int  # at the start of the file, where it's 0 for the oldest ones
    records: list = field(default_factory=list)
    banner: bool = False
    rest: bytes = b""  # after the end
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        banner = data.startswith(BANNER)
        place = len(BANNER) if banner else 0
        if not accepts(data) or len(data) < place + 4:
            raise UnknownFormat("Not a DraftChoice drawing")
        zero, version = struct.unpack_from("<HH", data, place)
        document = cls(version, banner=banner)
        if zero:
            raise UnknownFormat("Not a DraftChoice drawing")
        place += 4
        while True:
            if place + 4 > len(data):
                document.problem = "The DraftChoice drawing is cut short"
                break
            kind, size = struct.unpack_from("<HH", data, place)
            if kind == END:
                document.rest = data[place + 4 :]
                break
            if kind not in OBJECTS and kind not in SETTINGS or size < FIXED.get(kind, 0):
                document.problem = f"There's something unknown at byte {place} of the DraftChoice drawing"
                break
            size = _true_size(kind, size, data, place)
            if place + 4 + size > len(data):
                document.problem = "The DraftChoice drawing is cut short"
                break
            document.records.append(Record(kind, data[place + 4 : place + 4 + size]))
            place += 4 + size
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        found = [BANNER if self.banner else b"", struct.pack("<HH", 0, self.version)]
        for record in self.records:
            size = len(record.data)
            if record.kind == TAPE:
                size -= 6
            elif record.kind == OLD_WINDOW and size == 54:
                size = 60
            if not 0 <= size < 65536:
                raise FormatError(f"A {OBJECTS.get(record.kind, 'setting')} is too long for DraftChoice")
            found += [struct.pack("<HH", record.kind, size), record.data]
        return b"".join([*found, struct.pack("<HH", END, 0), self.rest])

    def one(self, kind):
        return next((record for record in self.records if record.kind == kind), None)

    @property
    def real_version(self):
        """Which program made it. The oldest two only say so in the settings."""
        window = self.one(WINDOW)
        return self.version or (round(window.reals(12, 1)[0]) if window else 131)

    @property
    def views(self):
        """The left, bottom and two scales of what the window shows, if it says, and a list of the named views."""
        window, named = self.one(WINDOW), []
        for record in self.records:
            if record.kind == NAMED_VIEW and len(record.data) >= 33:
                name = record.data[1 : 1 + min(8, record.data[0])].decode("cp437").rstrip()
                named.append((name, *record.reals(9, 4)))
        if not window:
            return None, named
        left, bottom, _, scale = window.reals(0, 4)
        return (left, bottom, scale, scale), named

    @property
    def layers(self):
        old = self.one(OLD_LAYERS)
        if old:
            visible = old.word(0)
            colours = [old.word(6 + 2 * place) for place in range(8)]
            return [Layer(n + 1, "", bool(visible >> n & 1), False, colour) for n, colour in enumerate(colours)]
        found = []
        for record in self.records:
            if record.kind == LAYER:
                data = record.data
                name = data[1 : 1 + min(12, data[0])].decode("cp437").rstrip()
                found.append(Layer(len(found) + 1, name, bool(data[13]), bool(data[14]), record.word(15)))
        return found

    @property
    def text_size(self):
        """The height and width of the text for angles."""
        if record := self.one(NEW_SIZES):
            return record.reals(92, 1)[0], record.reals(42, 1)[0]
        if record := self.one(SIZES):
            return tuple(record.reals(0, 2))
        return 0.005, 0.005

    @property
    def scale(self):
        """How many times smaller it is on paper, from the size that hatches start as. None if it doesn't say."""
        record = self.one(NEW_SIZES)
        size = record.reals(54, 1)[0] * 8 / 0.0254 if record else 0
        return round(size, 6) if 1e-6 < size < 1e9 else None

    @property
    def unit(self):
        """The number of the unit that sizes are written in, and how many decimals they have."""
        if record := self.one(CHOICES):
            return record.word(12), record.word(10)
        if record := self.one(SIZES):
            return record.word(36), record.word(38)
        return 9, 2

    @property
    def look_size(self):
        return 14 if self.version else 8

    def look(self, record):
        """What an object looks like, and where the rest of its record starts."""
        size = self.look_size
        if len(record.data) < size:
            raise FormatError(f"A DraftChoice {OBJECTS[record.kind]} is too short")
        style, width, font, fill, _, layer = struct.unpack_from("<HBBBBH", record.data)
        if self.real_version < 200:
            layer = layer.bit_length()
        return Look(style, width, font, fill, layer, real(record.data, 8) if size == 14 else 0)


def _true_size(kind, size, data, place):
    if kind == TAPE:
        return size + 6
    if kind == OLD_WINDOW and size == 60:
        # Some versions write 6 bytes less than they say.
        after = place + 4 + 54
        kinds = struct.unpack_from("<H", data, after)[0] if after + 2 <= len(data) else 0
        return 54 if kinds in SETTINGS or kinds in OBJECTS or kinds == END else 60
    return size
