"""The parts of a file from GFA-Draft or GFA-Draft plus, as they're stored.

Everything is a record of three numbers: what it is, and its x and y. A drawing starts with one that says how many there
are, and a symbol starts with the one that opens its group. Each level of a drawing is a file of its own, and a text file
with the program's settings says which ones go together.

There are 48 steps to a millimetre on the paper, with y going up. The second program starts to count at another place, and
only the first one has numbers below 0.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.beside import linked, nothing

RECORD = struct.Struct(">3H")
STEPS = 48  # in a millimetre
BLOCK = 512  # bytes, that the older programs fill up with whatever was there
# What a record is. An even number that isn't one of these is a letter.
CLOSE, OPEN = 0, 4
IS_LINE, IS_DRAWN = 1, 2  # bits of an odd one. Without the second it only moves the pen
STYLE, WIDTH, CODE, GUIDE = 2, 4, 12, 15  # where the numbers for how it looks start
THICKNESS = 0.3  # millimetres to a step of the width
SECOND_SET, TURN, MIRRORED, SIZE = 9, 10, 1 << 12, 13  # in a letter, after twice its number
LETTER = 0x1FE
START_OF_TEXT, END_OF_TEXT, MIDDLE = 4, 20, 28  # letters that aren't any. The last is the middle of a circle
# What the first byte of a group says. For a symbol that's the first letter of its name.
LINES, ROUND, OVAL, FIGURE, ENTRY, BOX, CURVE = 1, 2, 3, 4, 5, 6, 13
KINDS = LINES, ROUND, OVAL, FIGURE, ENTRY, BOX, CURVE
LEVELS = 10
DEEPEST = 40  # groups in groups
MOST = 65535


@dataclass(frozen=True)
class Kind:
    """One of the three programs."""

    name: str
    start: int  # the first number in a drawing
    zero: int  # the number for 0
    sizes: tuple  # how high each of the eight sizes of letters is, in millimetres
    widest: int  # millimetres that there's room for on its sheet
    styles: tuple  # the dashes and gaps of its types of line, in dots of the screen
    unit: int = 1  # how many records there are for each one that the start counts

    def count(self, records):
        """The number that says how many records there are."""
        return records * self.unit


_SHORT, _LONG, _DOTTED = (7, 9), (10, 6), (8, 3, 2, 3)
PLUS_3 = Kind("3.13", 0x60, 0, (1.5, 2.5, 3.5, 5, 7, 10, 14, 20), 1310, ((), _LONG, _SHORT, _DOTTED))
PLUS_1 = Kind("1.5", 0x40, 0x8440, (1.25, 1.75, 2.5, 3.5, 5, 7, 10, 14), 658, ((), _SHORT, _LONG, _DOTTED))
FIRST = Kind("2.0", 0, 0, (0, 1.5, 1, 0.75, 3, 6, 9, 12), 660, ((), _SHORT, _LONG, _DOTTED), 3)
PROGRAMS = {kind.name: kind for kind in (PLUS_3, PLUS_1, FIRST)}


@dataclass
class Group:
    """Records that are one thing. The name is in both of its ends."""

    first: bytes
    last: bytes = bytes(4)
    members: list = field(default_factory=list)  # records and other groups

    @property
    def kind(self):
        return self.first[0]

    @property
    def records(self):
        yield OPEN, *struct.unpack(">2H", self.first)
        yield from flat(self.members)
        yield CLOSE, *struct.unpack(">2H", self.last)


def flat(members):
    """All the records of some groups and records."""
    for member in members:
        if isinstance(member, Group):
            yield from member.records
        else:
            yield member


def is_letter(code):
    return not code & IS_LINE and code not in (OPEN, CLOSE)


@dataclass
class Document:
    kind: Kind
    members: list = field(default_factory=list)
    is_symbol: bool = False
    data: bytes = field(default=b"", repr=False)
    problem: str = ""
    name: str = ""  # what a level's file is called, if the settings say
    levels: dict = field(default_factory=dict)  # the other ones, by their numbers from 2
    sizes: tuple = ()  # of the letters
    settings: bytes = field(default=b"", repr=False)

    @classmethod
    def parse(cls, data, tolerant=False, beside=nothing):
        document = cls._level(data, tolerant)
        settings = beside("*.inf")
        if settings and not document.is_symbol:
            document.read(settings, beside)
        return document

    @classmethod
    def _level(cls, data, tolerant):
        kind = kind_of(data)
        if kind is None:
            raise UnknownFormat("Not a drawing from GFA-Draft")
        is_symbol = data[:2] == RECORD.pack(OPEN, 0, 0)[:2]
        document = cls(kind, [], is_symbol, data, sizes=kind.sizes)
        records = list(RECORD.iter_unpack(data[: len(data) // RECORD.size * RECORD.size]))
        if not is_symbol:
            count = records[0][1] // kind.unit
            if count > len(records):
                document.problem = "The file is cut short"
            records = records[1:count]
        document.members, left = _nested(records, is_symbol)
        document.problem = document.problem or left
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def read(self, settings, beside):
        """Take the sizes of letters and the other levels from a file of settings."""
        files, sizes = _settings(settings, self.kind)
        self.sizes = sizes or self.sizes
        if not files or not files[0] or linked(beside, files[0]) != self.data:
            return  # as it's for another drawing
        self.name, self.settings = files[0], settings
        for number, name in enumerate(files[1:], 2):
            data = name and name.upper() != files[0].upper() and linked(beside, name)
            if data and kind_of(data) == self.kind and not data.startswith(bytes((0, OPEN))):
                self.levels[number] = self._level(data, True)
                self.levels[number].name = name

    def to_bytes(self):
        return made(self.kind, flat(self.members), self.is_symbol)


def made(kind, records, is_symbol=False):
    """The bytes of a file with some records."""
    body = b"".join(RECORD.pack(*record) for record in records)
    count = kind.count(len(body) // RECORD.size + 1)
    if count > MOST:
        raise FormatError(
            f"That's too much for GFA-Draft, which has room for {MOST // kind.unit - 1} points and letters"
        )
    data = body if is_symbol else RECORD.pack(kind.start, count, count) + body
    return data if kind is PLUS_3 else data + bytes(-len(data) % BLOCK)


def _nested(records, is_symbol):
    """Records in the groups that they belong to, and what's wrong with them. After a symbol there's only rubbish."""
    found, problem = [], ""
    inside = [found]
    groups = []
    for code, x, y in records:
        if code == OPEN:
            if len(groups) == DEEPEST:
                return found, "There are too many groups in each other"
            group = Group(struct.pack(">2H", x, y))
            inside[-1].append(group)
            groups.append(group)
            inside.append(group.members)
        elif code == CLOSE:
            if not groups:
                problem = "A group ends that didn't start"
                continue
            groups.pop().last = struct.pack(">2H", x, y)
            inside.pop()
            if is_symbol and not groups:
                break
        else:
            inside[-1].append((code, x, y))
    return found, problem or ("The file is cut short" if groups else "")


def _settings(data, kind):
    """The names of the files with the levels, and the sizes of the letters, or nothing if they aren't there."""
    lines = [line.strip() for line in data.decode("latin-1").split("\r\n")]
    if kind is FIRST or len(lines) < 100:
        return [], ()
    start = 1 if lines[0].startswith("DATE") else 0
    pairs = lines[start : start + 2 * LEVELS]
    if any("*" not in path for path in pairs[::2]):
        return [], ()
    files = [name.replace("\\", "/").split("/")[-1] for name in pairs[1::2]]
    # The sizes come just before the first of some other lines, in quarters of a millimetre in the later program.
    marks = ("0", "30", "60") if kind is PLUS_3 else ("-1-", "-2-", "-3-")
    place = next((n for n in range(len(lines)) if tuple(lines[n : n + 3]) == marks), 0)
    try:
        sizes = tuple(float(line) / (4 if kind is PLUS_3 else 1) for line in lines[max(0, place - 8) : place])
    except ValueError:
        sizes = ()
    return files, sizes if len(sizes) == 8 and all(0 < size < 500 for size in sizes) else ()


