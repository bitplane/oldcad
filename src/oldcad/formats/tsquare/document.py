"""The parts of a T-Square file, as they're stored.

It's all in records of 20 bytes. The first 9 are the head, which is 45 numbers, and the others are the things in the
drawing, sorted by their kind. Each of those has one record or more, and the first of them starts with four bytes: its
kind and level, its type of line and pen, something that depends on its kind, and how many records it has.

Numbers are in the form that Microsoft's BASIC had, with four bytes each. Places are in millimetres on the paper, from
the bottom left corner of the sheet.
"""

import math
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

RECORD, HEAD = 20, 180  # bytes
NUMBERS = HEAD // 4
FIRST = HEAD // RECORD + 1  # the number of the first record after the head, as they're counted from 1
LEVELS, PENS = 15, 15  # that there's room for in one byte with something else. Only 8 of the pens are used
FURTHEST = 1e9

LINE, CIRCLE, ARC, PART, HATCH, SYMBOL, LOADED, TEXT, DIMENSION, NODE, THICK = *range(1, 11), 12
# The places of the numbers in the head of a drawing.
NEXT, SHEET, STARTS, ACROSS, UP, SCALE, ORIGIN, AGAIN = 0, 1, range(2, 11), 22, 23, 32, (35, 36), 40
SHEETS = (1189, 841), (841, 594), (594, 420), (420, 297), (297, 210)  # A0 to A4
# And in that of a symbol. The last record is there four times.
LAST, BOX, SNAPS = (4, 7, 8, 9), (2, 5, 3, 6), slice(10, 14)
SYMBOL_NUMBERS = 14  # that mean something

EXTENSION, PICKED = 2, 52  # the third byte of a line up to a dimension, and of one that a command made
JUMP = 151  # the first two bytes of a record that only goes from one edge of a hatching to the next
OWN = range(1, 10)  # the numbers of the arrows that the program has loaded from the start
# The least records that each kind can have.
LEAST = {
    LINE: 1, CIRCLE: 2, ARC: 2, PART: 2, HATCH: 3, SYMBOL: 2, LOADED: 2, TEXT: 3, DIMENSION: 1, NODE: 1, THICK: 1
}  # fmt: skip


def number(data):
    """A number from its four bytes."""
    low, middle, high, power = data
    if not power:
        return 0.0
    size = math.ldexp((high & 127 | 128) << 16 | middle << 8 | low, power - 152)
    return -size if high & 128 else size


def packed(value):
    """The four bytes of a number."""
    if not value:
        return bytes(4)
    part, power = math.frexp(abs(value))
    part = round(part * (1 << 24))
    if part == 1 << 24:
        part, power = part >> 1, power + 1
    if power < -127:
        return bytes(4)
    if power > 127:
        raise FormatError("A number is too big for T-Square")
    return bytes((part & 255, part >> 8 & 255, part >> 16 & 127 | (128 if value < 0 else 0), power + 128))


@dataclass(frozen=True)
class Item:
    """One thing in a drawing, with all its records."""

    data: bytes

    @property
    def kind(self):
        return (self.data[0] - 1) // LEVELS

    @property
    def level(self):
        return (self.data[0] - 1) % LEVELS + 1

    @property
    def look(self):
        """Its type of line, or its font, and its pen."""
        return look(self.data[1])

    @property
    def extra(self):
        """What the third byte says."""
        return self.data[2]

    @property
    def records(self):
        return [self.data[start : start + RECORD] for start in range(0, len(self.data), RECORD)]

    def numbers(self, record=0):
        """The four numbers of a record."""
        return numbers(self.data[record * RECORD :][:RECORD])

    @property
    def sound(self):
        """Whether it could be right."""
        if self.kind not in LEAST or len(self.data) < LEAST[self.kind] * RECORD:
            return False
        records = self.records
        if self.kind == DIMENSION and len(records) not in (1, *range(4, 256)):
            return False
        text = TEXT_AT.get(self.kind)
        if text is not None and len(records) > 1:
            if records[text][2] > (len(records) - text - 2) * RECORD - 4:
                return False
            records = records[: text + 2]
        places = 1 if self.kind in (SYMBOL, LOADED) else len(records)
        return all(abs(value) <= FURTHEST for record in records[:places] for value in numbers(record))


