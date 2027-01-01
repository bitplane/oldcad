"""The parts of ARCADE's files, as they're stored.

A layer is a file of records. A drawing has no shapes in it, only the names of its layers and of its files of symbols.
Each symbol in one of those is a group of the same kinds of record that a layer has.

Everything is in words of 16 bits with the high byte first, and lengths are in words too. Places are in 50ths of a
millimetre from the top left of the sheet, with y going down.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

DRAWING, LAYER, LIBRARY = "drawing", "layer", "library"
LAYERS, SLOTS = 6, 3  # how many layers a drawing can have, and files of symbols
LAYER_HEAD = struct.Struct(">IH8s2H6s")
LAYER_SIGN = b"ACB 2.0\0"
LIBRARY_HEAD = struct.Struct(">IH8s2H8sH12s")
LIBRARY_SIGN = b"ACS 2.0\0"
SYMBOL_HEAD = struct.Struct(">H4h2Hf16s2hH")
LAYER_SUM, LIBRARY_SUM = 2202, 21  # what the two words after the sign come to. They're never the same two
LINK = struct.Struct(">60s20s")  # a folder and the name of a file
SETTINGS = struct.Struct(">6H4H2sH2HH8s2s9I4s")
DRAWING_SIZE = (LAYERS + SLOTS) * LINK.size + SETTINGS.size
MOST = 1 << 24  # bytes in a layer, which is far more than an Atari has room for
NAME = 16  # bytes for the name of a symbol, and a zero ends a shorter one

LINE, BOX, ARC, POLYGON, TEXT, GROUP = 1, 2, 3, 4, 5, 10
START = 6  # words in any record before what its kind decides: how many it has, its box and its kind
LOOK = 9  # words in a shape before its places
TEXT_HEAD = 13  # words in a text before its letters
GROUP_SIZE = 12  # words in a group's own record
LEAST = {LINE: 4, BOX: 4, ARC: 6, POLYGON: 4}  # words of places


@dataclass
class Record:
    """One thing. A text has its letters apart, with the zeros behind them."""

    kind: int
    box: tuple  # its left, top, right and bottom
    values: tuple
    letters: bytes = b""

    @property
    def words(self):
        return START + len(self.values) + len(self.letters) // 2 + 1

    def to_bytes(self):
        size = struct.pack(">H", self.words)
        return size + struct.pack(f">{5 + len(self.values)}h", *self.box, self.kind, *self.values) + self.letters + size

    @property
    def known(self):
        if self.kind == TEXT:
            return len(self.values) == TEXT_HEAD
        if self.kind == GROUP:
            return self.words == GROUP_SIZE
        return self.kind in LEAST and len(self.values) >= LOOK + LEAST[self.kind]

    @property
    def text(self):
        return self.letters.partition(b"\0")[0]

    @property
    def inside(self):
        """How many words there are in a group, with its own record."""
        return self.values[1] & 0xFFFF


@dataclass
class Layer:
    records: list = field(default_factory=list)
    check: tuple = (1, LAYER_SUM - 1)
    spare: bytes = bytes(6)
    length: int | None = None  # as it's written, if that isn't how long it is
    rest: bytes = b""  # what couldn't be read
    problem: str = ""  # why that is, for a drawing that has this layer

    @classmethod
    def parse(cls, data, problems):
        length, _, _, one, two, spare = LAYER_HEAD.unpack_from(data)
        found = cls([], (one, two), spare)
        found.records, found.rest = _records(data[LAYER_HEAD.size : 2 * length], problems)
        found.rest += data[2 * length :]
        if 2 * length != len(data):
            found.length = length
            if 2 * length > len(data):
                problems.append("The file is cut short")
        return found

    def to_bytes(self):
        body = b"".join(record.to_bytes() for record in self.records) + self.rest
        length = (LAYER_HEAD.size + len(body)) // 2 if self.length is None else self.length
        return LAYER_HEAD.pack(length, LAYER_HEAD.size // 2, LAYER_SIGN, *self.check, self.spare) + body


@dataclass
class Symbol:
    """A symbol, whose places are from its top left corner."""

    number: int
    name: bytes  # with everything behind the zero
    records: list
    page: int = 0
    cell: tuple = (0, 0, 0, 0)  # its left, top, right and bottom on the page, in dots of the screen
    scale: float = 0.01  # dots of its little picture in a unit
    corner: tuple = (0, 3)  # where the picture starts in the frame, in dots
    spare: int = 0

    @property
    def title(self):
        return self.name.partition(b"\0")[0]

    def to_bytes(self):
        body = b"".join(record.to_bytes() for record in self.records)
        words = (SYMBOL_HEAD.size + len(body)) // 2
        return (
            SYMBOL_HEAD.pack(words, *self.cell, self.page, self.number, self.scale, self.name, *self.corner, self.spare)
            + body
        )


@dataclass
class Library:
    """A file of symbols."""

    symbols: list = field(default_factory=list)
    highest: int = 0  # number that a symbol has had, even if it's gone
    check: tuple = (1, LIBRARY_SUM - 1)
    screen: bytes = struct.pack(">4H", 1, 639, 639, 399)
    spare: bytes = bytes(12)
    length: int | None = None
    rest: bytes = b""

    @classmethod
    def parse(cls, data, problems):
        length, _, _, one, two, screen, highest, spare = LIBRARY_HEAD.unpack_from(data)
        found = cls([], highest, (one, two), screen, spare)
        place, end = LIBRARY_HEAD.size, min(len(data), 2 * length)
        while place < end:
            symbol, size = _symbol(data[place:end], problems)
            if not symbol:
                break
            found.symbols.append(symbol)
            place += size
        found.rest = data[place:]
        if 2 * length != len(data):
            found.length = length
            if 2 * length > len(data):
                problems.append("The file is cut short")
        return found

    def to_bytes(self):
        body = b"".join(symbol.to_bytes() for symbol in self.symbols) + self.rest
        length = (LIBRARY_HEAD.size + len(body)) // 2 if self.length is None else self.length
        head = length, LIBRARY_HEAD.size // 2, LIBRARY_SIGN, *self.check, self.screen, self.highest, self.spare
        return LIBRARY_HEAD.pack(*head) + body


@dataclass
class Link:
    """Where another file is."""

    folder: bytes  # with everything behind the zero
    name: bytes

    @property
    def title(self):
        return self.name.partition(b"\0")[0].decode("cp437")

    @property
    def place(self):
        """The name of the folder itself, without the ones that it's in."""
        return self.folder.partition(b"\0")[0].decode("cp437").upper().rstrip("\\").rpartition("\\")[2]


