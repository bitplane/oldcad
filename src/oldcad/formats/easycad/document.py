"""The blocks in an EasyCAD file, as they are in the file, and what's in each of them.

Its objects have the same kinds and mostly the same bodies as FastCAD's, but the start of each is shorter.
"""

import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.fastcad.document import FURTHEST, NAME, Layer, Letters, numbers, string

MAGIC = re.compile(rb"ECWin 4\.\d\d Drawing File:")
FOR_DOS = re.compile(rb"[EF]CAD v\d")
START = 128  # where the blocks begin
SIZE = 0x1FFF  # the part of the length of an object that is one
POINT, LINE, PATH, TEXT, CIRCLE, ARC, ELLIPSE, ELLIPTIC = 1, 2, 3, 5, 6, 7, 8, 9
LENGTH, WIDE, SHAPE, ANGLE, RADIUS, SYMBOL, END, PART = 12, 13, 17, 26, 27, 28, 29, 255
KINDS_OF_PART = dict(enumerate((PATH, TEXT, CIRCLE, ARC, ELLIPSE, ELLIPTIC)))  # what the number of a part stands for
SETTINGS, STYLES, VIEWS, LAYERS, GRIDS, DIMENSION_STYLES, FONTS, GROUPS = 0, 1, 2, 3, 4, 16, 17, 18
WITH_FLAGS = PATH, CIRCLE, ARC, ELLIPSE, ELLIPTIC  # the kinds with a byte more at the start, for arrows
HEAD, PART_HEAD = struct.Struct("<B3H"), 1  # after the length and the kind
DEFINITION = 1  # what a symbol says if it isn't a copy
PLACE = 48  # bytes for where a copy goes
OUTLINED, FILLED, SEE_THROUGH, ON_PAPER = 1, 2, 4, 8  # flags of a style
LEAST = 96  # bytes in the settings
LAYER, STYLE, DIMENSION_STYLE, FONT = 40, 58, 144, 56  # bytes in each entry of a table
FROM_MIDDLE = 0x10  # a flag of a dimension style


def accepts(data):
    """Whether it's one of these, or a file from the makers' programs for DOS, which `parse` says no to."""
    return is_ours(data) or bool(FOR_DOS.match(data[:16]))


def is_ours(data):
    return (
        bool(MAGIC.match(data[:32]))
        and data[65:70] == b"\r\n\x1a\x0e\0"
        and data[START - 1 : START] == b"\xff"
        and data[START + 2 : START + 4] == b"\0\0"
    )


@dataclass
class Entity:
    """An object. `head` is its start, after the length and the kind."""

    kind: int
    head: bytes
    body: bytes
    items: list = field(default_factory=list)  # the parts of a shape, or what's in a symbol
    end: bytes = b""  # the block after those
    mark: int = 0  # the highest bits of the length, which stand for something else
    place: int = field(default=0, compare=False)  # in the file

    def _look(self):
        return HEAD.unpack_from(self.head) if len(self.head) >= HEAD.size else (0, 0, 0, 0)

    colour = property(lambda self: self._look()[0])
    layer = property(lambda self: self._look()[1])
    style = property(lambda self: self._look()[2])
    group = property(lambda self: self._look()[3])
    flags = property(lambda self: self.head[HEAD.size] if len(self.head) > HEAD.size else 0)

    @property
    def is_definition(self):
        return self.kind == SYMBOL and len(self.body) > PLACE and self.body[PLACE] == DEFINITION

    def to_bytes(self):
        size = 3 + len(self.head) + len(self.body)
        if size > SIZE:
            raise FormatError("An object is too big for the file")
        data = struct.pack("<HB", size | self.mark, self.kind) + self.head + self.body
        return data + b"".join(item.to_bytes() for item in self.items) + self.end


@dataclass
class Table:
    data: bytes  # all of the block

    kind = property(lambda self: self.data[3])

    def to_bytes(self):
        return self.data


