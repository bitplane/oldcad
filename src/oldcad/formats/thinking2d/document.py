"""The parts of a Thinking2D 3.0 file, as they're stored.

It's a list of the things that were drawn, in that order, saved with Microsoft's MFC library: how many there
are, and then each with a tag for its kind. The first of a kind has the kind's name in the place of the tag, and
the others have the number of that name, where names and things are counted together from 1.

All of them start with two points and a colour. Numbers have their low byte first and are hundredths of a
millimetre in the way that the program starts, with y going up from the top of the sheet. So it's nearly always
below 0.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

VERSION = 3  # of every kind of thing
NEW_KIND = 0xFFFF  # a tag that has a name after it
BIG = 0x7FFF  # a tag for a number that doesn't fit in one
KIND = 0x8000  # is added to the number of a name, and not to the number of a thing
BIG_KIND = 0x80000000
LONG = 0xFF  # a text whose length is in the next two bytes
WIDE = 0xFFFE

LINE, BEZIER, POLYGON, THREAD = "CLine", "CBezier", "CPolygon", "CTrigon"
RECTANGLE, ROUNDED, CIRCLE = "CRectangle", "CRectRound", "CCircle"
FILLED_RECTANGLE, FILLED_ROUNDED, FILLED_CIRCLE = "CRectFill", "CRectRoundFill", "CCircleFill"
ARC, CHORD, PIE, FILLED_CHORD, FILLED_PIE = "CArc", "CChord", "CPie", "CChordFill", "CPieFill"
TEXT, MEASURE, FLOOD = "CText", "CMeasure", "CFloodFill"

# How many points and other numbers each has. In front of the numbers of the last two there's a text.
PEN = 3  # a width, whether there's a cross in the middle, and a style
FILL = 2  # a style, and whether there's a cross
PARTS = {
    LINE: (2, 2),
    POLYGON: (3, 3),
    THREAD: (2, 2),
    FLOOD: (2, 2),
    **dict.fromkeys((RECTANGLE, ROUNDED, CIRCLE), (2, PEN)),
    **dict.fromkeys((FILLED_RECTANGLE, FILLED_ROUNDED, FILLED_CIRCLE), (2, FILL)),
    **dict.fromkeys((ARC, CHORD, PIE, BEZIER), (4, PEN)),
    **dict.fromkeys((FILLED_CHORD, FILLED_PIE), (4, FILL)),
    TEXT: (2, 0),
    MEASURE: (2, 1),
}
WITH_TEXT = TEXT, MEASURE
FURTHEST = 1 << 31

CUT = "The file is cut short"


@dataclass
class Record:
    """One thing that was drawn."""

    kind: str
    points: list
    colour: int = 0  # blue, green and red, in that order from the highest byte that's used
    numbers: tuple = ()  # the ones that only its kind has
    text: bytes = b""

    def to_bytes(self):
        first, more = self.points[:2], self.points[2:]
        found = struct.pack("<4iI", *first[0], *first[1], self.colour)
        found += b"".join(struct.pack("<2i", *point) for point in more)
        if self.kind in WITH_TEXT:
            size = len(self.text)
            found += bytes([size]) if size < LONG else struct.pack("<BH", LONG, size)
            found += self.text
        return found + struct.pack(f"<{len(self.numbers)}i", *self.numbers)


@dataclass
class Document:
    records: list = field(default_factory=list)  # one can be there twice, or be None if there's nothing in its place
    problem: str = ""
    rest: bytes = b""  # what couldn't be read
    count: int | None = None  # how many there should be, if it isn't as many as there are

    @classmethod
    def parse(cls, data, tolerant=False):
        document = _read(data)
        if document is None:
            raise UnknownFormat("Not a Thinking2D drawing")
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        count = len(self.records) if self.count is None else self.count
        found = [struct.pack("<H", count) if count < 0xFFFF else struct.pack("<HI", 0xFFFF, count)]
        numbers, last = {}, 0  # of the names, and of each thing
        for record in self.records:
            if record is None:
                found.append(bytes(2))
                continue
            if id(record) in numbers:
                found.append(_tag(numbers[id(record)]))
                continue
            if record.kind in numbers:
                found.append(_tag(numbers[record.kind], True))
            else:
                last += 1
                numbers[record.kind] = last
                name = record.kind.encode("ascii")
                found.append(struct.pack("<3H", NEW_KIND, VERSION, len(name)) + name)
            last += 1
            numbers[id(record)] = last
            found.append(record.to_bytes())
        return b"".join(found) + self.rest


def _tag(number, kind=False):
    if number < BIG:
        return struct.pack("<H", number | KIND * kind)
    return struct.pack("<HI", BIG, number | BIG_KIND * kind)


class _Bytes:
    """Takes a file apart from its start."""

    def __init__(self, whole):
        self.whole = whole
        self.place = 0
        self.known = [None]  # each name and thing, by its number

    def take(self, size):
        found = self.whole[self.place : self.place + size]
        if len(found) < size:
            raise FormatError(CUT)
        self.place += size
        return found

    def unpack(self, form):
        return struct.unpack(form, self.take(struct.calcsize(form)))

    def count(self):
        (count,) = self.unpack("<H")
        if count == 0xFFFF:
            (count,) = self.unpack("<I")
            if count < 0xFFFF:
                raise FormatError("The number of things in it is damaged")
        return count

    def text(self):
        (size,) = self.unpack("<B")
        if size == LONG:
            (size,) = self.unpack("<H")
            if size >= WIDE or size < LONG:
                raise FormatError("There's a text of a kind that the program doesn't have")
        return self.take(size)

    def kind(self):
        """The kind of the next thing. It's a thing instead if that has been there already, or None."""
        (tag,) = self.unpack("<H")
        if tag == 0:
            return None
        if tag == NEW_KIND:
            version, size = self.unpack("<2H")
            if version != VERSION or size > max(map(len, PARTS)):
                raise FormatError("There's a kind of thing that oldcad doesn't know")
            name = self.take(size).decode("ascii", "replace")
            if name not in PARTS or name in self.known:
                raise FormatError("There's a kind of thing that oldcad doesn't know")
            self.known.append(name)
            return name
        named, number = tag & KIND, tag & ~KIND
        if number == BIG:
            (tag,) = self.unpack("<I")
            named, number = tag & BIG_KIND, tag & ~BIG_KIND
            if number < BIG:
                raise FormatError("There's a tag that's damaged")
        found = self.known[number] if 0 < number < len(self.known) else None
        if found is None or isinstance(found, str) != bool(named):
            raise FormatError("There's a tag that's damaged")
        return found

    def record(self):
        kind = self.kind()
        if not isinstance(kind, str):
            return kind
        points, numbers = PARTS[kind]
        *places, colour = self.unpack("<4iI")
        places += self.unpack(f"<{2 * points - 4}i")
        text = self.text() if kind in WITH_TEXT else b""
        numbers = self.unpack(f"<{numbers}i")
        record = Record(kind, list(zip(places[::2], places[1::2], strict=True)), colour, numbers, text)
        self.known.append(record)
        return record


def _read(data):
    """What's in a file, up to where it goes wrong, or None if it isn't one of these.

    Other programs that were made with the same library have files like this too. It has to start with something
    whole of a kind that this program has, whose colour could be one.
    """
    start = _Bytes(data)
    document = Document()
    try:
        count = start.count()
        place = start.place
        while len(document.records) < count:
            document.records.append(start.record())
            place = start.place
    except FormatError as error:
        if not document.records:
            return None
        document.problem, document.count = str(error), count
    document.rest = data[place:]
    if document.rest and not document.problem:
        document.problem = "There's something after the end of the drawing"
    if not document.records:
        return None if document.rest else document
    first = document.records[0]
    if not isinstance(first, Record) or first.colour >> 24:
        return None
    if len(document.records) == 1 and document.problem not in ("", CUT):
        return None
    return document


def accepts(data):
    """Whether it's a drawing, even a damaged one.

    One with nothing in it is only two zeros. Those could be from anything, so they don't count here.
    """
    return any(data[:3]) and _read(data) is not None
