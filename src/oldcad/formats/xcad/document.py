"""Reads X-CAD's drawings (.xdr) and symbols (.sym) into the objects that X-CAD keeps, with nothing left out.

Every block of data is kept as it was, in `Block.data`. The ones that are understood
have their fields in `Block.value` too.
"""

import struct
from dataclasses import dataclass, field, fields

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"ACDR"
SYMBOL_MAGIC = b"ACSY"
HEADER = 16
SYMBOL_HEADER = 128
HANDLE = 48  # where a symbol's header has the point that it's held by
FIRST = 1025  # the number of the first object that somebody drew
NO_STROKES = 1  # the only one of the header's flags that X-CAD looks at
FLOATS = 1  # the last revision to have 4-byte numbers where later ones have 8
LARGEST = 1e12  # further than any drawing goes: only a damaged file has more

# The kinds of object
SHEET = 2  # the number of its object. The other viewports come next
SETTINGS, VIEWPORT, ATTRIBUTE, STRING, ARC, ELLIPSE, POINT, POLYGON, LINE, SPLINE = range(10)
HATCH, TEXT, TEXT_NODE, DIMENSION, SYMBOL, TERMINAL, NETLINE = range(10, 17)
KINDS = {
    STRING: "string",
    ARC: "arc",
    ELLIPSE: "ellipse",
    POINT: "construction point",
    POLYGON: "polygon",
    LINE: "line",
    SPLINE: "spline",
    HATCH: "cross-hatch",
    TEXT: "text",
    TEXT_NODE: "text node",
    DIMENSION: "dimension",
    SYMBOL: "symbol",
    TERMINAL: "terminal",
    NETLINE: "netline",
}

# The kinds of dimension
HORIZONTAL, VERTICAL, LINEAR, POINT_DIMENSION, ANGULAR, DIAMETRIC, RADIAL = range(7)

# The kinds of stroke list
VECTORS, FILLED, FILLED_LINE, MARK = 1, 2, 3, 4


class Record:
    """The base of the records that are a row of numbers and names."""

    LAYOUT = ""

    @classmethod
    def read(cls, data, precise):
        """Read one, which can be cut short by the older programs. `precise` says that d is 8 bytes and not 4."""
        layout = ">" + (cls.LAYOUT if precise else cls.LAYOUT.replace("d", "f"))
        values = struct.unpack_from(layout, data.ljust(struct.calcsize(layout), b"\0"))
        return cls(*(_text(value) if isinstance(value, bytes) else _number(value) for value in values))

    def to_bytes(self):
        """The same with 8-byte numbers, as the later programs have them."""
        values = (getattr(self, each.name) for each in fields(self))
        return struct.pack(f">{self.LAYOUT}", *(_bytes(value) if isinstance(value, str) else value for value in values))


@dataclass
class Viewport(Record):
    LAYOUT = "22sddhddd9hdd"

    name: str
    width: float
    height: float
    units: int
    x_origin: float
    y_origin: float
    scale: float  # display units in each of the viewport's own units
    x_offset: int  # of the top left corner on the sheet, in display units
    y_offset: int
    x_max: int  # the size, in display units
    y_max: int
    clip_x_min: int
    clip_y_min: int
    clip_x_max: int
    clip_y_max: int
    open: int
    sheet_x: float  # of the bottom left corner on the sheet, in the sheet's units
    sheet_y: float


@dataclass
class LayerName(Record):
    LAYOUT = "16sh"

    name: str
    layer: int


@dataclass
class LayerList:
    """A named choice of layers to show."""

    name: str
    layers: list


@dataclass
class Zoom(Record):
    """A part of the sheet to go back to, in display units."""

    LAYOUT = "10s4h"

    name: str
    x_min: int
    y_min: int
    x_max: int
    y_max: int


@dataclass
class HardFont(Record):
    LAYOUT = "BB"

    weight: int
    style: int


@dataclass
class NamedFont(Record):
    """A line font that's kept outside of the file."""

    LAYOUT = "16sf"

    name: str
    scale: float


@dataclass
class SoftFont:
    type: int
    units: int
    name: str
    flags: int
    colour: int
    pattern: str
    weight: int
    style: int
    width: float
    dashes: tuple


@dataclass
class PolygonFont(Record):
    LAYOUT = "BxBB12s"

    type: int
    flags: int
    colour: int
    pattern: str


@dataclass
class ArcSize(Record):
    LAYOUT = "3d"

    radius: float
    start: float
    end: float