def _sound(records):
    """Whether every record could be one of the program's, and each group that ends has started."""
    deep = 0
    for code, _, _ in records:
        deep += (code == OPEN) - (code == CLOSE)
        if deep < 0 or code & IS_LINE and code >> 8 & 14:
            return False
    return True


def _is_symbol(data):
    """Whether it's one group with something in it, and no more after that than what fills up the last block."""
    deep, place, full = 0, 0, False
    for code, _, _ in RECORD.iter_unpack(data[: len(data) // RECORD.size * RECORD.size]):
        place += RECORD.size
        deep += (code == OPEN) - (code == CLOSE)
        if code & IS_LINE and code >> 8 & 14:
            return False
        full = full or code not in (OPEN, CLOSE)
        if not deep:
            return full and (len(data) == place or len(data) == place + -place % BLOCK)
    return False


def kind_of(data):
    """Which program a file is from, or None. A symbol doesn't say, so that goes by its letters."""
    if len(data) < RECORD.size:
        return None
    start, count, most = RECORD.unpack_from(data)
    records = RECORD.iter_unpack(data[RECORD.size : len(data) // RECORD.size * RECORD.size])
    if start == OPEN:
        return _of_symbol(data) if _is_symbol(data) else None
    for kind in PROGRAMS.values():
        if start != kind.start or not count or count % kind.unit or most < count or most % kind.unit:
            continue
        size = count // kind.unit * RECORD.size
        if kind is not PLUS_3 and (len(data) % BLOCK or most // kind.unit * RECORD.size > len(data) + BLOCK):
            # A drawing that's cut short has to say so some other way, as the first number is too common.
            if kind is FIRST or count != most:
                continue
        elif kind is PLUS_3 and len(data) > size + BLOCK:
            continue
        if _sound(record for _, record in zip(range(count // kind.unit - 1), records, strict=False)):
            return kind
    return None


def _of_symbol(data):
    """Which program a symbol is from. Without any letters it's the same in the two older ones."""
    if len(data) % BLOCK:
        return PLUS_3
    (group, *_), _ = _nested(RECORD.iter_unpack(data[: len(data) // RECORD.size * RECORD.size]), True)
    numbers = [code & LETTER for code, _, _ in group.records if is_letter(code)]
    return FIRST if numbers and 2 * END_OF_TEXT not in numbers else PLUS_1
