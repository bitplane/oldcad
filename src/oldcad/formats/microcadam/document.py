"""What's in a Micro CADAM drawing, as it is in the file.

A file has a header, a table with a place for each element, and a record for each of the
places that's in use. Elements that are in the same view and of the same sort are in a
ring, which starts and ends at the view.
"""

import re
import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat

HEADER = 0x100
TABLE = HEADER + 8
ENTRY = struct.Struct("<HHBBBBHHHHHHHH")
STEP = 6  # from the number of one element to the next, which is how many words a place in the table has
MOST_WORDS = 0xFFFF  # in the table, and in all of the records
MOST_ELEMENTS = (MOST_WORDS - 1) // STEP
START = re.compile(rb"\0\x01[!-~]{1,6}00[ -~]*")

POINT, LINE, CIRCLE, CURVE, MULTILINE = 1, 2, 3, 15, 21
TEXT, ORIGIN, DITTO, SYMBOL, GRID = 1000, 2000, 2001, 2002, 2004
PROGRAM, VIEWS, DETAILS, SYMBOLS, VIEW, MATRIX, DETAIL = 3001, 3002, 3003, 3004, 3005, 3006, 3007
ATTRIBUTE, VALUE, SET, ISO_DIMENSION, DIMENSION, ARROW, LIBRARY, SETTINGS = (
    3008,
    3009,
    3012,
    3015,
    3016,
    3018,
    3099,
    3100,
)
OWNERS = {VIEW, DETAIL, LIBRARY}
RINGS = 8  # in each owner: points, lines, circles, curves, texts, places, groups and more points
RING_OF = {POINT: 0, LINE: 1, CIRCLE: 2, CURVE: 3, MULTILINE: 3, TEXT: 4, ORIGIN: 5, DITTO: 5, SYMBOL: 5}  # or 6

# What was in the window when it was filed, what the program needs, and what isn't hidden.
ON_SCREEN, SYSTEM, SHOWN = 0x2000, 0x4000, 0x8000  # flags


