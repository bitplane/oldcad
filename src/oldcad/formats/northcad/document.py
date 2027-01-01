"""The parts of a NorthCAD-3D file, as they're stored.

First come the settings, which are always as long, and then the lines and the points that they go between. After
those there's a number that's always 0, and 120 short names. They're likely to be for the surfaces, objects and
groups that only the larger version of the program had, and no file with any of those is known.

Numbers are 16 bits with the low byte first. A point is how far it is to the right, how high it is, and how far it
comes towards you. The program shows the last of those the other way round, and calls it Y.
"""

import struct
from dataclasses import dataclass, field, fields

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"\x04\0Ver8"  # which is a text with its length, and is there in files from version 4.2 as well
SETTINGS = struct.Struct("<4f3h2h2h15h3h3h9hf8h")
SIZE = len(MAGIC) + SETTINGS.size
LINE = struct.Struct("<7h")
POINT = struct.Struct("<3h")
COUNT = struct.Struct("<h")
FURTHEST = 7000  # that a number in a point can be from 0
NAMES = 120
NO_NAME = b"[]"
COLOURS = 16
PALETTE = 64
ALL = 3000.0  # from the middle to the edges of the screen, if it isn't zoomed in
LEFT_RIGHT, FRONT_BACK, TOP_BOTTOM = 1, 2, 3  # the planes that it draws on


@dataclass
class Settings:
    window: tuple = (-ALL, -ALL, ALL, ALL)  # the left, bottom, right and top of what shows
    background: int = 0  # the number of a colour
    axes: int = 1  # or 2 if they show
    cursor: int = 2  # 1 is a small one
    unknown_28: tuple = (0, 16000)
    relative: int = 1  # or 2 to show how far the cursor is from the last point
    unknown_34: int = 1000
    palette: tuple = (46, 54, 15, 39, 58, 59, 19, 28, 9, 10, 17, 47, 27, 60, 63)  # for the colours from 1. 0 is black
    drawn_at: tuple = (0, 0, 0)  # where the cursor was when it last drew
    at: tuple = (0, 0, 0)  # and where it is
    colour: int = 1  # for the next lines
    plane: int = FRONT_BACK
    rotation: int = 0  # degrees that you've gone round it to the right
    tip: int = 0  # degrees that you've gone up from there
    step: int = 10  # degrees for each key that turns it
    unit: int = 100  # how far a key moves the cursor
    zoom: int = 8  # 1 is the closest
    has_lines: int = 0  # The program doesn't look for any if this is 0
    move: int = 500
    scale: float = 0.9
    unknown_100: tuple = (-1, 2, 2, 2, 2, 1000, 50, 1)

    @classmethod
    def parse(cls, data):
        values = iter(SETTINGS.unpack_from(data, len(MAGIC)))
        found = {}
        for one in fields(cls):
            size = len(one.default) if isinstance(one.default, tuple) else 0
            found[one.name] = tuple(next(values) for _ in range(size)) if size else next(values)
        return cls(**found)

    def to_bytes(self):
        values = []
        for one in fields(self):
            value = getattr(self, one.name)
            values += value if isinstance(value, tuple) else [value]
        return MAGIC + SETTINGS.pack(*values)


@dataclass
class Line:
    first: int  # the number of a point, from 1
    second: int
    colour: int
    unknown: tuple = (-1, 1, 0, 0)


@dataclass
class Document:
    settings: Settings = field(default_factory=Settings)
    lines: list = field(default_factory=list)
    points: list = field(default_factory=list)
    surfaces: int = 0  # whose own data would be in `rest`. That's a guess
    names: list = field(default_factory=lambda: [NO_NAME] * NAMES)
    rest: bytes = b""  # what's left over from an older file, as the program writes over it
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a NorthCAD-3D drawing")
        found = cls(Settings.parse(data), names=[])
        reader = _Reader(data, SIZE)
        try:
            found.lines = [Line(*values[:3], values[3:]) for values in reader.table(LINE)]
            found.points = reader.table(POINT)
            found.surfaces = reader.number()
            if not found.surfaces:
                found.names = [reader.text() for _ in range(NAMES)]
        except _Damaged as damage:
            found.problem = str(damage)
            if not tolerant:
                raise FormatError(found.problem) from None
            if damage.found:
                # The points are what was cut off.
                found.points = damage.found
        found.rest = data[reader.at :]
        return found

    def to_bytes(self):
        lines = [LINE.pack(line.first, line.second, line.colour, *line.unknown) for line in self.lines]
        points = [POINT.pack(*point) for point in self.points]
        parts = [self.settings.to_bytes(), COUNT.pack(len(lines)), *lines, COUNT.pack(len(points)), *points]
        parts.append(COUNT.pack(self.surfaces))
        for name in self.names:
            parts += [COUNT.pack(len(name)), name]
        return b"".join(parts) + self.rest

    def ends(self, line):
        """Both of the points of a line, or None if they aren't there."""
        numbers = line.first, line.second
        if not all(0 < number <= len(self.points) for number in numbers):
            return None
        return [self.points[number - 1] for number in numbers]


def accepts(data):
    """Whether something is a NorthCAD-3D file, going by what's in it."""
    if data[: len(MAGIC)] != MAGIC or len(data) < SIZE:
        return False
    settings = Settings.parse(data)
    return 0 <= settings.background < COLOURS and all(0 <= number < PALETTE for number in settings.palette)


class _Damaged(Exception):
    def __init__(self, text, found=()):
        super().__init__(text)
        self.found = list(found)


class _Reader:
    def __init__(self, data, at):
        self.data, self.at = data, at

    def number(self):
        if self.at + COUNT.size > len(self.data):
            raise _Damaged("The file is cut short")
        (number,) = COUNT.unpack_from(self.data, self.at)
        if number < 0:
            raise _Damaged("The file is damaged, as it has fewer than no parts of a kind")
        self.at += COUNT.size
        return number

    def table(self, form):
        count = self.number()
        there = min(count, (len(self.data) - self.at) // form.size)
        end = self.at + there * form.size
        found = list(form.iter_unpack(self.data[self.at : end]))
        self.at = end
        if there < count:
            raise _Damaged("The file is cut short", found if form is POINT else ())
        return found

    def text(self):
        start = self.at
        end = start + COUNT.size + self.number()
        if end > len(self.data):
            self.at = start
            raise _Damaged("The file is cut short")
        self.at = end
        return self.data[start + COUNT.size : end]
