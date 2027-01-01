"""The records in a FelixCAD drawing, as they are in the file."""

import itertools
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.felixcad.settings import MORE_SETTINGS, SETTINGS

VERSIONS = {1: "2.1", 2: "2.1", 4: "3.0", 8: "5", 9: "5"}
TABLES = 0x28  # where the places of the tables are
SLOTS = (
    "settings",
    "screens",
    "line types",
    "layers",
    "styles",
    "views",
    "coordinates",
    "unused",
    "applications",
    "dimension styles",
    "parts",
    "entities",
)
NOWHERE = 0xFFFFFFFF
FURTHEST = 1e30  # that any number can be from 0
SOMEWHERE = 1  # for a place in the program's memory, where 0 would say that there's nothing to read
THUMBNAIL = 0x150
PICTURE = 40 + 4 * 256 + 152 * 100  # bytes in the thumbnail, which is always the same size
POINT, LINE, CIRCLE, ARC, FACE, TEXT, DEFINITION = 1, 2, 3, 4, 6, 7, 11
POLYLINE, FACE_3D, DIMENSION, INSERT, VIEWPORT, COMPACT = 13, 17, 18, 23, 26, 28
GROUPS, PROGRAMS = b"GroupDic\0", b"AppDataDic\0"  # what comes after the entities
NO_PROGRAMS = PROGRAMS + bytes(8)
VERTEX, ATTRIBUTE = "vertex", "attribute"  # these are only inside others, so they don't have a number
KINDS = {
    POINT: "point",
    LINE: "line",
    CIRCLE: "circle",
    ARC: "arc",
    FACE: "face",
    TEXT: "text",
    DEFINITION: "attribute definition",
    POLYLINE: "polyline",
    FACE_3D: "3D face",
    DIMENSION: "dimension",
    INSERT: "part",
    VIEWPORT: "viewport",
    COMPACT: "polyline",
}
LAYER, LINE_TYPE, THICK, COLOUR, PAPER, DIRECTION, EXTRA = 1, 2, 8, 16, 32, 64, 128  # the flags of an entity
BY_LAYER, BY_PART = 0xFFFF, 0xFFFE  # in the place of a line type
CLOSED, CURVED, SPLINE, CLOSED_ACROSS, MESH, POLYFACE = 1, 2, 4, 32, 16, 64  # the flags of a polyline
MADE, CONTROL, IS_MESH, IS_POLYFACE = 8, 16, 64, 128  # the flags of a vertex
MADE_PART, HAS_ATTRIBUTES, OUTSIDE = 1, 2, 4  # the flags of a part


def accepts(data):
    return len(data) >= TABLES + 48 and data[0] == 0 and data[1] in VERSIONS and data[2:7] == b"FCAD "


@dataclass
class Record:
    """An entity, or something in one. `values` has everything that's in it by name."""

    kind: object
    values: dict = field(default_factory=dict)
    items: list = field(default_factory=list)  # vertices or attributes
    data: bytes = field(default=b"", repr=False)  # as it was in the file

    def get(self, name, default=None):
        return self.values.get(name, default)

    def __getitem__(self, name):
        return self.values[name]

    def pack(self):
        out = _Out()
        _entity(out, self)
        return bytes(out.data)


@dataclass
class Part:
    name: str
    flags: int = 0
    file: str | None = None  # for a drawing that's in another file
    second: str | None = None
    entities: list = field(default_factory=list)
    layer: int | None = None
    mask: int = 0x120

    def pack(self):
        mask = self.mask | 0x10 * bool(self.flags) | 0x80 * (self.file is not None) | 0x40 * (self.second is not None)
        mask |= 0x100 * bool(self.entities)
        out = _Out()
        out.add("I", mask)
        if mask & 8:
            out.add("H", self.layer)
        if mask & 0x10:
            out.add("H", self.flags)
        for text in (self.name, self.file, self.second):
            if text is not None:
                out.add("s", text)
        if mask & 0x100:
            out.add("I", len(self.entities))
        return bytes(out.data) + b"".join(entity.data or entity.pack() for entity in self.entities)


