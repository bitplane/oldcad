"""Files with small files in them, which many Windows programs kept their documents in.

Microsoft calls it a compound file, or structured storage. It works like a disc: it's cut into
sectors, a table says which sector comes after each one, and there are folders. Streams of less
than 4096 bytes share a stream of their own, which is cut into smaller sectors with another table.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError

MAGIC = bytes.fromhex("D0CF11E0A1B11AE1")
FREE, END, TABLE, TABLES = 0xFFFFFFFF, 0xFFFFFFFE, 0xFFFFFFFD, 0xFFFFFFFC
FOLDER, STREAM, ROOT = 1, 2, 5
ENTRY = struct.Struct("<64sHBB3I16sIQQIQ")  # of a folder
HEADER = struct.Struct("<8s16s6H10I")
IN_HEADER = 109  # sectors of the table that the header has room for
SECTOR, SMALL, CUT = 512, 64, 4096  # sizes in the files written here
DEEPEST = 20  # folders in folders
RED, BLACK = 0, 1


@dataclass
class Folder:
    """Streams and other folders by their names."""

    entries: dict = field(default_factory=dict)
    kind: bytes = bytes(16)  # the class of program it's for

    def stream(self, name):
        """What's in a stream, or None if there isn't one."""
        found = self.entries.get(name)
        return found if isinstance(found, bytes) else None


@dataclass
class _Entry:
    name: str
    kind: int
    size: int = 0
    first: int = 0  # sector
    owner: bytes = bytes(16)
    before: int = FREE  # the numbers of others in the same folder
    after: int = FREE
    inside: int = FREE  # and of one that's in this folder
    colour: int = BLACK
    data: bytes = b""

    def to_bytes(self):
        name = self.name.encode("utf-16-le")[:62] + b"\0\0"
        links = self.before, self.after, self.inside
        return ENTRY.pack(name, len(name), self.kind, self.colour, *links, self.owner, 0, 0, 0, self.first, self.size)


NO_ENTRY = ENTRY.pack(b"", 0, 0, 0, FREE, FREE, FREE, bytes(16), 0, 0, 0, 0, 0)


def is_compound(data):
    return data[:8] == MAGIC


def read(data):
    """The main folder of a file."""
    if not is_compound(data) or len(data) < SECTOR:
        raise FormatError("Not a compound file")
    return _Reader(data).folder()


class _Reader:
    def __init__(self, data):
        self.data = data
        *_, power, small, _, _, _, _, first, _, self.cut, minis, _, more, _ = HEADER.unpack_from(data)
        if not 7 <= power <= 16 or not 2 <= small < power:
            raise FormatError("The sizes in a compound file are wrong")
        self.size, self.small = 1 << power, 1 << small
        self.left = len(data)  # bytes that streams can still have, as no two of them share any
        places = list(struct.unpack_from(f"<{IN_HEADER}I", data, HEADER.size))
        seen = set()
        while more < TABLES and more not in seen:
            seen.add(more)
            *found, more = self.numbers(self.sector(more)) or [END]
            places += found
        self.table = []
        for place in dict.fromkeys(place for place in places if place < TABLES):
            self.table += self.numbers(self.sector(place))
        self.names = self.chain(first)
        if len(self.names) < ENTRY.size:
            raise FormatError("A compound file has no folder")
        self.minis = self.numbers(self.chain(minis))
        self.shared = self.chain(self.entry(0).first)

    def sector(self, number):
        start = (number + 1) * self.size
        return self.data[start : start + self.size]

    @staticmethod
    def numbers(data):
        return list(struct.unpack_from(f"<{len(data) // 4}I", data))

    def chain(self, first):
        found = b"".join(map(self.sector, _follow(self.table, first)))
        self.left -= len(found)
        if self.left < 0:
            raise FormatError("Parts of a compound file overlap")
        return found

    def entry(self, number):
        if (number + 1) * ENTRY.size > len(self.names):
            raise FormatError("A folder of a compound file is damaged")
        name, length, kind, _, before, after, inside, owner, _, _, _, first, size = ENTRY.unpack_from(
            self.names, number * ENTRY.size
        )
        name = name[: max(0, min(64, length) - 2)].decode("utf-16-le", "replace")
        # Older files have rubbish in the high half of a size.
        return _Entry(name, kind, size & 0xFFFFFFFF, first, owner, before, after, inside)

    def folder(self, number=0, seen=None, deep=0):
        entry, seen = self.entry(number), seen or set()
        found = Folder({}, entry.owner)
        left = [entry.inside]
        while left:
            number = left.pop()
            if number in seen or (number + 1) * ENTRY.size > len(self.names):
                continue
            seen.add(number)
            entry = self.entry(number)
            left += [entry.before, entry.after]
            if entry.kind == STREAM:
                found.entries[entry.name] = self.stream(entry.first, entry.size)
            elif entry.kind == FOLDER and deep < DEEPEST:
                found.entries[entry.name] = self.folder(number, seen, deep + 1)
        return found

    def stream(self, first, size):
        if size >= self.cut:
            return self.chain(first)[:size]
        parts = [
            self.shared[place * self.small : (place + 1) * self.small]
            for place in _follow(self.minis, first, size // self.small + 1)
        ]
        return b"".join(parts)[:size]


def _follow(table, first, most=None):
    """The numbers of the sectors from the first on."""
    seen = {}
    while first < len(table) and first not in seen and (most is None or len(seen) < most):
        seen[first] = None
        first = table[first]
    return seen


def pack(folder):
    """A new file with this as its main folder."""
    entries = []
    _list(folder, "Root Entry", ROOT, entries)
    shared, minis = [], []
    table, sectors = [], []

    def add(data, numbers=table, parts=sectors, size=SECTOR):
        """Where some data starts, once it's in sectors of its own."""
        if not data:
            return END
        first, count = len(numbers), -(-len(data) // size)
        numbers += [*range(first + 1, first + count), END]
        parts.append(data.ljust(count * size, b"\0"))
        return first

    for entry in entries:
        entry.size = len(entry.data)
        if entry.kind == STREAM:
            entry.first = add(entry.data, minis, shared, SMALL) if entry.size < CUT else add(entry.data)
    inner = b"".join(shared)
    entries[0].first, entries[0].size = add(inner), len(inner)
    names = b"".join(entry.to_bytes() for entry in entries)
    first_name = add(names + NO_ENTRY * (-len(entries) % (SECTOR // ENTRY.size)))
    first_mini = add(_table(minis))
    each = SECTOR // 4
    count = more = 0
    while len(table) + count + more > count * each:
        count += 1
        more = max(0, -(-(count - IN_HEADER) // (each - 1)))
    own = list(range(len(table), len(table) + count))
    others = list(range(len(table) + count, len(table) + count + more))
    table += [TABLE] * count + [TABLES] * more
    sectors.append(_table(table).ljust(count * SECTOR, b"\xff"))
    rest = own[IN_HEADER:]
    for number, _ in enumerate(others):
        part = rest[number * (each - 1) : (number + 1) * (each - 1)]
        following = others[number + 1] if number + 1 < more else END
        sectors.append(struct.pack(f"<{each}I", *part, *[FREE] * (each - 1 - len(part)), following))
    numbers = count, first_name, 0, CUT, first_mini, -(-len(minis) // each), others[0] if others else END, more
    header = HEADER.pack(MAGIC, bytes(16), 0x3E, 3, 0xFFFE, 9, 6, 0, 0, 0, *numbers)
    places = own[:IN_HEADER]
    header += struct.pack(f"<{IN_HEADER}I", *places, *[FREE] * (IN_HEADER - len(places)))
    return header + b"".join(sectors)


def _table(numbers):
    """A table in whole sectors."""
    data = struct.pack(f"<{len(numbers)}I", *numbers)
    return data + b"\xff" * (-len(data) % SECTOR)


def _list(folder, name, kind, entries):
    """Add a folder and everything in it to a list, and give its number."""
    number = len(entries)
    entries.append(_Entry(name, kind, owner=folder.kind))
    numbers = []
    for inner in sorted(folder.entries, key=lambda name: (len(name.encode("utf-16-le")), name.upper())):
        found = folder.entries[inner]
        if isinstance(found, Folder):
            numbers.append(_list(found, inner, FOLDER, entries))
        else:
            numbers.append(len(entries))
            entries.append(_Entry(inner, STREAM, data=found))
    if numbers:
        entries[number].inside = top = _tree(numbers, entries, len(numbers).bit_length())
        entries[top].colour = BLACK
    return number


def _tree(numbers, entries, levels):
    """Link the entries of a folder to each other, from the middle one out. Only the last level can have gaps."""
    if not numbers:
        return FREE
    middle = len(numbers) // 2
    entry = entries[numbers[middle]]
    entry.before = _tree(numbers[:middle], entries, levels - 1)
    entry.after = _tree(numbers[middle + 1 :], entries, levels - 1)
    entry.colour = RED if levels == 1 and len(numbers) == 1 else BLACK
    return numbers[middle]
