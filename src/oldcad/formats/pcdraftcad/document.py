"""The records of a PC-Draft-CAD file, as they're stored.

A drawing has a header with ten views, then its layers, which say where each object goes, and then
the objects with their elements. A library is only the objects. Numbers have their low byte first,
and y goes down.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEADER = struct.Struct("<9s3Hf160s4h")
VIEWS, VIEW = 10, struct.Struct("<8h")
LAYER = struct.Struct("<9s3H")
PLACEMENT = struct.Struct("<2hf2H")
OBJECT = struct.Struct("<9s2H4h")
ELEMENT = struct.Struct("<H4h4sHh")
KINDS = range(15)
POINT, LINE, DOUBLE, BOX, CIRCLE, ARC, ELLIPSE, TEXT, ACROSS, UP, CURVE, PATTERN, UNKNOWN, JOINED, SMOOTH = KINDS
DIMENSIONS, PATHS = (ACROSS, UP), (JOINED, SMOOTH)
PLAIN = POINT, LINE, BOX, CIRCLE, ELLIPSE  # whose four other bytes are always 0
STYLES = range(8)  # 0 is only in old files
SCALES = 1e-9, 1e9  # that a drawing or a copy of an object could have
MOST_LETTERS, MOST_POINTS = 255, 64
UNITS_OF_TEXT = 1000  # its size is kept in thousandths
NAME = 8  # letters
USUAL_SCALE = 0.0625  # inches in a unit of a new drawing
FURTHEST = 32767
NOTHING = 16000, 13823  # where the extents of a new drawing are


@dataclass
class Element:
    """One line, shape or text. Some of what a text or a path has here is an address in the program's memory."""

    kind: int
    numbers: tuple  # two points, usually
    extra: bytes = bytes(4)
    style: int = 1  # or the size of a text or a dimension
    width: int = 1  # or where the line of a dimension is
    text: bytes = b""
    path: list = field(default_factory=list)

    @property
    def points(self):
        return self.numbers[:2], self.numbers[2:]

    @property
    def places(self):
        """The points that count for how big its object is."""
        return self.path or self.points[: 1 if self.kind == TEXT else 2]

    @property
    def pair(self):
        """The other bytes as two numbers: the third point of a curve, or how a double line looks."""
        return struct.unpack("<2h" if self.kind == CURVE else "<2H", self.extra)

    @property
    def angle(self):
        """How far an arc goes, in radians."""
        return struct.unpack("<f", self.extra)[0]

    @property
    def turn(self):
        """How far a text is turned, in degrees. Before version 3 none was, and part of an address is there."""
        _, high, low, _ = struct.pack("<2h", *self.numbers[2:])
        turn = signed(low << 8 | high)
        return turn if abs(turn) <= 360 else 0

    @property
    def length(self):
        """How many letters or points come after it."""
        if self.kind == TEXT:
            return self.numbers[2] & 0xFF
        return self.extra[1] if self.kind in PATHS else 0

    @classmethod
    def lettering(cls, x, y, text, size, turn=0, width=1):
        numbers = struct.unpack("<2h", struct.pack("<BHB", len(text), turn % 0x10000, 4))
        return cls(TEXT, (x, y, *numbers), bytes(4), size, width, text)

    @classmethod
    def along(cls, kind, points, style=1, width=1):
        return cls(kind, (*points[0], 4, 0), bytes((0, len(points), 0, 0)), style, width, path=points)

    def to_bytes(self):
        points = b"".join(struct.pack("<2h", *point) for point in self.path)
        return ELEMENT.pack(self.kind, *self.numbers, self.extra, self.style, self.width) + self.text + points


@dataclass
class Object:
    """Elements with a name, which are drawn wherever a layer puts them."""

    name: bytes = bytes(9)
    number: int = 0
    box: tuple = (0, 0, 0, 0)  # two corners, the other way round if it was mirrored
    elements: list = field(default_factory=list)

    def to_bytes(self):
        start = OBJECT.pack(self.name, len(self.elements), self.number, *self.box)
        return start + b"".join(element.to_bytes() for element in self.elements)


@dataclass
class Placement:
    x: int
    y: int
    size: float
    turn: int  # in degrees, where the ones below 0 are just under 65536
    number: int  # of the object, from 1

    def to_bytes(self):
        return PLACEMENT.pack(self.x, self.y, self.size, self.turn, self.number)


@dataclass
class Layer:
    name: bytes = bytes(9)
    shown: int = 1
    spare: int = 0
    placements: list = field(default_factory=list)

    def to_bytes(self):
        start = LAYER.pack(self.name, self.shown, self.spare, len(self.placements))
        return start + b"".join(placement.to_bytes() for placement in self.placements)


@dataclass
class Header:
    name: bytes
    view: int  # the one on the screen, from 0
    scale: float  # inches in one of its units
    views: bytes
    extents: tuple  # which only grow, so they don't say how big the drawing is

    def to_bytes(self, layers, objects):
        return HEADER.pack(self.name, layers, objects, self.view, self.scale, self.views, *self.extents)


