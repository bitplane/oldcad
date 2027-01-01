"""The parts of a Technobox CAD4 file, as they're stored.

A drawing and a library of symbols are the same kind of file. It starts with the sheet, the pens and the line
types, and how many there are of everything in the tables that follow: fonts, the program's settings, and layers.
Then there's a small picture, and a record for each element to the end of the file. The records of what's in a
group come after the group's own.

Numbers have their low byte first. Places and sizes are in millimetres, with y going up, and angles in degrees.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEAD = 1102  # bytes before the tables
SIZE = 4  # where it says how many bytes there are before the records
VERSION, VERSIONS = 12, range(4000, 5000)  # 4000 or 4010. The program won't open anything without it
SCALE = 14  # how many times larger things are on paper
SHEET = 22  # its left, bottom, width and height, as they'd be without the scale
PATTERNS = 86
WIDTHS = 310  # of the pens, in 1/100 mm
COLOURS = 342  # of the paper and then the pens
FONTS = 922  # how many there are
VIEW = 924  # the left, bottom, right and top of what's on the screen
COUNTS = struct.Struct("<5H")  # how many numbers, switches, variables, texts and layers there are
COUNTS_AT = 1054
PENS, LINE_TYPES, PATTERN = 16, 7, 16
PREVIEW = 8192  # bytes in the small picture, which has 256 rows of 256 dots
FONT, NUMBER, SWITCH, VARIABLE, WORDS, LAYER = 54, 8, 2, 30, 532, 58
GONE = 0xFFFF  # the number of a layer or font that was deleted
VISIBLE, ACTIVE, LOCKED = 2, 4, 8
HIDDEN = 1
SIZES = 82, 83, 84  # which of the numbers are the width, height and scale of the sheet again
UNIT = 27  # which of the numbers says how many millimetres there are to the unit

MARK, LINE, ARC, ELLIPSE, HATCH, TEXT, DIMENSION, SYMBOL = 1, 2, 3, 4, 10, 12, 13, 20
GROUPS = HATCH, DIMENSION, SYMBOL
RECORD = struct.Struct("<BBHBxHH4dI")
OPTIONS = 0x100  # is in every record of a drawing. In a library its high byte is the number of the symbol
LEFT, CENTRE, RIGHT = 1, 2, 4  # in the high half of a text's flags
UNDERLINED, BOLD = 1, 2  # and in the low half
LEAN_AT, LEAN = (
    48,
    struct.Struct("<HBB"),
)  # the angle of its letters, its flags and its font, which is one more than its number
WORDS_AT = 52  # where the letters of a text start in its body
NAME_AT, NAME = 36, 14  # the name of a symbol
ARROW, PLACED = 1, 0x100  # kinds of mark
FURTHEST = 1e12
DEEPEST = 20
# How many numbers there are at the start of each body, and the least bytes that it can have.
NUMBERS = {LINE: 4, ARC: 5, ELLIPSE: 7, TEXT: 6}
LEAST = {MARK: 42, LINE: 32, ARC: 40, ELLIPSE: 56, HATCH: 36, TEXT: 53, DIMENSION: 36, SYMBOL: 37}


@dataclass
class Record:
    """One element. What's in its body depends on its kind."""

    kind: int
    look: int  # its pen and line type. For a dimension it's what it measures
    layer: int
    box: tuple  # the left, bottom, right and top
    number: int
    body: bytes
    state: int = 1  # 2 if it was made last
    options: int = OPTIONS
    members: list = field(default_factory=list)  # in a group

    @property
    def pen(self):
        return self.look >> 3

    @property
    def line_type(self):
        return self.look & 7

    def numbers(self):
        if self.kind == MARK:
            return struct.unpack_from("<5d", self.body, 2)
        return struct.unpack_from(f"<{NUMBERS.get(self.kind, 0)}d", self.body)

    @property
    def mark(self):
        return struct.unpack_from("<H", self.body)[0]

    @property
    def text(self):
        return cut(self.body[WORDS_AT:])

    @property
    def name(self):
        return cut(self.body[NAME_AT : NAME_AT + NAME])

    @property
    def sound(self):
        """Whether its numbers could be right."""
        return len(self.body) >= LEAST.get(self.kind, 0) and all(abs(value) <= FURTHEST for value in self.numbers())

    def to_bytes(self):
        inner = b"".join(member.to_bytes() for member in self.members)
        body = struct.pack("<I", len(inner)) + self.body[4:] if self.kind in GROUPS else self.body
        size = RECORD.size + len(body)
        start = RECORD.pack(self.kind, self.state, size, self.look, self.options, self.layer, *self.box, self.number)
        return start + body + inner


@dataclass
class Row:
    """A font or a layer in its table."""

    number: int
    flags: int
    data: bytes

    @property
    def name(self):
        return cut(self.data[18:] if len(self.data) == FONT - 4 else self.data[:32])

    def to_bytes(self):
        return struct.pack("<2H", self.number, self.flags) + self.data


def cut(data):
    """Text up to the 0 that ends it, as whatever's after that was left from something else."""
    return data.partition(b"\0")[0]


