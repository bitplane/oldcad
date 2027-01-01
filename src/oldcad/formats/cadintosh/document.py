"""The parts of a CADintosh file, for the Macintosh, as they're stored.

There are two kinds of file. A drawing has its settings, the names of all 1024 layers and some lists, and then
a record for everything in it, one kind after another. What's in a symbol is among the rest, with the symbol's
number in place of a group's. A library has a list of its symbols, and each of those has its own few records.

Numbers have their high byte first. Places and lengths are in millimetres on paper, with y going up, and each
record has the scale to get the real size with. Angles are in degrees. Whatever was in memory is in the gaps.
"""

import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared import macfile
from oldcad.shared.macfile import MacFile

MARK = bytes.fromhex("00000010")
OLDER, NEWER = 0x0252, 0x0350  # versions of the format. CADintosh 6 has the newer one
VERSIONS = OLDER, NEWER
STARTS = tuple(MARK + struct.pack(">H", version) for version in VERSIONS)
LIBRARY_MARK = b"\x01\x02\x03\xff"
MAC_TYPE, LIBRARY_TYPE, CREATOR = b"FZEI", b"Fsym", b"Fcad"

NUMBER, SCALE_NAME = 0x18, 0x248  # texts in the settings
SHOWN = 0xF44  # a bit for each layer, the first one highest, and how many bytes that is before it
SETTINGS = 0x27C8  # bytes
LAYERS = 1024
VARIABLE, VIEW, PRINT_AREA = 256, 176, 242  # the lengths of the records in the three lists
VIEW_SHOWN, VIEW_BOX = 20, 144  # which layers a view has, and its left, bottom, right and top
MIDDLE = 124  # bytes between the lists and the counts, and what they are in every newer drawing. It won't open without
MIDDLE_BYTES = bytes.fromhex(
    "4cdf18084e7591c8343cffce60ee28572054508c2203610000184a426be8204160da00000000000000000000000000004e56"
    "ffe048e71f002d41fff02d7c00000001ffec42aeffe82d6cfff8ffe42d6cfffcffe061ffffffd05a6b0000d22d48fffc2478"
    "1ff4242a00045342262efffc4483c4832d42fff400000020"
)
ENTRY, LIBRARY_SYMBOLS = 26, 1024  # bytes in the list of a library, and how many of them
LIBRARY_START = len(LIBRARY_MARK) + ENTRY * LIBRARY_SYMBOLS  # of the first symbol
LIBRARY_VERSION = b"\xff\xff"
ENTRY_END = b"\x02\x01"
FURTHEST = 1e12

LINE, ARC, TEXT, DIMENSION, COPY, CURVE, SYMBOL, HATCH = "line", "arc", "text", "dimension", "copy", "curve", "symbol", "hatch"  # fmt: skip
COUNTED = LINE, ARC, TEXT, DIMENSION, COPY, CURVE, SYMBOL, HATCH  # in the order of the counts
STORED = LINE, ARC, TEXT, DIMENSION, COPY, CURVE, HATCH, SYMBOL  # and of the records
IN_LIBRARY = LINE, ARC, TEXT, DIMENSION, CURVE, HATCH

SIZES = {LINE: 64, ARC: 70, TEXT: 180, DIMENSION: 190, COPY: 120, CURVE: 78, HATCH: 80, SYMBOL: 62}  # that all have
SYMBOL_NAME, LONGEST_NAME = 32, 19  # where that is, and how many letters it can have
USUAL_FLAGS = 0x6000  # of a dimension
JUNK = {TEXT: ("arrow", "box", "stretch"), DIMENSION: ("box", "third")}  # numbers that can be left from anything
ROUND = 0xFFFF  # in place of how many sides an edge has
BOX = 0x08  # in the flags of a text
FIRST_SYMBOL = 0xFFFF  # and the next ones count down
LOWEST_SYMBOL = 0x8000