@dataclass
class Style:
    """How lines and areas look. An area has a pattern in it, and any line can have arrows."""

    number: int
    flags: int
    line: int  # a pattern
    weight: int  # in dots
    length: float  # of the pattern in the drawing
    fill: int  # another pattern
    arrow: int
    arrow_length: float
    arrow_height: float
    name: str


@dataclass
class DimensionStyle:
    """The settings for a dimension, in the order that they're in the file."""

    number: int
    flags: int
    places: int
    font: int
    before: str
    after: str
    height: float
    past: float
    gap: float
    arrow_length: float
    arrow_height: float
    arrow: int
    inside: bool  # the line of a radius goes from the middle


@dataclass
class Settings:
    """What the first table says about the whole drawing."""

    paper: int = 0  # a colour
    inches: float = 1  # in each of its units


def letters(body):
    """A text, and whether it's only the name of a file with the text."""
    values = numbers("H6fBBB", body)
    font, x, y, height, stretch, angle, spacing, style, elsewhere, place = values
    text = string(body[29:])
    return Letters(font, (x, y), height, stretch, angle, spacing, style, place, text), bool(elsewhere)


@dataclass
class Document:
    """A file. `blocks` has the tables and the objects, in order."""

    header: bytes
    blocks: list
    end: bytes = b"\0\0"  # and what's left over
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not is_ours(data):
            if accepts(data):
                raise FormatError("It's from EasyCAD or FastCAD for DOS, and oldcad only reads the ones for Windows")
            raise UnknownFormat("Not an EasyCAD drawing")
        reader = _Reader(bytes(data), tolerant)
        blocks = reader.blocks()
        return cls(reader.data[:START], blocks, reader.data[reader.place :], reader.problem)

    def to_bytes(self):
        return self.header + b"".join(block.to_bytes() for block in self.blocks) + self.end

    @property
    def entities(self):
        return [block for block in self.blocks if isinstance(block, Entity)]

    def table(self, kind):
        """The first table of a kind, or nothing."""
        return next((block.data for block in self.blocks if isinstance(block, Table) and block.kind == kind), b"")

    @property
    def is_whole(self):
        """Whether it has the tables that something can be added to."""
        return len(self.table(SETTINGS)) >= LEAST and bool(self.styles)

    @property
    def views(self):
        """The name and box of each saved view. The drawing opens with the one called Startup."""
        found, data = [], self.table(VIEWS)
        place = 8
        while place + 50 <= len(data):
            (size,) = struct.unpack_from("<H", data, place)
            name = data[place + 4 : place + 36].split(b"\0")[0].decode("cp437")
            wide, high, x, y = struct.unpack_from("<4f", data, place + 36)
            if name and name != "Last":  # which is the one before, for going back to
                box = x - wide / 2, y - high / 2, x + wide / 2, y + high / 2
                found.append(("" if name == "Startup" else name, box, name == "Startup"))
            if size < 50:
                break
            place += size
        return found

    @property
    def settings(self):
        data = self.table(SETTINGS)
        if len(data) < 56:
            return Settings()
        (inches,) = struct.unpack_from("<f", data, 52)
        return Settings(data[20], inches if 0 < inches < FURTHEST else 1)

    @property
    def layers(self):
        data = self.table(LAYERS)
        return [
            Layer(*struct.unpack_from("<HB", data, place + 4), string(data[place + 12 : place + LAYER]))
            for place in _places(data, LAYER)
        ]

    @property
    def styles(self):
        return [_style(entry) for entry in self.style_entries]

    @property
    def style_entries(self):
        """Each style as it is in the file. They start with their own length."""
        data, place, found = self.table(STYLES), 8, []
        for _ in range(int.from_bytes(data[6:8], "little")):
            size = int.from_bytes(data[place : place + 2], "little")
            if size < 54 or place + size > len(data):
                break
            found.append(data[place : place + size])
            place += size
        return found

    @property
    def dimension_styles(self):
        data, found = self.table(DIMENSION_STYLES), []
        for place in _places(data, DIMENSION_STYLE):
            number, inside, flags, places, font = struct.unpack_from("<H32xHBBH", data, place + 2)
            texts = string(data[place + 42 : place + 82]), string(data[place + 82 : place + 122])
            values = struct.unpack_from("<5fH", data, place + 122)
            if not all(abs(value) < FURTHEST for value in values):
                values = (0.25, 0.18, 0.0625, 0.18, 0.075, 0)
            found.append(DimensionStyle(number, flags, places, font, *texts, *values, bool(inside & FROM_MIDDLE)))
        return found

    @property
    def fonts(self):
        """The names of the fonts by their numbers, which only say which place each has."""
        data = self.table(FONTS)
        return {at: string(data[place + 24 : place + FONT]) for at, place in enumerate(_places(data, FONT))}

    @property
    def groups(self):
        """The group that each group is in, or 0."""
        data = self.table(GROUPS)
        parents = struct.unpack_from(f"<{(len(data) - 6) // 4 * 2}H", data, 6)[1::2] if len(data) > 6 else ()
        return dict(enumerate(parents, 1))


