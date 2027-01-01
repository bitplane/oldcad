"""The records of a Home Plan Pro file, as they're stored.

Every record is 323 bytes. The first says what sort of file it is, and each of the others is one object, in the
order that they're drawn in. Numbers have their low byte first. Places are in steps from the top left, with y going
down, and there are 32 steps to an inch or one to a millimetre.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.beside import nothing

SIZE = 323
MOST_RECORDS = 100000
MARK, MARKS = 1000000, 2000000  # the two numbers that a drawing starts with. A clip has them the other way round
HEADER = 16
NAMES = b"HPP", b"HomePro", b"HP Clip"
CLIP = b"HP Clip"
LINE, DIMENSION, ELLIPSE, RECTANGLE, PATTERNED, TEXT, DOOR, ARC, POLYGON, FILLED, WALL, OTHER, HIDE, WINDOW, FIGURE = (
    range(15)
)
PICTURE, BEZIER, PATTERNED_POLYGON = 34, 35, 36
KINDS = {*range(15), PICTURE, BEZIER, PATTERNED_POLYGON}
MOST_POINTS = 32
MOST_LAYER, MOST_FONT, MOST_WORDS = 10, 23, 220  # letters
NO_OUTLINE = 244
IN_RGB = 4744  # what a text has in the place of a pattern if its colour isn't a number in a list
LEVEL, UPRIGHT = 1, 2  # which way a pattern goes

# Where things are in a record.
WEIGHT, STYLE, COLOUR, EXTRA, LAYER, FILL, PATTERN, TRUE_COLOUR, POINTS, COUNT = 17, 21, 25, 29, 37, 49, 53, 57, 58, 322
RADII, TURN = 58, 66  # of an ellipse
PAGE, NUMBER, SCALES, FIGURE_TURN = 58, 62, 66, 74
FONT, TEXT_COLOUR, TEXT_SIZE, TEXT_TURN, TEXT_LOOKS, WORDS = 58, 82, 90, 94, 98, 102
SPACING, THICKNESS, WHOLE, WALL_WIDTH = 90, 94, 98, 102  # of a wall, whose first two are for its framing
PATTERN_SIZES = {PATTERNED: 90, PATTERNED_POLYGON: 314}
SLANTED = 186  # whether a dimension has slanted lines at its ends and not arrows
METRIC, NAME, ZOOM = 33, 37, 58  # in the header
CAPTION = 102  # the name of a figure in the program's own files of them


@dataclass(frozen=True)
class Record:
    data: bytes

    @property
    def kind(self):
        return self.data[0]

    def number(self, place):
        return struct.unpack_from("<i", self.data, place)[0]

    def numbers(self, place, count):
        return struct.unpack_from(f"<{count}i", self.data, place)

    def words(self, place, most):
        """Some letters, with how many of them there are before them."""
        return self.data[place + 1 : place + 1 + min(self.data[place], most)]

    @property
    def ends(self):
        """The two corners or ends that every object has."""
        x, y, right, bottom = self.numbers(1, 4)
        return (x, y), (right, bottom)

    @property
    def layer(self):
        return self.words(LAYER, MOST_LAYER)

    @property
    def points(self):
        """The points of the shape, which are stored as how far they are from its first place."""
        x, y = self.numbers(1, 2)
        values = self.numbers(POINTS, 2 * min(self.data[COUNT], MOST_POINTS))
        return [(x + across, y + down) for across, down in zip(values[::2], values[1::2], strict=True)]

    def changed(self, *changes):
        """A copy with other numbers or bytes in some places."""
        data = bytearray(self.data)
        for place, value in changes:
            value = struct.pack("<i", value) if isinstance(value, int) else value
            data[place : place + len(value)] = value
        return Record(bytes(data))


def letters(text, most):
    """Some letters as they're stored, with zeros after them."""
    return bytes((len(text),)) + text.ljust(most, b"\0")


@dataclass
class Document:
    header: Record
    records: list = field(default_factory=list)
    problem: str = ""
    figures: dict = field(default_factory=dict, repr=False, compare=False)  # those of the program that were found
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the files of its pictures

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Home Plan Pro drawing")
        count = len(data) // SIZE
        document = cls(Record(data[:SIZE].ljust(SIZE, b"\0")))
        if len(data) % SIZE:
            document.problem = "The file is cut short"
        if count > MOST_RECORDS:
            document.problem = "There's too much in the file"
        for place in range(SIZE, min(count, MOST_RECORDS) * SIZE, SIZE):
            document.records.append(Record(data[place : place + SIZE]))
        if any(record.kind not in KINDS for record in document.records):
            document.problem = document.problem or "There's a kind of object that oldcad doesn't know"
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    @property
    def metric(self):
        return self.header.number(METRIC) == 1

    @property
    def is_clip(self):
        return self.header.words(NAME, len(CLIP)) == CLIP

    def to_bytes(self):
        return b"".join(record.data for record in (self.header, *self.records))


def accepts(data):
    """Whether it could be a drawing or a clip, from the start of it."""
    if len(data) < POINTS or data[0] != HEADER:
        return False
    marks = struct.unpack_from("<2i", data, 1)
    size = data[NAME]
    name = data[NAME + 1 : NAME + 1 + size]
    known = 3 <= size <= MOST_FONT and name.startswith(NAMES) and name.isascii()
    return known and marks == ((MARKS, MARK) if name.startswith(CLIP) else (MARK, MARKS))