@dataclass
class Document:
    head: bytes
    fonts: list = field(default_factory=list)
    numbers: list = field(default_factory=list)
    switches: bytes = b""
    variables: list = field(default_factory=list)
    words: list = field(default_factory=list)  # texts, each with its name after it
    layers: list = field(default_factory=list)
    preview: bytes = b"\xff" * PREVIEW
    records: list = field(default_factory=list)
    problem: str = ""

    def __post_init__(self):
        (self.scale,) = struct.unpack_from("<d", self.head, SCALE)
        *self.corner, width, height = struct.unpack_from("<4d", self.head, SHEET)
        self.sheet = width, height
        self.widths = struct.unpack_from(f"<{PENS}H", self.head, WIDTHS)
        self.colours = struct.unpack_from(f"<{PENS + 1}I", self.head, COLOURS)
        every = struct.unpack_from(f"<{LINE_TYPES * PATTERN}H", self.head, PATTERNS)
        rows = [every[start : start + PATTERN] for start in range(0, len(every), PATTERN)]
        self.patterns = [row[: row.index(0)] if 0 in row else row for row in rows]

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Technobox CAD4 file")
        size, counts = _size(data), _counts(data)
        tables, place = [], HEAD
        for count, length in zip(counts, (FONT, NUMBER, SWITCH, VARIABLE, WORDS, LAYER), strict=True):
            tables.append([data[start : start + length] for start in range(place, place + count * length, length)])
            place += count * length
        fonts, numbers, switches, variables, words, layers = tables
        problem = ""
        if len(data) < size:
            problem = "The file is cut short"
            fonts, layers = ([row for row in rows if len(row) == len(rows[0]) >= 54] for rows in (fonts, layers))
            numbers = [row for row in numbers if len(row) == NUMBER]
        document = cls(
            data[:HEAD],
            [_row(row) for row in fonts],
            [struct.unpack("<d", row)[0] for row in numbers],
            b"".join(switches),
            variables,
            words,
            [_row(row) for row in layers],
            data[place:size],
            problem=problem,
        )
        if not problem:
            document.records, document.problem = _records(data, size)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        tables = [
            *(font.to_bytes() for font in self.fonts),
            struct.pack(f"<{len(self.numbers)}d", *self.numbers),
            self.switches,
            *self.variables,
            *self.words,
            *(layer.to_bytes() for layer in self.layers),
            self.preview,
        ]
        tables = b"".join(tables)
        head = bytearray(self.head)
        struct.pack_into("<I", head, SIZE, HEAD + len(tables))
        struct.pack_into("<H", head, FONTS, len(self.fonts))
        counts = map(len, (self.numbers, self.switches[::2], self.variables, self.words, self.layers))
        COUNTS.pack_into(head, COUNTS_AT, *counts)
        return b"".join((head, tables, *(record.to_bytes() for record in self.records)))


def _row(data):
    return Row(*struct.unpack_from("<2H", data), data[4:])


def _size(data):
    return struct.unpack_from("<I", data, SIZE)[0]


def _counts(data):
    return *struct.unpack_from("<H", data, FONTS), *COUNTS.unpack_from(data, COUNTS_AT)


def _records(data, place):
    """Every record from a place to the end, with the ones in groups inside those, and what went wrong."""
    found = []
    open_groups = [(found, len(data))]
    while place < len(data):
        while place == open_groups[-1][1]:
            open_groups.pop()
        members, end = open_groups[-1]
        if place + RECORD.size > len(data):
            return found, "The file is cut short"
        kind, state, size, look, options, layer, *box, number = RECORD.unpack_from(data, place)
        if place + size > len(data):
            return found, "The file is cut short"
        if size < RECORD.size or place + size > end:
            return found, "The size of an element is wrong"
        record = Record(kind, look, layer, tuple(box), number, data[place + RECORD.size : place + size], state, options)
        if not record.sound:
            return found, "There's a number that can't be right"
        place += size
        members.append(record)
        if kind in GROUPS:
            inner = place + struct.unpack_from("<I", record.body)[0]
            if inner > min(end, len(data)):
                return found, "The file is cut short" if end == len(data) else "The size of a group is wrong"
            if len(open_groups) > DEEPEST:
                return found, "There are too many groups inside each other"
            if inner > place:
                open_groups.append((record.members, inner))
    return found, ""


def accepts(data):
    """Whether it's one of these. The sizes of all its tables have to add up to the one that it gives."""
    if len(data) < HEAD:
        return False
    fonts, numbers, switches, variables, words, layers = _counts(data)
    tables = fonts * FONT + numbers * NUMBER + switches * SWITCH + variables * VARIABLE + words * WORDS + layers * LAYER
    version, scale = struct.unpack_from("<Hd", data, VERSION)
    *corner, width, height = struct.unpack_from("<4d", data, SHEET)
    return (
        _size(data) == HEAD + tables + PREVIEW
        and version in VERSIONS
        and layers > 0
        and 0 < scale < FURTHEST
        and all(0 < length < FURTHEST for length in (width, height))
        and all(abs(place) < FURTHEST for place in corner)
    )
