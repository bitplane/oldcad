"""The records of a FloorPlan Plus drawing, as they're stored.

A file starts with the program's settings and its styles for each kind of object, which are always the same length.
Then come the objects of each of the 20 levels of a building, with a zero between two levels, and a last byte. Numbers
have their low byte first. Places and lengths are in inches, with y going up, and angles are in radians.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"FloorPlan Plus/3D Drawing File\0"
START = 0x7B6F  # of the first object
LEVELS = 20
END = 0xFF  # after the last level
MOST_RECORDS = 200000

WALL, DOOR, WINDOW, FLOOR, SYMBOL, RAILING, STAIRS, SPIRAL, WIRE, AREA, SHAPE, TEXT, DIMENSION = range(1, 14)

# In a shape, which can be an object, or the end of one, or a part of one.
SHAPE_HEAD = 19
S_COLOUR, S_FILL, S_LINE, S_CLOSED, S_COUNT, S_POINTS = 5, 6, 7, 8, 9, 19
# How long the others are, without the parts that some have.
SIZES = {WALL: 213, STAIRS: 313, SPIRAL: 333, TEXT: 313, DIMENSION: 30, DOOR: 623, WINDOW: 623, SYMBOL: 338}
COUNTS = {DOOR: 290, WINDOW: 290, SYMBOL: 5}  # where the number of parts is
SHAPED = {FLOOR: 139, RAILING: 151, WIRE: 129, AREA: 130}  # where the shape of each of these starts
NAMES = {
    WALL: 0x16,
    DOOR: 79,
    WINDOW: 79,
    FLOOR: 0x0D,
    SYMBOL: 0x34,
    RAILING: 0x19,
    STAIRS: 2,
    SPIRAL: 2,
    WIRE: 3,
    AREA: 4,
}
NAMED = 42  # letters that there's room for in a name, and then in a part number and a category

NUMBER = 1
W_COLOUR, W_LINE, W_FILL, W_THICKNESS, W_HEIGHT, W_ENDS, W_FACE, W_LENGTH, W_LEFT, W_ANGLE = (
    5,
    6,
    8,
    9,
    14,
    0x9C,
    0xBC,
    0xCC,
    0xD0,  # whether its thickness is on the left
    0xD1,
)
ALONG, IN_WALL, O_COLOUR, O_LINE, O_FILL, O_WIDTH, O_HEIGHT, O_SILL, O_BOX = 5, 9, 56, 58, 59, 60, 64, 68, 292
O_FITS, O_TURN, O_ANGLE = 72, 74, 75  # whether it's as thick as the wall, and which way round it is
BOX, P_COLOUR, P_LINE, P_FILL, P_WIDTH = 7, 31, 33, 34, 35  # of a symbol
T_WORDS, T_FONT, T_COLOUR, T_LOOKS, T_HEIGHT, T_FAMILY, T_PLACE, T_ANGLE = (
    5,
    0x104,
    0x124,
    0x125,
    0x128,
    0x12C,
    0x12D,
    0x135,
)
MOST_WORDS, MOST_FONT = 255, 32
R_WIDTH, R_STEPS, R_COLOUR, R_LINE, R_PLACE, R_ANGLE = 0x80, 0x8C, 0x92, 0x93, 0x12D, 0x135  # of straight stairs
C_POLE, C_SIZE, C_ANGLES, C_COLOUR, C_LINE, C_CLOCKWISE, C_PLACE = (
    0x84,
    0x8C,
    0x9C,
    0xA4,
    0xA6,
    0xA7,
    0x13F,
)  # of spiral stairs
M_POINTS, M_COLOUR, M_HEIGHT = 2, 18, 25  # of a dimension
VERSION, LEVEL_HEIGHTS, LEVEL_NAMES, GRID, LARGEST = 0x32, 0x35, 0x39, 0x7787, 0x778B  # in the settings
LEVEL_SIZE, MOST_LEVEL = 37, 30
# That a shape or a symbol can have. The program crashes when it opens a shape with 100 points.
MOST_POINTS, MOST_PARTS = 64, 250
# Where the points of each are, and how many.
PLACES = {
    WALL: ((W_ENDS, 6),),
    DOOR: (),
    WINDOW: (),
    SYMBOL: ((BOX, 3),),
    STAIRS: ((R_PLACE, 1),),
    SPIRAL: ((C_PLACE, 1),),
    TEXT: ((T_PLACE, 1),),
    DIMENSION: ((M_POINTS, 2),),
}


@dataclass(frozen=True)
class Record:
    data: bytes
    parts: tuple = ()  # the records of the shapes and texts at the end of it

    @property
    def kind(self):
        return self.data[0]

    @property
    def number(self):
        """What its level calls it."""
        return self.data[NUMBER] if self.kind in (STAIRS, SPIRAL, DIMENSION) else self.whole(NUMBER)

    def whole(self, place):
        return struct.unpack_from("<I", self.data, place)[0]

    def real(self, place):
        return struct.unpack_from("<f", self.data, place)[0]

    def points(self, place, count):
        values = struct.unpack_from(f"<{2 * count}f", self.data, place)
        return list(zip(values[::2], values[1::2], strict=True))

    def words(self, place, most):
        return self.data[place : place + most].split(b"\0")[0].decode("cp1252", "replace")

    @property
    def corners(self):
        """The points of a shape."""
        return self.points(S_POINTS, struct.unpack_from("<H", self.data, S_COUNT)[0])

    @property
    def shape(self):
        """The shape that's the last part of a floor and some others."""
        return self.parts[-1] if self.kind in SHAPED and self.parts else self

    @property
    def name(self):
        return self.words(NAMES[self.kind], NAMED) if self.kind in NAMES else ""

    def changed(self, *changes):
        """A copy with other bytes, or numbers with a fraction, in some places before its parts."""
        data = bytearray(self.data)
        for place, value in changes:
            value = struct.pack("<f", value) if isinstance(value, float) else value
            data[place : place + len(value)] = value
        return Record(bytes(data), self.parts)

    def places(self):
        """The points that say where it is."""
        if self.kind == SHAPE or self.kind in SHAPED and not self.parts:
            return self.corners
        if self.kind in SHAPED:
            return self.shape.corners
        return [point for place, count in PLACES[self.kind] for point in self.points(place, count)]

    def moved(self, across, up):
        """A copy somewhere else. Doors and windows don't move by themselves, but with their wall."""
        if self.kind == SHAPE or self.kind in SHAPED and not self.parts:
            spots = ((S_POINTS, len(self.corners)),)
        else:
            spots = PLACES.get(self.kind, ())
        changes = []
        for place, count in spots:
            values = [value for x, y in self.points(place, count) for value in (x + across, y + up)]
            changes.append((place, struct.pack(f"<{2 * count}f", *values)))
        parts = self.parts if self.kind in (DOOR, WINDOW) else tuple(part.moved(across, up) for part in self.parts)
        return Record(self.changed(*changes).data, parts)

    def numbered(self, number):
        small = self.kind in (STAIRS, SPIRAL, DIMENSION)
        return self.changed((NUMBER, bytes((number % 256,)) if small else struct.pack("<I", number)))

    def to_bytes(self):
        return self.data + b"".join(part.to_bytes() for part in self.parts)


