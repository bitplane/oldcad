"""The parts of a MultiCAD file, as they're stored.

A drawing has a short header with its unit, scale and sheet, and then one item after another. A saved
block is only the items, whose places are from the top left corner of the box that marked them.
Numbers have their high byte first.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.atari import decode

MAGIC = b"MULTICAD c1994 JHTaylor\0"
VERSION = b"120\0"
SETTINGS = struct.Struct(">12sHffIIfBB")
HEADER = len(MAGIC) + len(VERSION) + SETTINGS.size
LINE, CIRCLE, ARC, LABEL, RECTANGLE, POLYGON, ELLIPSE, ELLIPSE_ARC, POLYLINE, TEXT = range(10)
# How many numbers each kind has, and then how many bytes for how it looks. The last of those is often a leftover.
SIZES = {
    LINE: (4, 6),
    CIRCLE: (3, 6),
    ARC: (5, 6),
    LABEL: (2, 6),
    RECTANGLE: (4, 6),
    POLYGON: (0, 5),
    ELLIPSE: (4, 6),
    ELLIPSE_ARC: (6, 6),
    POLYLINE: (0, 7),
    TEXT: (4, 8),
}
LINES, AREAS = (LINE, ARC, ELLIPSE_ARC, POLYLINE), (CIRCLE, RECTANGLE, POLYGON, ELLIPSE)
LAYERS = 16
NAMES, NAME = 0x2A, 22  # where the first layer's name is in the other file, and how much room each has
FURTHEST = 1e30
# What a block can have in it, as nothing else says that it's one.
SMALLEST, LARGEST = 1e-12, 1e9
MOST_WIDE = 100  # dots across a line


@dataclass
class Item:
    """One thing in the drawing. What `look` means depends on its kind."""

    kind: int
    layer: int  # from 1
    numbers: tuple
    look: bytes
    text: bytes = b""
    spare: bytes = b""  # a leftover that makes a text's length even

    @property
    def points(self):
        return list(zip(self.numbers[::2], self.numbers[1::2], strict=True))

    def to_bytes(self):
        start = bytes((self.layer - 1, self.kind))
        numbers = struct.pack(f">{len(self.numbers)}f", *self.numbers)
        if self.kind in (POLYGON, POLYLINE):
            return start + self.look + bytes([len(self.numbers) // 2]) + numbers
        text = self.text + b"\0" + self.spare if self.kind in (LABEL, TEXT) else b""
        return start + numbers + self.look + text


@dataclass
class Header:
    name: bytes  # of the file with the other settings
    unit: int
    size: tuple  # of the sheet in millimetres, when it's upright
    scale: tuple  # 1 and 2 are for 1:2
    inches: float  # in each of its units
    landscape: int
    last: int = 1  # nobody knows what this is. It's 3 in a few drawings

    @classmethod
    def parse(cls, data):
        name, unit, across, up, one, other, inches, *last = SETTINGS.unpack(data)
        if not all(0 < value < FURTHEST for value in (across, up, one, other, inches)):
            raise FormatError("One of the settings can't be right")
        return cls(name, unit, (across, up), (one, other), inches, *last)

    def to_bytes(self):
        settings = self.name, self.unit, *self.size, *self.scale, self.inches, self.landscape, self.last
        return MAGIC + VERSION + SETTINGS.pack(*settings)


@dataclass
class Document:
    header: Header | None = None  # which a block doesn't have
    items: list = field(default_factory=list)
    problem: str = ""
    rest: bytes = b""  # what couldn't be read after that
    names: dict = field(default_factory=dict)  # of the layers, from the other file

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a MultiCAD drawing")
        document = cls()
        place = 0
        if data.startswith(MAGIC):
            place = HEADER
            document.header = Header.parse(data[HEADER - SETTINGS.size : HEADER])
        try:
            while place < len(data):
                item, place = _item(data, place)
                document.items.append(item)
        except FormatError as error:
            if not tolerant:
                raise
            document.problem, document.rest = str(error), data[place:]
        return document

    def read_names(self, data):
        """Take the names of the layers from the file that the program keeps them in."""
        for number in range(LAYERS):
            start = NAMES + number * NAME
            name = bytes(data[start : start + NAME]).partition(b"\0")[0]
            if name.strip():
                self.names[number + 1] = decode(name).strip()

    def to_bytes(self):
        start = self.header.to_bytes() if self.header else b""
        return start + b"".join(item.to_bytes() for item in self.items) + self.rest


def _item(data, place):
    """The item that starts at a place, and where the next one does."""

    def take(size):
        nonlocal place
        found = data[place : place + size]
        if len(found) < size:
            raise FormatError("The file is cut short")
        place += size
        return found

    layer, kind = take(2)
    if kind not in SIZES or layer >= LAYERS:
        raise FormatError("There's a kind of item that oldcad doesn't know")
    count, size = SIZES[kind]
    look = take(size) if not count else b""
    count = count or 2 * take(1)[0]
    numbers = struct.unpack(f">{count}f", take(4 * count))
    if not all(abs(value) <= FURTHEST for value in numbers):
        raise FormatError("There's a number that can't be right")
    item = Item(kind, layer + 1, numbers, look or take(size))
    if kind in (LABEL, TEXT):
        end = data.find(b"\0", place)
        if end < 0:
            raise FormatError("The file is cut short")
        item.text = take(end - place)
        take(1)
        item.spare = take(place % 2)
    return item, place


def accepts(data):
    """Whether it could be one, from the start of a drawing or all of a block."""
    if data.startswith(MAGIC):
        return len(data) >= HEADER and data[len(MAGIC) :].startswith(VERSION)
    place = 0
    while place < len(data):
        try:
            item, place = _item(data, place)
        except FormatError:
            return False
        if not _usual(item):
            return False
    return bool(data)


def _usual(item):
    """Whether everything about an item is something that the program could have put there."""
    if not all(value == 0 or SMALLEST < abs(value) < LARGEST for value in item.numbers):
        return False
    look = item.look
    if item.kind in LINES:
        width, colour, style, start, end, mode = look[:6]
        usual = width <= MOST_WIDE and colour < 2 and style < 8 and start < 3 and end < 3 and mode < 5
        return usual and (item.kind != POLYLINE or len(item.numbers) > 2)
    if item.kind in AREAS:
        interior, colour, style, edge, mode = look[:5]
        usual = interior < 5 and colour < 2 and style < 25 and edge < 2 and mode < 5
        return usual and (item.kind != POLYGON or len(item.numbers) > 2)
    if any(letter < 32 for letter in item.text):
        return False
    if item.kind == LABEL:
        angle, points, effects, colour, mode = struct.unpack(">H4B", look)
        return angle < 3600 and points > 0 and effects < 64 and colour < 2 and mode < 5
    zero, font, interior, colour, style, edge, orientation, mode = look
    usual = not zero and font < 4 and interior < 5 and colour < 2 and style < 25 and edge < 2
    return usual and orientation < 4 and mode < 5 and math.isfinite(item.numbers[3]) and item.numbers[3] > 0
