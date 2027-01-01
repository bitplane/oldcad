"""What's in a bCAD drawing or macro: layers with a list for each kind of thing.

Most of them have their shape, and then the lines that bCAD drew for it, such as the dashes of a line or the strokes
of a letter. Those are what it shows, and some of its tools only change them.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

FIRST, VERSION = 1, 100
NAME = 16
CIRCLE, ARC, POLYLINE, TEXT, GROUP = "circle", "arc", "polyline", "text", "group"
ORDER = None, CIRCLE, ARC, None, POLYLINE, TEXT, None, GROUP  # of the lists, where some are always empty
STRAIGHT, CURVE, FILLED = range(3)  # kinds of polyline
LEAST = {CIRCLE: 28, ARC: 48, POLYLINE: 20, TEXT: 40, GROUP: 28}  # bytes
COLOURS = range(1, 16)
LINES = range(5)
FURTHEST = 1e9


@dataclass
class Record:
    """Anything that was drawn."""

    kind: str
    points: list = field(default_factory=list)  # the centre, or the start, the middle and the end, or the corner
    pieces: list = field(default_factory=list)  # the lines that bCAD drew for it
    line: int = 0
    colour: int = 7
    radius: float = 0
    shape: int = STRAIGHT  # of a polyline
    text: bytes = b""
    size: tuple = (0, 0)  # the width and height of a letter
    angle: float = 0
    slant: float = 0
    parts: list = field(default_factory=list)  # of a group

    def to_bytes(self):
        if self.kind == GROUP:
            return _lists(self.parts, ORDER[:-1])
        look = struct.pack("<2i", self.line, self.colour)
        pieces = struct.pack("<i", len(self.pieces)) + b"".join(map(_points, self.pieces))
        if self.kind == CIRCLE:
            return _floats(*self.points[0], self.radius) + pieces + look
        if self.kind == ARC:
            return b"".join(_floats(*point) for point in self.points) + pieces + look
        if self.kind == POLYLINE:
            return _points(self.points) + pieces + struct.pack("<i", self.shape) + look
        text = struct.pack("<i", len(self.text)) + self.text + pieces
        return text + _floats(*self.points[0], *self.size, self.angle, self.slant) + look[4:]


@dataclass
class Layer:
    name: bytes = b""
    rest: bytes = b""  # whatever was in memory after the name
    records: list = field(default_factory=list)


@dataclass
class Document:
    layers: list = field(default_factory=list)
    base: tuple | None = None  # of a macro, which has just one layer without a name
    data: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("This isn't a bCAD 1.00 drawing")
        new = cls(data=bytes(data))
        reader = _Reader(new.data)
        try:
            new._read(reader)
        except FormatError as error:
            if not tolerant:
                raise
            new.problem = str(error)
        return new

    def _read(self, reader):
        reader.at = 8
        count = reader.count(NAME + 32, "layers")
        if not count:
            reader.point()
            self.base = reader.point()
            self.layers.append(Layer())
            reader.lists(self.layers[0].records, ORDER)
        for _ in range(count):
            name, _, rest = reader.take(NAME).partition(b"\0")
            self.layers.append(Layer(name, rest))
            reader.lists(self.layers[-1].records, ORDER)
        if reader.at < len(self.data):
            raise FormatError("There's something after the end of the drawing")

    def to_bytes(self):
        data = struct.pack("<3i", FIRST, VERSION, 0 if self.base else len(self.layers))
        if self.base:
            data += _floats(0, 0, 0, *self.base)
        for layer in self.layers:
            if not self.base:
                data += (layer.name[: NAME - 1] + b"\0" + layer.rest).ljust(NAME, b"\0")[:NAME]
            data += _lists(layer.records, ORDER)
        return data


class _Reader:
    def __init__(self, data):
        self.data, self.at = data, 0

    def take(self, size):
        if self.at + size > len(self.data):
            raise FormatError("The end of the file is missing")
        self.at += size
        return self.data[self.at - size : self.at]

    def whole(self):
        return struct.unpack("<i", self.take(4))[0]

    def one_of(self, known, what):
        value = self.whole()
        if value not in known:
            raise FormatError(f"There's no {what} {value}")
        return value

    def count(self, size, what):
        """How many of something there are, which all have to fit in the rest of the file."""
        count = self.whole()
        if not 0 <= count * size <= len(self.data) - self.at:
            raise FormatError(f"There can't be {count} {what}")
        return count

    def floats(self, count):
        found = struct.unpack(f"<{count}f", self.take(4 * count))
        if not all(abs(value) < FURTHEST for value in found):  # which a number that isn't one fails too
            raise FormatError("A number can't be right")
        return found

    def point(self):
        return self.floats(3)

    def points(self):
        return [self.point() for _ in range(self.count(12, "points"))]

    def lists(self, records, order):
        """The lists of a layer or a group, added to some records as they're read."""
        for kind in order:
            if not kind:
                if self.whole():
                    raise FormatError("There's something of a kind that isn't known")
                continue
            for _ in range(self.count(LEAST[kind], f"{kind}s")):
                records.append(self.record(kind))

    def record(self, kind):
        new = Record(kind)
        if kind == GROUP:
            self.lists(new.parts, ORDER[:-1])
            return new
        if kind == CIRCLE:
            new.points, new.radius = [self.point()], self.floats(1)[0]
        elif kind == ARC:
            new.points = [self.point() for _ in range(3)]
        elif kind == POLYLINE:
            new.points = self.points()
        else:
            new.text = self.take(self.count(1, "letters"))
        new.pieces = [self.points() for _ in range(self.count(4, "pieces"))]
        if kind == TEXT:
            new.points, new.size = [self.point()], self.floats(2)
            new.angle, new.slant = self.floats(2)
        else:
            new.shape = self.one_of(range(3), "kind of line") if kind == POLYLINE else STRAIGHT
            new.line = self.one_of(LINES, "line type")
        new.colour = self.one_of(COLOURS, "colour")
        return new


def accepts(data):
    """Whether these are the first bytes of a drawing, which has a layer at least, or of a macro."""
    if len(data) < 12:
        return False
    first, version, layers = struct.unpack_from("<3i", data)
    return (first, version) == (FIRST, VERSION) and 0 <= layers * (NAME + 32) <= max(0, len(data) - 12) + NAME


def _floats(*values):
    if not all(math.isfinite(value) and abs(value) < FURTHEST for value in values):
        raise FormatError("bCAD can't have a number this big")
    return struct.pack(f"<{len(values)}f", *values)


def _points(points):
    return struct.pack("<i", len(points)) + b"".join(_floats(*point) for point in points)


def _lists(records, order):
    data = b""
    for kind in order:
        found = [record.to_bytes() for record in records if record.kind == kind]
        data += struct.pack("<i", len(found)) + b"".join(found)
    return data
