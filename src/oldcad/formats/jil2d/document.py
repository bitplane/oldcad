"""The layout of files from JIL2D: drawings and figures, which are the same, and libraries of figures.

A drawing has lines, then copies of figures, then some of the program's text buffers. A line is a list of points that
each say how to get there. A text and a dimension are lines on layers of their own, with something in front of their points.
"""

import functools
import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

DRAWING, LIBRARY = 0x14D, 0x6F
LATEST, FIRST = 15, 1  # the versions of files that are known
HEAD = struct.Struct(">3H")  # of a file, and of a line
POINT = struct.Struct(">2dH")
# A text has where its middle is, some memory, its angle and height, its box, and its place.
TEXT = struct.Struct(">2d32s2dH4dH2dH")
COPY = struct.Struct(">4dH")
COUNT = struct.Struct(">H")
DIMENSIONS, TEXTS, HATCHES = 32001, 32002, 32003  # layers that only the program uses
STYLE = 13  # the bit that the number of a line style starts at
CHOSEN, CONSTRUCTION, IS_TEXT, IS_DIMENSION = 0x1000, 0x0800, 0x0200, 0x0100
DRAWN, ON_ARC, CENTRE, CLOCKWISE = 8, 2, 1, 16  # what a point can say
SCALE, UNIT = "DWGSCALE", "UNITS"  # the names of text buffers
MOST = 65535


@dataclass(frozen=True)
class Record:
    """A line, a text or a dimension."""

    layer: int
    look: int
    points: tuple  # each with x, y and its flags. For a text that's its place
    words: bytes = b""  # a text, or how a dimension says its number
    kind: int = 0  # of a dimension
    middle: tuple = (-1, -1)  # where the place of a text is in its box, from -1 to 1 each way
    angle: float = 0
    height: float = 0  # in inches on paper
    inch: float = field(default=1, repr=False, compare=False)  # how long one of those is in the drawing, for the box
    data: bytes = field(default=b"", repr=False, compare=False)

    @property
    def is_text(self):
        return bool(self.look & IS_TEXT)

    @property
    def is_dimension(self):
        return bool(self.look & IS_DIMENSION) and not self.is_text

    def to_bytes(self):
        if self.data:
            return self.data
        head = HEAD.pack(len(self.points), self.layer, self.look)
        if self.is_text:
            (x, y, _), rows = self.points[0], self.words.split(b"\n")
            box = box_of(rows, self.height * self.inch, self.middle, self.angle, (x, y))
            head += self.words + b"\0"
            return head + TEXT.pack(*self.middle, bytes(32), self.angle, self.height, 0, *box, 0, x, y, 0)
        if self.is_dimension:
            head += self.words + b"\0" + COUNT.pack(self.kind)
        return head + b"".join(POINT.pack(*point) for point in self.points)


def box_of(rows, height, middle, angle, place):
    """The left, bottom, right and top of a text, as the program works them out."""
    wide, high = max(map(len, rows)) * height, (1.5 * len(rows) - 0.5) * height
    left, bottom = (-(part + 1) / 2 * size for part, size in zip(middle, (wide, high), strict=True))
    cos, sin = math.cos(angle), math.sin(angle)
    corners = [(x, y) for x in (left, left + wide) for y in (bottom, bottom + high)]
    across = [place[0] + x * cos - y * sin for x, y in corners]
    up = [place[1] + x * sin + y * cos for x, y in corners]
    return min(across), min(up), max(across), max(up)


@dataclass(frozen=True)
class Copy:
    """A copy of a figure, which only has its name."""

    name: bytes
    place: tuple
    angle: float = 0
    scale: float = 1
    look: int = 3

    def to_bytes(self):
        return self.name + b"\0" + COPY.pack(*self.place, self.angle, self.scale, self.look)


@dataclass(frozen=True)
class Figure:
    """One from a library."""

    name: bytes
    records: tuple


