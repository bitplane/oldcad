"""The parts of a DESI-III binary export, as they're stored.

It's a row of records that are all as long. One with the name of the format starts each drawing, and then there are
12 for its settings and one for each object. Two more with the name end the file. Numbers have the low byte first,
and places are in millimetres on the paper, from the bottom left corner of the sheet.
"""

import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"DESI-III-BIN-V"
SIZES = {b"03": 170, b"05": 180, b"07": 180, b"08": 180}  # of a record, in each version
NEWEST = b"08"
OLD = b"03", b"05"  # where dimensions and the gaps beside texts are different
HEADERS = 12  # records

LINE, TEXT, SYMBOL, POLYGON, SIDE_POLYGON, ARC, SECTOR, SEGMENT = range(1, 9)
ELLIPSE, ELLIPSE_SECTOR, ELLIPSE_SEGMENT, RECTANGLE, TRIANGLE = range(9, 14)
LENGTH, COORDINATE, ARROW, ANGLE = range(14, 18)
DIMENSIONS = range(14, 23)
CURVE, MORE, AREA, AREA_END, CHAIN, CHAIN_END = range(23, 29)
ROUND = range(ARC, RECTANGLE)
FILLED = (*range(POLYGON, LENGTH), CURVE, AREA)  # the kinds that can have hatching. The rest have old numbers there

FULL = 0.05  # how much closer together than their width the lines of a solid fill are, in millimetres
LAYERS = 32
LAYER_NAME = 16
LETTERS = 80
IN_DIMENSION = 40
NAME, OLD_NAME = 20, 16  # letters for a drawing in the newest version and the others
IN_FIRST, IN_MORE = 8, 9  # points of a curve in each of its two records
MOST_POINTS = IN_FIRST + IN_MORE
MOST_DRAWINGS = 0xFFFF
ENCODING = "cp437"
POLISH = str.maketrans("╡╢╖╕├╞╟╨╤╥╙╘╒╓╫┘┌", "ĆćŁłÓŹźŚśĄąĘęŻżŃń")  # which has some of its lines' places
PATTERNS = 10  # that a drawing has itself
CUT = "The file is cut short"


def marker(version=NEWEST):
    """The record in front of a drawing, and twice at the end of a file."""
    return (MAGIC + version).ljust(SIZES[version], b"\0")


def decode(data):
    return data.replace(b"\0", b" ").decode(ENCODING).translate(POLISH).rstrip()


def encode(text):
    """The bytes of a text, or nothing if it has a letter that the program hasn't got."""
    if any(letter in text for letter in map(chr, POLISH)):
        return None
    try:
        return text.translate({new: old for old, new in POLISH.items()}).encode(ENCODING)
    except UnicodeEncodeError:
        return None


def _at(form, place):
    """A number or several of them at one place in a record."""
    packed = struct.Struct("<" + form)
    single = len(packed.unpack(bytes(packed.size))) == 1

    def get(self):
        found = packed.unpack_from(self.data, place)
        return found[0] if single else found

    get.form, get.place = form, place
    return property(get)


@dataclass(frozen=True)
class Element:
    """An object. What its numbers mean depends on its kind, and the ones that it doesn't need can be anything."""

    data: bytes

    mask = _at("I", 12)
    kind = _at("h", 16)
    width = _at("h", 18)  # the number of a pen, which is also its colour
    pattern = _at("h", 20)
    text_colour = _at("h", 22)
    text_size = _at("h", 24)
    zone = _at("h", 26)  # which side of its place a text is on
    angle = _at("f", 28)  # of a text
    font = _at("h", 32)
    hatch = _at("h", 34)  # its angle in degrees, and 1000 times its mode
    hatch_width = _at("h", 36)  # which isn't more than 0 if there's no hatching
    distance = _at("f", 38)
    shift = _at("f", 110)
    first = _at("2f", 110)
    second = _at("2f", 118)
    third = _at("2f", 126)
    box = _at("4f", 154)

    sides = turn = _at("f", 42)
    radius = across = _at("f", 46)
    start = up = _at("f", 50)
    sweep = _at("f", 54)
    ratio = _at("f", 58)
    mirrors = _at("2h", 102)  # -1 for upside down, and for left to right
    settings = _at("I", 106)  # of a dimension
    closed = _at("h", 126)
    count = _at("h", 128)
    steps = _at("h", 130)

    @property
    def layer(self):
        """The number of its layer, or None if it has none."""
        return (self.mask & -self.mask).bit_length() or None

    @property
    def text(self):
        return decode(self.data[42 : 42 + (LETTERS if self.kind == TEXT else IN_DIMENSION)])

    def name(self, version):
        """Which drawing a symbol is."""
        return decode(self.data[42 : 42 + (NAME if version == NEWEST else OLD_NAME)])

    @property
    def points(self):
        """The ones in this record of a curve. In the second record, the first of them comes last."""
        found = [struct.unpack_from("<2f", self.data, place) for place in range(42, 106, 8)]
        return [struct.unpack_from("<2f", self.data, 106), *found] if self.kind == MORE else found

    @property
    def hatched(self):
        return self.kind in FILLED and self.hatch_width > 0

    def linked(self, number, last):
        """The same in drawing 1, with the numbers of the records before and after it, which count from 1."""
        return Element(struct.pack("<3i", 1, number - 1, 0 if last else number + 1) + self.data[12:])


