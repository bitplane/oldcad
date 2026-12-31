"""The parts of a CAD/DRAW file, as they're stored.

A drawing has a header with its texts, its scale and its origin, and then a record for each object to the end of the
file. A library of symbols starts in the same way. Each of its symbols has a header of its own, and then records like
those of a drawing.

Numbers have their low byte first. Places are millimetres on the paper from the middle of the sheet, with y going up,
and angles are in radians. The sheet, the unit and the layers aren't in there. The program can save those in another
file with the same name, which ends in `.mpi`.
"""

import struct
from dataclasses import dataclass, field
from pathlib import Path

from oldcad.errors import FormatError

DRAWING, LIBRARY, SETTINGS = b"TommySoftware MPG 1.00\0", b"TommySoftware TVL 1.00\0", b"TommySoftware MPI 1.00\0"
SIZE, START = 0x18, 0x1C  # where it says how many bytes there are, and where the first object is
HEAD = 0x31C  # bytes in the header of a drawing
LIBRARY_HEAD = 0x2E0
TEXTS = {"title": 0x1E, "topic": 0x5E, "author": 0x9E, "made": 0x21E, "changed": 0x25E, "changed by": 0x29E}
SHORT, LONG = 64, 256  # bytes in a text
COMMENT = 0x11E
PAPER = struct.Struct("<3dI4d")  # its scale, its origin, how many groups there are, and the box round everything
PAPER_AT = 0x2E0
FURTHEST = 1e12  # that any number can be from 0

LINE, ZIGZAG, HATCH, POLYLINE, TRIANGLE, QUADRANGLE, POLYGON, POLYGON_ON_THREE = range(1, 9)
CIRCLE, CIRCLE_ON_THREE, ARC, ARC_ON_THREE, SECTOR, RING, RING_SECTOR = range(10, 17)
ELLIPSE, ELLIPSE_ARC, ELLIPSE_SECTOR, ELLIPSE_RING, ELLIPSE_RING_SECTOR = range(20, 25)
PARABOLA, PARABOLA_ON_THREE = 25, 26
BEZIER, SPLINE, OUTLINE = 30, 31, 32
MARK = 40
ARROW, CURVED_ARROW, LENGTH, ANGLE, ARC_LENGTH = range(50, 55)
# How many points each kind has to have. More than that only mean something in a few.
LEAST = {
    LINE: 2, ZIGZAG: 2, HATCH: 2, POLYLINE: 2, TRIANGLE: 3, QUADRANGLE: 4, POLYGON: 3, POLYGON_ON_THREE: 5,
    CIRCLE: 2, CIRCLE_ON_THREE: 4, ARC: 4, ARC_ON_THREE: 4, SECTOR: 4, RING: 3, RING_SECTOR: 7,
    ELLIPSE: 3, ELLIPSE_ARC: 5, ELLIPSE_SECTOR: 5, ELLIPSE_RING: 5, ELLIPSE_RING_SECTOR: 9,
    PARABOLA: 4, PARABOLA_ON_THREE: 4, BEZIER: 2, SPLINE: 2, OUTLINE: 1, MARK: 1,
    ARROW: 2, CURVED_ARROW: 4, LENGTH: 5, ANGLE: 7, ARC_LENGTH: 8,
}  # fmt: skip
# And how many pairs of angles.
PAIRS = dict.fromkeys(
    (ARC, ARC_ON_THREE, SECTOR, RING_SECTOR, ELLIPSE_ARC, ELLIPSE_SECTOR, ELLIPSE_RING_SECTOR, CURVED_ARROW, LENGTH), 1
) | {ANGLE: 2, ARC_LENGTH: 2}
WITH_ENDS = (ARROW, CURVED_ARROW)
DIMENSIONS = (LENGTH, ANGLE, ARC_LENGTH)

RECORD = struct.Struct("<12xIH4d10x4H12B5H")
POINT = struct.Struct("<H2d")
LAST = 0x8000  # is set in the number of the last entry
# What the entries after the head of a record are. The ones below 0x10 are points.
CORNER, FIRST, NEXT, LEAVE, ARRIVE, CURVE_END = 0, 1, 2, 4, 5, 6
PAIR, SETTING, POLYGON_ANGLE, TEXT = 0x10, 0x20, 0x30, 0x40
ENDS = struct.Struct("<8H")  # the settings of a dimension or a line with arrows
WORDS = 16  # bytes in a text of a dimension
SIZES = {PAIR: 18, SETTING: 18, POLYGON_ANGLE: 18, TEXT: 18}  # and so has a point

