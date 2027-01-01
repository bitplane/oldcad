"""The parts of an MTcad file, as they're stored.

There's a header, a small picture and the names of the layers if the header says so, and then
records of 27 bytes. A line or a circle is one record. A text has more after it, which say how
it's written and what it says. Copies of a group, linked files and pictures are texts of
another kind. Numbers have their low byte first, and letters are in Shift JIS.
"""

import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.mtcad import tables
from oldcad.shared.beside import nothing

VERSION = 5
NAMED, PICTURED = 1, 2  # bits of the second byte
HEAD, PICTURE, NAMES = 1024, 4998, 6528  # bytes
LAYERS, LISTS, NAME = 256, 32, 19  # NAME is bytes, with a 0 at the end
STATE = LAYERS // 8

# Places in the header.
COMMENT, COMMENT_SIZE = 2, 40
CURRENT = struct.Struct("<3BH")  # colour, line type, layer and group
CURRENTLY, SHOWN, LOCKED, NOT_SNAPPED = 42, 47, 79, 111
WINDOW = struct.Struct("<4i")
SEEN, SCALE, UNIT, DECIMALS, SHEET = 143, 159, 163, 164, 165
DIMENSIONS = 166
OVERLAY = struct.Struct("<19s2B2i")
OVERLAYS, MOST_OVERLAYS = 181, 8

# Places in the block with the names of the layers.
SWITCHES = LAYERS * NAME
MEMBERS = SWITCHES + LISTS
LIST_NAMES = MEMBERS + LISTS * STATE

SIZE = 27
RECORD = struct.Struct("<B5i3BHB")
LINE, CIRCLE, TEXT, MORE = range(4)
# The gap, how many letters there are, the base point, the font, the kind, the width, the height and the lines.
WRITING = struct.Struct("<xiH3B2iH")
LETTERS, COPY, DRAWING, FILE, BITMAP = range(5)  # the kinds
COPIED = struct.Struct("<xH3i")  # the group, its first record and how far away the copy is
FILE_LINES = struct.Struct("<xiHB")  # the gap between lines, the letters in one and how far a tab goes
CODES = 13  # letters in a record
CODE = struct.Struct(f"<x{CODES}H")
DEGREE = 1000000
BASE, DOWNWARDS = 0x0F, 0x10  # bits of the base point
LEFT_TOP = 2
MOST_LETTERS = 65535
SHIFT_JIS = "cp932"


@dataclass
class Item:
    """A record, with the ones that go with it."""

    kind: int
    values: tuple  # five numbers
    colour: int = 7
    style: int = 0
    layer: int = 0
    group: int = 0
    deleted: int = 0
    more: tuple = ()  # whole records, as bytes

    @classmethod
    def parse(cls, data):
        kind, *values, colour, style, layer, group, deleted = RECORD.unpack(data)
        return cls(kind, tuple(values), colour, style, layer, group, deleted)

    @classmethod
    def writing(cls, values, text, writing, **look):
        """A text, or something else that has one."""
        codes = codes_of(text)
        gap, base, font, kind, size, lines = writing
        first = WRITING.pack(gap, len(codes), base, font, kind, *size, lines)
        rows = [codes[start : start + CODES] for start in range(0, max(1, len(codes)), CODES)]
        more = (first, *(CODE.pack(*row, *[0] * (CODES - len(row))) for row in rows))
        return cls(TEXT, values, more=tuple(bytes([MORE]) + part[1:].ljust(SIZE - 1, b"\0") for part in more), **look)

    def to_bytes(self):
        look = self.colour, self.style, self.layer, self.group, self.deleted
        return RECORD.pack(self.kind, *self.values, *look) + b"".join(self.more)

    @property
    def records(self):
        return 1 + len(self.more)

    @property
    def about(self):
        """How a text is written: its gap, letters, base point, font and kind, then a width, a height and its lines."""
        if not self.more:
            raise FormatError("A text doesn't say what it says")
        return WRITING.unpack_from(self.more[0])

    @property
    def copied(self):
        """The group that this is a copy of, the number of its first record and how far away the copy is."""
        if len(self.more) < 2:
            raise FormatError("A copy doesn't say what it's a copy of")
        return COPIED.unpack_from(self.more[1])

    @property
    def lines(self):
        """How a linked text file is written: the gap between lines, the letters in one and how far a tab goes."""
        if len(self.more) < 2:
            raise FormatError("A linked text doesn't say how it's written")
        return FILE_LINES.unpack_from(self.more[1])

    @property
    def text(self):
        """What it says, or the name of the file that's linked."""
        about = self.about
        start = 2 if about[4] == FILE else 1
        codes = [code for part in self.more[start:] for code in CODE.unpack(part)][: about[1]]
        if len(codes) < about[1]:
            raise FormatError("A text is shorter than it says")
        letters = b"".join(code.to_bytes(2 if code > 255 else 1, "big") for code in codes)
        return letters.decode(SHIFT_JIS, "replace")

    def at_top_left(self):
        """The same with its base point at the left top."""
        base = self.about[2] & ~BASE | LEFT_TOP
        return replace(self, more=(self.more[0][:7] + bytes([base]) + self.more[0][8:], *self.more[1:]))


