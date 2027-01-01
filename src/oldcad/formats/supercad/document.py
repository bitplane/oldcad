"""The parts of SuperCAD's files, as they're stored.

A drawing is a header, up to six layers and a file of symbols. A layer and a file of symbols can also be saved by
themselves, and a drawing has the same bytes in it. Both are lists of records, whose first word is their kind and
whose last word is the kind again.

Everything is in words of 16 bits with the high byte first, and so are lengths and offsets. Places are in 320ths of an
inch from the top left of the sheet, with y going down.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

DRAWING, LAYER, LIBRARY = "drawing", "layer", "library"
LAYERS, SLOTS = 6, 3  # how many layers a drawing can have, and files of symbols
HEADER = struct.Struct(">20I")
LAYER_HEAD = struct.Struct(">I8s8s8sH3H4s")
LIBRARY_HEAD = struct.Struct(">I8s2H24s")
SYMBOL_HEAD = struct.Struct(">3H4h2H2hH16s")
A3, A4_SIDEWAYS, A4 = 1, 2, 3  # what the number of a sheet means
NAME = 16  # bytes for the name of a symbol, with a zero at the end

LINE, BOX, ARC, ELLIPSE, SEED, TEXT, FILLED_BOX, SLICE, ELLIPSE_SLICE, PLACED = range(1, 11)
# How many words each has between its kind at the start and at the end.
SIZES = {LINE: 8, BOX: 6, ARC: 9, ELLIPSE: 10, SEED: 3, FILLED_BOX: 5, SLICE: 6, ELLIPSE_SLICE: 7, PLACED: 9}
TEXT_HEAD = 6  # words in a text before its letters: how many bytes those have, its place, style, height and turn
MOST_LETTERS = 256  # bytes in a text
MOST_KINDS = 64  # for a record that oldcad doesn't know, as anything more isn't a kind
MOST_WORDS = 256  # in one of those


@dataclass
class Record:
    """One thing. A text has its letters apart, with the zero and whatever is left behind that."""

    kind: int
    values: tuple
    letters: bytes = b""

    def to_bytes(self):
        more = (len(self.letters),) if self.kind == TEXT else ()
        start = struct.pack(f">{1 + len(more) + len(self.values)}h", self.kind, *more, *self.values)
        return start + self.letters + struct.pack(f">{len(more) + 1}h", *more, self.kind)

    @property
    def text(self):
        return self.letters.partition(b"\0")[0]

    @property
    def known(self):
        return self.kind == TEXT or self.kind in SIZES


@dataclass
class Layer:
    names: tuple = (bytes(8),) * SLOTS  # of the files that its symbols are from
    sheet: int = A4
    spare: bytes = bytes(4)
    records: list = field(default_factory=list)
    length: int = 0  # as it's written, which can be 0 in a drawing
    counts: tuple | None = None  # of the copies of symbols from each file, if that isn't how many there are
    rest: bytes = b""  # what couldn't be read

    @classmethod
    def parse(cls, data, problems):
        length, *names, sheet, one, two, three, spare = LAYER_HEAD.unpack_from(data)
        found = cls(tuple(names), sheet, spare, length=length)
        found.records, found.rest = _records(data[LAYER_HEAD.size :], problems)
        counts = one, two, three
        found.counts = None if counts == found.placed else counts
        return found

    @property
    def placed(self):
        """How many copies of symbols there are from each file."""
        numbers = [record.values[0] for record in self.records if record.kind == PLACED]
        return tuple(numbers.count(slot) & 0xFFFF for slot in range(1, SLOTS + 1))

    def to_bytes(self):
        head = LAYER_HEAD.pack(self.length, *self.names, self.sheet, *(self.counts or self.placed), self.spare)
        return head + b"".join(record.to_bytes() for record in self.records) + self.rest


@dataclass
class Symbol:
    """A symbol, whose places are from its middle."""

    number: int
    name: bytes  # with everything behind the zero
    records: list
    page: int = 0
    cell: tuple = (0, 0, 0, 0)  # its left, top, right and bottom on the page, in dots of the screen
    size: tuple = (0, 0)  # of the cell
    middle: tuple = (0, 0)  # where that is in the cell
    ten: int = 10  # nobody knows what this is

    @property
    def title(self):
        return self.name.partition(b"\0")[0]

    def to_bytes(self):
        body = b"".join(record.to_bytes() for record in self.records)
        words = (SYMBOL_HEAD.size + len(body)) // 2 + 1
        head = self.number, self.page, words, *self.cell, *self.size, *self.middle, self.ten, self.name
        return SYMBOL_HEAD.pack(*head) + body + struct.pack(">H", words)


@dataclass
class Library:
    """A file of symbols."""

    symbols: list = field(default_factory=list)
    highest: int = 0  # number that a symbol has had, even if it's gone
    length: int = 0
    count: int | None = None  # if it isn't how many there are
    spare: tuple = (bytes(8), bytes(24))
    rest: bytes = b""

    @classmethod
    def parse(cls, data, problems):
        length, first, count, highest, second = LIBRARY_HEAD.unpack_from(data)
        found = cls([], highest, length, spare=(first, second))
        place, numbers = LIBRARY_HEAD.size, set()
        while place < len(data):
            symbol, size = _symbol(data[place:], problems)
            if not symbol:
                found.rest = data[place:]
                break
            if symbol.number in numbers:
                problems.append("Two symbols have the same number")
            numbers.add(symbol.number)
            found.symbols.append(symbol)
            place += size
        found.count = None if count == len(found.symbols) else count
        return found

    def to_bytes(self):
        count = len(self.symbols) if self.count is None else self.count
        head = LIBRARY_HEAD.pack(self.length, self.spare[0], count, self.highest, self.spare[1])
        return head + b"".join(symbol.to_bytes() for symbol in self.symbols) + self.rest


@dataclass
class Document:
    kind: str
    layers: dict = field(default_factory=dict)  # by number, from 1
    libraries: dict = field(default_factory=dict)  # by the number that the copies of their symbols have, from 1
    order: list = field(default_factory=list)  # which of those come first in a drawing, such as (LAYER, 1)
    problem: str = ""
    # All of a damaged file, as its parts can't be put together again.
    damaged: bytes = field(default=b"", repr=False)
    rest: bytes = b""  # what's after the end

    @classmethod
    def parse(cls, data, tolerant=False):
        kind = kind_of(data)
        if not kind:
            raise UnknownFormat("Not a SuperCAD file")
        found, problems = cls(kind), []
        long = 2 * int.from_bytes(data[:4], "big")
        if long > len(data):
            problems.append("The file is cut short")
        body, found.rest = data[:long], data[long:]
        if kind == LAYER:
            found.layers[1] = Layer.parse(body, problems)
        elif kind == LIBRARY:
            found.libraries[1] = Library.parse(body, problems)
        else:
            for name, number, start, end in sorted(_parts(data), key=lambda part: part[2]):
                part = body[start:end]
                parser, home = (Layer, found.layers) if name == LAYER else (Library, found.libraries)
                if len(part) < LAYER_HEAD.size:
                    continue
                home[number] = parser.parse(part, problems)
                found.order.append((name, number))
        if problems:
            found.problem = problems[0]
            if not tolerant:
                raise FormatError(found.problem)
        if found.to_bytes() != data:
            found.damaged = bytes(data)
        return found

    def to_bytes(self):
        if self.damaged:
            return self.damaged
        if self.kind == LAYER:
            return self.layers[1].to_bytes() + self.rest
        if self.kind == LIBRARY:
            return self.libraries[1].to_bytes() + self.rest
        layers, libraries = [0] * 2 * LAYERS, [0] * 2 * SLOTS
        body, place = [], HEADER.size
        for name, number in self.order:
            part = (self.layers if name == LAYER else self.libraries)[number].to_bytes()
            numbers, many = (layers, LAYERS) if name == LAYER else (libraries, SLOTS)
            numbers[number - 1], numbers[many + number - 1] = place // 2, len(part) // 2
            body.append(part)
            place += len(part)
        where = *layers[:LAYERS], *libraries[:SLOTS], *layers[LAYERS:], *libraries[SLOTS:]
        return HEADER.pack(place // 2, len(self.libraries), *where) + b"".join(body) + self.rest


def _records(data, problems):
    """The records in some bytes, and what's left if they can't all be read."""
    words = struct.unpack(f">{len(data) // 2}h", data[: len(data) // 2 * 2])
    found, place = [], 0
    while place < len(words):
        size = _length(words, place)
        if not size:
            problems.append("There's something in it that oldcad can't read")
            break
        kind, start, end = words[place], place + 1, place + size - 1
        if kind == TEXT:
            letters = start + TEXT_HEAD
            record = Record(kind, words[start + 1 : letters], bytes(data[2 * letters : 2 * end - 2]))
        else:
            record = Record(kind, words[start:end])
        found.append(record)
        place += size
    return found, bytes(data[2 * place :])


def _length(words, place):
    """How many words the record at a place has, or 0 if it isn't one."""
    kind = words[place]
    if kind == TEXT:
        if place + TEXT_HEAD + 3 > len(words):
            return 0
        many = words[place + 1]
        size = TEXT_HEAD + 3 + many // 2
        good = 0 <= many <= MOST_LETTERS and not many % 2 and place + size <= len(words)
        return size if good and words[place + size - 2] == many and words[place + size - 1] == kind else 0
    if kind in SIZES:
        size = SIZES[kind] + 2
        return size if place + size <= len(words) and words[place + size - 1] == kind else 0
    if not 0 < kind <= MOST_KINDS:
        return 0
    # Every record ends with its kind, so this one does where another begins after that.
    for end in range(place + 1, min(len(words), place + MOST_WORDS)):
        if words[end] == kind and (end + 1 == len(words) or words[end + 1] in SIZES and _length(words, end + 1)):
            return end + 1 - place
    return 0


