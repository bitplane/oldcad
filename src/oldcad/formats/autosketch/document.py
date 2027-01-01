"""The parts of an AutoSketch 5 file, as they're stored.

A file has two numbered parts, which are the size of the drawing and a small picture of it,
and then parts with names: the settings, layers, symbols, palette, entities and so on.
Numbers have their low byte first, and a text has its length before it. Everything is in
inches, whatever unit the program shows.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"\x0a\0\0\0\0\x0b\x03401"
EXTENT, PREVIEW = 1, 2  # the parts that have numbers
SETTINGS, LAYERS, FIELDS, SCENES = "Drawing Variables", "Layer", "Field", "Scene"
SYMBOLS, PALETTE, ENTITIES, REPORT = "Symbol Definitions", "Color Palette", "Entity List", "Report"
ORDER = SETTINGS, LAYERS, FIELDS, SCENES, SYMBOLS, PALETTE, ENTITIES, REPORT
LINE, CIRCLE, ARC, POLY = "SxDbLine", "SxDbCircle", "SxDbArc", "SxDbPoly"
TEXT, MARKER, INSERT, GRID = "SxDbText", "SxDbMarker", "SxDbInsert", "SxDbGrid"
DIMENSION, ROUND = "SxDbDim", "SxDbDimDia"  # what the kinds of dimension start with, and the one for circles
NEW = 4  # the version of the lists of entities that AutoSketch 5.01 writes. 3 is a little older
BY_LAYER, BY_SYMBOL = -1, -2
SOLID, HATCH = 1, 2  # kinds of fill
FURTHEST = 1e30
COLOURS = 240  # in the palette
# Settings, by their numbers.
CURRENT_COLOUR, CURRENT_WIDTH, SHOWN_UNIT = 1, 2, 0x1E
DIGITS, ANGLE_DIGITS = 0x20, 0x9C  # of dimensions that don't say
PAGE, SCALE, SPACING, INVERSE, PAPER, NEXT = 0x28, 0x49, 0x5A, 0x8E, 0x8F, 0xC2
_SIZES = {1: "i", 2: "i", 3: "d", 5: "2d", 6: "6d", 9: "2i"}
_NAMED, _TEXTS = (3, 4), (0x48, 0x60, 0xC5, 0xC9)  # a number with a name after it, and only a name


def text(value):
    """A text as the file has it, with its length first."""
    size = struct.pack("<BH", 255, len(value)) if len(value) >= 255 else bytes([len(value)])
    return size + value


@dataclass
class Entity:
    """One thing in the drawing. What `geometry` has in it depends on its kind."""

    kind: str
    layer: bytes = b""
    colour: int = BY_LAYER
    colour_name: bytes = b""
    rgb: bytes = bytes(4)
    width: int = 0
    style: bytes = b"Solid"
    style_scale: float = 1
    style_number: int = 0
    codes: tuple = (0, 0)
    fill: int = 0
    fill_name: bytes = b""  # of its colour, or of the pattern
    fill_rgb: bytes = bytes(4)
    pattern: tuple = (1, 0, 0, 0, 0)  # its scale and angle, and three that are always 0
    pattern_number: int = 0
    number: int = 0
    link: bytes = b""
    after_link: int = 0
    fields: list = field(default_factory=list)  # pairs of a name and a value, with 15 bytes between them
    last: int = 0
    geometry: bytes = b""

    def look(self, version):
        """All that comes before the geometry."""
        found = [text(self.layer), struct.pack("<i", self.colour)]
        if self.colour >= 0:
            found += [text(self.colour_name), self.rgb]
        found += [struct.pack("<i", self.width), text(self.style), struct.pack("<d", self.style_scale)]
        if version >= NEW:
            found.append(struct.pack("<i", self.style_number))
        found.append(struct.pack("<3I", *self.codes, self.fill))
        if self.fill == SOLID:
            found += [text(self.fill_name), self.fill_rgb]
        elif self.fill == HATCH:
            found += [text(self.fill_name), struct.pack("<5d", *self.pattern)]
            if version >= NEW:
                found.append(struct.pack("<i", self.pattern_number))
        found += [struct.pack("<2I", len(self.fields), self.number), text(self.link)]
        found.append(struct.pack("<I", self.after_link))
        found += [text(name) + kind + text(value) for name, kind, value in self.fields]
        return b"".join(found) + struct.pack("<I", self.last)

    def to_bytes(self, version):
        body = bytes(8) + self.look(version) + self.geometry
        return text(self.kind.encode("latin-1")) + struct.pack("<I", len(body)) + body


@dataclass
class Symbol:
    name: bytes
    look: Entity
    items: list = field(default_factory=list)
    description: bytes = b""
    category: bytes = b""

    def to_bytes(self, version):
        found = [self.look.look(version), struct.pack("<I", len(self.items))]
        found += [item.to_bytes(version) for item in self.items]
        found += [bytes(8), text(self.name), text(self.description), text(self.category)]
        body = b"".join(found)
        return text(self.name) + struct.pack("<I", len(body)) + body


@dataclass
class Layer:
    name: bytes
    description: bytes = b""
    state: int = 0  # 0 is the one that's drawn on, 1 can be changed, 2 is only a background and 3 is hidden
    colour: int = 0
    width: int = 0
    style: int = 0

    def to_bytes(self):
        return text(self.name) + text(self.description) + struct.pack("<4i", *self.numbers)

    @property
    def numbers(self):
        return self.state, self.colour, self.width, self.style


@dataclass
class Group:
    """A list of entities. The drawing is in one that's called Main."""

    name: bytes
    number: int = 0
    items: list = field(default_factory=list)

    def to_bytes(self, version):
        start = text(self.name) + struct.pack("<2I", self.number, len(self.items))
        return start + b"".join(item.to_bytes(version) for item in self.items)