@dataclass
class LineType:
    name: str
    look: str = ""
    dashes: tuple = ()  # with gaps below 0, and 0 for a dot
    index: int = 0
    status: int = 0x40

    def pack(self):
        out = _Out()
        out.add("IHIHHd", SOMEWHERE, self.status, SOMEWHERE, 65, len(self.dashes), sum(map(abs, self.dashes)))
        out.add("IHss", bool(self.dashes), self.index, self.name, self.look)
        out.add(f"{len(self.dashes)}d", *self.dashes)
        return bytes(out.data)


@dataclass
class Layer:
    name: str
    colour: int = 7
    index: int = 0
    line_type: int = 0
    status: int = 0x40  # 1 if it's frozen and 4 if it's locked

    def pack(self):
        out = _Out()
        out.add("IHhHHs", SOMEWHERE, self.status, self.colour, self.line_type, self.index, self.name)
        return bytes(out.data)


@dataclass
class Style:
    """How text looks."""

    name: str
    font: str
    height: float = 0
    width: float = 1
    slant: float = 0
    turned: int = 0
    last: float = 0.2  # the height that was used last
    status: int = 0

    def pack(self, version=4):
        out = _Out()
        out.add("IHdddHd", SOMEWHERE, self.status, self.height, self.width, self.slant, self.turned, self.last)
        out.add("III", SOMEWHERE, 0, SOMEWHERE)
        if version >= 8:
            out.add("I", 0)
        out.add("ss", self.name, self.font)
        return bytes(out.data)


@dataclass
class Screen:
    """What a window on the screen showed."""

    centre: tuple = (0, 0)
    direction: tuple = (0, 0, 1)
    target: tuple = (0, 0, 0)
    height: float = 1
    twist: float = 0
    name: str = ""
    ratio: float = 1.3874  # how many times wider it is than high

    def pack(self):
        out = _Out()
        out.add("IH4d", 0, 0, 0, 0, 1, 1)
        out.add("2d", *self.centre)
        out.add("6d", 0, 0, 1, 1, 1, 1)
        out.add("3d3d", *self.direction, *self.target)
        out.add("7d", self.height, self.ratio, 50, 0, 0, 0, self.twist)
        out.add("10H", 1, 0, 0, 100, 1, 1, 0, 0, 0, 0)
        out.add("s", self.name)
        return bytes(out.data)


@dataclass
class SavedView:
    name: str
    centre: tuple
    size: tuple
    direction: tuple
    target: tuple
    twist: float = 0


@dataclass
class Group:
    name: str
    selectable: int
    description: str
    handles: list


class _In:
    """Reads values from a place in the file."""

    writes = False

    def __init__(self, data, place=0, end=None):
        self.data, self.place, self.end = data, place, len(data) if end is None else end

    def take(self, size):
        start, self.place = self.place, self.place + size
        if size < 0 or self.place > self.end:
            raise FormatError(f"The file ends in the middle of something at {start}")
        return self.data[start : self.place]

    def get(self, layout):
        """One value, or a tuple of several."""
        if layout == "s":
            return self.take(self.get("H")).decode("cp1252", "replace")
        start = self.place
        values = struct.unpack("<" + layout, self.take(struct.calcsize("<" + layout)))
        if "d" in layout and not all(-FURTHEST < value < FURTHEST for value in values):
            raise FormatError(f"There's a number that makes no sense at {start}")
        return values[0] if len(values) == 1 else values

    def count(self, least):
        """How many there are of something that takes up some bytes."""
        found = self.get("I")
        if found * least > self.end - self.place:
            raise FormatError(f"There can't be {found} things in the rest of the file, at {self.place}")
        return found

    def field(self, record, name, layout):
        record.values[name] = self.get(layout)

    def items(self, record, kind, least, one):
        for _ in range(self.count(least)):
            item = Record(kind)
            one(self, item)
            record.items.append(item)


