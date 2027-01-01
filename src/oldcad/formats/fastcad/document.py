"""The blocks in a FastCAD file, as they are in the file, and what's in each of them.

An object is a block with a short start that says how it looks, and then a body. Other programs by the
same makers have another start and the same bodies, so everything here that reads one only needs that.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.fastcad.implode import explode
from oldcad.shared.beside import nothing

MAGIC = b"FCW (FastCAD for Windows)"
START = 128  # where the blocks begin
VERSION, PACKED = 47, 48  # places in the header
STARTS = {21: 24, 23: 24, 24: 28}  # how long the start of an object is in each version
OPEN, CLOSE = 0, 1  # kinds of blocks with nothing in them, on each side of what's in an object in the last version
BARE = 5  # the length of those
POINT, LINE, PATH, TEXT, CIRCLE, ARC, ELLIPSE, ELLIPTIC, ACTION = 1, 2, 3, 5, 6, 7, 8, 9, 10
LINE_3D, PATH_3D, SHAPE, GROUP = 14, 15, 17, 18
LENGTH, ANGLE, RADIUS, ORDINATE = 20, 21, 22, 23
SYMBOL, COPY, ATTRIBUTE, ASSEMBLY, NOTE = 28, 29, 30, 128, 129
OWN = {SHAPE: 2, GROUP: 0, SYMBOL: 60, COPY: 108}  # bytes in the bodies of the ones with others in them
SETTINGS, VIEW_SETS, LAYERS, GRIDS, STYLES, FILLS, VIEWS, DIMENSION_STYLES, FONTS = 0, 2, 3, 4, 6, 7, 8, 16, 17
DEEPEST = 100  # objects in objects
BIGGEST = 1 << 28  # bytes in a file, once it's unpacked
FURTHEST = 1e30  # that any number can be from 0
AT_START, AT_END, INSIDE = 1, 2, 0x40  # flags of an object: which ends have arrows, and that it's in another object
STRAIGHT, B_SPLINE, THROUGH, BEZIER = range(4)  # types of path
CLOSED = 0x80
HIDDEN, FROZEN = 1, 2  # flags of a layer
DRAWN_FIRST, FITTED, ON_PAPER = 1, 4, 8  # flags of a line style
DOTS, HATCH, PICTURE, SYMBOLS = range(4)  # types of fill
DOWN, BOLD, ITALIC, UNDERLINED, STRUCK = 1, 16, 32, 64, 128  # styles of a text, the first with its letters in a column
NAME = 32  # bytes for one

_LOOK = {24: struct.Struct("<BBxHHHHfI"), 28: struct.Struct("<BxBx3xHHHHfI")}  # after the length and kind


def accepts(data):
    return (
        len(data) > START
        and data[: len(MAGIC)] == MAGIC
        and data[44:47] == b"\r\n\x1a"
        and data[VERSION] in STARTS
        and data[PACKED] in (0, 1)
        and data[START - 1] == 0xFF
    )


def string(data):
    return data.split(b"\0")[0].decode("cp1252", "replace")


def numbers(layout, data, place=0):
    """Some values, none of them so big that it can't be right."""
    try:
        found = struct.unpack_from("<" + layout, data, place)
    except struct.error:
        raise FormatError("An object ends too soon") from None
    if not all(-FURTHEST < value < FURTHEST for value in found if isinstance(value, float)):
        raise FormatError("There's a number that makes no sense")
    return found


@dataclass
class Entity:
    """An object. `head` is its start, after the length and the kind."""

    kind: int
    head: bytes
    body: bytes
    items: list = field(default_factory=list)
    end: bytes = b""  # what comes after them
    place: int = field(default=0, compare=False)  # in the file

    def _look(self):
        return _LOOK[len(self.head) + BARE].unpack(self.head)

    flags = property(lambda self: self._look()[0])
    colour = property(lambda self: self._look()[1])
    layer = property(lambda self: self._look()[2])
    style = property(lambda self: self._look()[3])
    fill = property(lambda self: self._look()[5])
    width = property(lambda self: self._look()[6])
    number = property(lambda self: self._look()[7])


