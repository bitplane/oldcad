"""The parts of a CAD-M file, as they're stored.

It's a piece of the program's memory, where the drawing grows downwards. So the texts in it go backwards, and every
polygon has what it's like after its points. Those only make sense from the end of the file.

Numbers are 16 bits with the high byte first. A point is how far it comes towards you, how far it is to the right,
and how far it's down. The edges of the program's world are at 8448.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEADER = 107
FIRST = 3  # the first byte of every file, and what's added to the number of polygons
NOTE = slice(17, 97)
NOTE_LINE = 40
COLOURS = slice(97, 101)  # of the polygons, from the third to the first, and then of the paper
POINTS = 101  # where the decimal point is when it shows a place
RANGE = 102
COUNT = 106
EMPTY = b"\0"  # what comes after the header if there are no polygons
POINT = struct.Struct(">3h")
MOST_POINTS = 16
MOST_POLYGONS = 252
WORLD = 8448
NORMAL = 512  # how long the arrow is that says which way a polygon faces
TURNED, TWO_FACED = 0x20, 0x10
CUT = "The file is cut short or damaged"


@dataclass
class Polygon:
    points: list  # each is how far it is to the right, up, and towards you
    flags: int
    tip: tuple = (0, 0, 0)  # of the arrow
    base: tuple = (0, 0, 0)

    @classmethod
    def made(cls, points, colour):
        """A new one that shows from both sides."""
        base = tuple((a + b) // 2 for a, b in zip(points[0], points[1 % len(points)], strict=True))
        normal = _normal(points)
        size = math.hypot(*normal)
        arrow = [round(value / size * NORMAL) if size else 0 for value in normal]
        flags = colour << 6 | TWO_FACED | len(points) % MOST_POINTS | (TURNED if arrow[2] < 0 else 0)
        return cls(points, flags, tuple(a + b for a, b in zip(base, arrow, strict=True)), base)

    @classmethod
    def parse(cls, data):
        *points, tip, base = (_place(stored) for stored in POINT.iter_unpack(data[:-1]))
        return cls(points, data[-1], tip, base)

    def to_bytes(self):
        return b"".join(POINT.pack(z, x, -y) for x, y, z in (*self.points, self.tip, self.base)) + bytes([self.flags])

    @property
    def colour(self):
        """From 1 to 3."""
        return self.flags >> 6

    def faces(self, eye):
        """Whether its front is seen from a place."""
        if self.flags & TWO_FACED:
            return True
        arrow = [a - b for a, b in zip(self.tip, self.base, strict=True)]
        towards = sum(a * (b - c) for a, b, c in zip(arrow, eye, self.base, strict=True))
        return (towards >= 0) != bool(self.flags & TURNED)


def _place(stored):
    z, x, down = stored
    return x, -down, z


def _normal(points):
    """Which way the program's arrow goes: away from you for points that go round anticlockwise."""
    sums = [0, 0, 0]
    for a, b in zip(points, [*points[1:], points[0]], strict=True):
        for axis in range(3):
            one, two = (axis + 1) % 3, (axis + 2) % 3
            sums[axis] -= a[one] * b[two] - a[two] * b[one]
    return sums


@dataclass
class Document:
    header: bytes
    polygons: list = field(default_factory=list)
    problem: str = ""
    rest: bytes = field(default=b"", repr=False)  # what couldn't be read of a damaged file

    @classmethod
    def new(cls, colours, name="DRAWING"):
        """An empty one, given the numbers of the colours of the paper and the polygons."""
        name = name.encode("ascii") + b"\0"
        header = bytes([FIRST]) + name.ljust(16)[::-1] + b"\xa0" * 80 + bytes(colours[::-1])
        return cls(header + bytes([6, 0, 0x80, 0x80, 0x80, FIRST]))

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a CAD-M drawing")
        header, count = data[:HEADER], data[COUNT] - FIRST
        if not count and data[HEADER:] in (EMPTY, b""):
            return cls(header)
        parts = _backwards(data, count)
        if parts is not None:
            return cls(header, [Polygon.parse(part) for part in parts])
        if not tolerant:
            raise FormatError(CUT)
        parts = _forwards(data, count)
        rest = data[HEADER + sum(map(len, parts)) :]
        return cls(header, [Polygon.parse(part) for part in parts], CUT, rest)

    def to_bytes(self):
        count = self.header[COUNT] if self.problem else len(self.polygons) + FIRST
        parts = [self.header[:COUNT], bytes([count]), *(polygon.to_bytes() for polygon in self.polygons), self.rest]
        return b"".join(parts) + (b"" if self.polygons or self.problem else EMPTY)

    @property
    def colours(self):
        """The numbers of the colours of the paper, and then of polygons with colours 1 to 3."""
        return tuple(self.header[COLOURS][::-1])

    @property
    def name(self):
        return self.header[16:0:-1].split(b"\0")[0].decode("latin-1").rstrip()

    @property
    def text(self):
        """The two lines that somebody wrote about the drawing."""
        text = "".join(_letter(code & 0x7F) for code in self.header[NOTE][::-1])
        lines = text[:NOTE_LINE].rstrip(), text[NOTE_LINE:].rstrip()
        return "\n".join(lines).strip("\n")


def note(text):
    """The bytes of the two lines about a drawing."""
    lines = [*text.upper().splitlines(), "", ""][:2]
    text = "".join(line[:NOTE_LINE].ljust(NOTE_LINE) for line in lines)
    codes = {_letter(code): code for code in range(64)}
    return bytes(0x80 | codes.get(letter, codes["?"]) for letter in text)[::-1]


def _letter(code):
    """A letter of the screen of the C64, whose numbers aren't those of its files."""
    if code < 32:
        return "@ABCDEFGHIJKLMNOPQRSTUVWXYZ[£]↑←"[code]
    return chr(code) if code < 64 else "?"


def _backwards(data, count):
    """The bytes of each polygon, or None if they don't come out even."""
    parts, end = [], len(data)
    for _ in range(count):
        flags = data[end - 1]
        start = end - 1 - POINT.size * (2 + ((flags % MOST_POINTS) or MOST_POINTS))
        if start < HEADER or not flags >> 6:
            return None
        parts.append(data[start:end])
        end = start
    return parts[::-1] if end == HEADER else None


def _forwards(data, count):
    """The polygons at the start of a damaged file. How long each is has to be found from what would make sense."""
    parts, start = [], HEADER
    while len(parts) < count:
        for points in range(1, MOST_POINTS + 1):
            part = data[start : start + POINT.size * (points + 2) + 1]
            if len(part) == POINT.size * (points + 2) + 1 and _sensible(part, points):
                parts.append(part)
                start += len(part)
                break
        else:
            break
    return parts


def _sensible(part, points):
    """Whether a polygon has as many points as it says, and its arrow is in the middle between two of them."""
    if not part[-1] >> 6 or part[-1] % MOST_POINTS != points % MOST_POINTS:
        return False
    found = Polygon.parse(part)
    return any(
        all(abs((a + b) / 2 - middle) <= 1.5 for a, b, middle in zip(one, other, found.base, strict=True))
        for place, one in enumerate(found.points)
        for other in found.points[place:]
    )


def accepts(data):
    """Whether something is a CAD-M file, going by what's at its start."""
    if len(data) < HEADER or data[0] != FIRST or data[COUNT] < FIRST:
        return False
    if not all(code & 0x80 for code in data[NOTE]) or any(code > 15 for code in data[COLOURS]):
        return False
    # The rest of a damaged file can be anything.
    return data[POINTS] <= 6 and data[RANGE] <= 3 and len(set(data[RANGE + 1 : COUNT])) == 1