class _Out:
    """Writes the same values."""

    writes = True

    def __init__(self):
        self.data = bytearray()

    def add(self, layout, *values):
        place = 0
        for part in layout.split("s"):
            if part:
                count = len(struct.unpack("<" + part, bytes(struct.calcsize("<" + part))))
                self.data += struct.pack("<" + part, *values[place : place + count])
                place += count
            if place < len(values) and isinstance(values[place], str):
                text = values[place].encode("cp1252", "replace")
                self.data += struct.pack("<H", len(text)) + text
                place += 1

    def field(self, record, name, layout):
        value = record.values.get(name)
        if value is None:
            value = "" if layout == "s" else (0,) * len(struct.unpack("<" + layout, bytes(struct.calcsize(layout))))
        self.add(layout, *(value if isinstance(value, tuple) else (value,)))

    def items(self, record, kind, least, one):
        self.add("I", len(record.items))
        for item in record.items:
            one(self, item)


# Each of these says what's in something, and either reads it or writes it.


def _entity(io, record):
    if not io.writes:
        record.kind = io.get("H")
        if record.kind not in KINDS:
            raise FormatError(f"There's an unknown kind of object, {record.kind}, at {io.place - 2}")
    else:
        io.add("H", record.kind)
    _base(io, record)
    BODIES[record.kind](io, record)


def _base(io, record):
    io.field(record, "flags", "H")
    flags = record["flags"]
    if flags & ~0xFF:
        raise FormatError(f"An object has unknown flags, {flags:#x}, at {io.place - 2}")
    if flags & LAYER:
        io.field(record, "layer", "H")
    if flags & LINE_TYPE:
        io.field(record, "line type", "H")
    io.field(record, "handle", "Q")
    if flags & THICK:
        io.field(record, "thickness", "d")
    if flags & COLOUR:
        io.field(record, "colour", "H")
    if flags & PAPER:
        io.field(record, "paper", "H")
    if flags & DIRECTION:
        _direction(io, record)
    if flags & EXTRA:
        _extra(io, record)


def _direction(io, record):
    """Each length is a byte that says if it's 0, and the number if it isn't."""
    if io.writes:
        for length in record["direction"]:
            io.add("Bd" if length else "B", *((1, length) if length else (0,)))
        return
    lengths = []
    for _ in range(3):
        kind = io.get("B")
        if kind > 1:
            raise FormatError(f"An object has a direction that makes no sense at {io.place - 1}")
        lengths.append(io.get("d") if kind else 0.0)
    record.values["direction"] = tuple(lengths)


def _extra(io, record):
    """What other programs wrote about it."""
    if io.writes:
        io.add("I", len(record["extra"]))
        for code, value in record["extra"]:
            io.add("H", code)
            io.add(_extra_layout(code), *(value if isinstance(value, tuple) else (value,)))
        return
    found = []
    for _ in range(io.count(4)):
        code = io.get("H")
        layout = _extra_layout(code)
        if layout is None:
            raise FormatError(f"There's an unknown kind of extra value, {code}, at {io.place - 2}")
        found.append((code, io.get(layout)))
    record.values["extra"] = found


def _extra_layout(code):
    if code in (1000, 1001, 1002, 1003, 1005):
        return "s"
    if 1010 <= code <= 1013:
        return "3d"
    if 1040 <= code <= 1042:
        return "d"
    return {1070: "h", 1071: "i"}.get(code)


def _fields(*layout):
    def body(io, record):
        for name, kind in layout:
            io.field(record, name, kind)

    return body


def _text(io, record):
    kind = record.kind
    io.field(record, "at", "3d")
    io.field(record, "height", "d")
    # These change from one save to the next, as they're places in the program's memory.
    io.field(record, "address", {TEXT: "I", ATTRIBUTE: "2I", DEFINITION: "3I"}[kind])
    if kind != TEXT:
        io.field(record, "switches", "I")
    for name in ("angle", "width", "slant"):
        io.field(record, name, "d")
    io.field(record, "address 2", "I")
    for name in ("turned", "across", "up"):
        io.field(record, name, "H")
    io.field(record, "aligned at", "3d")
    io.field(record, "text", "s")
    if kind != TEXT:
        io.field(record, "tag", "s")
    if kind == DEFINITION:
        io.field(record, "prompt", "s")
    io.field(record, "style", "s")


