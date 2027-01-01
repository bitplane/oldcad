"""The parts of an OCAD 6 map, as they're stored.

An object only has its points and the number of a symbol, and the symbols say how everything looks. Those are in the
file too, and so are the colours, in the order that they're printed: the first is on top of all the others.

Places are in hundredths of a millimetre on paper, from the middle and up. So is every size.
"""

import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"\xad\x0c"
VERSION = 6
HEAD, COLOUR, INKS = 72, 72, 18504  # how long the head and a colour are, and where the printing inks start
SETTINGS = 19272
SETTINGS_SIZE = 1080
MOST_COLOURS = 256
BLOCK = 256  # entries in each block of an index
ENTRY, OBJECT, SYMBOL = 24, 32, 348  # the sizes of an entry for an object, and of the heads of objects and symbols
POINT, LINE, AREA, TEXT, RECTANGLE = range(1, 6)  # kinds of symbols, and of objects, where the last is a text in a box
ENTRY_FORM = struct.Struct("<4iIHh")
NO_SYMBOL = -1
HIDDEN = 2
# What's marked on a point.
FIRST_HANDLE, SECOND_HANDLE, NO_LEFT, CORNER, HOLE, NO_RIGHT, DASH = 1, 2, 4, 16, 32, 64, 128
STROKE, FILLING, CIRCLE, DOT = range(1, 5)  # the parts of a symbol
FLAT, ROUND, POINTED = range(3)  # the ends of a line
LEFT, MIDDLE, RIGHT, JUSTIFIED = range(4)
SCALE = 24  # where that is in the settings
ZOOM = 924
FURTHEST = (1 << 23) - 1  # hundredths of a millimetre
MOST_POINTS = 32767
MOST_BYTES = 65535  # in an object
ENCODING = "cp1252"


@dataclass(frozen=True)
class Colour:
    """A row of the table."""

    data: bytes

    @property
    def number(self):
        return struct.unpack_from("<H", self.data)[0]

    @property
    def inks(self):
        """Its cyan, magenta, yellow and black, up to 1."""
        return tuple(min(part, 200) / 200 for part in self.data[4:8])

    @property
    def name(self):
        return _string(self.data, 8, 31)


@dataclass(frozen=True)
class Part:
    """A line, an area, a circle or a dot in a symbol."""

    kind: int
    marks: int
    colour: int
    width: int
    diameter: int
    points: tuple

    @property
    def round(self):
        return bool(self.marks & 1)


@dataclass(frozen=True)
class Font:
    """How a text looks."""

    name: str
    colour: int
    size: int  # in tenths of a point
    weight: int
    italic: bool
    letters: int = 0  # the space between them, in percent of an m
    words: int = 100  # and between words, in percent of the usual
    align: int = LEFT

    @property
    def bold(self):
        return self.weight > 400


