"""The objects in a Rad CAD 1.01 file, as they're stored.

It starts with the size of the screen and the number of objects. Each object is 74 bytes and then its points. One that
was changed has how it was before right after it, as a whole object that isn't counted. The program swaps the two to
undo the change, and again and again to make a drawing move.

Places are dots of the screen, from its top left corner, with y going down. Numbers have their low byte first.
"""

import math
import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat

POINTS, LINE, OUTLINE, SPUN = range(4)
CHANGES = 8  # that can have been the last one, from 0 for none to 7 for spun

ACROSS = 639  # one less than how many dots there are
DOWN = (479, 349, 199)  # the same, for VGA, EGA and CGA

HEAD = struct.Struct("<3H")
OBJECT = struct.Struct("<4H4h4f4h8fH")
POINT = struct.Struct("<4f")
SWAPPED = 72  # where an object says if its other state comes after it
WIDER = 2  # dots that the box of something without a width or height gets on both sides
FURTHEST = 16000  # dots from the corner. The program draws a line wrong if its ends are more than 32767 apart

CUT = "The file is cut short"


@dataclass
class Record:
    """An object. It's kept as its bytes, since some of them are only what happened to be in the memory."""

    data: bytes = field(repr=False)
    other: "Record | None" = None  # its other state

    @classmethod
    def made(cls, kind, points, per=0):
        """A new object that was never changed. A spun one has so many points in each copy of its outline."""
        columns = list(zip(*points, strict=True))
        ends = [(min(values), max(values)) for values in columns]
        middle = [(low + high) / 2 for low, high in ends]
        box = []
        for low, high in ends[:2]:
            wider = WIDER * (high - low < 1)
            box.append((int(low) - wider, int(high) + wider))
        (left, right), (top, bottom) = box
        head = OBJECT.pack(kind, 0, len(points), per, left, top, right, bottom, *middle, 1, *[0] * 11, 1, 0)
        return cls(head + b"".join(POINT.pack(*point, 1) for point in points))

    @property
    def kind(self):
        return struct.unpack_from("<H", self.data)[0]

    @property
    def per(self):
        """How many points are in each copy of the outline that was spun."""
        return struct.unpack_from("<H", self.data, 6)[0]

    @property
    def points(self):
        return [point[:3] for point in POINT.iter_unpack(self.data[OBJECT.size :])]

    def beside(self, other):
        """The same object with another state, or without one."""
        data = bytearray(self.data)
        struct.pack_into("<H", data, SWAPPED, other is not None)
        return replace(self, data=bytes(data), other=other and other.beside(None))


@dataclass
class Document:
    down: int = DOWN[0]  # one less than how many dots high the screen is
    records: list = field(default_factory=list)
    rest: bytes = b""  # what comes after the last object, which the program doesn't look at
    problem: str = ""
    count: int | None = None  # how many there should be, if it isn't as many as there are

    @classmethod
    def parse(cls, data, tolerant=False):
        document = _read(data)
        if document is None:
            raise UnknownFormat("Not a Rad CAD drawing")
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        count = len(self.records) if self.count is None else self.count
        states = [state for record in self.records for state in (record, record.other) if state]
        return HEAD.pack(ACROSS, self.down, count) + b"".join(state.data for state in states) + self.rest


def _state(data, place):
    """One state of an object, and whether there's another after it."""
    if place + OBJECT.size > len(data):
        raise FormatError(CUT)
    kind, change, count, per, *_, swapped = OBJECT.unpack_from(data, place)
    if kind > SPUN or change >= CHANGES or not count or swapped > 1:
        raise FormatError("There's an object that's damaged")
    if kind == SPUN and (not per or count % per):
        raise FormatError("There's a 3D shape that's damaged")
    end = place + OBJECT.size + POINT.size * count
    if end > len(data):
        raise FormatError(CUT)
    record = Record(data[place:end])
    if not all(math.isfinite(value) for point in record.points for value in point):
        raise FormatError("There's an object that's damaged")
    return record, bool(swapped)


def _read(data):
    """What's in a file, up to where it goes wrong, or None if it isn't one of these."""
    if len(data) < HEAD.size:
        return None
    across, down, count = HEAD.unpack_from(data)
    if across != ACROSS or down not in DOWN:
        return None
    document, place = Document(down), HEAD.size
    try:
        while len(document.records) < count:
            record, swapped = _state(data, place)
            end = place + len(record.data)
            if swapped:
                record.other, again = _state(data, end)
                if again:
                    raise FormatError("There's an object with too many other states")
                end += len(record.other.data)
            document.records.append(record)
            place = end
    except FormatError as error:
        if not document.records:
            return None
        document.problem, document.count = str(error), count
    document.rest = data[place:]
    return document if document.records else None  # as the program doesn't save an empty one


def accepts(data):
    """Whether it's a drawing, even a damaged one."""
    return _read(data) is not None
