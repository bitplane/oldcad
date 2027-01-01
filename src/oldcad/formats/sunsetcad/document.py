"""The parts of a SunsetCAD 1.00 drawing, as they're stored.

The file is the program's memory, written out one piece after another: the 64 layers, the records of what was drawn,
the groups, the strings, the fonts and the page. Records, groups and strings are kept in blocks, and before each kind
there's a table of its blocks. Numbers have their low byte first, and places are 4 byte floats. They're on the paper,
with y going up.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

LAYERS = 64
NAME = 16  # bytes in a layer's name, with a zero at the end
COLOURS, STYLES = 16, 5
HEADER = struct.Struct(f"<H{LAYERS}H{LAYERS}H{LAYERS}H{LAYERS * NAME}s{LAYERS}H")
ENTRY = struct.Struct("<6H")  # where a block was in memory, which means nothing now, how much is used, free, and locked
BLOCKS, FEW_BLOCKS = 100, 10  # that there can be of records, and of groups or strings
START = HEADER.size + 2 + BLOCKS * ENTRY.size  # of the first record
MOST_RECORDS = 1500  # that the program puts in a block
ROOM = 65535 // 42  # and that fit in one at all
LINE, CIRCLE, ARC, TEXT, WORDS, POINT = 1, 2, 3, 4, 5, 6
KINDS = LINE, CIRCLE, ARC, TEXT, WORDS, POINT
RECORD = struct.Struct("<H8f4H")  # kind, numbers, group, 1, style of a text, layer
LEFT, CENTRE, RIGHT, MIDDLE = 0x434F, 0x4351, 0x4353, 0x4355
BOLD, ITALIC, UNDERLINED, STRUCK, REVERSED = 1, 2, 4, 8, 16
GROUP = struct.Struct("<3H")  # the block that its members are listed in, the first of them, and how many
PAIR = struct.Struct("<2H")  # a block and a place in it, for a member of a group or a string
STRINGS = 2048  # bytes in a block of strings
FONTS, FONT = 10, 30
PAGE = struct.Struct("<4H7f")
MILLIMETRES, INCHES = 1, 2
LANDSCAPE, PORTRAIT = 1, 2
CUT = "The file is cut short"


@dataclass
class Header:
    """The layers, with a number in each list for every one of them."""

    current: int = 0
    shown: list = field(default_factory=lambda: [1] * LAYERS)
    protected: list = field(default_factory=lambda: [0] * LAYERS)
    colours: list = field(default_factory=lambda: [0] * LAYERS)
    names: list = field(default_factory=lambda: [usual_name(number) for number in range(LAYERS)])
    styles: list = field(default_factory=lambda: [0] * LAYERS)

    @classmethod
    def parse(cls, data):
        current, *flags, names, styles = _split(HEADER.unpack_from(data))
        return cls(current, *flags, [names[at : at + NAME] for at in range(0, len(names), NAME)], styles)

    def to_bytes(self):
        flags = *self.shown, *self.protected, *self.colours
        return HEADER.pack(self.current, *flags, b"".join(self.names), *self.styles)


def _split(values):
    lists = [list(values[1 + number * LAYERS : 1 + (number + 1) * LAYERS]) for number in range(3)]
    at = 1 + 3 * LAYERS
    return values[0], *lists, values[at], list(values[at + 1 :])


def stored_name(name):
    """A layer's name as it is in the file."""
    return name[: NAME - 1].ljust(NAME - 1) + b"\0"


def usual_name(number):
    return stored_name(b"Layer No. %d" % number)