@dataclass
class Element:
    number: int
    kind: int
    data: bytes  # its record, without the length and number at the start
    flags: int = SHOWN | ON_SCREEN
    style: int = 0
    colour: int = 0
    end: int = 0  # what's drawn at the end of a line
    start: int = 0
    owner: int = 0  # the view or detail that it's in
    spare: int = 0
    order: int = 0  # it was the how-manyth to be made
    group: int = 0  # where the note is that says what it's part of
    attribute: int = 0  # and what's written about it
    before: int = 0  # on its ring
    after: int = 0
    group_note: tuple | None = None  # numbers of elements
    attribute_note: tuple | None = None
    place: int = 0  # of its record, in words

    @property
    def shown(self):
        return bool(self.flags & SHOWN)

    @property
    def sort(self):
        """Which it is of the things that there are of its kind."""
        return self.flags >> 8 & 15

    def reals(self, start=0, count=None):
        """Some numbers one after another, where the start is in words."""
        count = len(self.data) // 4 - start if count is None else count
        if count < 0 or 4 * (start + count) > len(self.data):
            raise FormatError(f"Micro CADAM's element {self.number} is too short")
        return struct.unpack_from(f"<{count}f", self.data, 4 * start)

    def words(self, start=0, count=None):
        """The same for whole numbers of 16 bits."""
        count = len(self.data) // 2 - start if count is None else count
        if count < 0 or 2 * (start + count) > len(self.data):
            raise FormatError(f"Micro CADAM's element {self.number} is too short")
        return struct.unpack_from(f"<{count}H", self.data, 2 * start)

    def listed(self):
        """The numbers in a record that starts with how many there are."""
        count, *numbers = self.words()
        return [number for number in numbers[:count] if number]

    @property
    def record(self):
        return struct.pack("<HH", len(self.data) // 4 + 1, self.number) + self.data


@dataclass
class Plot:
    """What to plot, and how."""

    angle: float
    corner: tuple  # the lower right one
    scale: float
    note_scale: float
    size: tuple


@dataclass
class Document:
    header: bytes  # 256 of them
    elements: dict = field(default_factory=dict)  # by number, in the order that the table has them
    size: int = 0  # places in the table
    made: int = 0  # how many elements there have ever been
    first_free: int = 0
    free: dict = field(default_factory=dict)  # which free place comes after another
    words: int = 0  # in all the records
    rest: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data) or len(data) < TABLE:
            raise UnknownFormat("Not a Micro CADAM drawing")
        table, words, first_free, made = struct.unpack_from("<4H", data, HEADER)
        size, base = (table - 1) // STEP, HEADER + 4 * table
        end = base + 4 * words
        found = cls(bytes(data[:HEADER]), size=size, made=made, first_free=first_free, words=words, rest=data[end:])
        if table % STEP != 1 or len(data) < end:
            found.problem = "The Micro CADAM drawing is cut short"
        for place in range(size):
            if TABLE + ENTRY.size * (place + 1) > len(data):
                break
            fields = ENTRY.unpack_from(data, TABLE + ENTRY.size * place)
            number = 1 + STEP * place
            if not fields[9]:
                found.free[number] = fields[1]
                continue
            element = _element(data, base, number, fields)
            if element:
                found.elements[number] = element
            else:
                found.problem = found.problem or f"Micro CADAM's element {number} is damaged"
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found

    def to_bytes(self):
        """The file. Whatever hasn't got a place for its record yet has to be given one by `lay_out`."""
        table = self.size * STEP + 1
        area = bytearray(4 * self.words)
        found = [self.header, struct.pack("<4H", table, self.words, self.first_free, self.made)]
        for number in range(1, table, STEP):
            element = self.elements.get(number)
            if element is None:
                found.append(ENTRY.pack(0, self.free.get(number, table), *[0] * 12))
                continue
            e = element
            look = e.flags, e.kind, e.style, e.colour, e.end, e.start, e.owner, e.spare, e.order
            found.append(ENTRY.pack(*look, e.place, e.group, e.attribute, e.before, e.after))
            area[4 * e.place : 4 * e.place + 4 + len(e.data)] = e.record
            for place, note in ((e.group, e.group_note), (e.attribute, e.attribute_note)):
                if note is not None:
                    area[4 * place : 4 * place + 8] = struct.pack("<4H", 2, number, *note)
        # The first word of the records is the last of the table.
        return b"".join([*found, bytes(area[4:]) if self.words else b"", self.rest])

    def lay_out(self):
        """Work out what depends on everything else, after some elements were added or taken away."""
        numbers = sorted(self.elements)
        self.size = (max(numbers, default=1) - 1) // STEP + 1
        if self.size > MOST_ELEMENTS:
            raise FormatError("There's too much in the drawing for Micro CADAM")
        end = self.size * STEP + 1
        empty = [number for number in range(1, end, STEP) if number not in self.elements]
        self.free = dict(zip(empty, [*empty, end][1:], strict=True))
        self.first_free = empty[0] if empty else end
        place = 1
        for number in numbers:
            element = self.elements[number]
            element.place, place = place, place + len(element.data) // 4 + 1
            for name in ("group", "attribute"):
                if getattr(element, f"{name}_note") is not None:
                    setattr(element, name, place)
                    place += 2
        if place > MOST_WORDS:
            raise FormatError("There's too much in the drawing for Micro CADAM")
        self.words, self.rest = place, b""

    def kind(self, kind):
        return [element for element in self.elements.values() if element.kind == kind]

    def one(self, kind):
        return next((element for element in self.elements.values() if element.kind == kind), None)

    def rings(self, owner):
        """What's in a view or detail: a list of elements for each sort."""
        words = owner.words()
        found = []
        for place in range(min(RINGS, len(words) // 3)):
            ring, seen, number = [], set(), words[3 * place]
            while number in self.elements and number != owner.number and number not in seen:
                seen.add(number)
                ring.append(self.elements[number])
                number = ring[-1].after
            found.append(ring)
        return found

    @property
    def name(self):
        """What a person calls it: up to 16 letters, and 4 more after a comma."""
        name, more = (_letters(self.header[a:b]) for a, b in ((0x18, 0x28), (0x28, 0x2C)))
        return f"{name},{more}" if more else name

    @property
    def text(self):
        """What was written about the drawing."""
        return _letters(self.header[0x3C:0x76])

    @property
    def per_inch(self):
        """How many of its units there are to an inch."""
        program = self.one(PROGRAM)
        try:
            return program.reals(4, 1)[0] if program else 1
        except FormatError:
            return 1

    @property
    def plot(self):
        if not struct.unpack_from("<H", self.header, 0xAA)[0]:
            return None
        angle, x, y, scale, _, notes, high, wide = struct.unpack_from("<8f", self.header, 0xAE)
        return Plot(angle, (x, y), scale, notes, (wide, high))

    def copy(self):
        """One whose elements can be changed without changing these."""
        return replace(self, elements={number: replace(e) for number, e in self.elements.items()}, free={**self.free})


def accepts(data):
    """Whether it starts like a drawing, with who made it. The first 16 bytes are enough."""
    if not START.fullmatch(data[:18]):
        return False
    if len(data) < TABLE:
        return True
    table, _, first_free, _ = struct.unpack_from("<4H", data, HEADER)
    return table > 1 and first_free % STEP == 1 and data[HEADER + 10 : HEADER + 12] in (b"", b"\xb9\x0b")


def _letters(data):
    return data.split(b"\0")[0].decode("cp437").rstrip()


def _element(data, base, number, fields):
    """An element, or None if its record isn't where the table says."""
    flags, kind, style, colour, end, start, owner, spare, order, place, group, attribute, before, after = fields
    at = base + 4 * place
    if at + 4 > len(data):
        return None
    size, back = struct.unpack_from("<HH", data, at)
    if back != number or not size or at + 4 * size > len(data):
        return None
    notes = []
    for where in (group, attribute):
        note = struct.unpack_from("<4H", data, base + 4 * where) if where and base + 4 * where + 8 <= len(data) else ()
        # The first element uses these for something else.
        notes.append(note[2:] if note[:2] == (2, number) else None)
    look = flags, style, colour, end, start, owner, spare, order, group, attribute, before, after
    return Element(number, kind, bytes(data[at + 4 : at + 4 * size]), *look, *notes, place)