@dataclass(frozen=True)
class Symbol:
    data: bytes

    def _numbers(self, place, form):
        return struct.unpack_from("<" + form, self.data, place)

    @property
    def number(self):
        return self._numbers(2, "h")[0]

    @property
    def kind(self):
        return self._numbers(4, "h")[0]

    @property
    def words_on_line(self):
        """Whether it's a text that goes along a line."""
        return self.kind == LINE and self.data[6] == 1

    @property
    def extent(self):
        return self._numbers(8, "h")[0]

    @property
    def hidden(self):
        return bool(self.data[11] & HIDDEN)

    @property
    def name(self):
        return _string(self.data, 52, 31)

    @property
    def line(self):
        """Everything about a line, by name."""
        found = dict(zip(LINE_NAMES, self._numbers(348, "38h"), strict=True))
        return found

    @property
    def area(self):
        return dict(zip(AREA_NAMES, self._numbers(348, "16h"), strict=True))

    @property
    def parts(self):
        """The parts of a point or an area. A line has five lists, one for each place where it has some."""
        if self.kind == POINT:
            return _parts(self.data, 352, self._numbers(348, "H")[0])
        if self.kind == AREA:
            return _parts(self.data, 380, self._numbers(378, "H")[0])
        found, place = [], 424
        for size in self._numbers(412, "5H"):
            found.append(_parts(self.data, place, size))
            place += 8 * size
        return found

    @property
    def font(self):
        name = _string(self.data, 348, 31)
        colour, size, weight, italic, _, letters, words, align = self._numbers(380, "3hBB3h")
        return Font(name, colour, size, weight, bool(italic), letters, words, align)

    @property
    def second(self):
        """The font that's behind the first and how far to the right and up it is, or None."""
        place = 394 if self.words_on_line else 542
        if not self._numbers(place, "h")[0]:
            return None
        colour, size, weight, italic, x, y = self._numbers(place + 34, "6h")
        return replace(
            self.font,
            name=_string(self.data, place + 2, 31),
            colour=colour,
            size=size,
            weight=weight,
            italic=bool(italic),
        ), (x, y)

    @property
    def paragraphs(self):
        """The distance of the lines in percent, what's added after a paragraph, and how far in its lines start."""
        return self._numbers(394, "4h")

    @property
    def tabs(self):
        count = max(0, min(32, self._numbers(402, "h")[0]))
        return self._numbers(404, "32i")[:count]

    @property
    def underline(self):
        """The colour, width and distance of a line below each paragraph, or None."""
        there, *line = self._numbers(532, "4h")
        return line if there else None

    @property
    def frame(self):
        """The colour and width of a rectangle, the radius of its corners and its grid, with the size of its cells."""
        return self._numbers(348, "3hH2h")

    @property
    def unnumbered(self):
        """How many cells at the end have no number, and what's in those."""
        return self._numbers(364, "h")[0], _string(self.data, 366, 3)


LINE_NAMES = [
    "colour",
    "width",
    "ends",
    "from_start",
    "to_end",
    "main",
    "end",
    "gap",
    "second_gap",
    "end_gap",
    "least",
    "symbols",
    "apart",
    "double",
    "filled",
    "fill",
    "left",
    "right",
    "double_width",
    "left_width",
    "right_width",
    "dash",
    "dash_gap",
    "spare1",
    "spare2",
    "spare3",
    "shrinks",
    "last",
    "spare4",
    "frame_colour",
    "frame_width",
    "frame_ends",
    "main_size",
    "second_size",
    "corner_size",
    "start_size",
    "end_size",
    "spare5",
]
AREA_NAMES = [
    "spare1",
    "filled",
    "fill",
    "hatched",
    "hatch_colour",
    "hatch_width",
    "clear",
    "angle",
    "crossing",
    "spare2",
    "pattern",
    "wide",
    "high",
    "turn",
    "spare3",
    "size",
]