VERTEX_FIELDS = (
    ("start width", "d"),
    ("end width", "d"),
    ("bulge", "d"),
    ("vertex flags", "H"),
    ("tangent", "d"),
    ("corner 1", "h"),
    ("corner 2", "h"),
    ("corner 3", "h"),
    ("corner 4", "h"),
)


def _vertex(io, record):
    _base(io, record)
    if io.writes:
        record.values["mask"] = sum(1 << bit for bit, (name, _) in enumerate(VERTEX_FIELDS) if name in record.values)
    io.field(record, "mask", "I")
    if record["mask"] >> len(VERTEX_FIELDS):
        raise FormatError(f"A corner has unknown parts, {record['mask']:#x}, at {io.place - 4}")
    io.field(record, "at", "3d")
    for bit, (name, layout) in enumerate(VERTEX_FIELDS):
        if record["mask"] >> bit & 1:
            io.field(record, name, layout)


def _polyline(io, record):
    _fields(
        ("follows", "H"),
        ("at", "3d"),
        ("polyline flags", "H"),
        ("start width", "d"),
        ("end width", "d"),
        ("mesh", "4H"),
        ("curve", "H"),
        ("address", "I"),
    )(io, record)
    io.items(record, VERTEX, 38, _vertex)


INSERT_FIELDS = (
    (4, "x scale", "d"),
    (8, "y scale", "d"),
    (0x10, "z scale", "d"),
    (0x10, "z scale 2", "d"),
    (0x20, "angle", "d"),
    (0x40, "columns", "H"),
    (0x80, "rows", "H"),
    (0x100, "column step", "d"),
    (0x200, "row step", "d"),
)


def _insert(io, record):
    io.field(record, "mask", "I")
    mask = record["mask"]
    if mask & ~0x7FF:
        raise FormatError(f"A copy of a part has unknown parts, {mask:#x}, at {io.place - 4}")
    io.field(record, "at", "3d")
    if mask & 1:
        io.field(record, "follows", "H")
    io.field(record, "part", "s")
    for bit, name, layout in INSERT_FIELDS:
        if mask & bit:
            io.field(record, name, layout)
    if mask & 0x400:
        io.items(record, ATTRIBUTE, 100, _attribute)


def _attribute(io, record):
    _base(io, record)
    _text(io, record)


def _dimension(io, record):
    _fields(
        ("typed", "I"),
        ("address", "2I"),
        ("line at", "3d"),
        ("text at", "3d"),
        ("moved", "3d"),
        ("first", "3d"),
        ("second", "3d"),
        ("third", "3d"),
        ("arc at", "3d"),
        ("leader", "d"),
        ("angle", "d"),
        ("level", "d"),
        ("slant", "d"),
        ("text angle", "d"),
        ("address 2", "2I"),
        ("type", "H"),
        ("part", "s"),
        ("style", "s"),
    )(io, record)
    if record["typed"]:
        io.field(record, "text", "s")


def _compact(io, record):
    """A flat polyline in newer files."""
    if io.writes:
        record.values["count"] = len(record["points"]) // 2
    _fields(("count", "I"), ("polyline flags", "H"), ("width", "d"), ("address", "2I"))(io, record)
    count = record["count"]
    if not io.writes and count * 16 > io.end - io.place:
        raise FormatError(f"A line can't have {count} corners at {io.place}")
    io.field(record, "points", f"{2 * count}d")
    if record["polyline flags"] & 0x30:
        io.field(record, "sides", f"{3 * count}d")


