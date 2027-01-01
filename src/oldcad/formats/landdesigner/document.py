"""The items of a LandDesigner file, as they're stored.

Everything is as Microsoft's class library saves it. An item starts with its class, which has a name the first time and
a number after that, and both classes and items count for those. In each item there's another one with its geometry. A
group has a list of numbered settings, and each thing in it is one of those, with class numbers of its own.

Lengths are in feet, with x from the left of the lot, y from the top of it, and z up. An item's place is its middle.
What's in the file that nobody knows the meaning of is kept as it is.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"\x12BTW Landscape File"
VERSION = 0x98
PROGRAM = "LandDesigner 3D 7.0"
GROUND = "BTWSimpleAreaGround"  # which the lot has the same parts as
LOT = 16  # bytes after the first settings
GEOMETRY = struct.Struct("<7f28s15s4f")
LINE, CURVE = 2, 4  # how many points a part of an outline has
TEXT, ARROW, FONT, MATERIALS, COUNT, MEMBER = 0x7D8, 0x7D9, 0x7EF, 0x7DE, 0x7E2, 0x7E3  # settings
LABELS = 0x10  # of what's shown
SHOWN = 582  # where that is, in what's after the items
DEEPEST = 20  # groups in groups
MOST = 200000  # items, and points of one
POINTS = "BTWSegmentedPolyLineGrobj", "BTWSegmentedPolygonGrobj", "BTWSprinklerGrobj", "BTWHouseBlockGrobj"
PLAIN = "BTWGlyphGrobj", "BTWGrobj"


class Reader:
    def __init__(self, data, place=0):
        self.data, self.place = data, place
        self.names = [None]

    def take(self, size):
        found = self.data[self.place : self.place + size]
        if len(found) != size:
            raise FormatError("The file is cut short")
        self.place += size
        return found

    def unpack(self, form):
        return struct.unpack(form, self.take(struct.calcsize(form)))

    def number(self):
        return self.unpack("<I")[0]

    def count(self):
        found = self.number()
        if found > MOST:
            raise FormatError("There's too much in the file, or it's damaged")
        return found

    def text(self):
        size = self.take(1)[0]
        return self.take(self.unpack("<H")[0] if size == 0xFF else size).decode("cp1252", "surrogateescape")

    def name(self):
        """The class of an item."""
        number = self.unpack("<H")[0]
        if number == 0xFFFF:
            _, size = self.unpack("<HH")
            found = self.take(size).decode("latin-1")
            self.names.append(found)
        else:
            number &= 0x7FFF
            found = self.names[number] if number < len(self.names) else None
        if not found:
            raise FormatError("There's an item of no kind")
        self.names.append(None)
        return found

    def settings(self):
        found = []
        for _ in range(self.count()):
            size, key = self.unpack("<IH")
            found.append((key, self.take(size)))
        return found


class Writer:
    def __init__(self):
        self.parts = []
        self.names = {}
        self.count = 1

    def add(self, *parts):
        self.parts += parts

    def numbers(self, *numbers):
        self.parts.append(struct.pack(f"<{len(numbers)}I", *numbers))

    def text(self, text):
        data = text.encode("cp1252", "surrogateescape")
        self.add(bytes([len(data)]) if len(data) < 0xFF else struct.pack("<BH", 0xFF, len(data)), data)

    def name(self, name):
        if name in self.names:
            self.add(struct.pack("<H", 0x8000 | self.names[name]))
        else:
            data = name.encode("latin-1")
            self.add(struct.pack("<3H", 0xFFFF, 0, len(data)), data)
            self.names[name] = self.count
            self.count += 1
        self.count += 1

    def settings(self, settings):
        self.numbers(len(settings))
        for key, value in settings:
            self.add(struct.pack("<IH", len(value), key), value)

    def to_bytes(self):
        return b"".join(self.parts)


@dataclass
class Geometry:
    kind: str = PLAIN[0]
    centre: tuple = (0, 0, 0)  # x, z and y
    size: tuple = (1, 1, 1)  # and the same for this
    angle: float = 0  # clockwise
    limits: bytes = bytes(28)  # of its size
    first_size: bytes = bytes(15)  # and its level, for what has no outline
    drawn: tuple = (1, 1, 1)  # the size that the outline is in
    level: float = 0  # above the ground
    parts: list = field(default_factory=list)  # of the outline: a class, and points that have the centre as 0, 0
    rest: bytes = bytes(12)
    shown: tuple = (1, 0, 0)  # which layer it's on, and two numbers

    @classmethod
    def parse(cls, reader):
        kind = reader.name()
        *place, limits, first, wide, high, deep, level = GEOMETRY.unpack(reader.take(GEOMETRY.size))
        found = cls(kind, tuple(place[:3]), tuple(place[3:6]), place[6], limits, first, (wide, high, deep), level)
        if kind in POINTS:
            for _ in range(reader.count()):
                name, count = reader.name(), reader.number()
                if count not in (LINE, CURVE):
                    raise FormatError("There's an outline with an unknown part")
                values = reader.unpack(f"<{2 * count}f")
                found.parts.append((name, list(zip(values[::2], values[1::2], strict=True))))
        elif kind not in PLAIN:
            raise FormatError(f"There's an item with an unknown shape: {kind}")
        found.rest = reader.take(12 if kind in POINTS else 14)
        found.shown = reader.unpack("<3I")
        return found

    def write(self, writer):
        writer.name(self.kind)
        numbers = *self.centre, *self.size, self.angle
        writer.add(GEOMETRY.pack(*numbers, self.limits, self.first_size, *self.drawn, self.level))
        if self.kind in POINTS:
            writer.numbers(len(self.parts))
            for name, points in self.parts:
                writer.name(name)
                writer.numbers(len(points))
                writer.add(struct.pack(f"<{2 * len(points)}f", *(value for point in points for value in point)))
        writer.add(self.rest, struct.pack("<3I", *self.shown))

    def placed(self, point):
        """Where a point of the outline is on the lot."""
        x, y = (
            value * now / before if before else value
            for value, now, before in zip(point, self.size[::2], self.drawn[::2], strict=True)
        )
        cos, sin = math.cos(self.angle), math.sin(self.angle)
        return self.centre[0] + x * cos - y * sin, self.centre[2] + x * sin + y * cos


@dataclass
class Item:
    kind: str
    title: str  # where it is in the program's library
    geometry: Geometry = field(default_factory=Geometry)
    materials: list = field(default_factory=list)  # pairs of a number and a name
    settings: list = field(default_factory=list)
    before: bytes = bytes(20)
    usual: int = 4  # how many settings there are, once more
    middle: bytes = bytes(12)
    program: str = PROGRAM
    after: bytes = bytes(9)
    numbers: bytes = b""  # after the geometry, for a plant or a group
    items: list = field(default_factory=list)  # settings of a group. The value of some is another item

    def setting(self, key, usual=b""):
        return next((value for number, value in self.settings if number == key), usual)

    @property
    def members(self):
        return [value for _, value in self.items if isinstance(value, Item)]

    @classmethod
    def parse(cls, reader, kind=None, deep=0):
        kind = kind or reader.name()
        if deep > DEEPEST:
            raise FormatError("There are too many groups in groups")
        found = cls(kind, "")
        found.materials = [(reader.number(), reader.text()) for _ in range(reader.count())]
        found.before, found.usual = reader.take(20), reader.number()
        found.settings = reader.settings()
        found.middle = reader.take(12)
        found.title, found.program = reader.text(), reader.text()
        found.after = reader.take(9)
        found.geometry = Geometry.parse(reader)
        if "Grouper" in kind:
            for key, value in reader.settings():
                if key == MEMBER:
                    inner = Reader(value)
                    item = cls.parse(inner, deep=deep + 1)
                    # A part of a house has more at its end.
                    item.numbers += value[inner.place :]
                    found.items.append((key, item))
                else:
                    found.items.append((key, value))
            found.numbers = reader.take(8)
        elif kind == "BTWPlant":
            found.numbers = reader.take(12)
        return found

    def write(self, writer, named=True):
        if named:
            writer.name(self.kind)
        writer.numbers(len(self.materials))
        for number, name in self.materials:
            writer.numbers(number)
            writer.text(name)
        writer.add(self.before)
        writer.numbers(self.usual)
        writer.settings(self.settings)
        writer.add(self.middle)
        writer.text(self.title)
        writer.text(self.program)
        writer.add(self.after)
        self.geometry.write(writer)
        if "Grouper" in self.kind:
            settings = []
            for key, value in self.items:
                if isinstance(value, Item):
                    inner = Writer()
                    value.write(inner)
                    value = inner.to_bytes()
                settings.append((key, value))
            writer.settings(settings)
        writer.add(self.numbers)


@dataclass
class Document:
    version: int = VERSION
    settings: list = field(default_factory=list)
    before: bytes = bytes(LOT)
    size: tuple = (100, 100)  # of the lot
    middle: bytes = b""
    picture: str = ""
    sound: str = ""
    walk: bytes = b""
    ground: Item = None  # the lot itself
    profile: list = field(default_factory=list)  # heights along the ground, as pairs
    lists: tuple = ((), ())  # things, and then wires and so on that were put in later
    rest: bytes = b""
    problem: str = ""

    @property
    def items(self):
        return [item for group in self.lists for item in group]

    @property
    def shown(self):
        return self.rest[SHOWN] if len(self.rest) > SHOWN else 0

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a LandDesigner design")
        reader = Reader(data)
        found = cls(reader.number())
        reader.take(len(MAGIC))
        found.lists = [], []
        try:
            found.head(reader)
            for group in found.lists:
                for _ in range(reader.unpack("<H")[0]):
                    group.append(Item.parse(reader))
            found.rest = data[reader.place :]
        except FormatError as error:
            found.problem = str(error)
            if not tolerant:
                raise
        return found

    def head(self, reader):
        self.settings = reader.settings()
        self.before, self.size = reader.take(LOT), reader.unpack("<2f")
        if not all(math.isfinite(side) and side > 0 for side in self.size):
            raise FormatError("The lot has no size")
        self.middle = reader.take(38)
        self.picture, self.sound = reader.text(), reader.text()
        self.walk = reader.take(44)
        self.ground = Item.parse(reader, GROUND)
        self.ground.numbers = reader.take(34)
        self.profile = [reader.unpack("<2f") for _ in range(reader.count())]

    def to_bytes(self):
        writer = Writer()
        writer.numbers(self.version)
        writer.add(MAGIC)
        writer.settings(self.settings)
        writer.add(self.before, struct.pack("<2f", *self.size), self.middle)
        writer.text(self.picture)
        writer.text(self.sound)
        writer.add(self.walk)
        self.ground.write(writer, named=False)
        writer.numbers(len(self.profile))
        for point in self.profile:
            writer.add(struct.pack("<2f", *point))
        for group in self.lists:
            writer.add(struct.pack("<H", len(group)))
            for item in group:
                item.write(writer)
        writer.add(self.rest)
        return writer.to_bytes()


def accepts(data):
    """Whether it's a design, from the start of it."""
    return data[4 : 4 + len(MAGIC)] == MAGIC