@dataclass(frozen=True)
class Item:
    """An object. The box round it is only in the index."""

    data: bytes
    box: tuple = (0, 0, 0, 0)

    def _number(self, place):
        return struct.unpack_from("<h", self.data, place)[0]

    @property
    def symbol(self):
        return self._number(0)

    @property
    def kind(self):
        return self.data[2]

    @property
    def angle(self):
        """Tenths of a degree."""
        return self._number(8)

    @property
    def points(self):
        return _points(self.data, OBJECT, self._count)

    @property
    def _count(self):
        return struct.unpack_from("<H", self.data, 4)[0]

    @property
    def text(self):
        words = self.data[OBJECT + 8 * self._count :].split(b"\0")[0]
        return words.decode(ENCODING, "replace").replace("\r\n", "\n") if self._number(6) else ""

    @property
    def layer_name(self):
        """Of something from a DXF file."""
        return _string(self.data, 16, 15) if self.data[16] <= 15 and self.symbol == NO_SYMBOL else ""

    @classmethod
    def made(cls, symbol, kind, points, angle=0, text=None, box=(0, 0, 0, 0)):
        words = b"" if text is None else text.replace("\n", "\r\n").encode(ENCODING, "replace") + b"\0"
        words = words.ljust(-(-len(words) // 8) * 8, b"\0")
        head = struct.pack("<hBBHHh", symbol, kind, 0, len(points), len(words) // 8, angle).ljust(OBJECT, b"\0")
        return cls(head + packed(points) + words, box)


@dataclass
class Document:
    head: bytes
    colours: list
    settings: bytes = b""
    information: bytes = b""
    symbols: list = field(default_factory=list)
    items: list = field(default_factory=list)
    inks: bytes = b"\0" * (SETTINGS - INKS)
    problem: str = ""
    original: bytes = field(default=b"", repr=False)  # the file, if it's still the same

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not an OCAD 6 map")
        if len(data) < SETTINGS:
            raise FormatError("The file is cut short")
        reader = _Reader(data)
        count = min(struct.unpack_from("<H", data, 48)[0], MOST_COLOURS)
        colours = [Colour(data[place : place + COLOUR]) for place in range(HEAD, HEAD + COLOUR * count, COLOUR)]
        first_symbol, first_item, at, size, text, text_size = struct.unpack_from("<6I", data, 8)
        symbols = reader.symbols(first_symbol)
        items = reader.items(first_item)
        if at + size > len(data) or text + text_size > len(data):
            reader.problem = reader.problem or "The file is cut short"
        if reader.problem and not tolerant:
            raise FormatError(reader.problem)
        settings, information = data[at : at + size], data[text : text + text_size]
        return cls(
            data[:HEAD], colours, settings, information, symbols, items, data[INKS:SETTINGS], reader.problem, data
        )

    @property
    def scale(self):
        """How many times smaller the map is than what it's of."""
        if len(self.settings) < SCALE + 8:
            return 0
        found = struct.unpack_from("<d", self.settings, SCALE)[0]
        return found if 0.001 <= found <= 1e9 else 0

    def to_bytes(self):
        if self.original:
            return self.original
        place = SETTINGS
        found = [self.inks, self.settings]
        text_place = place + len(self.settings) if self.information else 0
        found.append(self.information)
        place += len(self.settings) + len(self.information)
        symbols, places = b"", []
        for symbol in self.symbols:
            places.append(place + len(symbols))
            symbols += symbol.data
        place += len(symbols)
        blocks = _blocks(place, [struct.pack("<I", at) for at in places], 4)
        first_symbol = place if places else 0
        found += [symbols, blocks]
        place += len(blocks)
        # The index has a fixed size, so where the objects go is known before it's made.
        size = -(-len(self.items) // BLOCK) * (4 + BLOCK * ENTRY)
        at, entries = place + size, []
        for item in self.items:
            box = (value << 8 for value in item.box)
            entries.append(ENTRY_FORM.pack(*box, at, len(item.data), item.symbol))
            at += len(item.data)
        found.append(_blocks(place, entries, ENTRY))
        found += [item.data for item in self.items]
        head = bytearray(self.head)
        struct.pack_into("<6I", head, 8, first_symbol, place if entries else 0, SETTINGS, len(self.settings), text_place,
                         len(self.information))  # fmt: skip
        struct.pack_into("<H", head, 48, len(self.colours))
        colours = b"".join(colour.data for colour in self.colours).ljust(INKS - HEAD, b"\0")
        return b"".join((bytes(head), colours, *found))


class _Reader:
    def __init__(self, data):
        self.data, self.problem = data, ""

    def blocks(self, place, size):
        """Every entry of an index that's in blocks which each say where the next one is."""
        seen = set()
        while place:
            end = place + 4 + BLOCK * size
            if place in seen or end > len(self.data):
                self.problem = self.problem or "The file is cut short"
                return
            seen.add(place)
            for at in range(place + 4, end, size):
                yield self.data[at : at + size]
            place = struct.unpack_from("<I", self.data, place)[0]

    def symbols(self, place):
        found = []
        for entry in self.blocks(place, 4):
            at = struct.unpack("<I", entry)[0]
            if not at:
                continue
            size = struct.unpack_from("<H", self.data, at)[0] if at + 2 <= len(self.data) else 0
            symbol = Symbol(self.data[at : at + size])
            if len(symbol.data) != size or not _is_sound(symbol):
                self.problem = self.problem or "A symbol in it is damaged"
                continue
            found.append(symbol)
        return found

    def items(self, place):
        found = []
        for entry in self.blocks(place, ENTRY):
            *box, at, size, symbol = ENTRY_FORM.unpack(entry)
            if not symbol or not at:
                continue  # it was deleted
            data = self.data[at : at + size]
            points, words = struct.unpack_from("<2H", data, 4) if len(data) >= OBJECT else (0, 0)
            long = OBJECT + 8 * (points + words)
            if len(data) != size or not points or long > len(self.data) - at:
                self.problem = self.problem or "An object in it is damaged"
                continue
            found.append(Item(self.data[at : at + long], tuple(value >> 8 for value in box)))
        return found


def _is_sound(symbol):
    """Whether everything that a symbol says it has is there."""
    sizes = {
        POINT: 352,
        LINE: 440 if len(symbol.data) > 6 and symbol.data[6] == 1 else 424,
        AREA: 380,
        TEXT: 588,
        RECTANGLE: 416,
    }
    if len(symbol.data) < 6 or len(symbol.data) < sizes.get(symbol.kind, 1 << 20):
        return False
    try:
        if symbol.kind in (POINT, LINE, AREA) and not symbol.words_on_line:
            _ = symbol.parts
    except (struct.error, ValueError):
        return False
    return True


def _blocks(place, entries, size):
    """An index as blocks, of which the first is at a place."""
    found, whole = [], 4 + BLOCK * size
    for start in range(0, len(entries), BLOCK):
        place += whole
        rest = b"".join(entries[start : start + BLOCK]).ljust(BLOCK * size, b"\0")
        found.append(struct.pack("<I", place if start + BLOCK < len(entries) else 0) + rest)
    return b"".join(found)


def _string(data, place, most):
    """A text with its length in front of it."""
    size = min(data[place], most)
    return data[place + 1 : place + 1 + size].split(b"\0")[0].decode(ENCODING, "replace")


def string(text, size):
    """The same the other way round, in a space of some bytes."""
    data = text.encode(ENCODING, "replace")[: size - 1]
    return (bytes((len(data),)) + data).ljust(size, b"\0")


def _points(data, place, count):
    values = struct.unpack_from(f"<{2 * count}i", data, place)
    return [(x >> 8, y >> 8, x & 15 | (y & 15) << 4) for x, y in zip(values[::2], values[1::2], strict=True)]


def packed(points):
    """Points with their marks, as the file has them."""
    for x, y, _ in points:
        if abs(x) > FURTHEST or abs(y) > FURTHEST:
            raise FormatError("Something is too far away for an OCAD map")
    return b"".join(struct.pack("<2i", x << 8 | marks & 15, y << 8 | marks >> 4) for x, y, marks in points)


def _parts(data, place, size):
    found, end = [], place + 8 * size
    if end > len(data):
        raise ValueError("The symbol is cut short")
    while place < end:
        kind, marks, colour, width, diameter, count = struct.unpack_from("<3H2hH", data, place)
        if place + 16 + 8 * count > end:
            raise ValueError("The symbol is cut short")
        found.append(Part(kind, marks, colour, width, diameter, tuple(_points(data, place + 16, count))))
        place += 16 + 8 * count
    return found


def part_bytes(part):
    head = struct.pack("<3H2hHi", part.kind, part.marks, part.colour, part.width, part.diameter, len(part.points), 0)
    return head + packed(part.points)


def accepts(data):
    """Whether it's one of these."""
    if data[:2] != MAGIC or len(data) < HEAD:
        return False
    kind, version = struct.unpack_from("<2H", data, 2)
    count = struct.unpack_from("<H", data, 48)[0]
    return kind == 0 and version == VERSION and count <= MOST_COLOURS