TEXT_AT = {TEXT: 0, DIMENSION: 1}  # the record that a text starts at


def look(value):
    return (value - 1) // PENS, (value - 1) % PENS + 1


def numbers(record):
    return tuple(number(record[start : start + 4]) for start in range(4, RECORD, 4))


@dataclass
class Document:
    head: tuple  # its numbers
    items: list = field(default_factory=list)
    symbol: bool = False  # it's a file with one of those and not a drawing
    rest: bytes = b""  # what's left over from things that were erased
    problem: str = ""
    raw_head: bytes = b""  # as it was

    @classmethod
    def parse(cls, data, tolerant=False):
        kind = _kind(data)
        if kind is None:
            raise UnknownFormat("Not a T-Square file")
        head = _numbers(data)
        end = (int(head[LAST[0]]) if kind else int(head[NEXT]) - 1) * RECORD
        items, place, problem = _items(data, end)
        if problem and not tolerant:
            raise FormatError(problem)
        return cls(head, items, kind, data[place:], problem, data[:HEAD])

    @property
    def scale(self):
        """How many times smaller things are on the paper. A symbol doesn't have one."""
        return 1 if self.symbol else self.head[SCALE]

    @property
    def origin(self):
        """Where the places that somebody types are measured from, in millimetres on the paper."""
        return self.head[:2] if self.symbol else tuple(self.head[place] for place in ORIGIN)

    def to_bytes(self):
        head = self.raw_head if self.raw_head else b"".join(map(packed, self.head))
        return b"".join((head, *(item.data for item in self.items), self.rest))


def _numbers(data):
    return tuple(number(data[start : start + 4]) for start in range(0, HEAD, 4))


def _items(data, end):
    """What's up to a place in a file, where the reading stopped, and what went wrong."""
    found, place = [], HEAD
    while place < end:
        if place + RECORD > len(data):
            return found, place, "The file is cut short"
        size = max(1, data[place + 3]) * RECORD
        if place + size > len(data):
            return found, place, "The file is cut short"
        item = Item(data[place : place + size])
        if place + size > end or not item.sound:
            return found, place, "There's something that can't be right"
        found.append(item)
        place += size
    return found, place, ""


def accepts(data):
    """Whether it's one of these. Nothing says so, but the head has to agree with what comes after it."""
    return _kind(data) is not None


def _kind(data):
    """False for a drawing, True for a symbol, and None for anything else."""
    if len(data) < HEAD:
        return None
    head = _numbers(data)
    if not all(abs(value) <= FURTHEST for value in head):
        return None
    for symbol, sure in ((False, _is_drawing), (True, _is_symbol)):
        if sure(head) and _begins_well(data, head, symbol):
            return symbol
    return None


def _is_drawing(head):
    after, starts = head[NEXT], [head[place] for place in STARTS]
    return (
        after == head[AGAIN]
        and after.is_integer()
        and after >= FIRST
        and head[SHEET] in range(len(SHEETS))
        and head[SCALE] > 0
        and math.isclose(head[ACROSS] * head[SCALE], 1, rel_tol=1e-4)
        and math.isclose(head[UP] * head[SCALE], 1, rel_tol=1e-4)
        and all(start.is_integer() and (not start or FIRST <= start < after) for start in starts)
        and sorted(filter(None, starts)) == list(filter(None, starts))
    )


def _is_symbol(head):
    last = {head[place] for place in LAST}
    left, bottom, right, top = (head[place] for place in BOX)
    return (
        len(last) == 1
        and head[LAST[0]].is_integer()
        and head[LAST[0]] >= FIRST
        and left < right
        and bottom < top
        and not any(head[SYMBOL_NUMBERS:])
    )


def _begins_well(data, head, symbol):
    """Whether there's something to read after the head. In a drawing, each kind has to begin where that says."""
    end = (int(head[LAST[0]]) if symbol else int(head[NEXT]) - 1) * RECORD
    if end == HEAD:
        return True
    items, _, _ = _items(data, end)
    place, begins = FIRST, {}
    for item in items:
        begins.setdefault(item.kind, place)
        place += len(item.data) // RECORD
    return bool(items) and (symbol or all(head[kind] == begins[kind] for kind in begins if kind in STARTS))
