"""The parts of a MicroCAD 2.0 diagram, as they're stored.

There are three blocks, which each start with their own size: how the diagram is looked at, its objects, and the
letters of its texts. Numbers are 16 bits with the low byte first. Places are in dots of the screen when it isn't
zoomed, with y going down and z away from you.

The program's own manual describes the file, in section 8 of MICROCAD.DOC.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

EMPTY, POINT, LINE, ELLIPSE, RECTANGLE, TEXT, BOX = 0, 1, 2, 3, 4, 6, 8
COLOUR, PATTERN = 0x1C, 0x1F  # what the user changed, which are among the objects
SHAPES = POINT, LINE, ELLIPSE, RECTANGLE, TEXT, BOX
ERASED = 0x80  # is added to the kind of an object, which stays in the file

PERSPECTIVE, ORTHOGRAPHIC, ISOMETRIC = range(3)
OFF, WHOLE, TENTHS, FEET, SIXTEENTHS = range(5)  # how lengths are shown
VERSION = 2

# What the mode of an object can have in it. Something with a line style has no fill.
STYLED, OUTLINED, SOLID = 1, 2, 4  # solid turns a pattern into its opposite
PATTERNED = 0xF8  # 8 times the number of a pattern
STYLE = 0x0F
RIGHT, LEFT = 0x40, 0x80  # arrows, or the top and bottom of an upright line
LARGE = 1  # letters
NO_SIZES = 8  # in the place for the part of an ellipse, for something whose size isn't written on it

COLOURS, SLICES, STYLES = 4, 9, 8
VIEW = struct.Struct("<Hh3h2BH2B2B2B3h2b2B16s")
RECORD = struct.Struct("<2B6h2B3h")
MOST_BYTES = 32761  # for the objects
MOST_LETTERS = 1026  # in all, with the size and the 0 after each text
END = 0xFF
CUT = "The file is cut short"


@dataclass
class View:
    """How the whole diagram looks."""

    current: int = 0  # how far into the objects the last one that was picked is
    shift: tuple = (0, 0, 0)  # to take away from every place. The program doesn't use the last
    projection: int = PERSPECTIVE
    units: int = OFF
    date: tuple = (1992, 6, 1)  # the year, month and day when it was saved
    time: tuple = (0, 0)
    version: int = VERSION
    mixes: int = 1  # colours mix where they cross, or the highest covers the others
    tilt: int = 0  # degrees, as in an object
    spin: int = 0
    roll: int = 0
    zoom: int = 0  # how many times it's been halved
    distance: int = 0  # how many times further away it's seen from than usual, as a power of 2
    windows: int = 0  # it's also shown from the front, side and top
    axes: int = 0
    registers: bytes = bytes(16)  # the number of the screen's colour for each mix of the four. The first is the paper

    @classmethod
    def parse(cls, data):
        size, current, *shift = VIEW.unpack(data)[:5]
        projection, units, year, month, day, hour, minute, version, mixes, *turns, registers = VIEW.unpack(data)[5:]
        zoom, distance, windows, axes = turns[3:]
        looks = projection, units, (year, month, day), (hour, minute), version, mixes
        view = cls(current, tuple(shift), *looks, *turns, registers)
        good = (
            size == VIEW.size
            and current % RECORD.size == 0 <= current
            and projection <= ISOMETRIC
            and units <= SIXTEENTHS
            and 1980 <= year < 2200
            and 1 <= month <= 12
            and 1 <= day <= 31
            and hour < 24
            and minute < 60
            and version == VERSION
            and max(mixes, windows, axes) <= 1
            and abs(zoom) <= 15
            and 0 <= distance <= 15
            and max(registers) < 64
        )
        return view if good else None

    def to_bytes(self):
        looks = self.projection, self.units, *self.date, *self.time, self.version, self.mixes
        turns = self.tilt, self.spin, self.roll, self.zoom, self.distance, self.windows, self.axes
        return VIEW.pack(VIEW.size, self.current, *self.shift, *looks, *turns, self.registers)


@dataclass
class Record:
    """An object, which has two corners or ends. They come with y first."""

    kind: int
    group: int = 0
    start: tuple = (0, 0, 0)
    end: tuple = (0, 0, 0)  # and the last number in a text is where its letters are
    colour: int = 0
    slice: int = 0  # which part of an ellipse it is
    mode: int = 0
    tilt: int = 0  # degrees, which can be many times round
    roll: int = 0
    spin: int = 0
    erased: bool = False

    @classmethod
    def parse(cls, data):
        kind, group, *places, look, mode, tilt, roll, spin = RECORD.unpack(data)
        (y, x, z), (y2, x2, z2) = places[:3], places[3:]
        turns = tilt, roll, spin, bool(kind & ERASED)
        return cls(kind & ~ERASED, group, (x, y, z), (x2, y2, z2), look & 15, look >> 4, mode, *turns)

    @property
    def sound(self):
        """Whether it could be one of the program's."""
        if self.kind in SHAPES:
            return self.colour < COLOURS and self.slice < SLICES
        if self.kind == COLOUR:
            return all(0 <= value < 64 for value in (self.number, *self.levels))
        return self.kind in (EMPTY, PATTERN)

    @property
    def turned(self):
        return bool(self.tilt % 360 or self.roll % 360 or self.spin % 360)

    @property
    def style(self):
        """The number of its line style, or 0."""
        return (self.mode & STYLE) // 2 + 1 if self.mode & STYLED else 0

    # A colour or a pattern has other things in the same places.

    @property
    def number(self):
        """The screen's colour or the pattern that the user changed."""
        return self.start[1] >> 3 if self.kind == PATTERN else self.start[1]

    @property
    def levels(self):
        """The red, green and blue of a colour, up to 63."""
        return self.start[0], self.start[2], self.end[1]

    @property
    def rows(self):
        """The dots of a pattern, from the top left."""
        return struct.pack("<4h", self.start[0], self.start[2], self.end[1], self.end[0])

    def to_bytes(self):
        (x, y, z), (x2, y2, z2) = self.start, self.end
        kind = self.kind | (ERASED if self.erased else 0)
        look = self.colour | self.slice << 4
        return RECORD.pack(kind, self.group, y, x, z, y2, x2, z2, look, self.mode, self.tilt, self.roll, self.spin)