@dataclass
class Table:
    data: bytes  # all of the block

    @property
    def kind(self):
        return self.data[BARE] if len(self.data) > BARE else -1


@dataclass
class Layer:
    number: int
    flags: int
    name: str


@dataclass
class Style:
    """A line style. Its dashes and gaps are parts of its length."""

    number: int
    length: float
    flags: int
    name: str
    parts: tuple


@dataclass
class Fill:
    number: int
    type: int
    outlined: bool
    name: str
    data: bytes


@dataclass
class Settings:
    """What the first table says about the whole drawing."""

    paper: int = 0  # a colour
    inches: float = 1  # in each of its units
    arrow: int = 0
    arrow_length: float = 0.18
    arrow_height: float = 0.08


@dataclass
class Path:
    """A path. A point can have two or three numbers."""

    type: int
    start: float  # in pieces, from the first point
    end: float
    closed: bool
    points: list


@dataclass
class Letters:
    font: int
    position: tuple
    height: float
    stretch: float
    angle: float
    spacing: float  # from line to line, in hundredths of the height
    style: int
    place: int  # which part of it is at the position
    text: str


@dataclass
class Label:
    """What every dimension has. `rest` is what it measures, which is different for each kind."""

    font: int
    arrow: int
    flags: int
    height: float
    past: float
    gap: float
    arrow_length: float
    arrow_height: float
    plus: float
    minus: float
    step: float
    places: int
    before: str
    after: str
    rest: bytes


def path(body, across=2):
    kind, start, end, count, flags = numbers("BxffHB", body)
    values = numbers(f"{count * across}f", body, 14)
    points = [values[place : place + across] for place in range(0, len(values), across)]
    return Path(kind, start, end, bool(flags & CLOSED), points)


def letters(body):
    font, x, y, height, stretch, angle, spacing, style, place = numbers("H6fI", body) + numbers("B", body, 30)
    return Letters(font, (x, y), height, stretch, angle, spacing, style, place, string(body[32:]))


def label(body):
    *values, places = numbers("3H8fB", body)
    texts = body[39:72].split(b"\0")
    before, after = (texts + [b"", b""])[:2]
    return Label(*values, places, string(before), string(after), body[72:])


def attribute(entity):
    """The tag, question and value of an attribute, and how its text looks."""
    body, start = entity.body, len(entity.head) + BARE
    *places, font, x, y, height, stretch, angle, spacing, style, column = numbers("3IH6fIB", body, 2)
    if min(places) < start:
        raise FormatError("An attribute says that its texts are somewhere else")
    tag, question, value = (string(body[place - start :]) for place in places)
    return tag, question, value, Letters(font, (x, y), height, stretch, angle, spacing, style, column, value)


def name_of(entity):
    """The name of a symbol, or of the one that something is a copy of."""
    place = {SYMBOL: 28, COPY: 24}[entity.kind]
    return string(entity.body[place : place + NAME])