# Where each number is in a record, and what it is.
FIELDS = {
    LINE: {"group": (0, "H"), "ends": (2, "H"), "layer": (4, "H"), "pen": (6, "H"), "style": (8, "H"),
           "points": (10, "4d"), "scale": (42, "d"), "colour": (52, "3H"), "width": (58, "H")},
    ARC: {"group": (0, "H"), "layer": (2, "H"), "pen": (4, "H"), "style": (6, "H"), "centre": (8, "2d"),
          "radius": (24, "d"), "angles": (32, "2d"), "scale": (48, "d"), "colour": (58, "3H"), "width": (64, "H")},
    TEXT: {"group": (0, "H"), "layer": (2, "H"), "pen": (4, "H"), "point": (8, "H"), "flags": (10, "H"),
           "position": (12, "2d"), "arrow": (28, "2d"), "angle": (44, "d"), "slant": (52, "d"), "height": (68, "d"),
           "stretch": (76, "d"), "font": (84, "H"), "box": (86, "8d"), "scale": (150, "d"), "colour": (168, "3H"),
           "width": (174, "H")},
    DIMENSION: {"group": (0, "H"), "layer": (2, "H"), "pen": (4, "H"), "first": (6, "2d"), "second": (22, "2d"),
                "third": (38, "2d"), "radius": (54, "d"), "box": (62, "8d"), "places": (126, "H"), "kind": (128, "H"),
                "height": (152, "d"), "scale": (168, "d"), "flags": (176, "H"), "colour": (178, "3H"),
                "width": (184, "H")},
    COPY: {"group": (0, "H"), "layer": (2, "H"), "symbol": (4, "H"), "position": (6, "2d"), "angle": (22, "d"),
           "across": (30, "d"), "box": (38, "8d"), "scale": (102, "d"), "up": (112, "d")},
    CURVE: {"group": (0, "H"), "layer": (2, "H"), "pen": (4, "H"), "style": (6, "H"), "kind": (10, "H"),
            "sizes": (18, "3d"), "count": (42, "H"), "scale": (56, "d"), "colour": (66, "3H"), "width": (72, "H")},
    HATCH: {"group": (0, "H"), "layer": (2, "H"), "pen": (4, "H"), "angle": (6, "d"), "spacing": (14, "d"),
            "kind": (22, "H"), "box": (24, "4d"), "count": (56, "H"), "scale": (58, "d"), "colour": (68, "3H"),
            "width": (74, "H")},
    SYMBOL: {"box": (0, "4d"), "symbol": (52, "H"), "scale": (54, "d")},
}  # fmt: skip


@dataclass
class Record:
    """One thing in a file. Its numbers have names, and whatever can be of any length is after them."""

    kind: str
    data: bytes

    @classmethod
    def new(cls, kind, tail=b"", /, **values):
        return cls(kind, bytes(SIZES[kind]) + tail).changed(**values)

    def get(self, name):
        place, layout = FIELDS[self.kind][name]
        found = struct.unpack_from(">" + layout, self.data, place)
        return found if len(found) > 1 else found[0]

    def changed(self, **values):
        """The same with other numbers."""
        data = bytearray(self.data)
        for name, value in values.items():
            place, layout = FIELDS[self.kind][name]
            struct.pack_into(">" + layout, data, place, *(value if isinstance(value, (tuple, list)) else (value,)))
        return Record(self.kind, bytes(data))

    @property
    def tail(self):
        return self.data[SIZES[self.kind] :]

    @property
    def text(self):
        """The letters of a text or a dimension, or the name of a symbol."""
        start = SYMBOL_NAME if self.kind == SYMBOL else SIZES[self.kind]
        size, start = self.data[start], start + 1
        if self.kind == TEXT and self.boxed:
            size, start = struct.unpack_from(">I", self.data, start - 1)[0], start + 3
        return self.data[start : start + size]

    @property
    def boxed(self):
        """Whether a text has a box, where it can have several lines and styles."""
        return bool(self.get("flags") & BOX)

    @property
    def points(self):
        """The corners of a curve."""
        values = struct.unpack(f">{len(self.tail) // 8}d", self.tail)
        return list(zip(values[::2], values[1::2], strict=True))

    @property
    def contours(self):
        """The edges of a hatch. Each is the corners, with the first again at the end, or the centre and two radii."""
        found, place = [], SIZES[HATCH]
        while place < len(self.data):
            size, many = contour_size(self.data, place)
            values = struct.unpack_from(f">{size // 8}d", self.data, place + 2)
            found.append(list(zip(values[::2], values[1::2], strict=True)) if many else values)
            place += size
        return found

    @property
    def sound(self):
        """Whether its numbers could be right."""
        real = [layout for layout in FIELDS[self.kind].values() if layout[1].endswith("d")]
        skipped = [FIELDS[self.kind][name] for name in JUNK.get(self.kind, ())]
        values = [
            value
            for place, layout in real
            if (place, layout) not in skipped
            for value in struct.unpack_from(">" + layout, self.data, place)
        ]
        if self.kind == CURVE:
            values += [value for point in self.points for value in point]
        if self.kind == HATCH:
            values += [
                value
                for edge in self.contours
                for part in edge
                for value in (part if isinstance(part, tuple) else (part,))
            ]
        return all(abs(value) <= FURTHEST for value in values)