@dataclass(frozen=True)
class Record:
    """Something that was drawn. Some of its bytes are whatever was in the program's memory."""

    data: bytes

    @classmethod
    def make(cls, kind, *numbers, group=0, style=0, layer=0, middle=None):
        """One with up to 8 numbers. A text has its alignment and not the last of those."""
        data = RECORD.pack(kind, *numbers, *(0.0 for _ in range(8 - len(numbers))), group, 1, style, layer)
        return cls(data if middle is None else data[:30] + PAIR.pack(0, middle) + data[34:])

    @property
    def kind(self):
        return self.data[0] | self.data[1] << 8

    @property
    def numbers(self):
        return RECORD.unpack(self.data)[1:9]

    @property
    def align(self):
        return PAIR.unpack_from(self.data, 30)[1]

    @property
    def group(self):
        return RECORD.unpack(self.data)[9]

    @property
    def style(self):
        return RECORD.unpack(self.data)[11]

    @property
    def layer(self):
        return RECORD.unpack(self.data)[12]

    def changed(self, group):
        """The same in another group."""
        return Record(self.data[:34] + struct.pack("<H", group) + self.data[36:])

    def with_string(self, number):
        """The same text settings with another string."""
        return Record(self.data[:22] + struct.pack("<f", number) + self.data[26:])


@dataclass
class Block:
    """Some of the records, members of groups or strings."""

    entry: tuple = (0, 0, 0, 0, 0, 0)
    items: list = field(default_factory=list)  # or bytes, for strings
    padding: bytes = b""


@dataclass
class Listed:
    """The groups or the strings: where each of them is, and the blocks that they're in."""

    count: int = 0
    places: list = field(default_factory=list)  # with room for more of them than there are
    blocks: list = field(default_factory=lambda: [Block()])
    spare: list = field(default_factory=lambda: [(0,) * 6] * (FEW_BLOCKS - 1))  # the table's other entries


@dataclass
class Fonts:
    names: list = field(default_factory=lambda: [bytes(FONT)] * FONTS)
    families: bytes = bytes(FONTS)  # as Windows has them
    sets: bytes = bytes(FONTS)  # and the numbers of their character sets
    count: int = 0

    def to_bytes(self):
        return b"".join([*self.names, self.families, self.sets, struct.pack("<H", self.count)])

    def face(self, number):
        return self.names[number].partition(b"\0")[0].decode("cp1252", "replace") if number < FONTS else ""


@dataclass
class Page:
    paper: int = 5
    border: int = 1
    turned: int = LANDSCAPE
    unit: int = MILLIMETRES
    scale: float = 1.0
    origin: tuple = (0.0, 0.0)  # where (0, 0) is on the paper
    view: tuple = (0.0, 297.0, 0.0, 210.0)  # the left, right, bottom and top of what was on the screen

    @classmethod
    def parse(cls, data):
        *start, scale, x, y, left, right, bottom, top = PAGE.unpack(data)
        return cls(*start, scale, (x, y), (left, right, bottom, top))

    def to_bytes(self):
        return PAGE.pack(self.paper, self.border, self.turned, self.unit, self.scale, *self.origin, *self.view)


@dataclass
class Document:
    header: Header = field(default_factory=Header)
    blocks: list = field(default_factory=lambda: [Block()])  # of records
    spare: list = field(default_factory=lambda: [(0,) * 6] * (BLOCKS - 1))
    groups: Listed = field(default_factory=Listed)
    strings: Listed = field(default_factory=Listed)
    fonts: Fonts = field(default_factory=Fonts)
    page: Page = field(default_factory=Page)
    rest: bytes = b""  # after everything, or from where it couldn't be read
    complete: int = 5  # how many of the five parts after the header there are
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        data = bytes(data)
        if not accepts(data):
            raise UnknownFormat("Not a SunsetCAD drawing")
        found = cls(Header.parse(data))
        _Reader(data, found).run()
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found

    @property
    def records(self):
        return [record for block in self.blocks for record in block.items]

    def string(self, number):
        """The bytes of one, or None if it isn't there."""
        if not 0 <= number < min(self.strings.count, len(self.strings.places)):
            return None
        block, start = self.strings.places[number]
        if block >= len(self.strings.blocks) or start >= len(self.strings.blocks[block].items):
            return None
        return bytes(self.strings.blocks[block].items[start:]).partition(b"\0")[0]

    def to_bytes(self):
        parts = [self.header.to_bytes(), _table(self.blocks, self.spare)]
        for block in self.blocks:
            parts += [*(record.data for record in block.items), block.padding]
        if self.complete > 1:
            parts.append(_listed(self.groups, GROUP))
            parts += [PAIR.pack(*member) for block in self.groups.blocks for member in block.items]
        if self.complete > 2:
            parts.append(_listed(self.strings, PAIR))
            parts += [block.items for block in self.strings.blocks]
        if self.complete > 3:
            parts.append(self.fonts.to_bytes())
        if self.complete > 4:
            parts.append(self.page.to_bytes())
        return b"".join([*parts, self.rest])


