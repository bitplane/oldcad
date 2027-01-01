"""The records in a MacDraft 1.2 file, for the Macintosh.

The data fork is all there is. It starts with the settings of the window, which have scraps
of memory between them. Then there's a record for each object, with its length first, from the
back of the drawing to the front. The members of a group are after its own record, up to a
length of 0. Another 0 is the end of the drawing, and after that are the fill patterns that
the user changed. The rest is 120 bytes of whatever was in memory, with their length first.
"""

import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.macdraft import tables
from oldcad.shared import macfile
from oldcad.shared.macfile import MacFile

MARK = bytes.fromhex("000200000002026202620000")  # the version, and how long the settings are, twice
START = 0x272  # of the records
MAC_TYPE, CREATOR = b"DRWG", b"MDFT"

SCALE = 0x108  # places in the settings. This is the code for the scale and the units
RATIO, METRIC, FRACTIONS, SHOWS_FEET, SHOWS_INCHES = 0x16E, 0x172, 0x176, 0x178, 0x179
HEIGHT, WIDTH, PAGES = 0x186, 0x188, 0x244  # of the sheet, and how many pages it is across and down
RULERS = 0x1CE, 0x1F6  # what goes with the scale, twice
GRID, SCALE_NUMBER = 0x220, 0x266
LAST_POINT = 0x232

LABEL, GROUP, TEXT, RECTANGLE, ROUNDED, OVAL = 0x00, 0x04, 0x0C, 0x14, 0x18, 0x1C
CIRCLE, WIDE_CIRCLE, ARC, WIDE_ARC = 0x24, 0x28, 0x30, 0x34  # by the radius, or by the diameter or three points
POLYGON, SMOOTHED, FREEHAND, LEVEL, UPRIGHT = 0x38, 0x3C, 0x40, 0x44, 0x48
WITH_POINTS = POLYGON, SMOOTHED, FREEHAND, LEVEL, UPRIGHT

ARROW_AT_END, ARROW_AT_START, MEASURED, DASHED = 0x08, 0x10, 0x20, 0x40  # in byte 11
LOCKED = 0x80  # in byte 12
MIRRORED, METRIC_UNIT, FIRST_METRIC_UNIT = 0x200, 0xC00, 0x400  # in the word at 14
BOLD, ITALIC, UNDERLINED = 1, 2, 4

HAS_LABEL = b"\x01\0\0\0"  # at 28 for a line that's measured, and the program adds an address to it

SHORT = 16  # as much as some programs look at first
LEAST_RECORD, LEAST_SHAPE, LEAST_TEXT = 24, 40, 58
DEEPEST = 100  # groups in groups
PATTERN = 30  # the length of a changed pattern
LEFTOVERS = 120  # bytes of memory at the very end, which the program wants to have there
END = bytes(8) + struct.pack(">I", LEFTOVERS) + bytes(LEFTOVERS)  # of a new file


@dataclass
class Record:
    """An object. A group has more of them in it."""

    data: bytes
    members: list = field(default_factory=list)

    @property
    def kind(self):
        return self.data[8] & 0x7C

    @property
    def weight(self):
        """The number of its line's width, from 0."""
        return (self.data[8] & 3) << 1 | self.data[9] >> 7

    @property
    def ink(self):
        """The pattern that its line is drawn with."""
        return self.data[9] >> 1 & 63

    @property
    def fill(self):
        return (self.data[9] & 1) << 5 | self.data[10] >> 3

    @property
    def side(self):
        """Where its line is: 0 for inside the shape, 1 for the middle, or 2 for outside."""
        return self.data[10] >> 1 & 3

    @property
    def flags(self):
        return self.data[11]

    @property
    def scale(self):
        """The code for what its sizes are in."""
        return self.data[12] & 0x7F

    @property
    def position_scale(self):
        """The same for its place, which stays in the old units if the others are converted."""
        return self.data[13] & 0x7F

    @property
    def turn(self):
        """Its angle in degrees, clockwise, and whether it's mirrored from left to right before that."""
        word = self.numbers("H", 14)[0]
        return word & 0x1FF, bool(word & MIRRORED)

    @property
    def page_box(self):
        """The top, left, bottom and right on the paper, in 576ths of an inch."""
        return self.numbers("4h", 16)

    @property
    def position(self):
        """How far down and across the point is that everything else is measured from."""
        return self.numbers("2h", 24)

    @property
    def box(self):
        """The top, left, bottom and right before it's turned. A line's bottom and right only go half way."""
        return self.numbers("4h", 32)

    @property
    def points(self):
        """The places down and across of the corners of a line, where a closed one ends where it starts."""
        count = self.numbers("H", 40)[0] + 1
        values = self.numbers(f"{2 * count}h", 42)
        return list(zip(values[::2], values[1::2], strict=True))

    @property
    def text(self):
        """The letters, and whether they stay the same size on paper if the scale changes."""
        count = self.numbers("h", 54)[0]
        if LEAST_TEXT + abs(count) > len(self.data):
            raise FormatError("A text is cut short")
        return self.data[LEAST_TEXT : LEAST_TEXT + abs(count)].decode("mac_roman"), count < 0

    def numbers(self, layout, start):
        if start + struct.calcsize(">" + layout) > len(self.data):
            raise FormatError("An object is cut short")
        return struct.unpack_from(">" + layout, self.data, start)

    def to_bytes(self):
        inside = b"".join(member.to_bytes() for member in self.members)
        return struct.pack(">H", len(self.data)) + self.data + (inside + bytes(2) if self.kind == GROUP else b"")