def contour_size(data, place):
    """How many bytes an edge of a hatch has, and whether those are corners."""
    count = struct.unpack_from(">H", data, place)[0]
    return (2 + 32, False) if count == ROUND else (2 + 16 * (count + 1), True)


@dataclass
class Symbol:
    """What a library has for one of its symbols."""

    record: Record
    records: list = field(default_factory=list)
    entry: bytes = b""  # in the list of them


@dataclass
class Document:
    settings: bytes = b""  # which only a drawing has
    sets: bytes = b""  # of pens and other choices
    filters: bytes = b""  # that show some of the layers
    names: list = field(default_factory=list)  # of the layers
    variables: list = field(default_factory=list)
    views: list = field(default_factory=list)
    print_areas: list = field(default_factory=list)
    middle: bytes = b""
    records: list = field(default_factory=list)  # each kind in turn
    end: bytes = b""
    symbols: list | None = None  # of a library
    file: MacFile = field(default_factory=lambda: MacFile(b""))
    problem: str = ""

    @classmethod
    def parse(cls, content, tolerant=False):
        file = MacFile.parse(content, (MAC_TYPE, LIBRARY_TYPE))
        reader = _Reader(file.data)
        document = cls(file=file)
        if file.data.startswith(LIBRARY_MARK):
            document.symbols = []
            read = reader.library
        elif file.data.startswith(STARTS):
            read = reader.drawing
        else:
            raise UnknownFormat("Not a drawing from CADintosh")
        try:
            read(document)
        except FormatError as error:
            if not tolerant or not (document.settings or document.symbols):
                raise
            document.problem = str(error)
        return document

    @property
    def version(self):
        return struct.unpack_from(">H", self.settings, len(MARK))[0]

    def of(self, kind):
        return [record for record in self.records if record.kind == kind]

    @property
    def shown(self):
        """The numbers of the layers that can be seen."""
        return {number for number in range(LAYERS) if self.settings[SHOWN + number // 8] << number % 8 & 0x80}

    @property
    def scale(self):
        """What the drawing's scale is written as, such as "1:10"."""
        return string_at(self.settings, SCALE_NAME).decode("mac_roman")

    def to_bytes(self):
        data = self._library() if self.symbols is not None else self._drawing()
        return replace(self.file, data=data).to_bytes()

    def _drawing(self):
        names = b"".join(bytes([len(name)]) + name for name in self.names)
        found = [self.settings]
        found += [struct.pack(">I", len(block)) + block for block in (self.sets, self.filters, names)]
        found += [
            struct.pack(">H", len(rows)) + b"".join(rows) for rows in (self.variables, self.views, self.print_areas)
        ]
        found.append(self.middle)
        found.append(struct.pack(">8I", *(len(self.of(kind)) for kind in COUNTED)))
        found += [record.data for kind in STORED for record in self.of(kind)]
        return b"".join(found) + self.end

    def _library(self):
        """A library's list has where each symbol starts, and that comes after all of the list."""
        entries, found, place = [], [], LIBRARY_START
        for symbol in self.symbols:
            entries.append(symbol.entry[:20] + struct.pack(">I", place) + symbol.entry[24:])
            data = symbol.record.data + LIBRARY_VERSION
            for kind in IN_LIBRARY:
                records = [record.data for record in symbol.records if record.kind == kind]
                data += struct.pack(">H", len(records)) + b"".join(records)
            found.append(data)
            place += len(data)
        entries.append(bytes(ENTRY * (LIBRARY_SYMBOLS - len(entries))))
        return b"".join([LIBRARY_MARK, *entries, *found]) + self.end


def string_at(data, place):
    return data[place + 1 : place + 1 + data[place]]


class _Reader:
    """Takes a file apart from its start."""

    def __init__(self, data):
        self.data = data
        self.place = 0
        self.old = False  # texts have nothing after their letters

    def take(self, size):
        found = self.data[self.place : self.place + size]
        if len(found) < size:
            raise FormatError("The file is cut short")
        self.place += size
        return found

    def number(self, layout="H"):
        return struct.unpack(">" + layout, self.take(struct.calcsize(layout)))[0]

    def ahead(self, layout, place):
        """A number that's further on in the file."""
        size = struct.calcsize(layout)
        if place + size > len(self.data):
            raise FormatError("The file is cut short")
        return struct.unpack_from(">" + layout, self.data, place)[0]

    def drawing(self, document):
        document.settings = self.take(SETTINGS)
        self.old = document.version < NEWER
        document.sets, document.filters = self.take(self.number("I")), self.take(self.number("I"))
        names = self.take(self.number("I"))
        while names and len(document.names) < LAYERS:
            document.names.append(string_at(names, 0))
            names = names[1 + names[0] :]
        if names or len(document.names) < LAYERS:
            raise FormatError("The names of the layers are damaged")
        for rows, size in ((document.variables, VARIABLE), (document.views, VIEW), (document.print_areas, PRINT_AREA)):
            rows += [self.take(size) for _ in range(self.number())]
        document.middle = self.take(MIDDLE)
        counts = dict(zip(COUNTED, struct.unpack(">8I", self.take(32)), strict=True))
        for kind in STORED:
            for _ in range(counts[kind]):
                document.records.append(self.record(kind))
        document.end = self.data[self.place :]

    def library(self, document):
        self.take(len(LIBRARY_MARK))
        entries = [entry for entry in (self.take(ENTRY) for _ in range(LIBRARY_SYMBOLS)) if entry[0]]
        starts = [struct.unpack_from(">I", entry, 20)[0] for entry in entries]
        for entry, start in zip(entries, starts, strict=True):
            for self.old in (False, True):
                self.place = start
                try:
                    symbol = self.symbol(entry)
                except FormatError:
                    if self.old:
                        raise
                    continue
                if self.old or self.place in (*starts, len(self.data)):
                    break
            document.symbols.append(symbol)
        document.end = self.data[self.place :]

    def symbol(self, entry):
        symbol = Symbol(self.record(SYMBOL), entry=entry)
        if self.take(2) != LIBRARY_VERSION:
            raise FormatError("There's a symbol that oldcad can't read")
        for kind in IN_LIBRARY:
            symbol.records += [self.record(kind) for _ in range(self.number())]
        return symbol

    def record(self, kind):
        start, size = self.place, SIZES[kind]
        if kind == TEXT:
            size = self.text_size()
        elif kind == DIMENSION:
            size += 1 + self.ahead("B", start + size)
        elif kind == CURVE:
            size += 16 * self.ahead("H", start + FIELDS[CURVE]["count"][0])
        elif kind == HATCH:
            edges = (self.ahead("H", start + FIELDS[HATCH]["count"][0]) + 2) & 0xFFFF
            for _ in range(edges):
                self.ahead("H", start + size)
                size += contour_size(self.data, start + size)[0]
                if start + size > len(self.data):
                    break
        found = Record(kind, self.take(size))
        if not found.sound:
            raise FormatError("There's a number that can't be right")
        return found

    def text_size(self):
        size = SIZES[TEXT]
        if self.ahead("H", self.place + FIELDS[TEXT]["flags"][0]) & BOX:
            size += 4 + self.ahead("I", self.place + size)
        else:
            size += 1 + self.ahead("B", self.place + size)
        return size if self.old else size + 8 + self.ahead("I", self.place + size + 4)


def accepts(content):
    """Whether it could be one. Less than what comes before its layers isn't enough to say."""
    if content.startswith(LIBRARY_MARK):
        return len(content) <= macfile.HEADER or _is_library(content)
    if not macfile.accepts(content, (MAC_TYPE, LIBRARY_TYPE), (*STARTS, LIBRARY_MARK)):
        return False
    if macfile.START < len(content) <= macfile.HEADER and not content.startswith(STARTS):
        return False  # only a name, and a whole file is more than that
    data = MacFile.parse(content, (MAC_TYPE, LIBRARY_TYPE)).data if len(content) > macfile.HEADER else content
    if data.startswith(LIBRARY_MARK):
        return _is_library(data)
    return len(data) >= SHOWN and struct.unpack_from(">I", data, SHOWN - 4)[0] == LAYERS // 8


def _is_library(data):
    """Whether the first symbol in the list of a library is where that says."""
    if len(data) < LIBRARY_START:
        return False
    start = struct.unpack_from(">I", data, len(LIBRARY_MARK) + 20)[0]
    return not data[len(LIBRARY_MARK)] or LIBRARY_START <= start < len(data)
