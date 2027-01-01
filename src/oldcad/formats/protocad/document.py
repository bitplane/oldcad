"""The records of a ProtoCAD 3D 2.0 drawing, as they're stored.

After the first 14 bytes, a file is a list of records: a type, a length and that many bytes. The
settings are first, then an empty record of type 255, and then the objects. Whole numbers are
Intel's, and other numbers are Turbo Pascal's with six bytes. Places and sizes are thousandths of
the unit, with x to the right, y up and z away from you.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"\rPC3D DRAWING\x1a"
FACTOR = 1000  # of the file's numbers in one of the drawing's unit
END = 255  # of the settings
VERSION, GENERAL, SPACE, SWITCHES, SHADING, VIEW, LAYER, CURRENT = 0, 16, 17, 32, 64, 80, 97, 112
LINE, BOX, BEZIER, OUTLINE, SPLINE, GROUP, MESH, HOLES, PATCH, TEXT, FACE = 1, 2, 4, 14, 17, 23, 24, 25, 26, 27, 29
WITH_PARTS = GROUP, HOLES, PATCH  # each only says how many of the next objects are in it
DEEPEST = 100  # groups inside groups
LETTERS = "cp437"
UNITS = {1: "mm", 2: "m", 3: "in", 4: "ft"}


@dataclass
class Record:
    type: int
    data: bytes
    parts: list = field(default_factory=list)  # the records that are in this one
    missing: int = 0  # how many more there should be

    @property
    def layer(self):
        return self.data[0] if self.type not in WITH_PARTS and self.data else None

    @property
    def count(self):
        return struct.unpack_from("<H", self.data)[0]

    @property
    def grid(self):
        """How many points are in each row of a mesh, and how many rows there are."""
        return struct.unpack_from("<HH", self.data, 1)

    @property
    def points(self):
        """The places in a line, curve or face."""
        start = 3 if self.type == FACE else 5 if self.type == MESH else 1
        return points(self.data[start:])

    def everything(self):
        """This record and the ones in it, in the order of the file."""
        left = [self]
        while left:
            record = left.pop()
            yield record
            left += reversed(record.parts)


@dataclass
class Words:
    """What's in a record for a text."""

    place: tuple
    height: float
    width: float
    turns: tuple  # about x, y and z, in radians
    text: str


@dataclass
class LayerLine:
    number: int
    name: str
    rgb: tuple
    visible: bool
    protected: bool


@dataclass
class Looking:
    """How the drawing was last looked at."""

    view: int
    origin: tuple  # where 0,0 is on the screen, in dots
    zoom: float  # dots to one of the drawing's unit
    up: float  # the angles of the perspective view, in radians
    around: float
    tilt: float
    lens: float
    distance: float


@dataclass
class Document:
    data: bytes
    settings: list = field(default_factory=list)
    objects: list = field(default_factory=list)
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not data.startswith(MAGIC):
            raise UnknownFormat("Not a ProtoCAD 3D drawing")
        found = cls(data)
        records, problem = _records(data)
        ended = next((place for place, record in enumerate(records) if record.type == END), None)
        if ended is None:
            problem = problem or "The settings don't end"
            ended = len(records)
        found.settings = records[:ended]
        found.objects, more = _tree(records[ended + 1 :])
        found.problem = problem or more
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found

    def setting(self, kind, size):
        """The bytes of the first setting of a type, or None if there isn't one that's as long as it should be."""
        return next((one.data for one in self.settings if one.type == kind and len(one.data) >= size), None)

    @property
    def unit(self):
        found = self.setting(GENERAL, 10)
        return UNITS.get(struct.unpack_from("<H", found, 8)[0], "") if found else ""

    @property
    def layers(self):
        found = {}
        for record in self.settings:
            if record.type == LAYER and len(record.data) >= 23:
                number, length = struct.unpack_from("<HB", record.data)
                name = record.data[3 : 3 + min(length, 12)].split(b"\0")[0].decode(LETTERS).rstrip()
                rgb = tuple(min(value, 255) for value in struct.unpack_from("<3H", record.data, 15))
                found[number] = LayerLine(number, name, rgb, bool(record.data[21]), bool(record.data[22]))
        return found

    @property
    def looking(self):
        general, space = self.setting(GENERAL, 58), self.setting(SPACE, 70)
        if not general or not space:
            return None
        up, around, tilt = (math.radians(value / 10) for value in struct.unpack_from("<3h", general))
        *origin, view = struct.unpack_from("<2hH", general, 52)
        zoom = unpack_real(general[18:24]) * FACTOR
        lens = math.radians(unpack_real(space[60:66]))
        distance = struct.unpack_from("<i", space, 66)[0] / FACTOR
        return Looking(view, tuple(origin), zoom, up, around, tilt, lens, distance)