@dataclass
class EllipseSize(Record):
    LAYOUT = "5d"

    major: float
    minor: float
    angle: float
    start: float
    end: float


@dataclass
class HatchLines(Record):
    LAYOUT = "2d"

    spacing: float
    angle: float


@dataclass
class TextStyle(Record):
    LAYOUT = "10s5fbBf"

    font: str
    height: float
    width: float
    angle: float
    spacing: float  # after each letter, in widths
    slant: float
    align: int
    flags: int
    line_spacing: float


@dataclass
class SymbolPlace(Record):
    LAYOUT = "3dH"

    x_scale: float
    y_scale: float
    angle: float
    flags: int


@dataclass
class DimensionStyle(Record):
    LAYOUT = "I4fdhbb2f"

    flags: int
    gap: float
    extension: float
    arrow_length: float
    arrow_ratio: float
    scale: float
    fraction: int
    precision: int
    units: int
    tolerance_plus: float
    tolerance_minus: float


@dataclass
class DimensionDetails:
    type: int
    flags: int
    points: list
    radius: float
    viewport: int
    centre: tuple = (0, 0)  # of what was measured, if it's round


@dataclass
class Attribute:
    """The value that an object has for an attribute, which is an entity of its own."""

    attribute: int
    value: object


@dataclass
class Block:
    """One set of data belonging to an entity."""

    kind: int
    sub: int
    data: bytes
    value: object = None


@dataclass
class Strokes:
    """Part of what X-CAD drew for an entity, in display units from the viewport's top left corner."""

    kind: int
    style: int  # a line style, fill style or mark number
    lists: list  # of lists of points
    pattern: str = ""
    width: int = 0
    layer_offset: int = 0
    depth_offset: int = 0
    data: bytes = field(default=b"", repr=False)  # only if the kind isn't known


@dataclass
class Entity:
    index: int
    flags1: int
    flags2: int
    words: tuple  # one of flags, and three to be used for anything
    blocks: list = field(default_factory=list)
    strokes: list = field(default_factory=list)
    data: bytes = field(default=b"", repr=False, compare=False)  # all of it, as it was in the file

    @property
    def kind(self):
        return self.flags1 & 31

    @property
    def visible(self):
        return bool(self.flags1 & 64)

    @property
    def layer(self):
        return self.flags1 >> 8

    @property
    def viewport(self):
        """The viewport's number. The sheet is 0."""
        return self.flags2 & 31

    @property
    def depth(self):
        return self.flags2 >> 5 & 15

    def all(self, kind, sub=None):
        """The values of every block of a kind."""
        return [block.value for block in self.blocks if block.kind == kind and sub in (None, block.sub)]

    def one(self, kind, sub=None):
        """The value of the first block of a kind, or None."""
        return next(iter(self.all(kind, sub)), None)


def _text(data):
    return data.split(b"\0")[0].decode("latin-1")


def _bytes(text):
    return text.encode("latin-1", "replace")


def _number(value):
    if isinstance(value, float) and not abs(value) < LARGEST:
        raise FormatError("A number in the X-CAD drawing is far too big")
    return value


def _numbers(data, precise):
    size, letter = (8, "d") if precise else (4, "f")
    count = len(data) // size
    return [_number(value) for value in struct.unpack_from(f">{count}{letter}", data)]


def _pairs(values):
    return list(zip(values[::2], values[1::2]))


def _words(data):
    return list(struct.unpack_from(f">{len(data) // 2}H", data))