BODIES = {
    POINT: _fields(("at", "3d"), ("angle", "d")),
    LINE: _fields(("start", "3d"), ("end", "3d")),
    CIRCLE: _fields(("centre", "3d"), ("radius", "d")),
    ARC: _fields(("centre", "3d"), ("radius", "d"), ("start", "d"), ("end", "d")),
    FACE: _fields(("corners", "12d")),
    TEXT: _text,
    DEFINITION: _text,
    POLYLINE: _polyline,
    FACE_3D: _fields(("corners", "12d"), ("hidden", "H")),
    DIMENSION: _dimension,
    INSERT: _insert,
    VIEWPORT: _fields(
        ("centre", "3d"),
        ("width", "d"),
        ("height", "d"),
        ("status", "H"),
        ("number", "H"),
        ("unknown", "7H"),
        ("target", "3d"),
        ("direction of view", "3d"),
        ("twist", "d"),
        ("view height", "d"),
        ("view centre", "2d"),
        ("unknown 2", "53H"),
    ),
    COMPACT: _compact,
}


@dataclass
class Document:
    """A whole file. The parts that aren't understood are kept as they are."""

    version: int
    head: bytes  # up to the thumbnail, though the places of the tables are worked out again
    thumbnail: bytes = b""
    tables: dict = field(default_factory=dict)  # the bytes of each, by its name in SLOTS
    parts: list = field(default_factory=list)
    entities: list = field(default_factory=list)
    marks: dict = field(default_factory=dict)  # what's after each table that nobody understands
    groups: list = field(default_factory=list)
    settings: dict = field(default_factory=dict)
    line_types: list = field(default_factory=list)
    layers: list = field(default_factory=list)
    styles: list = field(default_factory=list)
    screen: Screen | None = None
    named: list = field(default_factory=list)  # the views that were saved
    problem: str = ""
    original: bytes = field(default=b"", repr=False)

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a FelixCAD drawing")
        return _Parser(data, tolerant).run()

    def to_bytes(self):
        """The whole file again."""
        blocks = {**self.tables}
        parts = struct.pack("<I", len(self.parts)) + b"".join(part.pack() for part in self.parts)
        blocks["parts"] = parts + self.marks.get("parts", b"")
        entities = b"".join(entity.data or entity.pack() for entity in self.entities)
        blocks["entities"] = struct.pack("<I", len(self.entities)) + entities + self.marks.get("entities", b"")
        out = bytearray(self.head + self.thumbnail)
        out += self.marks.get("start", b"")
        for number, name in enumerate(SLOTS):
            place = len(out) if name in blocks else NOWHERE
            struct.pack_into("<I", out, TABLES + 4 * number, place)
            out += blocks.get(name, b"")
        return bytes(out)