@dataclass
class Document:
    header: Header | None = None  # which a library doesn't have
    layers: list = field(default_factory=list)
    objects: list = field(default_factory=list)
    rest: bytes = b""  # what's left of an older and longer file, or what couldn't be read
    problem: str = ""
    listing: bytes | None = None  # the whole file, if it was the program's text form

    @classmethod
    def parse(cls, data, tolerant=False):
        if is_drawing(data):
            return _Reader(data, tolerant).drawing()
        if is_library(data):
            return _Reader(data, tolerant).library()
        raise UnknownFormat("Not a PC-Draft-CAD drawing")

    def to_bytes(self):
        if self.listing is not None:
            return self.listing
        start = struct.pack("<H", len(self.objects))
        if self.header:
            start = self.header.to_bytes(len(self.layers), len(self.objects))
        return start + b"".join(part.to_bytes() for part in (*self.layers, *self.objects)) + self.rest


class _Reader:
    def __init__(self, data, tolerant):
        self.data, self.tolerant = data, tolerant
        self.place = 0
        self.document = Document()

    def drawing(self):
        name, layers, objects, view, scale, views, *extents = self.take(HEADER)
        self.document.header = Header(name, view, scale, views, tuple(extents))
        return self.run(layers, objects)

    def library(self):
        (objects,) = self.take(struct.Struct("<H"))
        return self.run(0, objects)

    def run(self, layers, objects):
        document = self.document
        try:
            for _ in range(layers):
                *start, count = self.take(LAYER)
                document.layers.append(Layer(*start))
                self.several(count, self.placement, document.layers[-1].placements)
            for _ in range(objects):
                name, count, number, *box = self.take(OBJECT)
                document.objects.append(Object(name, number, tuple(box)))
                self.several(count, self.element, document.objects[-1].elements)
        except FormatError as error:
            if not self.tolerant:
                raise
            document.problem = str(error)
            # What there is of the file can't be put back together, as it counts what isn't there.
            document.listing = self.data
        document.rest = self.data[self.place :]
        return document

    def take(self, record):
        if self.place + record.size > len(self.data):
            raise FormatError("The file is cut short")
        found = record.unpack_from(self.data, self.place)
        self.place += record.size
        return found

    def several(self, count, read, found):
        for _ in range(count):
            found.append(read())

    def placement(self):
        found = Placement(*self.take(PLACEMENT))
        if not SCALES[0] < abs(found.size) < SCALES[1]:
            raise FormatError("An object has a size that can't be right")
        return found

    def element(self):
        kind, *numbers, extra, style, width = self.take(ELEMENT)
        if kind not in KINDS:
            raise FormatError("There's a kind of element that oldcad doesn't know")
        element = Element(kind, tuple(numbers), extra, style, width)
        if kind == ARC and not math.isfinite(element.angle):
            raise FormatError("There's an arc with an angle that can't be right")
        if kind == TEXT:
            (element.text,) = self.take(struct.Struct(f"{element.length}s"))
        elif kind in PATHS:
            element.path = [self.take(struct.Struct("<2h")) for _ in range(element.length)]
        return element


def signed(number):
    return number - 0x10000 if number & 0x8000 else number


def new_header(name=bytes(NAME + 1), scale=USUAL_SCALE, window=(14720, 13024, 17280, 14944)):
    """The header of a new drawing, whose views all show the same window."""
    left, top, right, bottom = window
    base = min(max(left, 16000), right), min(max(top, 13300), bottom)  # where distances are measured from
    view = VIEW.pack(right - left, bottom - top, left, right, top, bottom, *base)
    return Header(name, 0, scale, view * VIEWS, (*NOTHING, *NOTHING))


def box_of(elements):
    """The corners of an object. It goes by the points that are stored, so a circle can be outside of it."""
    points = [point for element in elements for point in element.places]
    xs, ys = zip(*(points or [(0, 0)]), strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def accepts(data):
    return is_drawing(data) or is_library(data)


def is_drawing(data):
    """Whether it starts like a drawing. Each of the ten views says its size twice, which nothing else would."""
    if len(data) < HEADER.size:
        return False
    _, _, _, view, scale, views, *_ = HEADER.unpack_from(data)
    if view >= VIEWS or not SCALES[0] < scale < SCALES[1]:
        return False
    return all(
        wide > 0 and high > 0 and (right - left - wide) % 0x10000 == 0 and (bottom - top - high) % 0x10000 == 0
        for wide, high, left, right, top, bottom, _, _ in VIEW.iter_unpack(views)
    )


def is_library(data):
    """Whether all of it makes sense as a library, as nothing at its start says that it's one."""
    if len(data) < 2 + OBJECT.size + ELEMENT.size or data[:2] == b"\0\0":
        return False
    try:
        objects = _Reader(data, False).library().objects
    except FormatError:
        return False
    elements = [element for item in objects for element in item.elements]
    return (
        all(map(_usual_name, objects))
        and all(map(_usual, elements))
        and any(element.kind != POINT and any(element.numbers) for element in elements)
    )


def _usual_name(item):
    """Whether an object's name could be one. Its box is only 0 if there's nothing in it that's bigger than a point."""
    name, end, _ = item.name.partition(b"\0")
    return bool(end) and all(32 <= letter < 127 for letter in name) and bool(item.elements)


def _usual(element):
    """Whether everything about an element is something that the program could have put there."""
    if element.kind == UNKNOWN or element.kind in PLAIN and any(element.extra):
        return False
    if element.kind == TEXT:
        return element.style > 0 and element.width >= 0 and all(letter >= 32 for letter in element.text)
    if element.kind in DIMENSIONS:
        return element.style > 0 and not any(element.extra)
    if element.kind in PATHS and not (0 < element.length <= MOST_POINTS and element.path[0] == element.points[0]):
        return False
    if element.kind == ARC and not 0 <= element.angle <= math.tau + 1e-3:
        return False
    return element.style in STYLES and element.width >= 0