def _layer_list(data, precise):
    # Each word has 16 layers, starting from its lowest bit.
    words = _words(data[16:48])
    return LayerList(
        _text(data[:16]), [layer for layer in range(len(words) * 16) if words[layer // 16] >> layer % 16 & 1]
    )


def _soft_font(data, precise):
    layout = ">BB16sBB12sBBfh16f"
    values = struct.unpack_from(layout, data.ljust(struct.calcsize(layout), b"\0"))
    kind, units, name, flags, colour, pattern, weight, style, width, count, *dashes = values
    dashes = tuple(_number(dash) for dash in dashes[: max(0, count)])
    return SoftFont(kind, units, _text(name), flags, colour, _text(pattern), weight, style, _number(width), dashes)


def _dimension_details(data, precise):
    layout = ">BB11dBB" if precise else ">BB11fBB"
    kind, flags, *numbers, viewport, count = struct.unpack_from(layout, data.ljust(struct.calcsize(layout), b"\0"))
    points = _pairs([_number(value) for value in numbers[:10]])
    # The radius holds whatever was in memory unless it's used, so it isn't checked.
    return DimensionDetails(kind, flags, points[:count], numbers[10], viewport, points[2])


def _attribute(sub):
    def read(data, precise):
        parent = int.from_bytes(data[:2], "big")
        data = data[2:]
        if sub == 2:
            return Attribute(parent, list(struct.unpack_from(f">{len(data) // 4}i", data)))
        if sub == 3:
            return Attribute(parent, _numbers(data, precise))
        return Attribute(parent, _text(data) if sub == 4 else None)

    return read


def _points(data, precise):
    return _pairs(_numbers(data, precise))


def _colours(data, precise):
    return tuple(tuple((word >> shift & 15) * 17 for shift in (8, 4, 0)) for word in _words(data))


def _string(data, precise):
    return _text(data)


def _members(data, precise):
    return _words(data)


# How to read a block's data, by its kind and sub-kind. None is any sub-kind.
READERS = {
    (1, None): Viewport.read,
    (2, 1): LayerName.read,
    (2, 2): _layer_list,
    (2, 3): _colours,
    (2, 4): lambda data, precise: data,
    (2, 5): Zoom.read,
    (2, 6): _colours,
    (2, 7): _string,
    (2, 8): _string,
    (2, 9): _string,
    (3, None): _points,
    (4, 1): HardFont.read,
    (4, 2): NamedFont.read,
    (4, 3): _soft_font,
    (4, 4): PolygonFont.read,
    (4, 11): HardFont.read,
    (5, None): ArcSize.read,
    (6, None): EllipseSize.read,
    (7, None): _points,
    (8, None): HatchLines.read,
    (11, None): TextStyle.read,
    (12, None): _string,
    (13, None): _members,
    (14, None): _members,
    (15, None): _members,
    (16, None): SymbolPlace.read,
    (17, None): DimensionStyle.read,
    (18, None): lambda data, precise: (_numbers(data, precise) or [1.0])[0],
    (19, None): _dimension_details,
    (20, None): _points,
    (21, None): lambda data, precise: struct.unpack(">h", data[:2].ljust(2, b"\0"))[0],
    **{(22, sub): _attribute(sub) for sub in (1, 2, 3, 4)},
}


class _Reader:
    def __init__(self, data, at=HEADER):
        self.data = data
        self.at = at

    def take(self, size):
        if size > len(self.data) - self.at:
            raise FormatError("The X-CAD drawing is cut short")
        self.at += size
        return self.data[self.at - size : self.at]

    def fields(self, layout):
        return struct.unpack(layout, self.take(struct.calcsize(layout)))


def _strokes(kind, data):
    """Read a stroke list, which is a row of 16-bit words."""
    words = _words(data)
    if kind not in (VECTORS, FILLED, FILLED_LINE, MARK):
        return Strokes(kind, 0, [], data=data)
    try:
        style = words[0]
        if kind == MARK:
            count = words[1]
            return Strokes(kind, style, [_run(words, 2, count)])
        at, pattern = 1, ""
        if kind != VECTORS and style & 64:
            at, pattern = 7, _text(data[2:14])
        # The box around it all is left out if it wasn't worked out.
        at += 1 if words[at] == 0xFFFF else 4
        width = 0
        if kind == FILLED_LINE:
            width = words[at]
            at += 1
        lists = []
        count = words[at]
        at += 1
        for _ in range(count):
            points = _run(words, at + 2, words[at + 1] + 1)
            at += 2 + 2 * len(points)
            lists.append(points)
    except IndexError as error:
        raise FormatError("A stroke list in the X-CAD drawing is cut short") from error
    return Strokes(kind, style, lists, pattern, width)


def _run(words, at, count):
    if at + 2 * count > len(words):
        raise FormatError("A stroke list in the X-CAD drawing is cut short")
    # The numbers start from -16384, to leave room to the left and above.
    return [(words[place] - 16384, words[place + 1] - 16384) for place in range(at, at + 2 * count, 2)]


def _entity(reader, revision, has_strokes):
    precise, start = revision > FLOATS, reader.at
    index, _, flags1, flags2, more_strokes, more, *words = reader.fields(">HIHHIIHHHH")
    entity = Entity(index, flags1, flags2, tuple(words))
    while more:
        more, kind, sub, size = reader.fields(">IBBI")
        entity.blocks.append(_block(kind, sub, reader.take(size), precise))
    while has_strokes and more_strokes:
        more_strokes, layer, depth, more = reader.fields(">IBBI")
        while more:
            more, kind, _, size = reader.fields(">IBBI")
            strokes = _strokes(kind, reader.take(size))
            strokes.layer_offset, strokes.depth_offset = layer, depth
            entity.strokes.append(strokes)
    entity.data = reader.data[start : reader.at]
    return entity


def _block(kind, sub, data, precise):
    read = READERS.get((kind, sub)) or READERS.get((kind, None))
    return Block(kind, sub, data, read(data, precise) if read else None)


@dataclass
class Document:
    revision: int
    flags: int
    entities: list
    has_strokes: bool
    problem: str = ""  # why the rest is missing, if it's damaged
    tail: bytes = field(default=b"", repr=False)  # which X-CAD doesn't look at

    @classmethod
    def parse(cls, data, tolerant=False):
        """Read a drawing. A tolerant one gives whatever can be read before the damage."""
        if data[:4] != MAGIC:
            raise UnknownFormat("Not an X-CAD drawing")
        if len(data) < HEADER:
            raise FormatError("The X-CAD drawing is cut short")
        # The size of the data comes next, which X-CAD doesn't look at when it opens a file.
        revision, count, _, flags = struct.unpack_from(">HIIH", data, 4)
        if revision == 0:
            raise FormatError("X-CAD drawings don't have a revision 0")
        # The first revision sets this flag and has strokes anyway.
        document = cls(revision, flags, [], revision <= FLOATS or not flags & NO_STROKES)
        reader = _Reader(data)
        try:
            for _ in range(count):
                document.entities.append(_entity(reader, revision, document.has_strokes))
        except FormatError as error:
            if not tolerant:
                raise
            document.problem = str(error)
        if document.sheet is None:
            raise FormatError(document.problem or "The X-CAD drawing has no sheet")
        document.tail = data[reader.at :]
        return document

    def to_bytes(self):
        """The file, from the bytes of its objects."""
        data = b"".join(entity.data for entity in self.entities)
        flags = self.flags if self.has_strokes else self.flags | NO_STROKES
        return struct.pack(">4sHIIH", MAGIC, self.revision, len(self.entities), len(data), flags) + data + self.tail

    @property
    def viewports(self):
        """The viewports by number. The sheet is 0."""
        found = {}
        for entity in self.entities:
            if entity.kind == VIEWPORT and (viewport := entity.one(1)):
                found.setdefault(entity.index - 2, (entity, viewport))
        return found

    @property
    def sheet(self):
        return self.viewports.get(0, (None, None))[1]

    @property
    def settings(self):
        """Every block of settings for the drawing."""
        return [
            block
            for entity in self.entities
            if entity.kind == SETTINGS and entity.index < 34
            for block in entity.blocks
        ]

    def setting(self, sub):
        return next((block.value for block in self.settings if (block.kind, block.sub) == (2, sub)), None)


@dataclass
class Symbol:
    """A file with one symbol in it. Its objects are where they were when it was made."""

    header: bytes
    entities: list

    @classmethod
    def parse(cls, data, tolerant=False):
        if len(data) < SYMBOL_HEADER:
            raise FormatError("The X-CAD symbol is cut short")
        found = cls(data[:SYMBOL_HEADER], [])
        reader = _Reader(data, SYMBOL_HEADER)
        (count,) = struct.unpack_from(">I", data, 10)
        try:
            for _ in range(count):
                found.entities.append(_entity_of_symbol(reader))
        except FormatError:
            if not tolerant:
                raise
        return found

    @property
    def handle(self):
        """The point that it's held by, which goes where a copy is put."""
        return tuple(map(_number, struct.unpack_from(">2d", self.header, HANDLE)))

    def to_bytes(self):
        data = b"".join(entity.data for entity in self.entities)
        return self.header[:6] + struct.pack(">2I", len(data), len(self.entities)) + self.header[14:] + data


def _entity_of_symbol(reader):
    start = reader.at
    _, size = reader.fields(">HI")
    end = reader.at + size
    index, flags1, flags2, count, _ = reader.fields(">HHHHI")
    entity = Entity(index, flags1, flags2, (0, 0, 0, 0))
    for place in range(count):
        kind, sub, size = reader.fields(">BBI")
        entity.blocks.append(_block(kind, sub, reader.take(size), True))
        if place + 1 < count:
            reader.take(4)
    if reader.at != end:
        raise FormatError("An object in the X-CAD symbol isn't the size that it says")
    entity.data = reader.data[start:end]
    return entity


def accepts(prefix):
    return prefix[:4] in (MAGIC, SYMBOL_MAGIC)