@dataclass
class Document:
    numbered: dict = field(default_factory=dict)
    parts: dict = field(default_factory=dict)  # the bytes of the ones that aren't in the lists below
    layers: list = field(default_factory=list)
    palette: list = field(default_factory=list)  # pairs of four bytes and a name
    symbols: list | None = None  # or None if there's no such part
    groups: list = field(default_factory=list)
    version: int = NEW  # of the entities
    order: list = field(default_factory=lambda: list(ORDER))
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not an AutoSketch 5 drawing")
        document = cls(order=[])
        try:
            document._read(Bytes(data, len(MAGIC)))
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data):
        while tag := data.number():
            self.numbered[tag] = data.take(data.number())
        readers = {LAYERS: self._layers, PALETTE: self._palette, SYMBOLS: self._symbols, ENTITIES: self._entities}
        while size := data.number():
            name = data.text().decode("latin-1")
            self.order.append(name)
            whole = len(data.whole) - data.place
            part = Bytes(data.take(min(size, whole)))
            if name in readers:
                readers[name](part)
                part.end()
            else:
                self.parts[name] = part.whole
            if size > whole:
                raise FormatError("The file is cut short")
        data.end()
        if ENTITIES not in self.order:
            raise FormatError("There's no list of what's in the drawing")

    def _layers(self, data):
        data.version(1)
        while name := data.text():
            self.layers.append(Layer(name, data.text(), *data.unpack("4i")))

    def _palette(self, data):
        data.version(1)
        for _ in range(data.count(5)):
            self.palette.append((data.take(4), data.text()))

    def _entities(self, data):
        self.version = data.version(NEW - 1, NEW)
        while name := data.text():
            number, count = data.unpack("2I")
            group = Group(name, number)
            self.groups.append(group)
            data.items(group.items, count, self.version)

    def _symbols(self, data):
        version = data.version(NEW - 1, NEW)
        self.symbols = []
        while name := data.text():
            body = Bytes(data.take(data.number()))
            symbol = Symbol(name, body.entity("", version))
            self.symbols.append(symbol)
            body.items(symbol.items, body.number(), version)
            body.take(8)
            body.text()  # the name again
            symbol.description, symbol.category = body.text(), body.text()
            body.end()

    @property
    def scenes(self):
        """The names and boxes of the saved views, as far as they make sense."""
        data, found = Bytes(self.parts.get(SCENES, b"")), []
        try:
            data.version(1)
            while name := data.text():
                _, *box, _ = data.unpack("I4dI")
                found.append((name, tuple(box)))
        except FormatError:
            pass
        return found

    def settings(self):
        """The drawing's settings, as pairs of where each one is in its part of the file and its value."""
        data = Bytes(self.parts.get(SETTINGS, b""))
        old = data.version(2, 3) == 2
        found = {}
        while number := data.number():
            kind, _, _ = data.unpack("BBH")
            place = data.place
            if kind == 4 or number in _TEXTS and not old:
                value = data.text()
            elif kind not in _SIZES:
                raise FormatError("There's a kind of setting that oldcad doesn't know")
            else:
                value = data.unpack(_SIZES[kind])
                if number in _NAMED and not old:
                    value = *value, data.text()
                value = value if len(value) > 1 else value[0]
            found[number] = place, value
        return found

    def to_bytes(self):
        made = {
            LAYERS: lambda: struct.pack("<H", 1) + b"".join(layer.to_bytes() for layer in self.layers) + b"\0",
            PALETTE: lambda: (
                struct.pack("<HI", 1, len(self.palette)) + b"".join(rgb + text(name) for rgb, name in self.palette)
            ),
            SYMBOLS: lambda: self._list(self.symbols),
            ENTITIES: lambda: self._list(self.groups),
        }
        found = [MAGIC]
        for tag, part in self.numbered.items():
            found += [struct.pack("<2I", tag, len(part)), part]
        found.append(bytes(4))
        for name in self.order:
            part = made[name]() if name in made else self.parts[name]
            found += [struct.pack("<I", len(part)), text(name.encode("latin-1")), part]
        return b"".join(found) + bytes(4)

    def _list(self, items):
        return struct.pack("<H", self.version) + b"".join(item.to_bytes(self.version) for item in items) + b"\0"