class _Parser:
    def __init__(self, data, tolerant):
        self.data, self.tolerant = data, tolerant
        self.document = Document(data[1], data[:THUMBNAIL], original=data)

    def run(self):
        new, data = self.document, self.data
        places = dict(zip(SLOTS, struct.unpack_from("<12I", data, TABLES), strict=True))
        places = {name: place for name, place in places.items() if place != NOWHERE}
        order = sorted(places, key=places.get)
        if "entities" not in places or places[order[0]] < TABLES + 48:
            raise FormatError("The file doesn't say where its drawing is")
        first = places[order[0]]
        size = struct.unpack_from("<I", data, 0x5C)[0] if len(data) >= first >= THUMBNAIL and new.version > 1 else 0
        new.head = data[: min(THUMBNAIL, first)]
        new.thumbnail = data[THUMBNAIL : THUMBNAIL + size] if THUMBNAIL + size <= first else b""
        new.marks["start"] = data[len(new.head) + len(new.thumbnail) : first]
        ends = {name: places[after] for name, after in itertools.pairwise(order)}
        for name in order:
            start, end = places[name], min(ends.get(name, len(data)), len(data))
            if start > len(data):
                self.trouble(FormatError(f"The {name} aren't in the file"))
                continue
            read = getattr(self, "read_" + name.replace(" ", "_"), None)
            if name not in ("parts", "entities"):
                new.tables[name] = data[start:end]
            if read:
                try:
                    io = _In(data, start, end)
                    read(io)
                    new.marks.setdefault(name, data[io.place : end])
                except FormatError as error:
                    self.trouble(error)
        return new

    def trouble(self, error):
        if not self.tolerant:
            raise error
        self.document.problem = self.document.problem or str(error)

    def read_settings(self, io):
        for name, layout in (*SETTINGS, *MORE_SETTINGS):
            if name == MORE_SETTINGS[0][0] and io.place == io.end:
                break
            if layout == "z":
                stop = self.data.find(b"\0", io.place, io.end)
                if stop < 0:
                    raise FormatError("The settings end in the middle of a name")
                value = io.take(stop + 1 - io.place)[:-1].decode("cp1252", "replace")
            else:
                value = io.get(layout)
            self.document.settings[name] = value

    def read_screens(self, io):
        for _ in range(io.count(200)):
            io.take(4 + 2 + 32)
            screen = Screen(centre=io.get("2d"))
            io.take(48)
            screen.direction, screen.target = io.get("3d"), io.get("3d")
            screen.height, screen.ratio, _, _, _, _, screen.twist = io.get("7d")
            io.take(20)
            screen.name = io.get("s")
            if self.document.screen is None:
                self.document.screen = screen

    def read_views(self, io):
        """The views with names. What's between the target and the name isn't all known, so a strange one ends them."""
        try:
            for _ in range(io.count(130)):
                io.take(6)
                high, wide = io.get("2d")
                centre, direction, target = io.get("2d"), io.get("3d"), io.get("3d")
                io.take(34)
                name = io.get("s")
                if not name.isprintable() or not 0 < wide < 1e30 or not 0 < high < 1e30:
                    return
                self.document.named.append(SavedView(name, centre, (wide, high), direction, target))
                io.take(12)
        except FormatError:
            return

    def read_line_types(self, io):
        for _ in range(io.count(30)):
            _, status, _, _, count, _, _, index = io.get("IHIHHdIH")
            name, look = io.get("s"), io.get("s")
            dashes = tuple(io.get("d") for _ in range(count))
            self.document.line_types.append(LineType(name, look, dashes, index, status))

    def read_layers(self, io):
        for _ in range(io.count(14)):
            _, status, colour, line_type, index = io.get("IHhHH")
            self.document.layers.append(Layer(io.get("s"), colour, index, line_type, status))

    def read_styles(self, io):
        for _ in range(io.count(56)):
            _, status, height, width, slant, turned, last, _, second, _ = io.get("IHdddHdIII")
            if self.document.version >= 8:
                io.take(4)
            name, font = io.get("s"), io.get("s")
            if second:
                io.get("s")  # a font with more letters
            self.document.styles.append(Style(name, font, height, width, slant, turned, last, status))

    def read_parts(self, io):
        for _ in range(io.count(10)):
            mask = io.get("I")
            if mask & ~0x1F8 or not mask & 0x20:
                raise FormatError(f"A part has unknown parts, {mask:#x}, at {io.place - 4}")
            part = Part("", mask=mask)
            part.layer = io.get("H") if mask & 8 else None
            part.flags = io.get("H") if mask & 0x10 else 0
            part.name = io.get("s")
            part.file = io.get("s") if mask & 0x80 else None
            part.second = io.get("s") if mask & 0x40 else None
            self.document.parts.append(part)
            if mask & 0x100:
                self.entities(io, part.entities)
        self.document.marks["parts"] = self.data[io.place : io.end]

    def read_entities(self, io):
        self.entities(io, self.document.entities)
        self.document.marks["entities"] = self.data[io.place :]
        self.read_groups(io)

    def entities(self, io, found):
        for _ in range(io.count(12)):
            start = io.place
            entity = Record(None)
            _entity(io, entity)
            entity.data = self.data[start : io.place]
            found.append(entity)

    def read_groups(self, io):
        # A part that was saved by itself ends before them.
        if self.data[io.place : io.place + 9] != GROUPS:
            return
        io.take(9 + 6)
        for _ in range(io.count(10)):
            group = Group(io.get("s"), io.get("H"), io.get("s"), [])
            group.handles = [io.get("Q") for _ in range(io.count(8))]
            self.document.groups.append(group)