@dataclass
class Settings:
    """What a drawing has besides the names."""

    shown: tuple  # the numbers of the layers that are, with zeros after them
    count: int
    active: int
    first: int  # nobody knows what this is, but it's 2 or 3
    spare: int
    second: bytes
    sheet: int
    own_sheet: tuple  # how wide and high the user's own one is
    inches: int  # on the rulers
    steps: bytes  # two of 1 cm, for copies, and two of 10
    third: bytes
    lengths: tuple  # of each of the files, in words. The program won't open a drawing if one of them is wrong
    last: bytes

    @classmethod
    def parse(cls, data):
        values = SETTINGS.unpack(data)
        shown, rest = values[:LAYERS], values[LAYERS:]
        count, active, first, spare, second, sheet, wide, high, inches, steps, third, *lengths, last = rest
        numbers = count, active, first, spare, second, sheet, (wide, high), inches, steps, third
        return cls(shown, *numbers, tuple(lengths), last)

    def to_bytes(self):
        numbers = self.count, self.active, self.first, self.spare, self.second, self.sheet, *self.own_sheet, self.inches
        return SETTINGS.pack(*self.shown, *numbers, self.steps, self.third, *self.lengths, self.last)


@dataclass
class Document:
    kind: str
    layers: dict = field(default_factory=dict)  # by number, from 1. A drawing has the ones that were found
    library: Library | None = None
    links: list = field(default_factory=list)  # of a drawing, to six layers and then three files of symbols
    settings: Settings | None = None
    problem: str = ""
    # All of a damaged file, as its parts can't be put together again.
    damaged: bytes = field(default=b"", repr=False)

    @classmethod
    def parse(cls, data, tolerant=False):
        data = bytes(data)
        kind = kind_of(data)
        if not kind:
            raise UnknownFormat("Not an ARCADE file")
        found, problems = cls(kind), []
        if kind == LAYER:
            found.layers[1] = Layer.parse(data, problems)
        elif kind == LIBRARY:
            found.library = Library.parse(data, problems)
        else:
            found.links, found.settings = _links(data), Settings.parse(data[-SETTINGS.size :])
        if problems:
            found.problem = problems[0]
            if not tolerant:
                raise FormatError(found.problem)
        if found.to_bytes() != data:
            found.damaged = data
        return found

    def to_bytes(self):
        if self.damaged:
            return self.damaged
        if self.kind == LAYER:
            return self.layers[1].to_bytes()
        if self.kind == LIBRARY:
            return self.library.to_bytes()
        return b"".join(LINK.pack(link.folder, link.name) for link in self.links) + self.settings.to_bytes()