@dataclass
class Overlay:
    """Another drawing that's shown with this one."""

    name: str
    shown: int
    snaps: int
    place: tuple


@dataclass
class Document:
    head: bytes = b""
    picture: bytes = b""
    names: bytes = b""
    items: list = field(default_factory=list)
    rest: bytes = b""  # of a record that's cut short
    problem: str = ""
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the files that it's linked to

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not an MTcad 2 drawing")
        blocks, place = [], 0
        for size in (HEAD, PICTURE * bool(data[1] & PICTURED), NAMES * bool(data[1] & NAMED)):
            blocks.append(bytes(data[place : place + size]))
            place += size
        new = cls(*blocks)
        if len(data) < place:
            new.problem = "The file is cut short"
        more = []
        for start in range(place, len(data) - SIZE + 1, SIZE):
            record = bytes(data[start : start + SIZE])
            if record[0] == MORE and new.items and new.items[-1].kind == TEXT:
                more.append(record)
                continue
            if more:
                new.items[-1].more, more = tuple(more), []
            new.items.append(Item.parse(record))
        if more:
            new.items[-1].more = tuple(more)
        if left := max(0, len(data) - place) % SIZE:
            new.rest = bytes(data[-left:])
            new.problem = "The file is cut short"
        if new.problem and not tolerant:
            raise FormatError(new.problem)
        return new

    def to_bytes(self):
        return b"".join((self.head, self.picture, self.names, *(item.to_bytes() for item in self.items), self.rest))

    def bits(self, place):
        """The layers that have a bit in the header."""
        return _bits(self.head[place : place + STATE])

    def shown(self, layer):
        return bool(self.head[SHOWN + layer // 8] >> layer % 8 & 1)

    @property
    def comment(self):
        return _name(self.head, COMMENT, COMMENT_SIZE)

    @property
    def scale(self):
        """How many times smaller it is on paper."""
        (scale,) = struct.unpack_from("<i", self.head, SCALE)
        return -1 / scale if scale < 0 else scale or 1

    @property
    def unit(self):
        """The unit, and how many of it a step of the numbers is."""
        name, size = tables.unit_of(self.head[UNIT])
        return name, size / 10 ** self.head[DECIMALS]

    @property
    def sheet(self):
        """The name and size of the paper in millimetres, or None if the number isn't known."""
        number = self.head[SHEET]
        if number & 0x0F >= len(tables.SHEETS):
            return None
        name, size = tables.SHEETS[number & 0x0F]
        return name, size[::-1] if number & tables.UPRIGHT else size

    @property
    def overlays(self):
        found = (OVERLAY.unpack_from(self.head, OVERLAYS + place * OVERLAY.size) for place in range(MOST_OVERLAYS))
        return [Overlay(_name(name, 0, NAME), *look, (x, y)) for name, *look, x, y in found if name[0]]

    def layer_name(self, number):
        return _name(self.names, number * NAME, NAME)

    @property
    def layer_lists(self):
        """The groups of layers, each with its number, its name and the layers in it."""
        found = []
        if len(self.names) == NAMES:
            for number in range(LISTS):
                name = _name(self.names, LIST_NAMES + number * NAME, NAME)
                start = MEMBERS + number * STATE
                layers = _bits(self.names[start : start + STATE])
                if name or layers:
                    found.append((number, name, layers))
        return found


def _bits(data):
    return [place * 8 + bit for place, byte in enumerate(data) for bit in range(8) if byte >> bit & 1]


def _name(data, start, size):
    return data[start : start + size].partition(b"\0")[0].decode(SHIFT_JIS, "replace")


def codes_of(text):
    """The numbers of its letters, as they're stored."""
    return [int.from_bytes(letter.encode(SHIFT_JIS, "replace"), "big") for letter in text]


def accepts(data):
    """Whether it's one, from its header and its first records. Nothing in the file says so outright."""
    if len(data) < HEAD or data[0] != VERSION or data[1] > (NAMED | PICTURED):
        return False
    left, low, right, high = WINDOW.unpack_from(data, SEEN)
    if data[UNIT] > max(tables.UNITS) or data[DECIMALS] > tables.FINEST or left >= right or low >= high:
        return False
    if max(data[SHEET] & 0x0F, data[SHEET] >> 4 & 7) >= len(tables.SHEETS):
        return False
    if data[1] & PICTURED and not b"BM".startswith(bytes(data[HEAD : HEAD + 2])):
        return False
    start = HEAD + PICTURE * bool(data[1] & PICTURED) + NAMES * bool(data[1] & NAMED)
    records = range(start, min(len(data) - SIZE + 1, start + 100 * SIZE), SIZE)
    kinds = [data[place] for place in records]
    if kinds and kinds[0] == MORE or any(kind > MORE for kind in kinds):
        return False
    return all(
        0 < data[place + 21] < tables.COLOURS for place, kind in zip(records, kinds, strict=True) if kind != MORE
    )
