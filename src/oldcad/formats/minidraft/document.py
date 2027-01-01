"""What's in a MiniDraft file, as it's stored.

A drawing has a header of 64 bytes, and then a record for each thing in it. A block only has the records.
Numbers have their high byte first. Places are in dots of the screen at its normal size, with y going up,
and angles are in tenths of a degree, anticlockwise.
"""

import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEADER = 64
TITLE = 36  # bytes for the program's name and version
MAGIC = re.compile(rb"MiniDraft v\d|MINIDRAF v\d")
VERSION = b"MiniDraft v1.10 Aug 1992 J. Taylor\r\n"
SETTINGS = struct.Struct(">4hBB7hB3s")
(LINE, CIRCLE, ARC, LABEL, BOX, POLYGON, ELLIPSE, ELLIPSE_ARC, POLYLINE, TEXT) = range(10)
LINES = LINE, ARC, ELLIPSE_ARC, POLYLINE
AREAS = CIRCLE, BOX, POLYGON, ELLIPSE
# How many numbers come before the look of each, for the ones that always have as many.
COUNTS = {LINE: 4, CIRCLE: 3, ARC: 5, LABEL: 2, BOX: 4, ELLIPSE: 4, ELLIPSE_ARC: 6, TEXT: 4}
LOOK = 6  # bytes. A polygon has one less
NINE_PINS, MORE_PINS = 5, 39  # printers, with 9 and 24 pins
INCH = {NINE_PINS: 72, MORE_PINS: 180}  # how many dots of each printer are in one
CORNER = 1000, 1000  # where the bottom left of a sheet on its side always is
TOP = 1399  # where the top of an upright one is
SMALLEST, LARGEST = 50, 2000  # millimetres that a side of the sheet can have. Old versions left dots in their place


@dataclass
class Header:
    title: bytes = VERSION
    origin: tuple = (1100, 1100)  # the mark that the program measures from
    offset: tuple = CORNER  # the bottom left of what the window showed
    printer: int = MORE_PINS
    two: int = 2  # nobody knows what this is
    columns: int = 125  # lines of dots that the printer makes for a page
    dots: int = 719  # in each of those
    landscape: int = 1
    grid: int = 10
    size: tuple = (203, 279)  # of the sheet in millimetres, when it's upright
    pins: int = 2  # of a printer with 24 for each dot of the screen
    code: int = 8  # for the size of the sheet
    pages: bytes = b"\1\1\1"

    @classmethod
    def parse(cls, data):
        x, y, left, low, printer, two, columns, dots, landscape, grid, wide, high, *last = SETTINGS.unpack(
            data[TITLE:HEADER]
        )
        found = printer, two, columns, dots, landscape, grid, (wide, high), *last
        return cls(bytes(data[:TITLE]), (x, y), (left, low), *found)

    def to_bytes(self):
        numbers = self.printer, self.two, self.columns, self.dots, self.landscape, self.grid, *self.size
        return self.title + SETTINGS.pack(*self.origin, *self.offset, *numbers, self.pins, self.code, self.pages)

    @property
    def sheet(self):
        """How wide and high the sheet is in millimetres, or None if the file doesn't say."""
        if not all(SMALLEST <= side <= LARGEST for side in self.size) or not self.dot:
            return None
        return self.size[::-1] if self.landscape else self.size

    @property
    def corner(self):
        """Where the bottom left of the sheet is."""
        return CORNER if self.landscape else (CORNER[0], TOP - self.sheet[1] / self.dot)

    @property
    def dot(self):
        """How many millimetres on paper a dot of the screen is, or 0 if the file doesn't say."""
        if self.printer not in INCH or not 1 <= self.pins <= 3:
            return 0
        return 25.4 / INCH[self.printer] * (self.pins if self.printer == MORE_PINS else 1)


