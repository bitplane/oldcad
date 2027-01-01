"""The records of a GEM metafile, which are the calls that a program made to draw something.

A file is a header of 16-bit words and then a list of records. Each has the number of a call, some
points and some whole numbers. A call that sets a colour or a width counts until the next one like it.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

START = 0xFFFF  # the first word of the file, and the one after its last record
SHORTEST = 15  # words that a header can have
LONGEST = 256
VERSIONS = 100, 399  # one hundred for each whole number
AWAY_FROM_BOTTOM, FROM_TOP = 0, 2  # which way y goes, in the header
WHOLE = 24  # words in the usual header

# The calls.
CLEAR, UPDATE, ESCAPE = 3, 4, 5
LINE, MARKER, TEXT, AREA, CELLS, SHAPE = 6, 7, 8, 9, 10, 11
LETTER_HEIGHT, LETTER_ANGLE, COLOUR = 12, 13, 14
LINE_TYPE, LINE_WIDTH, LINE_COLOUR = 15, 16, 17
MARKER_TYPE, MARKER_HEIGHT, MARKER_COLOUR = 18, 19, 20
FONT, TEXT_COLOUR = 21, 22
INTERIOR, STYLE, AREA_COLOUR = 23, 24, 25
MODE, ALIGN = 32, 39
EDGE, EFFECTS, POINTS, ENDS = 104, 106, 107, 108
USER_PATTERN, USER_LINE, BOX, CLIP = 112, 113, 114, 129
SETTINGS = (
    MODE,
    LINE_TYPE,
    LINE_WIDTH,
    LINE_COLOUR,
    ENDS,
    MARKER_TYPE,
    MARKER_HEIGHT,
    MARKER_COLOUR,
    LETTER_ANGLE,
    FONT,
    TEXT_COLOUR,
    ALIGN,
    EFFECTS,
    POINTS,
    INTERIOR,
    STYLE,
    AREA_COLOUR,
    EDGE,
    LETTER_HEIGHT,
    USER_PATTERN,
    USER_LINE,
)
KNOWN = {*range(1, 41), *range(100, 135)}  # numbers of calls that there are

# Which shape or escape it is, for the calls that are several.
BAR, ARC, PIE, CIRCLE, ELLIPSE, ELLIPSE_ARC, ELLIPSE_PIE, ROUNDED, FILLED_ROUNDED, SPACED = range(1, 11)
IMAGE, EXTRA, NEW_IMAGE = 23, 99, 101

# What an extra record is about, which is its first number. Those after 100 are Easy-Draw's own.
GROUP_START, GROUP_END = 10, 11
NO_LINE, SHADOW, SHADOW_END, FIGURE, FIGURE_END = 49, 50, 51, 80, 81
KIND, GROUP, BLOCK, BLOCK_END, NEW_LINE, OPEN, SLICE, CLEAR_FILL, PAGE = 150, 151, 152, 153, 154, 155, 156, 157, 158
METRIC, INCHES = 159, 160


@dataclass(frozen=True)
class Record:
    call: int
    points: tuple = ()  # pairs of numbers
    values: tuple = ()
    sub: int = 0  # which shape or escape it is. For other calls it's what was left from the one before

    @property
    def extra(self):
        """What an extra record is about, or None for any other."""
        if self.call == ESCAPE and self.sub == EXTRA and self.values:
            return self.values[0]
        return None


@dataclass
class Document:
    header: tuple  # all its words, with a sign
    records: list = field(default_factory=list)
    big_endian: bool = False
    rest: bytes = b""  # what's after the end
    ended: bool = True  # it has the word that says so
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        order, length = _start(data)
        if order is None:
            raise UnknownFormat("Not a GEM metafile")
        header = struct.unpack_from(f"{order}{length}h", data)
        found = cls(header, big_endian=order == ">", ended=False)
        offset, end = 2 * length, len(data)
        head, word = struct.Struct(f"{order}4H"), struct.Struct(f"{order}H")
        while offset + 2 <= end:
            if word.unpack_from(data, offset)[0] == START:
                found.ended, found.rest = True, bytes(data[offset + 2 :])
                return found
            if offset + head.size > end:
                break
            call, points, values, sub = head.unpack_from(data, offset)
            offset += head.size
            if offset + 4 * points + 2 * values > end:
                break
            numbers = struct.unpack_from(f"{order}{2 * points + values}h", data, offset)
            pairs = tuple(zip(numbers[: 2 * points : 2], numbers[1 : 2 * points : 2], strict=True))
            found.records.append(Record(call, pairs, numbers[2 * points :], sub))
            offset += 4 * points + 2 * values
        found.problem = "The file is cut short"
        if not tolerant:
            raise FormatError(found.problem)
        return found

    def to_bytes(self):
        order = ">" if self.big_endian else "<"
        parts = [struct.pack(f"{order}{len(self.header)}h", *self.header)]
        for record in self.records:
            numbers = [number for point in record.points for number in point] + list(record.values)
            sizes = record.call, len(record.points), len(record.values), record.sub
            parts.append(struct.pack(f"{order}4H{len(numbers)}h", *sizes, *numbers))
        if self.ended:
            parts.append(struct.pack(f"{order}H", START))
        return b"".join(parts) + self.rest


def _start(data):
    """The byte order and the length of the header, or two Nones if it isn't one."""
    if data[:2] != b"\xff\xff" or len(data) < 2 * SHORTEST:
        return None, None
    for order in "<>":
        length, version, way = struct.unpack_from(f"{order}3H", data, 2)
        known = VERSIONS[0] <= version <= VERSIONS[1] and way in (AWAY_FROM_BOTTOM, FROM_TOP)
        if known and SHORTEST <= length <= LONGEST and 2 * length <= len(data):
            return order, length
    return None, None


def accepts(data):
    """Whether it's a metafile: it has the header, and its records follow on from each other for as long as we look."""
    order, length = _start(data)
    if order is None:
        return False
    offset = 2 * length
    for _ in range(8):
        if data[offset : offset + 2] == b"\xff\xff":
            return True
        if offset + 8 > len(data):
            break
        call, points, values, _ = struct.unpack_from(f"{order}4H", data, offset)
        if call not in KNOWN:
            return False
        offset += 8 + 4 * points + 2 * values
    # A file that's cut short has to have had something in it.
    return offset > 2 * length
