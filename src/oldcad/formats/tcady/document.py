"""What's in T-CAD-Y's four kinds of file.

- A sheet (.TEX) or a part of one (.PEX) is a picture, as GFA BASIC keeps a piece of the Atari's screen: three
  big-endian words for the width and the height, each less 1, and the number of bit planes, then the rows from the top.
- A polygon (.POL) is a number in a byte, then three digits for each x and y.
- A list of materials (.MAT) is a text with columns.

They all end with a CR and an LF.
"""

import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

SHEET = 550, 175  # pixels
SCREEN = 640, 200  # which nothing is bigger than
PLANES = 2
COLOURS = 1 << PLANES
WORD = 16  # pixels in a word of each plane
END = b"\r\n"
HEADER = struct.Struct(">3H")
SHEET_HEADER = HEADER.pack(SHEET[0] - 1, SHEET[1] - 1, PLANES)
MOST_POINTS = 127  # in a polygon
TITLES = "TYPE                     SIZE           AMOUNT      COST         TOTAL"
COLUMNS = 0, 25, 40, 52, 65  # where each of those starts
MARGIN = 100  # spaces before the name of a material
CHARACTERS = "cp437"  # which has the pound sign and the letters with accents where the Atari does
_SECTION = b" " * MARGIN + rb"[^\r\n]*\r\n\n" + TITLES.encode() + END
_LIST = re.compile(_SECTION)
_POLYGON = re.compile(rb"[\x01-\x80](?:\d{6}){2,130}\r\n", re.DOTALL)
# The dots of a byte as a byte each, for putting the planes together.
_SPREAD = [bytes(value >> bit & 1 for bit in range(7, -1, -1)) for value in range(256)]


@dataclass
class Picture:
    """Rows of colours, from the top. Each is filled up to a whole word with rubbish, which isn't in the picture."""

    width: int
    rows: list = field(repr=False)  # bytes, with the number of a colour in each
    end: bytes = field(default=END, repr=False)
    problem: str = ""

    @property
    def height(self):
        return len(self.rows)

    @property
    def is_sheet(self):
        return (self.width, self.height) == SHEET

    @classmethod
    def parse(cls, data, tolerant=False):
        if len(data) < HEADER.size:
            raise FormatError("The file ends before its picture")
        width, height, planes = HEADER.unpack_from(data)
        width, height = width + 1, height + 1
        if planes != PLANES or width > SCREEN[0] or height > SCREEN[1]:
            raise FormatError("Its picture isn't from the screen that T-CAD-Y uses")
        across = _bytes_across(width)
        body, problem = data[HEADER.size : HEADER.size + across * height], ""
        if len(body) < across * height:
            problem = f"The file ends after {len(body) // across} of its {height} rows"
            if not tolerant:
                raise FormatError(problem)
            body = body.ljust(across * height, b"\0")
        rows = [_unpacked(body[start : start + across]) for start in range(0, len(body), across)]
        return cls(width, rows, data[HEADER.size + across * height :], problem)

    def to_bytes(self):
        head = HEADER.pack(self.width - 1, self.height - 1, PLANES)
        return head + b"".join(map(_packed, self.rows)) + self.end


@dataclass
class Polygon:
    """The last polygon that was drawn. Its points are pixels of the screen, counted from the top left."""

    number: int  # one more than it has corners
    entries: list  # the first corner twice, the others, where the right button was pressed, and often one more
    problem: str = ""

    @property
    def corners(self):
        return self.entries[1 : self.number]

    @classmethod
    def parse(cls, data, tolerant=False):
        digits = re.match(rb"\d*", data[1:])[0]
        entries = [
            (int(digits[start : start + 3]), int(digits[start + 3 : start + 6]))
            for start in range(0, len(digits) // 6 * 6, 6)
        ]
        new = cls(data[0], entries)
        if new.to_bytes() != data or len(entries) < new.number:
            new.problem = "Some of the polygon is missing"
            if not tolerant:
                raise FormatError(new.problem)
        return new

    def to_bytes(self):
        return bytes([self.number]) + b"".join(b"%03d%03d" % entry for entry in self.entries) + END


@dataclass
class Materials:
    """What a drawing needs and what that costs, which the program writes and can't read."""

    text: bytes
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        new = cls(data)
        if not data.endswith(END):
            new.problem = "The list ends in the middle of a line"
            if not tolerant:
                raise FormatError(new.problem)
        return new

    def sections(self):
        """The name of each material, with the five columns of each of its lines."""
        found = []
        for line in self.text.decode(CHARACTERS).replace("\r", "").split("\n"):
            if line.startswith(" " * MARGIN):
                found.append((line.strip(), []))
            elif line.strip() and line != TITLES and found:
                found[-1][1].append(_columns(line))
        return found

    def to_bytes(self):
        return self.text


def accepts(data):
    """Whether it's one of the program's files, which TeX's don't look like."""
    return _kind(data) is not None


def parse(data, tolerant=False):
    """The picture, polygon or list of materials in a file."""
    kind = _kind(data)
    if kind is None:
        raise UnknownFormat("Not a file from T-CAD-Y")
    return kind.parse(data, tolerant)


def _kind(data):
    if data.startswith(SHEET_HEADER):
        return Picture
    if len(data) > HEADER.size:
        width, height, planes = HEADER.unpack_from(data)
        if planes == PLANES and width < SCREEN[0] and height < SCREEN[1]:
            size = HEADER.size + _bytes_across(width + 1) * (height + 1)
            return Picture if len(data) == size + len(END) and data.endswith(END) else None
    if _LIST.match(data):
        return Materials
    if _POLYGON.fullmatch(data) and (len(data) - 3) // 6 - data[0] in (1, 2) and data[1:7] == data[7:13]:
        return Polygon
    return None


def blank(width, height):
    """A picture of nothing."""
    return Picture(width, [bytes(-(-width // WORD) * WORD)] * height)


def _bytes_across(width):
    return -(-width // WORD) * 2 * PLANES


def _unpacked(row):
    """The colour of each pixel in a row, whose words are for each plane in turn."""
    found = bytearray()
    for place in range(0, len(row), 2 * PLANES):
        for part in (0, 1):
            low, high = (_SPREAD[row[place + part + 2 * plane]] for plane in range(PLANES))
            found += bytes(a | b << 1 for a, b in zip(low, high, strict=True)) if high != low else low.translate(_BOTH)
    return bytes(found)


_BOTH = bytes(3 * (value & 1) for value in range(256))  # a pixel that's the same in both planes


def _packed(row):
    found = bytearray()
    for place in range(0, len(row), WORD):
        for plane in range(PLANES):
            word = 0
            for colour in row[place : place + WORD]:
                word = word << 1 | colour >> plane & 1
            found += word.to_bytes(2, "big")
    return bytes(found)


def _columns(line):
    """The type, size, amount, cost and total in a line. The last two start with a pound sign."""
    start, *prices = line.rstrip().split("£")
    if len(prices) != 2:
        return [line[a:b].strip() for a, b in zip(COLUMNS, (*COLUMNS[1:], None), strict=True)]
    first, second, third = COLUMNS[:3]
    return [start[first:second].strip(), start[second:third].strip(), start[third:].strip()] + [
        "£" + price.strip() for price in prices
    ]
