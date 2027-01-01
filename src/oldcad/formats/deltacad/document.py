"""The parts of a DeltaCad 2.4 file, as they're stored.

A drawing has a header with its settings, then lists of its layers, of the regions to print and of its
fonts, and then a record for each object. The groups come last, each with a record that has its name and
then the ones that are in it. A symbol library has a list of names, and a whole drawing for each. Numbers
have their low byte first, and there are 10000 to a unit.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"MCB\x02\x04"
LIBRARY = b"Sym"
STEPS = 10000  # to a drawing unit, or to a degree
HEADER = 241  # bytes before the layers
LAYER = 17  # its number and its name
REGION = 75  # which part of the drawing to print, and how
FONT = 64
MOST_LAYERS = 256
FURTHEST = 2**31 - 1

POINT, LINE, ELLIPSE, RECTANGLE, TEXT, DIMENSION = range(6)
ARC, TURNED_ELLIPSE, ELLIPTICAL_ARC, POLYGON = 9, 10, 11, 12
SPLINE, DEFINITION, GROUP = 14, 15, 16
START = struct.Struct("<6B5i")
NAMED = struct.Struct("<BI32s")
# The numbers after the start of each record.
NUMBERS = {
    kind: struct.Struct(f"<{form}")
    for kind, form in {
        POINT: "",
        LINE: "",
        ELLIPSE: "",
        RECTANGLE: "",
        TEXT: "I10i",
        DIMENSION: "I12i",
        ARC: "9id",
        TURNED_ELLIPSE: "3i2d",
        ELLIPTICAL_ARC: "9i3d",
        POLYGON: "I",
        SPLINE: "I",
        GROUP: "I2id2i",
    }.items()
}


@dataclass
class Record:
    """One object. What `numbers` means depends on its kind."""

    kind: int
    pattern: int  # of its line, or which sort of dimension it is
    weight: int
    subtype: int  # for a line, which way it goes and its arrowheads
    colour: int
    layer: int
    size: int  # the longer side of its box
    box: tuple  # its left, top, right and bottom
    numbers: tuple = ()
    points: list = field(default_factory=list)
    text: bytes = b""

    def to_bytes(self):
        start = self.kind, self.pattern, self.weight, self.subtype, self.colour, self.layer, self.size
        found = START.pack(*start, *self.box) + NUMBERS[self.kind].pack(*self.numbers)
        values = [value for point in self.points for value in point]
        return found + struct.pack(f"<{len(values)}i", *values) + self.text


@dataclass
class Group:
    """What a record of the group kind puts in the drawing."""

    number: int
    name: bytes  # with whatever was in memory after it
    records: list = field(default_factory=list)

    def to_bytes(self):
        start = NAMED.pack(DEFINITION, self.number, self.name)
        return start + b"".join(record.to_bytes() for record in self.records)


@dataclass
class Font:
    """A font's name, and its own sizes: of its letters, and how far they go above and below a line."""

    size: int
    above: int
    below: int  # less than 0
    gap: int  # between two lines
    weight: int  # 400, or 700 if it's bold
    italic: int
    letters: int
    kind: int
    name: bytes

    FORM = struct.Struct("<8i32s")

    @classmethod
    def parse(cls, data):
        return cls(*cls.FORM.unpack(data))

    def to_bytes(self):
        values = self.size, self.above, self.below, self.gap, self.weight, self.italic, self.letters, self.kind
        return self.FORM.pack(*values, self.name)