def _records(data, problems):
    """The records in some bytes, and what's left if they can't all be read."""
    found, place = [], 0
    while place < len(data):
        size = 2 * int.from_bytes(data[place : place + 2], "big")
        part = data[place : place + size]
        if size < 2 * (START + 1) or len(part) < size or part[-2:] != part[:2]:
            problems.append("There's something in it that oldcad can't read")
            break
        *box, kind = struct.unpack_from(">5h", part, 2)
        start, end = 2 * START, size - 2
        letters = b""
        if kind == TEXT and size >= 2 * (START + TEXT_HEAD + 1):
            end = 2 * (START + TEXT_HEAD)
            letters = part[end:-2]
        found.append(Record(kind, tuple(box), struct.unpack(f">{(end - start) // 2}h", part[start:end]), letters))
        place += size
    return found, data[place:]


def _symbol(data, problems):
    """The symbol at the start of some bytes and how many it has, or None if there isn't one."""
    if len(data) >= SYMBOL_HEAD.size:
        words, *cell, page, number, scale, name, across, down, spare = SYMBOL_HEAD.unpack_from(data)
        size = 2 * words
        if SYMBOL_HEAD.size <= size <= len(data):
            records, rest = _records(data[SYMBOL_HEAD.size : size], problems)
            if not rest:
                return Symbol(number, name, records, page, tuple(cell), scale, (across, down), spare), size
    problems.append("A symbol can't be read")
    return None, 0


def _links(data):
    return [Link(*LINK.unpack_from(data, place * LINK.size)) for place in range(LAYERS + SLOTS)]


def _is_drawing(data):
    """Whether some bytes are the names of files and the settings. They have no sign, but they always look like this."""
    if len(data) != DRAWING_SIZE:
        return False
    links = _links(data)
    for place, link in enumerate(links):
        folder, zero, _ = link.folder.partition(b"\0")
        name, end, _ = link.name.partition(b"\0")
        ending = b".BID" if place < LAYERS else b".SMD"
        if not zero or not end or bool(name) and not (folder[1:3] == b":\\" and folder.endswith(b"\\")):
            return False
        if name and not name.upper().endswith(ending) or any(letter < 32 for letter in folder + name):
            return False
    settings = Settings.parse(data[-SETTINGS.size :])
    shown = [number for number in settings.shown if number]
    return (
        any(link.title for link in links)
        and settings.count == len(shown) == len({*shown})
        and max(settings.active, *settings.shown) <= LAYERS
        and all(bool(link.title) == bool(length) for link, length in zip(links, settings.lengths, strict=True))
    )


def kind_of(data):
    """What sort of ARCADE's files some bytes could be, or "" if they're something else."""
    sign = bytes(data[6:14])
    if sign == LAYER_SIGN and len(data) >= LAYER_HEAD.size and data[4:6] == bytes((0, LAYER_HEAD.size // 2)):
        return LAYER
    if sign == LIBRARY_SIGN and len(data) >= LIBRARY_HEAD.size and data[4:6] == bytes((0, LIBRARY_HEAD.size // 2)):
        return LIBRARY
    return DRAWING if _is_drawing(bytes(data)) else ""


def accepts(data):
    return bool(kind_of(data))