SYMBOL = struct.Struct("<12xIH4d4x2dH64s")  # its size, its box, how wide and high it is, its number and its name
SYMBOL_HEAD = 200
IN_USE = b"\x0d"  # is at the start of each, and the program doesn't show it otherwise

# The other file, with the settings.
LAYERS, LAYER, LAYER_COUNT = 0x2B3E, struct.Struct("<18s2H4B2x"), 256
UNIT, SHEET = 0x4B28, 0x4B60
SETTINGS_SIZE = 21572


@dataclass
class Record:
    """One object. Whatever isn't understood is only in `data`, which has all of it."""

    data: bytes

    def __post_init__(self):
        values = RECORD.unpack_from(self.data)
        self.start, self.box = values[1], values[2:6]
        self.kind, self.layer, self.group = values[6:9]
        self.line, self.fore, self.back = (values[place : place + 3] for place in (10, 14, 18))
        clear, self.fill, self.pattern, self.style, width = values[22:]
        self.clear = clear == 1
        self.width = width / 100
        self.points, self.pairs, self.settings, self.texts, self.corners = [], [], (), [], 0
        self.numbers = []  # what sort each of the points is
        place, last = self.start, False
        while not last and place + 2 <= len(self.data):
            (number,) = struct.unpack_from("<H", self.data, place)
            last, number = bool(number & LAST), number & ~LAST
            if place + POINT.size > len(self.data):
                raise FormatError("An object is cut short")
            if number == SETTING:
                self.settings = ENDS.unpack_from(self.data, place + 2)
            elif number == TEXT:
                self.texts.append(cut(self.data[place + 2 : place + 2 + WORDS]))
            elif number == POLYGON_ANGLE:
                (self.corners,) = struct.unpack_from("<I", self.data, place + 10)
            else:
                _, x, y = POINT.unpack_from(self.data, place)
                if not (abs(x) <= FURTHEST and abs(y) <= FURTHEST):
                    raise FormatError("There's a number that can't be right")
                if number == PAIR:
                    self.pairs.append((x, y))
                else:
                    self.points.append((x, y))
                    self.numbers.append(number)
            place += POINT.size

    @property
    def sound(self):
        """Whether it has everything that there should be in one of its kind."""
        return (
            len(self.points) >= LEAST.get(self.kind, 0)
            and len(self.pairs) >= PAIRS.get(self.kind, 0)
            and len(self.settings) >= 8 * (self.kind in (*WITH_ENDS, *DIMENSIONS))
            and len(self.texts) >= 5 * (self.kind in DIMENSIONS)
        )


@dataclass
class Symbol:
    """A symbol in a library, whose places are from the point that it's held by."""

    head: bytes
    records: list = field(default_factory=list)

    @property
    def name(self):
        return cut(SYMBOL.unpack_from(self.head)[-1])

    def to_bytes(self):
        body = b"".join(record.data for record in self.records)
        head = bytearray(self.head)
        struct.pack_into("<I", head, 12, len(head) + len(body))
        return bytes(head) + body


@dataclass
class Settings:
    """What the other file says about the sheet, the unit and the layers."""

    data: bytes = field(repr=False)

    def __post_init__(self):
        self.sheet = struct.unpack_from("<2d", self.data, SHEET)
        (self.unit,) = struct.unpack_from("<H", self.data, UNIT)
        self.layers = []  # the name, whether it's shown, and its colour if it has one for everything
        for number in range(LAYER_COUNT):
            name, shown, dyed, *rgb, _ = LAYER.unpack_from(self.data, LAYERS + number * LAYER.size)
            self.layers.append((cut(name), bool(shown), tuple(rgb) if dyed else None))

    @classmethod
    def beside(cls, path):
        """The settings that were saved with a drawing, or None if they aren't there or can't be read."""
        try:
            names = (other for other in Path(path).parent.iterdir() if other.suffix.lower() == ".mpi")
            found = next((other for other in sorted(names) if other.stem.lower() == Path(path).stem.lower()), None)
            if not found or found.stat().st_size != SETTINGS_SIZE:
                return None
            data = found.read_bytes()
        except OSError:
            return None
        if len(data) != SETTINGS_SIZE or not data.startswith(SETTINGS):
            return None
        settings = cls(data)
        return settings if all(0 < length <= FURTHEST for length in settings.sheet) else None


