"""The parts of a TigerCad file, as they're stored.

It's a short header and then elements to the end of the file: lines, arcs, texts and
dimensions. One that owns a region has a copy of everything around that region inside it.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEADER = struct.Struct("<IddI")  # always 1, the length of an arrow, the width of a bullet, and the number of a trial
START = struct.Struct("<II3x4IB2I")
UNSET = -1  # the size of the arrows or bullets before there are any
LINE, ARC, TEXT, DIMENSION = range(4)
SIZES = {LINE: 32, ARC: 40}
LINEAR, RADIUS, DIAMETER, ANGLE = range(4)
PART = START.size - 4  # what's before each part of a dimension, which is the start without its kind
MEASURED = 8 + PART + SIZES[LINE] + PART + SIZES[ARC]
DEEPEST = 4  # regions inside regions. There's no use for even one
FURTHEST = 1e30
SMALLEST = 1e-6  # that an arrow could be. Other files often have small whole numbers here, which look like less


@dataclass
class Element:
    start: bytes
    body: bytes
    boundary: list = field(default_factory=list)  # the elements around its region

    @property
    def kind(self):
        return START.unpack(self.start)[0]

    @property
    def colour(self):
        return START.unpack(self.start)[1]

    @property
    def look(self):
        """Numbers for its dashes, start, end and thickness."""
        return START.unpack(self.start)[2:6]

    @property
    def hatch(self):
        return START.unpack(self.start)[7] if self.boundary else 0

    def numbers(self, place=0, count=None):
        """Some of its numbers. Without a count, it's all of those in a line or an arc."""
        count = len(self.body) // 8 if count is None else count
        values = struct.unpack_from(f"<{count}d", self.body, place)
        if not all(map(math.isfinite, values)):
            raise FormatError("A shape has a number that isn't one")
        if any(abs(value) > FURTHEST for value in values):
            raise FormatError("A shape is too far away")
        return values

    @property
    def text(self):
        place = 32 if self.kind == TEXT else 20
        size = struct.unpack_from("<I", self.body, place)[0]
        return self.body[place + 4 : place + 4 + size].decode("cp1252", "replace")

    @property
    def measures(self):
        """What a dimension measures: LINEAR, RADIUS, DIAMETER or ANGLE."""
        return struct.unpack_from("<I", self.body)[0]

    @property
    def measured(self):
        """The direction of a dimension, and the numbers of its line and its arc."""
        place = len(self.body) - MEASURED
        line = place + 8 + PART
        arc = line + SIZES[LINE] + PART
        return self.numbers(place, 1)[0], self.numbers(line, 4), self.numbers(arc, 5)

    def to_bytes(self):
        return self.start + b"".join(part.to_bytes() for part in self.boundary) + self.body


@dataclass
class Document:
    arrow: float = UNSET  # the length of every arrow
    bullet: float = UNSET  # how wide every bullet is
    trial: int = 0  # the same in every drawing from one installation, which won't open those from another
    elements: list = field(default_factory=list)
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a TigerCad drawing")
        document = cls(*HEADER.unpack_from(data)[1:])
        place = HEADER.size
        try:
            while place < len(data):
                element, place = _element(data, place)
                document.elements.append(element)
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        head = HEADER.pack(1, self.arrow, self.bullet, self.trial)
        return head + b"".join(element.to_bytes() for element in self.elements)


def _element(data, place, deep=0):
    """The element that starts somewhere, and where the next one does."""
    start = data[place : place + START.size]
    if len(start) < START.size:
        raise FormatError("The file is cut short")
    kind, *_, owner, _, count = START.unpack(start)
    # In a region they're numbered from 1.
    kind -= bool(deep)
    if kind not in ((LINE, ARC) if deep else (LINE, ARC, TEXT, DIMENSION)):
        raise FormatError("There's a kind of shape that oldcad doesn't know")
    if deep > DEEPEST:
        raise FormatError("There are too many regions inside each other")
    place += START.size
    boundary = []
    for _ in range(count if owner == 1 else 0):
        part, place = _element(data, place, deep + 1)
        boundary.append(part)
    size = SIZES.get(kind)
    if size is None:
        size = 36 if kind == TEXT else 24
        if place + size > len(data):
            raise FormatError("The file is cut short")
        size += struct.unpack_from("<I", data, place + size - 4)[0] + (0 if kind == TEXT else MEASURED)
    if place + size > len(data):
        raise FormatError("The file is cut short")
    return Element(start, data[place : place + size], boundary), place + size


def accepts(data):
    """Whether it could be one, from the start of it."""
    if len(data) < HEADER.size:
        return False
    version, arrow, bullet, _ = HEADER.unpack_from(data)
    if version != 1 or not all(size in (UNSET, 0) or SMALLEST < size < FURTHEST for size in (arrow, bullet)):
        return False
    if len(data) < HEADER.size + START.size:
        return len(data) == HEADER.size
    kind, _, dashes, *rest = START.unpack_from(data, HEADER.size)
    ends, owner = rest[:3], rest[3]
    return kind <= DIMENSION and not any(data[HEADER.size + 8 : HEADER.size + 11]) and max(dashes, *ends, owner) <= 2