def _symbol(data, problems):
    """The symbol at the start of some bytes and how many it has, or None if there isn't one."""
    if len(data) < SYMBOL_HEAD.size + 2:
        problems.append("A symbol is cut short")
        return None, 0
    number, page, words, *numbers, ten, name = SYMBOL_HEAD.unpack_from(data)
    size = 2 * words
    if not SYMBOL_HEAD.size + 2 <= size <= len(data) or data[size - 2 : size] != data[4:6]:
        problems.append("A symbol is cut short")
        return None, 0
    records, rest = _records(data[SYMBOL_HEAD.size : size - 2], problems)
    if rest:
        return None, 0
    cell, wide, middle = tuple(numbers[:4]), tuple(numbers[4:6]), tuple(numbers[6:8])
    return Symbol(number, name, records, page, cell, wide, middle, ten), size


def _parts(data):
    """What the header of a drawing says is in it, with where each part starts and ends, or nothing if it can't be one."""
    if len(data) < HEADER.size:
        return []
    long, count, *numbers = HEADER.unpack_from(data)
    wheres, lengths = numbers[: LAYERS + SLOTS], numbers[LAYERS + SLOTS :]
    names = [(LAYER, number + 1) for number in range(LAYERS)] + [(LIBRARY, number + 1) for number in range(SLOTS)]
    found = [
        (*name, 2 * where, 2 * (where + length))
        for name, where, length in zip(names, wheres, lengths, strict=True)
        if where or length
    ]
    # They follow on from each other, from the end of the header to the end of the file.
    place = HEADER.size
    for _, _, start, end in sorted(found, key=lambda part: part[2]):
        if start != place or end - start < LAYER_HEAD.size:
            return []
        place = end
    libraries = sum(name == LIBRARY for name, *_ in found)
    return found if found and place == 2 * long and libraries == count else []


