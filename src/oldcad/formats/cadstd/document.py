"""The parts of a CadStd drawing, as they're stored.

There's a head with all the settings, and then records of 11 bytes. Each thing in the drawing has a record for every
point, angle, radius or 8 letters, and then one that says what they were. Lengths are in ten thousandths of an inch, at
their real size, and angles are in degrees.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"CADSTD\x1a"
VERSION = 7  # the place of that in the head
VERSIONS = range(3, 7)  # that are laid out like this
HEAD, RECORD = 1980, 11  # bytes. The last record of the head only says that it ends there
POINT, ANGLE, RADIUS, LETTERS = range(1, 5)
ARROW, ARC, LINE, DIMENSION, TEXT, CIRCLE, SPLINE, ROUND, CORNER = 5, 6, 7, 8, 9, 0x13, 0x15, 0x17, 0x19
# How many points, angles and radii each thing has. Some can have more points.
NEEDS = {
    ARROW: (2, 0, 0), ARC: (1, 2, 1), LINE: (2, 0, 0), DIMENSION: (3, 0, 0), TEXT: (1, 1, 0), CIRCLE: (1, 0, 1),
    SPLINE: (2, 0, 0), ROUND: (3, 0, 0), CORNER: (4, 0, 0),
}  # fmt: skip
# The places of the settings in the head.
WINDOWS, OWN_WIDTH, SIZES, EDGES, SLANTED, UNIT, PLACES, SCALE = 0x30, 0x2D0, 0x5C0, 0x5E8, 0x5F8, 0x5F9, 0x5FA, 0x5FC
KIND, WORDS, CORNER_AT, UPRIGHT, SLASHED, GRID = 0x604, 0x605, 0x606, 0x60E, 0x60F, 0x612
HEADS, ARROWS, SHOWN, SIDES, RATIO = 0x632, 0x633, 0x634, 0x654, 0x660
ROUND_PLACES, ANGLE_PLACES, DECIMAL = 0x65C, 0x65D, 0x65E
VIEWS = 17  # windows, where the first is what was on the screen
STYLES, STYLE = 0x164, 36  # the types of line, and how many bytes each has
LAYERS = 16
FURTHEST = 2**31 - 1


@dataclass(frozen=True)
class Item:
    """One thing in a drawing, with all its records."""

    data: bytes

    def _all(self, kind, form):
        starts = range(0, len(self.data) - RECORD, RECORD)
        return [struct.unpack_from(form, self.data, at + 3) for at in starts if self.data[at + 1] == kind]

    @property
    def points(self):
        return self._all(POINT, "<2i")

    @property
    def angles(self):
        return [value for (value,) in self._all(ANGLE, "<d")]

    @property
    def radii(self):
        return [value for (value,) in self._all(RADIUS, "<d")]

    @property
    def letters(self):
        starts = range(0, len(self.data) - RECORD, RECORD)
        records = [self.data[at : at + RECORD] for at in starts if self.data[at + 1] == LETTERS]
        return b"".join(record[3 : 3 + min(record[2], 8)] for record in records)

    @property
    def last(self):
        """The record that says what it is."""
        return self.data[-RECORD:]

    @property
    def kind(self):
        return self.last[1]

    @property
    def style(self):
        """Its type of line, the size of a text, or which way a dimension goes."""
        return self.last[4]

    @property
    def layer(self):
        return self.last[5]

    @property
    def width(self):
        """Of a line whose type says that it has one of its own."""
        return struct.unpack_from("<H", self.last, 9)[0]

    @property
    def whole(self):
        """Whether it has all that it needs. The program leaves out ones that don't."""
        points, angles, radii = NEEDS.get(self.kind, (1 << 30, 0, 0))
        return len(self.points) >= points and len(self.angles) >= angles and len(self.radii) >= radii


@dataclass
class Document:
    head: bytes
    items: list = field(default_factory=list)
    rest: bytes = b""  # of something that has no end
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a CadStd drawing")
        if len(data) < HEAD:
            raise FormatError("The file is cut short before its drawing starts")
        new, start = cls(bytes(data[:HEAD])), HEAD
        for place in range(HEAD, len(data) - RECORD + 1, RECORD):
            kind = data[place + 1]
            if not POINT <= kind <= LETTERS:
                if kind not in NEEDS and not new.problem:
                    new.problem = f"There's something of a kind that isn't known, {kind:#x}"
                new.items.append(Item(bytes(data[start : place + RECORD])))
                start = place + RECORD
        new.rest = bytes(data[start:])
        if new.rest and not new.problem:
            new.problem = "The file is cut short"
        if new.problem and not tolerant:
            raise FormatError(new.problem)
        return new

    def to_bytes(self):
        return b"".join((self.head, *(item.data for item in self.items), self.rest))

    def get(self, place, form="B"):
        """A setting, or several."""
        found = struct.unpack_from("<" + form, self.head, place)
        return found[0] if len(found) == 1 else found

    @property
    def hidden(self):
        """The layers that aren't shown."""
        return {number for number in range(LAYERS) if not self.head[SHOWN + number // 8] >> number % 8 & 1}


def accepts(data):
    return data[: len(MAGIC)] == MAGIC and len(data) > VERSION and data[VERSION] in VERSIONS
