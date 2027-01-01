"""The records of a 3D Home Architect plan, as they're stored.

A file is one floor of a house. It starts with the program's settings, which are always the same length, and then has a
list of records with what's in the plan, a list of the signs for electrical things that come from the program's library,
and a list of the electrical things themselves. Each list ends with a zero. Numbers have their low byte first. Places
and lengths are in inches, with y going up, or in sixteenths of an inch where they're whole numbers.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

LIST, VERSION = 0x2B8, 30
MAGIC = struct.pack("<2H", LIST, VERSION)
DEFAULTS = bytes.fromhex("1e0009003018")  # the start of the first record, which is more settings
START = LIST + 30  # of the other records
MOST_BYTES = 0xFFFF  # as the file has its own length, in two bytes

# What's in the settings.
LENGTH, CORNERS = 4, 0xF0  # and how many of those there are
VIEW_WIDE, VIEW_ACROSS, VIEW_DOWN, VIEW_TURN = 0x12, 0x30, 0x48, 0x84  # what's in the window, in pixels
SHOWN, SHOWN_TOO = 0xF2, 0xF3  # what the program shows, a bit for each kind of thing
MANUAL_SIZES, AUTOMATIC_SIZES, ROOM_NAMES, TEXTS, DOORS, CABINETS, FIXTURES = 1, 2, 4, 8, 0x10, 0x20, 0x80
DRAWN = 0x180
BESIDE_LINE, OPENING_SIZES = 2, 4  # where the numbers of dimensions are, and if doors and windows have theirs
HIDDEN_WALLS, BEAMS = 4, 8
SOME_FURNITURE, SOME_ELECTRICAL, ROOM_SIZES = 1, 2, 0x20
PATH, MOST_PATH = 0xF6, 0x7A
HEIGHT, NUMBER_HEIGHT = 0x19A, 0x170
COLOURS = 0x1B6

# The kinds of records.
LANDING_EDGE, CORNER, WALL, DOOR, WINDOW, BAY, BOW, FIREPLACE, PIER, OBJECT, HEARTH = (
    3,
    4,
    6,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    17,
)
ROOM, DIMENSION, TEXT, ARROW_TEXT, FOUNDATION, STAIR_SIZES, STAIRS, LANDING = 23, 24, 25, 26, 29, 44, 46, 47
SYMBOL = 0  # which has a name where the others have their kind
ELECTRICAL = 21
# The shortest that each can be and still have everything in it that's used.
SIZES = {
    LANDING_EDGE: 60,
    CORNER: 28,
    WALL: 110,
    DOOR: 60,
    WINDOW: 54,
    BAY: 438,
    BOW: 242,
    FIREPLACE: 70,
    PIER: 46,
    OBJECT: 120,
    HEARTH: 146,
    ROOM: 105,
    DIMENSION: 82,
    TEXT: 47,
    ARROW_TEXT: 62,
    FOUNDATION: 24,
    STAIRS: 122,
    LANDING: 114,
    ELECTRICAL: 34,
    SYMBOL: 91,
}

# Where things are in a record, from its first byte.
PLACE, WAY, LONG = 6, 24, 40  # its x and y, the way it goes, and how far
W_THICKNESS, W_SHIFT, W_NUMBER, W_FLAGS, W_CORNERS = 50, 58, 82, 100, 104
INVISIBLE, BEAM, NO_LOCATE, ROOM_EDGE, RAILING = 1, 2, 4, 8, 0x40
ALONG, WIDE = 6, 14  # of a door or a window
I_SILL = 32  # of a window, whose top is where a door's is
D_HEIGHT, D_OUTSIDE, D_LEAF, D_FAR, D_RIGHT, D_KIND, D_WAY = 30, 38, 44, 46, 48, 50, 52
DOORWAY, HINGED, DOUBLE, SLIDING, POCKET, BIFOLD, GARAGE = 0, 1, 2, 3, 4, 5, 6
F_SHIFT, F_BOX, F_RIGHT = 22, 44, 54  # of a fireplace, whose numbers start with the width of the place for the fire
H_WIDTH, H_BOX = 50, 120  # of one that isn't in a wall
P_SHIFT, P_SHAPE, ROUND = 22, 44, 1
G_PIERS, G_FOOTING = 10, 12  # of a foundation, which has a footing under each wall or only piers
B_PARTS, B_WINDOWS = (62, 132, 202), (288, 338, 388)  # of a bay window
B_WAY, B_LONG, B_THICKNESS = 18, 34, 44  # in each part of it, and of a bow window
C_PART, C_WINDOW, C_COUNT = 80, 158, 206
O_DEPTH, O_WIDTH, O_TOP, O_BOTTOM, O_KIND, O_SHAPE, O_SYMBOL, O_NUMBER, O_LEG = 40, 50, 52, 54, 102, 103, 106, 110, 114
FIRST_ROUND, LAST_ROUND = (1, 3), (9, 3)  # the shapes of a cabinet with a round end, or with two
WALL_CABINET = 6
O_BESIDE, BESIDE_FIRST = (56, 60, 64, 68), 10000  # the numbers of the objects that touch it
S_ID, S_NAME, S_OFFSET, S_SIZE, S_KIND, S_TITLE, S_LIBRARY, S_GROUP, S_PARTS = 2, 12, 20, 26, 38, 39, 80, 88, 89
S_TITLED, S_HEIGHT = 21, 60
SPA = 6  # one of the kinds of fixtures
LINE, ARC, BOX, CIRCLE = 0x1F, 0x20, 0x21, 0x23  # the parts of a symbol
PART_SIZES = {LINE: 21, ARC: 33, BOX: 29, CIRCLE: 17}
R_AREA, R_CEILING, USUAL_CEILING = 17, 59, 0x7FFE  # of a room
R_NUMBER = 49
M_MANUAL, M_COUNT, M_MARKS, MARK = 50, 58, 68, 14  # of a dimension
M_TO, FIRST_HOLE = 10, 10000  # the number of the wall that a mark is for, or from there on, of something in a wall
T_COUNT, T_HEIGHT, T_WIDTH, T_TALL, T_LOOKS, T_TIP, T_WORDS = 26, 28, 32, 36, 40, 46, 46
U_WIDE, U_TOP, U_BOTTOM, U_TREADS, U_DOWN = 54, 64, 66, 104, 106  # of stairs
E_KIND, E_SIDE, E_PLACE, E_HEIGHT, E_WALL, E_FIRST = 6, 10, 12, 20, 22, 26  # of something electrical
FIXTURE, FURNITURE, SIGN = 0, 1, 2  # the groups of symbols


# For each kind of record with a number: where that is in it, and where the settings have how many there are, how many
# numbers have been used, the first one that's free, and the last one that isn't, or 0xFFFF.
NUMBERED = {
    WALL: (W_NUMBER, 6, 8, 0xDC, 0xDE),
    OBJECT: (O_NUMBER, 10, 12, 0xE8, 0xEA),
    ROOM: (R_NUMBER, None, 14, 0xD0, 0xD2),
}


# What's anywhere on the plan, and not in a wall or joined to another.
MOVABLE = HEARTH, OBJECT, TEXT, ARROW_TEXT, STAIRS


@dataclass(frozen=True)
class Record:
    data: bytes  # with its length and kind
    is_symbol: bool = False

    @property
    def kind(self):
        return SYMBOL if self.is_symbol else struct.unpack_from("<H", self.data, 2)[0]

    def whole(self, place):
        return struct.unpack_from("<H", self.data, place)[0]

    def signed(self, place):
        return struct.unpack_from("<h", self.data, place)[0]

    def real(self, place):
        return struct.unpack_from("<d", self.data, place)[0]

    def reals(self, place, count=2):
        return struct.unpack_from(f"<{count}d", self.data, place)

    def floats(self, place, count=1):
        return struct.unpack_from(f"<{count}f", self.data, place)

    def words(self, place, most=None):
        end = len(self.data) if most is None else place + most
        return self.data[place:end].split(b"\0")[0].decode("cp1252", "replace")

    @property
    def corners(self):
        """The numbers of the corners that a wall starts from, ends at and has on the way."""
        count = (len(self.data) - W_CORNERS) // 2
        return [number for number in struct.unpack_from(f"<{count}H", self.data, W_CORNERS) if number]

    @property
    def parts(self):
        """The kind and the numbers of everything in a symbol."""
        found, place = [], S_PARTS
        while place + 2 <= len(self.data) and (size := self.whole(place)):
            if size < 5 or place + size > len(self.data):
                raise FormatError("There's a damaged symbol")
            kind = self.whole(place + 2)
            if size != PART_SIZES.get(kind, size):
                raise FormatError("There's a damaged symbol")
            found.append((kind, self.floats(place + 5, (size - 5) // 4)))
            place += size
        return found

    def moved(self, x, y):
        """A copy of something that's on its own, in another place."""
        left, bottom = self.reals(PLACE)
        places = [(PLACE, struct.pack("<2d", left + x, bottom + y))]
        if self.kind == ARROW_TEXT:
            left, bottom, across, up = self.floats(T_TIP, 4)
            places.append((T_TIP, struct.pack("<4f", left + x, bottom + y, across + x, up + y)))
        return self.changed(*places)

    def changed(self, *changes):
        """A copy with other bytes in some places."""
        data = bytearray(self.data)
        for place, value in changes:
            data[place : place + len(value)] = value
        return Record(bytes(data), self.is_symbol)


