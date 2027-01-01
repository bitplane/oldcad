"""The records of a Home Plan file, as they're stored.

Every record is 83 bytes. The first says how big the plan is, each of the others is one element, in the order that
they're drawn in, and then there's one that only marks the end. Numbers have their low byte first. Places are in dots
of the screen from its top left, with y going down, and a dot is a whole number of inches, or of 25 mm.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

SIZE = 83
LINE, ERASED, TEXT, RECTANGLE, SMALL, ELLIPSE, BLANK, FRAMING, DIMENSION, END = range(10)
OTHER, WALL, ARC, DOOR, DOUBLE_ELLIPSE, DOUBLE_RECTANGLE = 12, 237, 241, 242, 254, 255
FIGURES, LAST_FIGURE = 51, 154  # there are five numbers for each figure, and the first four are the ways it's turned
KINDS = {*range(10), OTHER, *range(FIGURES, LAST_FIGURE + 1), WALL, ARC, DOOR, DOUBLE_ELLIPSE, DOUBLE_RECTANGLE}
THICK, DOTTED = 1, 2
WORDS, STYLE = 9, 81  # where the text and the sort of line are in a record
MOST_WORDS = 70  # letters
MARK = b"\5HP3.0"  # which plans from before version 3 don't have
SMALLEST, LARGEST = 11, 39  # the numbers for the sizes of plan
MOST_RECORDS = 100000


@dataclass(frozen=True)
class Record:
    data: bytes

    @classmethod
    def made(cls, kind, numbers=(0, 0, 0, 0), words=b"", style=0):
        words = bytes((len(words),)) + words
        return cls(struct.pack("<B4h", kind, *numbers) + words.ljust(STYLE - WORDS, b"\0") + bytes((style, 0)))

    @property
    def kind(self):
        return self.data[0]

    @property
    def numbers(self):
        return struct.unpack_from("<4h", self.data, 1)

    @property
    def words(self):
        """The letters in it, which have how many there are before them."""
        return self.data[WORDS + 1 : WORDS + 1 + min(self.data[WORDS], MOST_WORDS)]

    @property
    def style(self):
        return self.data[STYLE]

    def number(self, usual):
        """The number that's written in its letters."""
        try:
            value = float(self.words.decode("ascii"))
        except ValueError:
            return usual
        return value if 0 < value < 2**15 else usual

    def changed(self, numbers, words=None):
        """A copy with other numbers, and maybe other letters of the same length."""
        data = bytearray(self.data)
        struct.pack_into("<4h", data, 1, *numbers)
        if words is not None:
            data[WORDS + 1 : WORDS + 1 + len(words)] = words
        return Record(bytes(data))


@dataclass
class Document:
    header: Record
    records: list = field(default_factory=list)
    end: bytes = b""  # the last record, and anything after it
    problem: str = ""

    @classmethod
    def new(cls, step, metric):
        """An empty plan whose dots are some inches, or some times 25 mm."""
        header = bytes((SMALLEST - 1 + step, int(metric))).ljust(WORDS, b"\0") + MARK
        return cls(Record(header.ljust(SIZE, b"\0")), end=Record.made(END).data)

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data) and not (tolerant and _has_header(data) and data[WORDS]):
            raise UnknownFormat("Not a Home Plan 3.1 plan")
        document, place = cls(Record(data[:SIZE])), SIZE
        while len(data) >= place + SIZE and data[place] != END and len(document.records) < MOST_RECORDS:
            document.records.append(Record(data[place : place + SIZE]))
            place += SIZE
        document.end = data[place:]
        if len(document.records) == MOST_RECORDS:
            document.problem = "There's too much in the file"
        elif len(document.end) < SIZE:
            document.problem = "The file is cut short"
        elif any(record.kind not in KINDS for record in document.records):
            document.problem = "There's a kind of element that oldcad doesn't know"
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    @property
    def metric(self):
        return self.header.data[1] == 1

    @property
    def step(self):
        """How many inches there are to a dot, or how many times 25 mm."""
        return self.header.data[0] - SMALLEST + 1

    def to_bytes(self):
        return b"".join(record.data for record in (self.header, *self.records)) + self.end


def _has_header(data):
    """Whether it starts like a plan. Only the older ones don't have a mark."""
    if len(data) < SIZE or not SMALLEST <= data[0] <= LARGEST or data[1] > 1 or any(data[2:WORDS]):
        return False
    rest = data[WORDS:SIZE]
    return rest.startswith(MARK) and not any(rest[len(MARK) :]) or not any(rest)


def accepts(data):
    """Whether it's a plan. One without a mark has to be right to the end, as there's little else to know it by."""
    if not _has_header(data):
        return False
    if data[WORDS]:
        return True
    kinds = data[SIZE::SIZE]
    return len(data) % SIZE == 0 and END in kinds and {*kinds[: kinds.index(END)]} <= KINDS