def accepts(data):
    return data.startswith(MAGIC)


def _records(data):
    """All the whole records in a file, and what's wrong with it."""
    found, place = [], len(MAGIC)
    while place < len(data):
        if place + 4 > len(data):
            return found, "The file ends in the middle of something"
        kind, size = struct.unpack_from("<HH", data, place)
        if place + 4 + size > len(data):
            return found, "The file ends in the middle of something"
        found.append(Record(kind, data[place + 4 : place + 4 + size]))
        place += 4 + size
    return found, ""


def _tree(records):
    """The objects with their parts in them, and what's wrong with them."""
    top, problem = [], ""
    waiting = []  # the ones that still need parts, with how many
    for record in records:
        wrong = fault(record)
        problem = problem or wrong
        (waiting[-1].parts if waiting else top).append(record)
        if waiting:
            waiting[-1].missing -= 1
        if record.type in WITH_PARTS and not wrong and record.count:
            if len(waiting) >= DEEPEST:
                problem = problem or f"There are more than {DEEPEST} groups inside each other"
            else:
                record.missing = record.count
                waiting.append(record)
        while waiting and not waiting[-1].missing:
            waiting.pop()
    return top, problem or ("A group has fewer objects than it should" if waiting else "")


def fault(record):
    """What's wrong with an object, or an empty text."""
    size = len(record.data)
    if record.type in WITH_PARTS:
        return "" if size >= 2 else "A group doesn't say how many objects it has"
    if record.type in (LINE, BOX, BEZIER, OUTLINE, SPLINE):
        fits = size > 1 and (size - 1) % 12 == 0
    elif record.type == FACE:
        fits = size > 3 and (size - 3) % 12 == 0
    elif record.type == MESH:
        fits = size >= 5 and math.prod(struct.unpack_from("<HH", record.data, 1)) * 12 == size - 5
    elif record.type == TEXT:
        fits = size >= 40 and size >= 40 + record.data[39]
    else:
        return ""  # nobody knows what's in it
    return "" if fits else f"An object of type {record.type} has the wrong size"


def points(data):
    """The places in some bytes. Any part of one at the end is left out."""
    whole = data[: len(data) // 12 * 12]
    return [tuple(value / FACTOR for value in place) for place in struct.iter_unpack("<3i", whole)]


def pack_points(places):
    """The bytes for some places."""
    try:
        return b"".join(struct.pack("<3i", *(round(value * FACTOR) for value in place)) for place in places)
    except (struct.error, OverflowError, ValueError):
        raise FormatError("Something is too far away for ProtoCAD 3D") from None


def words(record):
    """What a record for a text says."""
    data = record.data
    height, width = struct.unpack_from("<2i", data, 13)
    turns = tuple(unpack_real(data[place : place + 6]) for place in (21, 27, 33))
    said = data[40 : 40 + data[39]].decode(LETTERS)
    return Words(points(data[1:13])[0], height / FACTOR, width / FACTOR, turns, said)


def unpack_real(data):
    """A number in six bytes: a power of two, 39 bits after the point, and a sign."""
    if not data[0]:
        return 0.0
    bits = int.from_bytes(data[1:6], "little")
    size = math.ldexp(1 + (bits & (1 << 39) - 1) / (1 << 39), data[0] - 129)
    return -size if bits >> 39 else size


def pack_real(value):
    """The nearest number that there is to this one."""
    share, power = math.frexp(abs(value))
    bits = round((share * 2 - 1) * (1 << 39))
    if bits == 1 << 39:
        bits, power = 0, power + 1
    if not value or power + 128 < 1:
        return bytes(6)
    if power + 128 > 255:
        raise FormatError("A number is too big for ProtoCAD 3D")
    return bytes([power + 128]) + (bits | (value < 0) << 39).to_bytes(5, "little")


def pack_record(record):
    """The bytes of a record and of the ones in it."""
    return b"".join(struct.pack("<HH", one.type, len(one.data)) + one.data for one in record.everything())