def _table(blocks, spare):
    entries = [*(block.entry for block in blocks), *spare]
    return struct.pack("<H", len(blocks) - 1) + b"".join(ENTRY.pack(*entry) for entry in entries)


def _listed(listed, form):
    places = b"".join(form.pack(*place) for place in listed.places)
    return PAIR.pack(listed.count, len(listed.places)) + places + _table(listed.blocks, listed.spare)


def padding(records):
    """How many more bytes than it needs a block of records has."""
    return 16 - records * RECORD.size % 16


class _Cut(Exception):
    pass


class _Reader:
    def __init__(self, data, document):
        self.data, self.document, self.place = data, document, HEADER.size

    def run(self):
        document = self.document
        parts = self.records, self.groups, self.strings, self.fonts, self.page
        for number, part in enumerate(parts):
            start = self.place
            try:
                part()
            except _Cut as problem:
                document.problem = str(problem)
                # A block of records that isn't whole has been read as far as it goes.
                self.place = self.place if number == 0 else start
                document.complete = max(1, number)
                break
        document.rest = self.data[self.place :]

    def take(self, size):
        if self.place + size > len(self.data):
            raise _Cut(CUT)
        self.place += size
        return self.data[self.place - size : self.place]

    def table(self, most):
        """The blocks, which are still empty, and the entries that aren't used."""
        last = int.from_bytes(self.take(2), "little")
        entries = list(ENTRY.iter_unpack(self.take(most * ENTRY.size)))
        if last >= most:
            raise _Cut("A table of blocks can't be right")
        return [Block(entry) for entry in entries[: last + 1]], entries[last + 1 :]

    def records(self):
        document = self.document
        document.blocks, document.spare = self.table(BLOCKS)
        for block in document.blocks:
            count = block.entry[3]
            there = min(count, (len(self.data) - self.place) // RECORD.size)
            block.items = [Record(self.take(RECORD.size)) for _ in range(there)]
            if there < count:
                raise _Cut(CUT)
            block.padding = self.take(padding(count))

    def listed(self, form):
        count, room = PAIR.unpack(self.take(PAIR.size))
        places = list(form.iter_unpack(self.take(room * form.size)))
        if count > room:
            raise _Cut("There are more groups or strings than there's room for")
        return Listed(count, places, *self.table(FEW_BLOCKS))

    def groups(self):
        groups = self.listed(GROUP)
        for block in groups.blocks:
            block.items = list(PAIR.iter_unpack(self.take(block.entry[3] * PAIR.size)))
        self.document.groups = groups

    def strings(self):
        strings = self.listed(PAIR)
        for block in strings.blocks:
            block.items = self.take(block.entry[3])
        self.document.strings = strings

    def fonts(self):
        names = [self.take(FONT) for _ in range(FONTS)]
        self.document.fonts = Fonts(names, self.take(FONTS), self.take(FONTS), int.from_bytes(self.take(2), "little"))

    def page(self):
        self.document.page = Page.parse(self.take(PAGE.size))


def accepts(data):
    """Whether it's one, from its layers. Nothing in the file says so, but there's a lot that has to be right."""
    if len(data) < START:
        return False
    header = Header.parse(data)
    lists = (header.shown, 2), (header.protected, 2), (header.colours, COLOURS), (header.styles, STYLES)
    if header.current >= LAYERS or any(value >= most for values, most in lists for value in values):
        return False
    if not all(name[-1] == 0 and min(name.partition(b"\0")[0], default=32) >= 32 for name in header.names):
        return False
    last, *entries = struct.unpack_from(f"<{1 + BLOCKS * 6}H", data, HEADER.size)
    # An empty file, or one of zeros, could be anything.
    return (
        last < BLOCKS
        and all(count <= ROOM for count in entries[3::6])
        and any(name.strip(b" \0") for name in header.names)
    )