@dataclass
class Document:
    records: list = field(default_factory=list)
    copies: list = field(default_factory=list)
    buffers: list = field(default_factory=list)  # each with a name, what's in it, and a command for when it changes
    figures: list | None = None  # only of a library
    version: int = LATEST
    promised: int = 0  # how many buffers there should be. The program often says one and then leaves it out
    problem: str = ""
    data: bytes = field(default=b"", repr=False)

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("This isn't a JIL2D file")
        return _Parser(data).run(tolerant)

    def to_bytes(self):
        """A drawing's file."""
        found = [HEAD.pack(DRAWING, self.version, len(self.records)), *(record.to_bytes() for record in self.records)]
        found += [COUNT.pack(len(self.copies)), *(copy.to_bytes() for copy in self.copies)]
        found.append(COUNT.pack(len(self.buffers) or self.promised))
        found += [part + b"\0" for buffer in self.buffers for part in buffer]
        return b"".join(found)

    @functools.cached_property
    def values(self):
        """What's in each of the text buffers."""
        return {name.decode("latin-1"): value.decode("latin-1") for name, value, _ in self.buffers}


def accepts(data):
    """Whether something starts like a JIL2D file, and has a first line that could be one."""
    if len(data) < 6:
        return False
    kind, version, count = HEAD.unpack_from(data)
    if kind not in (DRAWING, LIBRARY) or not FIRST <= version <= LATEST:
        return False
    parser = _Parser(data)
    try:
        if kind == LIBRARY:
            return not count or parser.name().isascii()
        if count and not parser.record().look >> STYLE:
            return False
    except FormatError:
        return len(data) >= 12 and _could_be_line(data)
    return bool(count) or len(data) >= 10


def _could_be_line(data):
    """Whether the start of a line that isn't all there is like one."""
    count, layer, look = HEAD.unpack_from(data, 6)
    return 0 < count and layer <= HATCHES and look >> STYLE and not look & 0xFF


class _Parser:
    def __init__(self, data):
        self.data, self.place = data, 6

    def take(self, layout):
        if self.place + layout.size > len(self.data):
            raise FormatError("The file ends too early")
        self.place += layout.size
        return layout.unpack_from(self.data, self.place - layout.size)

    def name(self):
        """Some letters that end with a zero."""
        end = self.data.find(b"\0", self.place)
        if end < 0:
            raise FormatError("The file ends too early")
        found, self.place = self.data[self.place : end], end + 1
        return found

    def record(self):
        start = self.place
        count, layer, look = self.take(HEAD)
        if look & 0xFF:
            raise FormatError("There's a line of a kind that isn't known")
        if look & IS_TEXT:
            words = self.name()
            *middle, _, angle, height, _, _, _, _, _, _, x, y, flag = self.take(TEXT)
            points, more = ((x, y, flag),), (words, 0, tuple(middle), angle, height)
        else:
            more = (self.name(), *self.take(COUNT)) if look & IS_DIMENSION else ()
            if self.place + count * POINT.size > len(self.data):
                raise FormatError("The file ends too early")
            end = self.place + count * POINT.size
            points = tuple(POINT.iter_unpack(self.data[self.place : end]))
            self.place = end
        return Record(layer, look, points, *more, data=self.data[start : self.place])

    def run(self, tolerant):
        kind, version, count = HEAD.unpack_from(self.data)
        found = Document(version=version, data=self.data, figures=[] if kind == LIBRARY else None)
        try:
            if kind == LIBRARY:
                for _ in range(count):
                    name, records = self.name(), []
                    found.figures.append((name, records))
                    records += (self.record() for _ in range(self.take(COUNT)[0]))
            else:
                for _ in range(count):
                    found.records.append(self.record())
                for _ in range(self.take(COUNT)[0]):
                    name = self.name()
                    *place, angle, scale, look = self.take(COPY)
                    found.copies.append(Copy(name, tuple(place), angle, scale, look))
                (found.promised,) = self.take(COUNT)
                if self.data[self.place :].count(0) >= 3 * found.promised:
                    found.buffers = [(self.name(), self.name(), self.name()) for _ in range(found.promised)]
        except FormatError as error:
            if not tolerant:
                raise
            found.problem = str(error)
        if kind == LIBRARY:
            found.figures = [Figure(name, tuple(records)) for name, records in found.figures]
        return found