class Bytes:
    """Takes some bytes apart from their start."""

    def __init__(self, whole, place=0):
        self.whole = whole
        self.place = place

    def take(self, size):
        found = self.whole[self.place : self.place + size]
        if len(found) < size:
            raise FormatError("The file is cut short")
        self.place += size
        return found

    def end(self):
        if self.place != len(self.whole):
            raise FormatError("There's more in the file than there should be")

    def unpack(self, form):
        return struct.unpack(f"<{form}", self.take(struct.calcsize(f"<{form}")))

    def number(self):
        return self.unpack("I")[0]

    def count(self, least):
        """How many things come next, which each have at least some number of bytes."""
        count = self.number()
        if count * least > len(self.whole) - self.place:
            raise FormatError("The file is cut short")
        return count

    def version(self, *known):
        found = self.unpack("H")[0]
        if found not in known:
            raise FormatError("Part of the file is of a version that oldcad doesn't know")
        return found

    def text(self):
        size = self.take(1)[0]
        return self.take(self.unpack("H")[0] if size == 255 else size)

    def floats(self, count):
        values = self.unpack(f"{count}d")
        if not all(abs(value) <= FURTHEST for value in values):
            raise FormatError("There's a number that can't be right")
        return values

    def points(self, count):
        """Some points, without their heights, as those are always 0."""
        values = self.floats(3 * count)
        return list(zip(values[::3], values[1::3], strict=True))

    def items(self, found, count, version):
        for _ in range(count):
            kind = self.text().decode("latin-1")
            body = Bytes(self.take(self.number()))
            if any(body.take(8)):
                raise FormatError("There's an entity that doesn't start as it should")
            entity = body.entity(kind, version)
            entity.geometry = body.whole[body.place :]
            found.append(entity)

    def entity(self, kind, version):
        """What an entity looks like, up to its geometry."""
        item = Entity(kind, self.text(), self.unpack("i")[0])
        if item.colour >= 0:
            item.colour_name, item.rgb = self.text(), self.take(4)
        item.width, item.style, item.style_scale = self.unpack("i")[0], self.text(), self.unpack("d")[0]
        if version >= NEW:
            item.style_number = self.unpack("i")[0]
        *codes, item.fill = self.unpack("3I")
        item.codes = tuple(codes)
        if item.fill == SOLID:
            item.fill_name, item.fill_rgb = self.text(), self.take(4)
        elif item.fill == HATCH:
            item.fill_name, item.pattern = self.text(), self.floats(5)
            if version >= NEW:
                item.pattern_number = self.unpack("i")[0]
        elif item.fill:
            raise FormatError("There's a kind of fill that oldcad doesn't know")
        count = self.count(17)
        item.number, item.link, item.after_link = self.number(), self.text(), self.number()
        for _ in range(count):
            item.fields.append((self.text(), self.take(15), self.text()))
        item.last = self.number()
        return item


def accepts(data):
    """Whether it could be one, from the start of it."""
    return data.startswith(MAGIC)