@dataclass
class Document:
    settings: bytes
    records: list = field(default_factory=list)
    end: bytes = b""  # from the 0 at the end of the drawing
    file: MacFile = field(default_factory=lambda: MacFile(b""))  # that it was in
    problem: str = ""

    @classmethod
    def parse(cls, content, tolerant=False):
        file = MacFile.parse(content, (MAC_TYPE,))
        data = file.data
        if not data.startswith(MARK):
            raise UnknownFormat("Not a drawing from MacDraft 1.2")
        if len(data) < START:
            raise FormatError("The file is cut short, before any of the drawing")
        document = cls(data[:START], file=file)
        try:
            document._read(data)
        except FormatError as error:
            if not tolerant:
                raise
            document.problem = str(error)
        return document

    def _read(self, data):
        place, lists = START, [self.records]
        while lists:
            if place + 2 > len(data):
                raise FormatError("The file is cut short, in the objects")
            size = struct.unpack_from(">H", data, place)[0]
            if not size:
                lists.pop()
                if not lists:
                    self.end = data[place:]
                place += 2
                continue
            if size < LEAST_RECORD:
                raise FormatError("An object has the wrong size")
            place += 2
            if place + size > len(data):
                raise FormatError("The file is cut short, in the objects")
            record = Record(data[place : place + size])
            lists[-1].append(record)
            place += size
            if record.kind == GROUP:
                if len(lists) > DEEPEST:
                    raise FormatError("There are too many groups in groups")
                lists.append(record.members)

    def to_bytes(self):
        """The bytes of the file, with its settings just as they are here."""
        data = self.settings + b"".join(record.to_bytes() for record in self.records) + self.end
        return replace(self.file, data=data).to_bytes()

    def number(self, place):
        return struct.unpack_from(">H", self.settings, place)[0]

    @property
    def scale(self):
        return self.number(SCALE)

    @property
    def patterns(self):
        """The rows of dots in each fill, with the ones that the user has changed."""
        found = list(tables.PATTERNS)
        place = 8
        while self.end[place : place + 2] == struct.pack(">H", PATTERN) and place + 2 + PATTERN <= len(self.end):
            number = struct.unpack_from(">H", self.end, place + 6)[0]
            if number < len(found):
                found[number] = tuple(self.end[place + 24 : place + 32])
            place += 2 + PATTERN
        return tuple(found)


def accepts(content):
    """Whether it could be one, from as much of the start of it as there is."""
    if not macfile.accepts(content, (MAC_TYPE,), MARK):
        return False
    if len(content) != SHORT and len(content) <= macfile.HEADER and not content.startswith(MARK):
        return False  # only a name, and a whole file is more than that
    data = MacFile.parse(content, (MAC_TYPE,)).data if len(content) > macfile.HEADER else content
    if len(data) < START:
        return True
    scale, height, width = (struct.unpack_from(">H", data, place)[0] for place in (SCALE, HEIGHT, WIDTH))
    return scale in tables.SCALES and bool(height and width)
