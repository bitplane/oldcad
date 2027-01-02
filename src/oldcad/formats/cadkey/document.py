"""The parts of a CADKEY part or pattern, as they're stored.

After a head there are records, each with a class, a type and how long it is. Settings come first, then the views, and
then the objects. Lines and the like have their places in space. Anything round, and every text, is flat in one of the
views. Lengths are in the unit of the part, and angles are in radians.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

PART, PATTERN = b"\xa5\x0f\xf0\x5a", b"\x21\x84\x48\x12"
HEAD, RECORD = 542, 8  # bytes before the first record, and before the data of each
MARK = 255  # which every record has in its fourth byte
SETTINGS, PATTERN_SETTINGS, VIEW, WINDOW, COLOURS, LEVEL = (1, 200), (7, 200), (5, 129), (10, 201), (10, 205), (10, 130)
BLOCK = 10  # points of a polyline that are together
LEFTOVERS = 110  # bytes that can be in an angle, with nothing in them
OTHER_WINDOW, LAST = (10, 204), (11, 206)
POINT, LINE, ARC, CONIC, SPLINE, POLYGON, POLYLINE = ((2, number) for number in range(1, 8))
HATCH, HATCHED, NOTE = (2, 19), (2, 150), (3, 15)
LENGTH, RADIUS, DIAMETER, ANGLE, LABEL, ARROW, WITNESS = ((4, number) for number in (11, 12, 13, 14, 16, 17, 18))
OBJECTS = {2, 3, 4}  # the classes of what's drawn
# The least that each can have, in bytes.
NEEDS = {
    POINT: 88, LINE: 112, ARC: 112, CONIC: 212, SPLINE: 144, POLYGON: 70, POLYLINE: 80, HATCH: 140, HATCHED: 80,
    NOTE: 133, LENGTH: 133, RADIUS: 133, DIAMETER: 133, ANGLE: 133, LABEL: 133, ARROW: 150, WITNESS: 150, VIEW: 146,
    WINDOW: 56, LEVEL: 38, SETTINGS: 42, COLOURS: 24,
}  # fmt: skip
IN_SPACE = {POINT, LINE, POLYGON, POLYLINE}  # and not flat in a view
WORDED = {LENGTH, RADIUS, DIAMETER, ANGLE, LABEL}  # which begin like a text
LEVELS = 256
GROUPS, GROUP, GROUP_COUNT = 250, 9, 128  # the place of the names of groups in the settings, and how long each is
GROUPS_USED, GROUP_PARTS = 1402, 1418  # a bit for each group that there is, and 32 bytes of bits for the parts of each
WORDS = 133  # the place of the letters in a text
AFTER = 35  # bytes that come after those in a dimension
SIDE, STROKE, TAIL = 38, 80, 107  # bytes in a helping line and in a line with an arrow, and after those


@dataclass(frozen=True)
class Record:
    """One record, with what comes before its data."""

    data: bytes = field(repr=False)

    @classmethod
    def of(cls, kind, body):
        return cls(struct.pack("<4BI", *kind, 0, MARK, RECORD + len(body)) + body)

    @property
    def kind(self):
        return self.data[0], self.data[1]

    @property
    def body(self):
        return self.data[RECORD:]

    def numbers(self, place, count):
        """Some numbers, with their place in the body."""
        found = self.read(place, f"{count}d")
        if not all(map(math.isfinite, found)):
            raise FormatError("There's a number that isn't one")
        return found

    def points(self, place, count):
        found = self.numbers(place, 3 * count)
        return [found[start : start + 3] for start in range(0, len(found), 3)]

    def read(self, place, form):
        try:
            return struct.unpack_from("<" + form, self.data, RECORD + place)
        except struct.error:
            raise FormatError("A record is too short for what's in it") from None

    def word(self, place):
        return self.read(place, "H")[0]

    # What all the objects have.

    @property
    def number(self):
        return self.read(0, "I")[0]

    @property
    def group(self):
        return self.word(8)

    @property
    def colour(self):
        return self.word(12)

    @property
    def style(self):
        """The type of line, or the font of a text."""
        return self.word(14)

    @property
    def width(self):
        return self.word(16)

    @property
    def view(self):
        return self.word(24)

    @property
    def level(self):
        return self.word(48) or LEVELS

    @property
    def words(self):
        """The letters of a text, and the place after them."""
        end = WORDS + self.word(131)
        if end > len(self.body):
            raise FormatError("A text is longer than its record")
        return self.body[WORDS:end].split(b"\0")[0], end


@dataclass
class Document:
    head: bytes
    records: list = field(default_factory=list)
    rest: bytes = b""  # of something that has no end
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a CADKEY part or pattern")
        start = struct.unpack_from("<I", data, 4)[0]
        new = cls(bytes(data[:start]))
        if start > len(data):
            raise FormatError("The file is cut short before its first record")
        while start < len(data):
            long = struct.unpack_from("<I", data, start + 4)[0] if start + RECORD <= len(data) else 0
            if long < RECORD or data[start + 3] != MARK or start + long > len(data):
                new.rest = bytes(data[start:])
                new.problem = "The file is cut short or damaged"
                break
            record = Record(bytes(data[start : start + long]))
            if long - RECORD < NEEDS.get(record.kind, 0):
                new.problem = "A record is too short for what's in it"
            new.records.append(record)
            start += long
        if new.problem and not tolerant:
            raise FormatError(new.problem)
        return new

    def to_bytes(self):
        return b"".join((self.head, *(record.data for record in self.records), self.rest))

    @property
    def is_pattern(self):
        return self.head[:4] == PATTERN

    def of(self, *kinds):
        """The records of some kinds that are long enough."""
        return [record for record in self.records if record.kind in kinds and len(record.body) >= NEEDS[record.kind]]

    @property
    def objects(self):
        return [record for record in self.records if record.kind[0] in OBJECTS and len(record.body) >= 64]

    @property
    def settings(self):
        return next(iter(self.of(SETTINGS)), None)


def accepts(data):
    if data[:4] not in (PART, PATTERN) or len(data) < 12:
        return False
    return 12 <= struct.unpack_from("<I", data, 4)[0] <= 0x10000
