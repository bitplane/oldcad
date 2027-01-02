"""The lines and numbers of a BeckerCAD drawing or symbol, as they're stored.

A file starts with lines of text: 16 in a drawing and 7 in a symbol. The last of them is how many bytes come after. Those
are whole numbers of four bytes, and there are 12 columns in a drawing and 9 in a symbol. First all the kinds of the
objects are there, then all the first x, and so on. Each column has one more number than there are objects, for whatever
was in the program's memory.
"""

import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.atari import decode, encode

MARK = b'"BCAD V'
ENDING = b"\r\n"
KIND, X, Y, X2, Y2, FIRST, SECOND, PEN, EXTRA, GROUP, LAYER, MARKED = range(12)  # the columns
TALL, CODE, LOOK, TURN, WIDE, FONT_OF = range(3, 9)  # and those of a letter
REACH = EXTRA  # the radius of an angle
LINE, ROUND, STROKE, HATCH, LETTER, DIMENSION = 1000, 2000, 17, 18, 50, 3000  # the kinds
FONT, FONT2, PAGE, PORTRAIT, COUNT = range(1, 6)  # the lines
LAYER_NOW, LAYERS, PRECISION, STEP, UNIT, PER_METRE, ENDS, NO_UNIT, SPARE, LENGTH = range(6, 16)
FINER = 1000  # times, in a symbol
MOST_OBJECTS = 32500
MOST = 2**31 - 1
_NUMBER = rb"[ 0-9.+\-Ee]{1,30}"
_SYMBOL = re.compile(rb"(?:%s\r\n){7}" % _NUMBER)


@dataclass
class Document:
    """A drawing or a symbol. `lines` is the text at its start, and each of `objects` has a number from each column."""

    lines: list
    objects: list = field(default_factory=list)
    memory: list = field(default_factory=list)  # what's after the last of each column
    rest: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a BeckerCAD drawing")
        size = 16 if data.startswith(MARK) else 7
        *lines, rest = data.split(ENDING, size)
        document = cls([decode(line) for line in lines])
        try:
            document._read(rest, size)
        except (FormatError, ValueError, struct.error) as error:
            if not tolerant:
                raise FormatError(f"The file is damaged: {error}") from error
            document.problem = str(error)
            document.lines += ["0"] * (size - len(lines))
        return document

    def _read(self, data, size):
        columns = 12 if size == 16 else 9
        if len(self.lines) < size:
            raise FormatError("there's too little of it")
        count = int(self.lines[COUNT if size == 16 else 0])
        if count < 0 or count > len(data) // (4 * columns):
            raise FormatError("there's too little of it")
        whole = 4 * columns * (count + 1)
        if len(data) < whole:
            raise FormatError("there's too little of it")
        numbers = struct.unpack_from(f">{columns * (count + 1)}i", data)
        rows = [list(numbers[place :: count + 1]) for place in range(count + 1)]
        *self.objects, self.memory = rows
        self.rest = data[whole:]

    @property
    def is_symbol(self):
        return len(self.lines) == 7

    def number(self, line, usual=0.0):
        """A number from the start of a drawing."""
        try:
            return float(self.lines[line])
        except (ValueError, IndexError):
            return usual

    def word(self, line):
        """A text from there, which has quotation marks round it."""
        return self.lines[line].strip().strip('"') if line < len(self.lines) else ""

    def to_bytes(self):
        rows = [*self.objects, self.memory]
        data = struct.pack(
            f">{len(rows) * len(self.memory)}i", *(row[at] for at in range(len(self.memory)) for row in rows)
        )
        lines = list(self.lines)
        lines[0 if self.is_symbol else COUNT] = str(len(self.objects))
        lines[-1] = str(len(data))
        return b"".join(bytes(encode(line)) + ENDING for line in lines) + data + self.rest


def accepts(data):
    """Whether it's a drawing, which says so, or a symbol, which only has numbers."""
    if data.startswith(MARK):
        return True
    start = _SYMBOL.match(data[:256])
    if not start:
        return False
    try:
        count, *_, size = (float(line) for line in start[0].split(ENDING)[:7])
    except ValueError:
        return False
    return count >= 0 and size == 36 * (count + 1) and len(data) >= start.end() + size