@dataclass
class Settings:
    """What the header says about a drawing. The lengths are in inches on paper."""

    scale: float = 1  # how many units there are to an inch on paper
    middle: tuple = (0, 0)  # of what's seen when it's opened, in steps
    view: float = 0  # how many times smaller it is then, or 0 to show all of it
    thickness: tuple = (0.005, 0.01, 0.02)  # of thin, normal and thick lines
    # The dash and the gap of each line pattern: phantom, centre, hidden, cutting and stitch.
    styles: tuple = ((0.125, 0.0626), (0.125, 0.0625), (0.125, 0.03125), (0.25, 0.0625), (0.0625, 0.0625))
    gap: float = 0.1  # in a break line
    zigzag: float = 0.25  # 3/4 of how wide the break is
    long: tuple = (0.25, 1.5)  # the least and the most that the long dashes of a line can be
    arrow: float = 0.1875  # how long an arrowhead is
    memory: int = 0
    ratio: float = 3  # how many times longer it is than wide
    before: float = 0.0625  # from a point that's measured to the line that goes up from it
    after: float = 0.125  # how far that line goes past the arrowhead
    space: float = 0.0625  # round the text of a dimension
    leader: float = 0.1875  # the level part of a line that goes to a text
    outside: float = 0.375  # the line of an arrow that points in from the outside
    zooms: int = 1  # texts and arrowheads get bigger with everything else on the screen
    layer: int = 0  # the one to draw on
    shown: bytes = b"\x01".ljust(32, b"\0")  # a bit for each layer

    FORM = struct.Struct("<5sd2id17d2id7i32s")

    @classmethod
    def parse(cls, header):
        _, scale, x, y, view, *sizes, arrow, memory, ratio, b, a, s, le, o, zooms, layer, shown = cls.FORM.unpack(
            header
        )
        if not all(map(math.isfinite, (scale, view, ratio, *sizes))) or scale <= 0:
            raise FormatError("One of the settings isn't a number that it could be")
        styles = tuple(zip(sizes[3:13:2], sizes[4:13:2], strict=True))
        lengths = (length / STEPS for length in (b, a, s, le, o))
        found = scale, (x, y), view, tuple(sizes[:3]), styles, *sizes[13:15], tuple(sizes[15:])
        return cls(*found, arrow / STEPS, memory, ratio, *lengths, zooms, layer, shown)

    def to_bytes(self):
        styles = [length for style in self.styles for length in style]
        sizes = *self.thickness, *styles, self.gap, self.zigzag, *self.long
        lengths = self.before, self.after, self.space, self.leader, self.outside
        lengths = [round(length * STEPS) for length in lengths]
        start = MAGIC, self.scale, *self.middle, self.view, *sizes, round(self.arrow * STEPS), self.memory, self.ratio
        return self.FORM.pack(*start, *lengths, self.zooms, self.layer, self.shown)

    def shows(self, layer):
        return bool(self.shown[layer // 8] >> layer % 8 & 1)


@dataclass
class Document:
    header: bytes
    layers: list = field(default_factory=list)  # pairs of a number and a name
    region: int = 0  # the one to print
    regions: list = field(default_factory=list)
    fonts: list = field(default_factory=list)
    records: list = field(default_factory=list)
    groups: list = field(default_factory=list)
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False, counted=False):
        """One that's in a library says how many records it has."""
        if not _is_drawing(data):
            raise UnknownFormat("Not a DeltaCad 2.4 drawing")
        document = cls(data[:HEADER])
        try:
            document._read(_Bytes(data, HEADER), counted)
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data, counted):
        for _ in range(data.count(MOST_LAYERS)):
            self.layers.append(data.unpack("<B16s"))
        (self.region,) = data.unpack("<I")
        for _ in range(data.count(MOST_LAYERS)):
            self.regions.append(data.take(REGION))
        for _ in range(data.count(len(data.whole) // FONT)):
            self.fonts.append(Font.parse(data.take(FONT)))
        count = data.unpack("<I")[0] if counted else None
        records, found = self.records, 0
        while not data.done:
            found += 1
            if data.whole[data.place] == DEFINITION:
                _, number, name = NAMED.unpack(data.take(NAMED.size))
                records = []
                self.groups.append(Group(number, name, records))
            else:
                records.append(data.record())
        if count not in (None, found):
            raise FormatError("There aren't as many objects as the file says")

    @property
    def settings(self):
        return Settings.parse(self.header)

    def to_bytes(self, counted=False):
        found = [self.header, struct.pack("<I", len(self.layers))]
        found += [struct.pack("<B16s", *layer) for layer in self.layers]
        found += [struct.pack("<2I", self.region, len(self.regions)), *self.regions]
        found += [struct.pack("<I", len(self.fonts)), *(font.to_bytes() for font in self.fonts)]
        if counted:
            count = len(self.records) + sum(1 + len(group.records) for group in self.groups)
            found.append(struct.pack("<I", count))
        return b"".join(found + [part.to_bytes() for part in (*self.records, *self.groups)])


@dataclass
class Symbol:
    section: bytes
    name: bytes
    base: tuple  # the point that it's put in place by
    box: tuple  # its left, top, right and bottom
    document: Document

    @property
    def label(self):
        return self.section + b"\t" + self.name + b"\0"

    def to_bytes(self):
        found = struct.pack("<6i", *self.base, *self.box) + self.document.to_bytes(counted=True)
        return struct.pack("<I", len(found)) + found


@dataclass
class Library:
    symbols: list = field(default_factory=list)  # in the order of the list at the start
    order: list = field(default_factory=list)  # their places in that, in the order that their drawings are in
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not _is_library(data):
            raise UnknownFormat("Not a DeltaCad symbol library")
        library = cls()
        try:
            library._read(_Bytes(data, len(LIBRARY)), tolerant)
        except FormatError as error:
            library.problem = library.problem or str(error)
        if library.problem and not tolerant:
            raise FormatError(library.problem)
        return library

    def _read(self, data, tolerant):
        listed = []
        for _ in range(data.count(len(data.whole) // 8)):
            size, place = data.unpack("<2I")
            section, tab, name = data.take(size).partition(b"\t")
            if not tab or not name.endswith(b"\0"):
                raise FormatError("The names of the symbols are damaged")
            listed.append((place, section, name[:-1]))
        order = sorted(range(len(listed)), key=lambda number: listed[number][0])
        for number in order:
            if listed[number][0] != data.place:
                raise FormatError("The symbols aren't where they should be")
            (size,) = data.unpack("<I")
            # The last one can be cut short.
            whole = data.whole[data.place : data.place + size]
            data.place += size
            if len(whole) < 24:
                raise FormatError("The file is cut short")
            base, box = struct.unpack_from("<2i", whole), struct.unpack_from("<4i", whole, 8)
            document = Document.parse(whole[24:], tolerant, counted=True)
            self.problem = self.problem or document.problem
            self.order.append(number)
            self.symbols.append(Symbol(*listed[number][1:], base, box, document))
        if not data.done:
            raise FormatError("There's more in the file than there should be")
        # They were read in the order that they're stored in.
        self.symbols = [self.symbols[self.order.index(number)] for number in range(len(self.order))]

    def to_bytes(self):
        place = len(LIBRARY) + 4 + sum(8 + len(symbol.label) for symbol in self.symbols)
        parts = [symbol.to_bytes() for symbol in self.symbols]
        places = {}
        for number in self.order:
            places[number] = place
            place += len(parts[number])
        found = [LIBRARY, struct.pack("<I", len(self.symbols))]
        for number, symbol in enumerate(self.symbols):
            found += [struct.pack("<2I", len(symbol.label), places[number]), symbol.label]
        return b"".join(found + [parts[number] for number in self.order])


class _Bytes:
    """Takes a file apart from its start."""

    def __init__(self, whole, place=0):
        self.whole, self.place = whole, place

    @property
    def done(self):
        return self.place == len(self.whole)

    def take(self, size):
        found = self.whole[self.place : self.place + size]
        if len(found) < size:
            raise FormatError("The file is cut short")
        self.place += size
        return found

    def unpack(self, form):
        return struct.unpack(form, self.take(struct.calcsize(form)))

    def count(self, most):
        (found,) = self.unpack("<I")
        if found > most:
            raise FormatError("A list in the file is too long")
        return found

    def record(self):
        kind, *start, size, left, top, right, bottom = START.unpack(self.take(START.size))
        if kind not in NUMBERS:
            raise FormatError("There's a kind of object that oldcad doesn't know")
        numbers = NUMBERS[kind].unpack(self.take(NUMBERS[kind].size))
        record = Record(kind, *start, size, (left, top, right, bottom), numbers)
        if kind in (POLYGON, SPLINE):
            count = numbers[0] if kind == POLYGON else 1 + 3 * numbers[0]
            record.points = list(struct.iter_unpack("<2i", self.take(8 * count)))
        elif kind in (TEXT, DIMENSION):
            record.text = self.take(numbers[0])
        return record


def _is_drawing(data):
    if not data.startswith(MAGIC) or len(data) < HEADER + 4:
        return False
    return 1 <= int.from_bytes(data[HEADER : HEADER + 4], "little") <= MOST_LAYERS


def _is_library(data):
    if not data.startswith(LIBRARY) or len(data) < 15:
        return False
    count, size, place = struct.unpack_from("<3I", data, len(LIBRARY))
    label = data[15 : 15 + size]
    return count > 0 and place >= 15 + size and label.count(b"\t") == 1 and label.find(b"\0") == size - 1


def accepts(data):
    """Whether it could be one, from the start of it."""
    return _is_drawing(data) or _is_library(data)


def parse(data, tolerant=False):
    """A drawing or a library, whichever it is."""
    return (Library if _is_library(data) else Document).parse(data, tolerant)
