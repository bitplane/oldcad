"""The records of a TurboDraw drawing, as they're stored.

A file is a row of 16 bytes about the sheet and the screen, and then the program's own list in memory: 16 bytes for
each line, arc or letters. What doesn't fit in one goes on in the next. The bytes that a record doesn't use have
whatever was there before.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MORE, LINE, ELLIPSE, THROUGH, BEZIER, NAME, DOT, RING, ARROW, TEXT, ARC = 0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 13
# How many numbers each has. The rest of its bytes don't mean anything.
NUMBERS = {LINE: 4, ELLIPSE: 4, THROUGH: 6, BEZIER: 8, DOT: 2, RING: 2, ARROW: 4, TEXT: 2, ARC: 5}
LAST_TYPE = 15
STARTS, GOES_ON = 0x80, 0x40  # the bits for the first of an object, and for one that the next record belongs to
COLOURS = 8

ROW = 16
DATA = 12  # bytes of each record that are its own
LETTERS = 4  # bytes before the first letter of a text
RELEASE = 14  # in every file
FURTHEST = 0xFFFF  # that a place can be from the top left corner
SHEETS = 18
STEP = 3200  # an eighth of an inch, in units for every 64 dots of the screen
FIRST_LINK = 0x3000
CUT = "The file is cut short"


@dataclass
class Header:
    sheet: int = 0
    dots: tuple = (356, 457)  # how many units 64 dots of the screen are, across and down
    steps: tuple = (9, 7)  # dots to an eighth of an inch
    height: int = 799  # of what can be printed, in hundredths of an inch, or 1 or 2 less

    @classmethod
    def parse(cls, data):
        """The header, or None if it's from something else."""
        if len(data) < ROW:
            return None
        nothing, release, sheet, *dots, across, down, height = struct.unpack("<8H", data[:ROW])
        if nothing or release != RELEASE or sheet >= SHEETS or not all(100 <= size <= STEP for size in dots):
            return None
        whole = [round(STEP / size) for size in dots]
        half = [(size + 1) // 2 for size in whole]  # on the biggest sheets
        if [across, down] not in (whole, half) or not 100 <= height <= 10000:
            return None
        return cls(sheet, tuple(dots), (across, down), height)

    def to_bytes(self):
        return struct.pack("<8H", 0, RELEASE, self.sheet, *self.dots, *self.steps, self.height)


@dataclass
class Element:
    """One thing in the list, with all of its records put together."""

    type: int
    style: int = 0  # its line or its font, and 8 for each colour
    data: bytes = b""
    first: bool = True  # of an object
    styles: tuple = ()  # of the records that go on with it, if they aren't the same

    @classmethod
    def new(cls, kind, numbers=(), letters=b"", style=0, first=True):
        """One with zeros in all that it doesn't use."""
        data = struct.pack(f"<{len(numbers)}H", *(number & 0xFFFF for number in numbers)) + letters
        return cls(kind, style, data + bytes(-len(data) % DATA), first)

    @property
    def whole(self):
        """Whether it has all its numbers."""
        return 2 * NUMBERS.get(self.type, 0) <= len(self.data)

    @property
    def look(self):
        return self.style & 7

    @property
    def colour(self):
        return self.style >> 3

    @property
    def numbers(self):
        count = NUMBERS.get(self.type, 0)
        return struct.unpack(f"<{count}H", self.data[: 2 * count])

    @property
    def points(self):
        numbers = self.numbers[:4] if self.type == ARC else self.numbers
        return list(zip(numbers[::2], numbers[1::2], strict=True))

    @property
    def sweep(self):
        """How far an arc bulges. It goes clockwise if it's less than 0."""
        number = self.numbers[4]
        return number - 0x10000 if number & 0x8000 else number

    @property
    def letters(self):
        return self.data[LETTERS if self.type == TEXT else 0 :].partition(b"\0")[0]

    def records(self):
        """What each of its records has after the link to the next."""
        rows = [self.data[start : start + DATA] for start in range(0, len(self.data), DATA)]
        for number, row in enumerate(rows):
            goes_on = GOES_ON if number < len(rows) - 1 else 0
            first = STARTS if self.first and not number else 0
            style = self.styles[number - 1] if number and self.styles else self.style
            yield bytes([MORE if number else self.type, style | first | goes_on]) + row


@dataclass
class Document:
    header: Header = field(default_factory=Header)
    elements: list = field(default_factory=list)
    links: tuple | None = field(default=None, repr=False)  # where each record was in memory, if it's from a file
    problem: str = field(default="", compare=False)

    @classmethod
    def parse(cls, data, tolerant=False):
        header = Header.parse(data)
        if not header:
            raise UnknownFormat("Not a TurboDraw drawing")
        document = cls(header)
        try:
            document._read(data)
        except FormatError as error:
            if not tolerant:
                raise
            document.problem = str(error)
        return document

    def _read(self, data):
        links, groups = [], []
        try:
            for place in range(ROW, len(data) - ROW + 1, ROW):
                link, kind, style = struct.unpack_from("<HBB", data, place)
                going_on = bool(groups) and bool(groups[-1][-1][1] & GOES_ON)
                if kind > LAST_TYPE or going_on != (kind == MORE) or links and not links[-1]:
                    raise FormatError(f"There's something unknown at {place}")
                if kind != MORE:
                    groups.append([])
                groups[-1].append((kind, style, bytes(data[place + ROW - DATA : place + ROW])))
                links.append(link)
            if len(data) % ROW or links and links[-1] or groups and groups[-1][-1][1] & GOES_ON:
                raise FormatError(CUT)
        finally:
            self.links = tuple(links)
            self.elements = [element for element in map(_element, groups) if element.whole]
        if len(self.elements) < len(groups):
            raise FormatError("A curve doesn't have all its points")

    def to_bytes(self):
        rows = [row for element in self.elements for row in element.records()]
        links = self.links
        if links is None:
            links = [(FIRST_LINK + number) % FURTHEST + 1 for number in range(len(rows))]
            links[-1:] = [0] * len(links[-1:])
        found = (struct.pack("<H", link) + row for link, row in zip(links, rows, strict=True))
        return self.header.to_bytes() + b"".join(found)


def _element(rows):
    """An element from the type, the style and the rest of each of its records."""
    (kind, style, _), *more = rows
    styles = tuple(look & ~(STARTS | GOES_ON) for _, look, _ in more)
    plain = style & ~(STARTS | GOES_ON)
    styles = () if all(look == plain for look in styles) else styles
    return Element(kind, plain, b"".join(data for _, _, data in rows), bool(style & STARTS), styles)


def accepts(data):
    """Whether it's a TurboDraw drawing, going by its header and its first record."""
    if not Header.parse(data):
        return False
    return len(data) < ROW + 4 or 0 < data[ROW + 2] <= LAST_TYPE