def _is_layer(data):
    """Whether some bytes start like a layer."""
    if len(data) < LAYER_HEAD.size:
        return False
    _, *names, sheet, _, _, _, spare = LAYER_HEAD.unpack_from(data)
    named = all(_is_name(name) for name in names)
    return named and sheet in (A3, A4_SIDEWAYS, A4) and not any(spare) and _starts(data[LAYER_HEAD.size :])


def _is_library(data):
    """Whether some bytes start like a file of symbols."""
    if len(data) < LIBRARY_HEAD.size:
        return False
    _, first, count, highest, second = LIBRARY_HEAD.unpack_from(data)
    if any(first) or any(second) or count > highest:
        return False
    rest = data[LIBRARY_HEAD.size :]
    if len(rest) < SYMBOL_HEAD.size:
        return bool(count) == bool(rest)
    number, _, words, *_, name = SYMBOL_HEAD.unpack_from(rest)
    named = b"\0" in name and _is_name(name.partition(b"\0")[0])
    good = count > 0 and 0 < number <= highest and 2 * words > SYMBOL_HEAD.size and named
    return good and _starts(rest[SYMBOL_HEAD.size : 2 * words - 2])


def _is_name(name):
    letters = name.rstrip(b"\0")
    return all(letter >= 32 for letter in letters)


def _starts(data):
    """Whether the first of some records is one, or there's none."""
    words = struct.unpack(
        f">{min(len(data), 2 * MOST_LETTERS) // 2}h", data[: min(len(data), 2 * MOST_LETTERS) // 2 * 2]
    )
    if not words:
        return True
    kind = words[0]
    if kind != TEXT and kind not in SIZES:
        return False
    # One that's cut short can't be looked at any further.
    return bool(_length(words, 0)) or len(words) < TEXT_HEAD + 3 or kind in SIZES and len(words) < SIZES[kind] + 2


def kind_of(data):
    """What sort of SuperCAD's files some bytes could be, or "" if they're something else."""
    data = bytes(data)
    if parts := _parts(data):
        name, _, start, end = min(parts, key=lambda part: part[2])
        part = data[start:end]
        good = len(part) < LAYER_HEAD.size or (_is_layer(part) if name == LAYER else _is_library(part))
        return DRAWING if good else ""
    # The others start with how long they are, and nothing else is as sure.
    if 2 * int.from_bytes(data[:4], "big") < max(len(data), LAYER_HEAD.size) or len(data) < LAYER_HEAD.size:
        return ""
    return LAYER if _is_layer(data) else LIBRARY if _is_library(data) else ""


def accepts(data):
    return bool(kind_of(data))