@dataclass
class Document:
    """A file. `blocks` has the tables and the objects, in order."""

    header: bytes
    blocks: list
    end: bytes = b""  # what's left over
    problem: str = ""
    packed: tuple = field(default=(), repr=False)  # the blocks as they were, and the same packed
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the files of its pictures

    @property
    def start(self):
        """How long the start of an object is."""
        return STARTS[self.header[VERSION]]

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a FastCAD drawing")
        header, data, packed = bytes(data[:START]), bytes(data[START:]), ()
        if header[PACKED]:
            whole = explode(data, BIGGEST, tolerant)
            data, packed = whole, (whole, data)
        reader = _Reader(data, STARTS[header[VERSION]], tolerant)
        blocks = reader.blocks()
        return cls(header, blocks, data[reader.place :], reader.problem, packed)

    def to_bytes(self):
        data = b"".join(self._pack(block) for block in self.blocks) + self.end
        if self.header[PACKED]:
            if self.packed and data == self.packed[0]:
                return self.header + self.packed[1]
            # Nothing here packs it again, and the program reads both.
            return self.header[:PACKED] + b"\0" + self.header[PACKED + 1 :] + data
        return self.header + data

    def _pack(self, block):
        if isinstance(block, Table):
            return block.data
        inner = b"".join(map(self._pack, block.items))
        if self.start == STARTS[24]:
            inner, after = b"", (_bare(OPEN) + inner + _bare(CLOSE)) if block.end else b""
        else:
            inner, after = inner + block.end, b""
        size = BARE + len(block.head) + len(block.body) + len(inner)
        return struct.pack("<IB", size, block.kind) + block.head + block.body + inner + after

    @property
    def entities(self):
        return [block for block in self.blocks if isinstance(block, Entity)]

    def table(self, kind):
        """The first table of a kind, or nothing."""
        return next((block.data for block in self.blocks if isinstance(block, Table) and block.kind == kind), b"")

    @property
    def views(self):
        """The name and box of each saved view and set of views, and whether it's the set that was in use."""
        found, sets = [], self.table(VIEW_SETS)
        place, current = 18, struct.unpack_from("<H", sets, 16)[0] if len(sets) > 17 else 0
        while place + 56 <= len(sets):
            (size,) = struct.unpack_from("<I", sets, place)
            name = sets[place + 4 : place + 36].split(b"\0")[0].decode("cp1252", "replace")
            box = _seen(sets, place + 40)
            if not current:
                found.append(("", box, True))
            if name != "unnamed":
                found.append((name, box, False))
            current -= 1
            if size < 56:
                break
            place += size
        views = self.table(VIEWS)
        for place in range(16, len(views) - 79, 80):
            name = views[place + 52 : place + 80].split(b"\0")[0].decode("cp1252", "replace")
            if name and name.lower() != "unnamed view":
                found.append((name, _seen(views, place), False))
        return found

    @property
    def settings(self):
        data = self.table(SETTINGS)
        if len(data) < 104:
            return Settings()
        (inches,) = struct.unpack_from("<f", data, 60)
        arrow = struct.unpack_from("<Hff", data, 94)
        if not all(abs(value) < FURTHEST for value in (inches, *arrow)):
            return Settings(data[28])
        return Settings(data[28], inches, *arrow)

    @property
    def layers(self):
        return [
            Layer(*struct.unpack_from("<HB", entry, 4), string(entry[10:]))
            for entry in entries(self.table(LAYERS), 16, 11)
        ]

    @property
    def styles(self):
        table = self.table(STYLES)
        count = int.from_bytes(table[16:18], "little")
        found = []
        for entry in entries(table, 18, 50)[:count]:
            number, length, sections, flags = struct.unpack_from("<H4xfHH", entry, 4)
            sections = min(sections, (len(entry) - 50) // 4)
            parts = struct.unpack_from(f"<{sections}f", entry, 50)
            if not all(abs(value) < FURTHEST for value in (length, *parts)):
                length, parts = 1, ()
            found.append(Style(number, length, flags, string(entry[18:50]), parts))
        return found

    @property
    def fills(self):
        found = []
        for entry in entries(self.table(FILLS), 16, 10):
            kind, start, number, outlined = struct.unpack_from("<BBHB", entry, 4)
            found.append(Fill(number, kind, bool(outlined), string(entry[9:]), entry[start:]))
        return found

    @property
    def fonts(self):
        """The names of the fonts by their numbers."""
        table = self.table(FONTS)
        if self.start == STARTS[24]:
            return {int.from_bytes(entry[4:6], "little"): string(entry[8:40]) for entry in entries(table, 18, 40)}
        count = int.from_bytes(table[12:14], "little")
        parts = [table[place : place + 80] for place in range(14, len(table) - 79, 80)][:count]
        # Windows sets the lowest bit of the pitch when the letters aren't all as wide as each other.
        spare = {entry: "" if entry[3] & 1 else "Courier New" for entry in parts}
        return {int.from_bytes(entry[:2], "little"): string(entry[48:]) or spare[entry] for entry in parts}


def entries(table, place, least):
    """The entries of a table, which each start with their own length. After the last there's a 0, or rubbish."""
    found = []
    while place + 4 <= len(table):
        size = int.from_bytes(table[place : place + 4], "little")
        if size < least or place + size > len(table):
            break
        found.append(table[place : place + size])
        place += size
    return found


def _bare(kind):
    return struct.pack("<IB", BARE, kind)


class _Reader:
    def __init__(self, data, start, tolerant):
        self.data = data
        self.start = start
        self.tolerant = tolerant
        self.place = 0
        self.problem = ""

    def fail(self, text):
        if not self.tolerant:
            raise FormatError(text)
        self.problem = self.problem or text

    def size(self, place, end):
        """How long the block at a place is, or 0 if it can't be one."""
        if place + BARE > end:
            return 0
        size = int.from_bytes(self.data[place : place + 4], "little")
        return size if BARE <= size <= end - place else 0

    def blocks(self):
        """Every block, with the ones that are inside others in those."""
        found, outer = [], []
        data = self.data
        while self.place < len(data):
            place, size = self.place, self.size(self.place, len(data))
            if not size:
                self.fail(f"The blocks of the file stop making sense at {place + START}")
                break
            kind = data[place + 4]
            items = outer[-1].items if outer else found
            if size == BARE and kind == OPEN and self.start == STARTS[24] and items:
                if len(outer) >= DEEPEST or not isinstance(items[-1], Entity) or items[-1].end:
                    self.fail("There are objects in something that can't have any")
                    break
                items[-1].end = _bare(OPEN)
                outer.append(items[-1])
            elif size == BARE and kind == CLOSE and outer:
                outer.pop()
            elif kind == 0:
                items.append(Table(data[place : place + size]))
                if size == BARE:
                    self.fail(f"There's a table with nothing in it at {place + START}")
            else:
                try:
                    items.append(self.entity(place, place + size))
                except FormatError as error:
                    self.fail(str(error))
                    break
            self.place += size
        if outer:
            self.fail("The file ends in the middle of an object")
        return found

    def entity(self, place, end, deep=0):
        data, kind = self.data, self.data[place + 4]
        body = place + self.start
        if body > end:
            raise FormatError(f"There's an object that's too short at {place + START}")
        entity = Entity(kind, data[place + BARE : body], data[body:end], place=place + START)
        own = OWN.get(kind)
        if own is None:
            return entity
        if body + own > end:
            raise FormatError(f"There's an object that's too short at {place + START}")
        if self.start == STARTS[24]:
            return entity  # what's in it comes after it
        if deep >= DEEPEST:
            raise FormatError("There are too many objects inside each other")
        entity.body = data[body : body + own]
        inner = body + own
        while size := self.size(inner, end):
            entity.items.append(self.entity(inner, inner + size, deep + 1))
            inner += size
        if data[inner : inner + 4] != b"\4\0\0\0":
            self.fail(f"What's in an object stops making sense at {inner + START}")
        entity.end = data[inner:end]
        return entity


def corners(points):
    """The left, bottom, right and top of some points, or None if there aren't any."""
    points = [point for point in points if all(map(math.isfinite, point))]
    if not points:
        return None
    xs, ys = ([point[axis] for point in points] for axis in (0, 1))
    return min(xs), min(ys), max(xs), max(ys)


def _seen(data, place):
    """A box that's saved as its width, its height and its middle."""
    wide, high, x, y = struct.unpack_from("<4f", data, place)
    return x - wide / 2, y - high / 2, x + wide / 2, y + high / 2