def new_colour(number, levels):
    """A record that says what one of the screen's colours is."""
    red, green, blue = levels
    return Record(COLOUR, start=(red, number, green), end=(0, blue, 0))


@dataclass
class Document:
    view: View = field(default_factory=View)
    records: list = field(default_factory=list)
    letters: bytes = b""  # of every text, with a 0 after each
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        document = _find(data)
        if document is None:
            raise UnknownFormat("Not a MicroCAD diagram")
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def text(self, record):
        """The letters of a text, or None if they aren't there."""
        start = record.end[2]
        end = self.letters.find(0, start) if start >= 0 else -1
        return None if end < 0 else self.letters[start:end]

    def to_bytes(self):
        objects = b"".join(record.to_bytes() for record in self.records) + bytes([END])
        sizes = (struct.pack("<H", len(block) + 2) for block in (objects, self.letters))
        return b"".join((self.view.to_bytes(), next(sizes), objects, next(sizes), self.letters))


def _find(data):
    """What's in a file, up to where it goes wrong, or None if it isn't one of these.

    Nothing in it says what it is, so everything has to add up: every setting, both sizes, the kind of every object
    and the end of the file. One that's cut short has to be right as far as it goes, with an object or the end of them.
    """
    if len(data) < VIEW.size + 3 or data[0] != VIEW.size:
        return None
    view = View.parse(data[: VIEW.size])
    (size,) = struct.unpack_from("<H", data, VIEW.size)
    count, more = divmod(size - 3, RECORD.size)
    if view is None or more or not 0 <= count * RECORD.size <= MOST_BYTES - 3:
        return None
    document, start = Document(view), VIEW.size + 2
    for place in range(start, start + count * RECORD.size, RECORD.size):
        part = data[place : place + RECORD.size]
        if len(part) < RECORD.size:
            document.problem = CUT
            return document if document.records else None
        record = Record.parse(part)
        if not record.sound:
            return None
        document.records.append(record)
    place = VIEW.size + size
    if len(data) < place or data[place - 1] != END:
        document.problem = CUT
        return document if document.records and len(data) < place else None
    if len(data) < place + 2:
        document.problem = CUT
        return document
    (size,) = struct.unpack_from("<H", data, place)
    document.letters = data[place + 2 : place + size]
    if not 2 <= size <= MOST_LETTERS or len(data) > place + size:
        return None
    if len(data) < place + size:
        document.problem = CUT
    elif any(record.kind == TEXT and document.text(record) is None for record in document.records):
        document.problem = "There's a text without its letters"
    return document


def accepts(data):
    """Whether it could be one."""
    return _find(data) is not None