def cut(data):
    """A text up to the 0 that ends it, as whatever's after that was left from something else."""
    return data.partition(b"\0")[0].decode("cp1252", "replace")


@dataclass
class Document:
    head: bytes
    records: list = field(default_factory=list)
    symbols: list = field(default_factory=list)  # if it's a library
    rest: bytes = b""  # anything after the end
    settings: Settings | None = None
    problem: str = ""

    def __post_init__(self):
        self.library = self.head.startswith(LIBRARY)
        self.scale, self.origin = 1, (0, 0)
        if not self.library:
            self.scale, *origin = PAPER.unpack_from(self.head, PAPER_AT)[:3]
            self.origin = tuple(origin)

    @property
    def details(self):
        """The texts about the drawing that aren't empty. In a library most of them are leftovers."""
        if self.library:
            return {}
        found = {name: cut(self.head[place : place + SHORT]) for name, place in TEXTS.items()}
        found["comment"] = cut(self.head[COMMENT : COMMENT + LONG])
        return {name: text for name, text in found.items() if text}

    @classmethod
    def parse(cls, data, tolerant=False, settings=None):
        if not accepts(data):
            raise FormatError("Not a CAD/DRAW file")
        start = struct.unpack_from("<H", data, START)[0]
        size = struct.unpack_from("<I", data, SIZE)[0]
        if len(data) < start:
            raise FormatError("The file is cut short")
        document = cls(data[:start], rest=data[size:] if size >= start else b"", settings=settings)
        scale, origin = document.scale, document.origin
        if not (1 / FURTHEST < scale < FURTHEST and all(abs(place) <= FURTHEST for place in origin)):
            raise FormatError("There's a number that can't be right")
        end = min(size, len(data)) if size >= start else len(data)
        read = _symbols if document.library else _records
        found, document.problem = read(data, start, end)
        if document.library:
            document.symbols = found
        else:
            document.records = found
        if len(data) < size:
            document.problem = "The file is cut short"
        elif size < start:
            document.problem = document.problem or "The size of the file is wrong"
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        parts = [symbol.to_bytes() for symbol in self.symbols] or [record.data for record in self.records]
        body = b"".join(parts)
        head = bytearray(self.head)
        struct.pack_into("<I", head, SIZE, len(head) + len(body))
        return bytes(head) + body + self.rest


def _records(data, place, end):
    """The records from a place up to another, and what's wrong if there's something that can't be read."""
    found = []
    while place < end:
        if place + RECORD.size > end:
            return found, "The file is cut short"
        size, start = struct.unpack_from("<IH", data, place + 12)
        if place + size > end:
            return found, "The file is cut short" if end == len(data) else "The size of an object is wrong"
        if not RECORD.size <= start <= size:
            return found, "The size of an object is wrong"
        try:
            record = Record(data[place : place + size])
        except FormatError as error:
            return found, str(error)
        if not record.sound:
            return found, "An object doesn't have all of its points"
        found.append(record)
        place += size
    return found, ""


def _symbols(data, place, end):
    found = []
    while place < end:
        if place + SYMBOL.size > end:
            return found, "The file is cut short"
        size, start = struct.unpack_from("<IH", data, place + 12)
        if not SYMBOL.size <= start <= size or place + size > end:
            return found, "The size of a symbol is wrong"
        records, problem = _records(data, place + start, place + size)
        found.append(Symbol(data[place : place + start], records))
        if problem:
            return found, problem
        place += size
    return found, ""


def accepts(data):
    """Whether it's a drawing or a library of this program. A film with the same ending starts with other bytes."""
    if data.startswith(LIBRARY):
        least = LIBRARY_HEAD
    elif data.startswith(DRAWING):
        least = PAPER_AT + PAPER.size
    else:
        return False
    return len(data) >= least and least <= struct.unpack_from("<H", data, START)[0]