@dataclass
class Document:
    settings: bytes
    records: list = field(default_factory=list)
    signs: list = field(default_factory=list)  # symbols of electrical things
    electrical: list = field(default_factory=list)
    extra: bytes = b"\6\0\0\0"  # what's between the first two lists
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a 3D Home Architect plan")
        document = cls(data[:START].ljust(START, b"\0"))
        try:
            if len(data) > MOST_BYTES:
                raise FormatError("There's too much in the file")
            document.read_lists(data)
        except FormatError as error:
            if not tolerant:
                raise
            document.problem = str(error)
        return document

    def read_lists(self, data):
        place, after = START, None
        while size := _size(data, place):
            record = Record(data[place : place + size], after is not None and has_symbol(after))
            _check(record)
            self.records.append(record)
            place, after = place + size, record
        place += 2
        if place + 6 > len(data):
            raise FormatError("The file is cut short")
        self.extra, count = data[place : place + 4], struct.unpack_from("<H", data, place + 4)[0]
        place += 6
        for _ in range(count):
            size = _size(data, place)
            sign = Record(data[place : place + size], True)
            _check(sign)
            self.signs.append(sign)
            place += size
        while size := _size(data, place):
            record = Record(data[place : place + size])
            _check(record)
            if record.kind != ELECTRICAL:
                raise FormatError("There's a damaged record")
            self.electrical.append(record)
            place += size
        if place + 2 != len(data) or len(data) != struct.unpack_from("<H", data, LENGTH)[0]:
            raise FormatError("The file isn't as long as it says")

    def number(self, place):
        return struct.unpack_from("<H", self.settings, place)[0]

    def to_bytes(self):
        """The file, with its length and how many of some things there are in the settings."""
        parts, place = [], START
        for record in self.records:
            if record.is_symbol:
                # Each symbol says where it is in the file.
                record = record.changed((S_OFFSET, struct.pack("<I", place)))
            parts.append(record.data)
            place += len(record.data)
        parts += [b"\0\0", self.extra, struct.pack("<H", len(self.signs))]
        parts += [record.data for record in (*self.signs, *self.electrical)]
        body = b"".join([*parts, b"\0\0"])
        size = START + len(body)
        if size > MOST_BYTES:
            raise FormatError(f"That's too much for a 3D Home Architect plan, which can only have {MOST_BYTES} bytes")
        settings = bytearray(self.settings)
        struct.pack_into("<H", settings, LENGTH, size)
        return bytes(settings) + body


def _size(data, place):
    """How long the record at a place is, or 0 at the end of a list."""
    if place + 2 > len(data):
        raise FormatError("The file is cut short")
    size = struct.unpack_from("<H", data, place)[0]
    if size and size < 4:
        raise FormatError("There's a damaged record")
    if place + size > len(data):
        raise FormatError("The file is cut short")
    return size


def _check(record):
    size = SIZES.get(record.kind, 0)
    if record.kind == WALL:
        size += 2 * max(0, _between(record))
    elif record.kind == DIMENSION:
        size += 14 * (max(1, record.whole(58)) - 1)
    if len(record.data) < size:
        raise FormatError("There's a damaged record")


def _between(wall):
    """How many corners of a wall aren't its ends, which make it longer."""
    return (len(wall.data) - SIZES[WALL]) // 2


def has_symbol(record):
    """Whether the next record is the symbol that an object looks like."""
    return record.kind == OBJECT and struct.unpack_from("<I", record.data, O_SYMBOL)[0] != 0


def accepts(data):
    """Whether it's a plan, from the start of it."""
    return data.startswith(MAGIC) and DEFAULTS.startswith(data[LIST : LIST + len(DEFAULTS)])