def _places(table, size):
    """Where the entries of a table start, which are all as long as each other."""
    count = min(int.from_bytes(table[6:8], "little"), max(0, len(table) - 8) // size)
    return range(8, 8 + count * size, size)


def _style(entry):
    number, flags, line, weight, length, fill, arrow, arrow_length = struct.unpack_from("<4HfHHf", entry, 2)
    # The older versions didn't have the height.
    height = struct.unpack_from("<f", entry, 22)[0] if len(entry) >= STYLE else arrow_length * 0.44
    if not all(abs(value) < FURTHEST for value in (length, arrow_length, height)):
        length, arrow_length, height = 1, 0.18, 0.08
    name = string(entry[len(entry) - NAME :])
    return Style(number, flags, line, weight, length, fill, arrow, arrow_length, height, name)


class _Reader:
    def __init__(self, data, tolerant):
        self.data = data
        self.tolerant = tolerant
        self.place = START
        self.problem = ""

    def fail(self, text):
        if not self.tolerant:
            raise FormatError(text)
        self.problem = self.problem or text

    def blocks(self):
        """Every block, with the parts of the shapes and what's in the symbols inside those."""
        data, found = self.data, []
        symbol, shape, parts = None, None, 0
        while True:
            place = self.place
            word = int.from_bytes(data[place : place + 2], "little")
            if place + 2 > len(data):
                self.fail("The file ends too soon")
                break
            if not word:
                break
            kind = data[place + 2] if place + 2 < len(data) else 0
            size = word & SIZE if kind else word
            if size < (4 if kind == PART else 8) or place + size > len(data):
                self.fail(f"The blocks of the file stop making sense at {place}")
                break
            block, inside = data[place : place + size], symbol.items if symbol else found
            self.place += size
            if not kind:
                found.append(Table(block))
                continue
            length = 3 + (PART_HEAD if kind == PART else HEAD.size + (kind in WITH_FLAGS))
            if size < length:
                self.fail(f"There's an object that's too short at {place}")
                break
            entity = Entity(kind, block[3:length], block[length:], mark=word & ~SIZE, place=place)
            if kind == PART:
                if not parts:
                    self.fail(f"There's a part of nothing at {place}")
                (shape.items if parts else inside).append(entity)
                parts -= bool(parts)
                continue
            if parts:
                self.fail(f"A shape has lost some of its parts at {place}")
                parts = 0
            if kind == END and symbol:
                symbol.end, symbol = block, None
                continue
            if entity.is_definition:
                if symbol:
                    self.fail(f"There's a symbol that starts in another at {place}")
                symbol, inside = entity, found
            elif kind == SHAPE:
                shape, parts = entity, int.from_bytes(entity.body[:2], "little")
            inside.append(entity)
        if symbol or parts:
            self.fail("The file ends in the middle of an object")
        return found