PLACES = {
    name: (value.fget.form, value.fget.place)
    for name, value in vars(Element).items()
    if hasattr(getattr(value, "fget", None), "form")
}


def element(kind, layer, pen, **values):
    """A new object. The rest of its values are the names of the ones above."""
    data = bytearray(SIZES[NEWEST])
    data[42:106] = b" " * 64
    struct.pack_into("<3iI3h", data, 0, 1, 0, 0, 1 << layer - 1, kind, pen, 1)
    for name, value in values.items():
        if isinstance(value, bytes):
            data[42 : 42 + len(value)] = value
        else:
            form, place = PLACES[name]
            struct.pack_into("<" + form, data, place, *(value if isinstance(value, tuple) else (value,)))
    return Element(bytes(data))


@dataclass(frozen=True)
class Header:
    """The settings of a drawing. The oldest version has most of them in other places."""

    data: bytes
    version: bytes = NEWEST

    first = _at("i", 34)
    last = _at("i", 38)
    count = _at("i", 42)
    scale = _at("f", 54)
    unit = _at("f", 58)  # in millimetres

    @property
    def old(self):
        return self.version == b"03"

    @property
    def name(self):
        """In version 8 it has the code of its project in front."""
        return decode(self.data[10 : 10 + (NAME if self.version == NEWEST else OLD_NAME)])

    @property
    def origin(self):
        return (0, 0) if self.old else struct.unpack_from("<2f", self.data, 46)

    @property
    def sheet(self):
        return struct.unpack_from("<2f", self.data, 66 if self.old else 70)

    @property
    def masks(self):
        """The layer that's active, those that can be picked, those that can only be seen, and those that are used."""
        return struct.unpack_from("<4I", self.data, 204 if self.old else 78)

    @property
    def layer_names(self):
        start = 314 if self.old else 190
        ends = range(start, start + LAYERS * LAYER_NAME, LAYER_NAME)
        return [decode(self.data[place : place + LAYER_NAME]).strip() for place in ends]


def header(name, project, size, scale, unit, origin):
    """The settings of a new drawing, whose objects and layers are still to come. A unit is its number and length."""
    data = bytearray(HEADERS * SIZES[NEWEST])
    data[0] = 1
    data[10:30] = name.ljust(NAME)
    struct.pack_into("<8f", data, 46, *origin, scale, unit[1], 1, 1, *size)
    data[188:1662] = struct.pack("<h", PATTERNS).ljust(1474)
    data[2132] = unit[0]
    data[2138:2154] = project.ljust(16)
    return Header(bytes(data))


@dataclass
class Sheet:
    """A drawing, and the record in front of it."""

    marker: bytes
    header: Header
    elements: list = field(default_factory=list)

    @classmethod
    def new(cls, header, elements, version=NEWEST):
        """A drawing whose objects are numbered from 1."""
        last = len(elements)
        elements = [found.linked(number, number == last) for number, found in enumerate(elements, 1)]
        data = bytearray(header.data)
        struct.pack_into("<3i", data, 34, min(last, 1), last, last)
        return cls(marker(version), replace(header, data=bytes(data)), elements)

    def to_bytes(self):
        return self.marker + self.header.data + b"".join(element.data for element in self.elements)


@dataclass
class Document:
    version: bytes = NEWEST
    sheets: list = field(default_factory=list)
    end: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a DESI-III drawing")
        document = cls(data[len(MAGIC) : len(MAGIC) + 2])
        document._read(data)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data):
        size = SIZES[self.version]
        place = self._read_sheets(data, size)
        self.end = data[place:]
        if not self.problem and (len(self.end) < 2 * size or not self.end.startswith(MAGIC, size)):
            self.problem = CUT

    def _read_sheets(self, data, size):
        """Reads as far as it can, and gives the place where that is."""
        place, sheet = 0, None
        while place + size <= len(data):
            record, after = data[place : place + size], place + size
            if record.startswith(MAGIC):
                if data[after : after + len(MAGIC)] == MAGIC:
                    break  # as two in a row are the end
                after += HEADERS * size
                if after > len(data):
                    break
                sheet = Sheet(record, Header(data[place + size : after], self.version))
                self.sheets.append(sheet)
            elif 0 < struct.unpack_from("<i", record)[0] <= MOST_DRAWINGS:  # its drawing's number in the database
                sheet.elements.append(Element(record))
            else:
                self.problem = "There's something that isn't an object"
                break
            place = after
        return place

    def to_bytes(self):
        return b"".join(sheet.to_bytes() for sheet in self.sheets) + self.end


def accepts(data):
    """Whether it says that it's one, in a version that's known."""
    return data.startswith(MAGIC) and data[len(MAGIC) : len(MAGIC) + 2] in SIZES