@dataclass
class Document:
    settings: bytes
    levels: list = field(default_factory=lambda: [[] for _ in range(LEVELS)])  # of lists of records
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a FloorPlan Plus drawing")
        document = cls(data[:START].ljust(START, b"\0"))
        document.problem = document.read_levels(data)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def read_levels(self, data):
        """Read all the objects, and say what's wrong if there's something."""
        place, level, count = START, 0, 0
        while place < len(data):
            kind = data[place]
            if kind == END:
                whole = level == LEVELS - 1 and place + 1 == len(data)
                return "" if whole else "The drawing ends in the wrong place"
            if not kind and level == LEVELS - 1:
                return "The drawing has too many levels"
            if not kind:
                level, place = level + 1, place + 1
                continue
            if count == MOST_RECORDS:
                return "There's too much in the file"
            try:
                record, place = read_record(data, place)
            except FormatError as error:
                return str(error)
            self.levels[level].append(record)
            count += 1
        return "The file is cut short"

    def level_name(self, level):
        """What's written about a level. The program loses the first letter of it when it saves."""
        place = LEVEL_NAMES + LEVEL_SIZE * level
        return self.settings[place : place + MOST_LEVEL + 1].lstrip(b"\0").split(b"\0")[0].decode("cp1252", "replace")

    def height_of(self, level):
        return struct.unpack_from("<f", self.settings, LEVEL_HEIGHTS + LEVEL_SIZE * level)[0]

    def to_bytes(self):
        levels = (b"".join(record.to_bytes() for record in level) for level in self.levels)
        return self.settings + b"\0".join(levels) + bytes((END,))


def read_record(data, place, part=False):
    """The record at a place, and where the next one starts."""
    kind = data[place]
    if kind not in range(WALL, DIMENSION + 1) or part and kind not in (SHAPE, TEXT):
        raise FormatError("There's a kind of object that oldcad doesn't know")
    size, count = SIZES.get(kind) or SHAPED.get(kind) or SHAPE_HEAD, 0
    if place + size > len(data):
        raise FormatError("The file is cut short")
    if kind == SHAPE:
        size += 8 * struct.unpack_from("<H", data, place + S_COUNT)[0]
    elif kind in COUNTS:
        count = struct.unpack_from("<H", data, place + COUNTS[kind])[0]
    start, place, parts = place, place + size, []
    if place > len(data):
        raise FormatError("The file is cut short")
    record = data[start:place]
    if kind in SHAPED:
        shape, place = _shape_of(data, place, kind)
        parts.append(shape)
    for _ in range(count):
        if place >= len(data):
            raise FormatError("The file is cut short")
        inner, place = read_record(data, place, True)
        parts.append(inner)
    return Record(record, tuple(parts)), place


def _shape_of(data, place, kind):
    """The shape of a floor, a railing, a wire or an area, which starts with the same byte as that."""
    if place + SHAPE_HEAD > len(data):
        raise FormatError("The file is cut short")
    if data[place] != kind:
        raise FormatError("There's an object without its shape")
    end = place + SHAPE_HEAD + 8 * struct.unpack_from("<H", data, place + S_COUNT)[0]
    if end > len(data):
        raise FormatError("The file is cut short")
    return Record(data[place:end]), end


def accepts(data):
    """Whether it's a drawing, from the start of it."""
    return data.startswith(MAGIC)