@dataclass
class Record:
    kind: int
    numbers: tuple
    look: bytes
    guide: int = 0
    text: bytes = b""
    spare: bytes = b""  # to make it end at an even place

    @property
    def points(self):
        return list(zip(self.numbers[::2], self.numbers[1::2], strict=True))

    def to_bytes(self):
        start, numbers = bytes((self.guide, self.kind)), struct.pack(f">{len(self.numbers)}h", *self.numbers)
        if self.kind == POLYGON:
            return start + self.look + bytes([len(self.numbers) // 2]) + numbers
        if self.kind == POLYLINE:
            return start + self.look + struct.pack(">H", len(self.numbers) // 2) + numbers
        text = bytes([len(self.text)]) + self.text + self.spare if self.kind in (LABEL, TEXT) else b""
        return start + numbers + self.look + text


@dataclass
class Document:
    header: Header | None = None  # which a block doesn't have
    records: list = field(default_factory=list)
    problem: str = ""
    rest: bytes = b""  # what couldn't be read after that

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a MiniDraft drawing")
        document, place = cls(), 0
        if MAGIC.match(data):
            if len(data) < HEADER:
                raise FormatError("The file is cut short")
            place, document.header = HEADER, Header.parse(data)
        try:
            while place < len(data):
                record, place = _record(data, place)
                document.records.append(record)
        except FormatError as error:
            if not tolerant:
                raise
            document.problem, document.rest = str(error), bytes(data[place:])
        return document

    def to_bytes(self):
        start = self.header.to_bytes() if self.header else b""
        return start + b"".join(record.to_bytes() for record in self.records) + self.rest


def _record(data, place):
    """The record that starts at a place, and where the next one does."""

    def take(size):
        nonlocal place
        found = bytes(data[place : place + size])
        if len(found) < size:
            raise FormatError("The file is cut short")
        place += size
        return found

    guide, kind = take(2)
    if kind > TEXT:
        raise FormatError("There's a kind of record that oldcad doesn't know")
    look, count = b"", COUNTS.get(kind)
    if kind == POLYGON:
        look, count = take(LOOK - 1), 2 * take(1)[0]
    elif kind == POLYLINE:
        look, count = take(LOOK), 2 * int.from_bytes(take(2), "big")
    numbers = struct.unpack(f">{count}h", take(2 * count))
    record = Record(kind, numbers, look or take(LOOK), guide)
    if kind in (LABEL, TEXT):
        record.text = take(take(1)[0])
        record.spare = take(place % 2)
    return record, place


def accepts(data):
    """Whether it could be one, from the start of a drawing or all of a block."""
    if MAGIC.match(data):
        return True
    place = 0
    while place < len(data):
        try:
            record, place = _record(data, place)
        except FormatError:
            return False
        if not _usual(record):
            return False
    return bool(data)


def _usual(record):
    """Whether everything about a record is something that the program could have put there."""
    look, numbers = record.look, record.numbers
    if record.guide > 1:
        return False
    if record.kind in LINES:
        width, colour, style, start, end, mode = look
        angles = numbers[-2:] if record.kind in (ARC, ELLIPSE_ARC) else ()
        usual = 0 < width < 128 and colour < 2 and 0 < style < 8 and start < 3 and end < 3 and 0 < mode < 5
        usual = usual and all(0 <= angle <= 3600 for angle in angles)
        return usual and (record.kind != POLYLINE or len(numbers) > 1)
    if record.kind in AREAS:
        interior, colour, style, edge, mode = look[:5]
        usual = interior < 4 and colour < 2 and style < 25 and edge < 2 and 0 < mode < 5
        return usual and (record.kind != POLYGON or len(numbers) > 2)
    if not record.text or any(letter < 32 for letter in record.text):
        return False
    if record.kind == LABEL:
        angle, height, _, colour, mode = struct.unpack(">H4B", look)
        return angle <= 3600 and height > 0 and colour < 2 and 0 < mode < 5
    _, interior, colour, style, font, mode = look
    usual = interior < 4 and colour < 2 and style < 25 and font < 4 and 0 < mode < 5
    return usual and 0 <= numbers[2] <= 3600 and numbers[3] > 0
