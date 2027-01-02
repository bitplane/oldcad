"""The layout of drawings and parts from Aegis Draw, Draw Plus and Draw 2000.

They're text: numbers and strings in quotation marks, with spaces or the ends of lines between them. What a number means
only depends on where it is, and every list ends with -1.
"""

import math
import re
from dataclasses import dataclass, field, replace

from oldcad.errors import DamagedFile, FormatError

DRAWING, PART = b"81086", b"81186"
FIRST_DRAWING, FIRST_PART = b"32086", b"40186"  # what the first program starts them with. Draw Plus reads them as well
MAGICS = {DRAWING: False, FIRST_DRAWING: False, PART: True, FIRST_PART: True}

PATH, CIRCLE, TEXT, DIMENSION, COPY, ARC, ELLIPSE = range(1, 8)
# How many numbers each has after its name, if it has one, and before its text.
NUMBERS = {CIRCLE: 3, TEXT: 5, DIMENSION: 6, COPY: 6, ARC: 5, ELLIPSE: 5}
# How much room each takes in the memory of a program, which is in the file as well.
SIZES = {PATH: 36, CIRCLE: 44, TEXT: 56, DIMENSION: 56, COPY: 60, ARC: 52, ELLIPSE: 52}
SIZES_2000 = {PATH: 52, CIRCLE: 72, TEXT: 92, DIMENSION: 96, COPY: 96, ARC: 88, ELLIPSE: 88}

FILLED, SMOOTH, FREEHAND = 1, 2, 8
LAYERS = 250
SHOWN = 16  # of them that the programs show at first. The file doesn't say which ones are hidden
ACROSS = 25  # letters in the name of a layer, which goes from A0 to Y9
END = -1
SHEET = 0, 0, 168, 120  # the left, the bottom, the width and the height of a new drawing
DIGITS = 7  # of a number. The programs write 6, and get those of the millions wrong

_TOKEN = re.compile(rb'\s*(?:"((?:[^"\\]|\\.)*)"|([^\s"]+))', re.DOTALL)
_ESCAPED = re.compile(rb"\\(.)", re.DOTALL)
_START = re.compile(rb"\s*(\d{5})\s")


@dataclass(frozen=True)
class Element:
    """One thing in a list."""

    kind: int
    numbers: tuple  # of a path, its points
    colour: int = 0
    layer: int = 0
    pattern: int = 0  # of the line, or of what fills it
    weight: int = 0
    looks: int = 0
    text: bytes = b""  # or the name of a part
    size: int = 0
    box: tuple = (0, 0, 0, 0)  # the left, the bottom, the right and the top

    def to_bytes(self):
        head = b"%d %d %s %d %d %d %d %d " % (
            self.kind, self.size, _numbers(self.box), self.colour, self.layer, self.pattern, self.weight, self.looks
        )  # fmt: skip
        if self.kind == PATH:
            return head + b"\n" + b"".join(b"\t1 %s \n" % _numbers(point) for point in self.numbers) + b"\t0 \n"
        if self.kind == COPY:
            return head + _quoted(self.text) + _numbers(self.numbers[:5]) + b" %d \n" % self.numbers[5]
        if self.kind == TEXT:
            return head + _numbers(self.numbers) + b" " + _quoted(self.text) + b"\n"
        return head + _numbers(self.numbers) + b" \n"


@dataclass(frozen=True)
class Part:
    """A group of things with a name, which can be put into a drawing any number of times."""

    name: bytes
    elements: tuple
    box: tuple = (0, 0, 0, 0)
    state: int = 0  # 65535 if it was taken apart, and isn't needed any more

    def to_bytes(self):
        head = b"%d %s%s \n" % (self.state, _quoted(self.name), _numbers(self.box))
        return head + b"".join(one.to_bytes() for one in self.elements) + b"-1 "


@dataclass
class Document:
    sheet: tuple = SHEET
    scale: float = 1  # how many steps of the drawing an inch on paper is
    name: bytes = b""
    parts: list = field(default_factory=list)
    elements: list = field(default_factory=list)
    is_part: bool = False  # the file is only the one part
    data: bytes = field(default=b"", repr=False)
    problem: str | None = None

    @property
    def is_2000(self):
        """Whether Draw 2000 wrote it, which has another background."""
        every = [*self.elements, *(one for part in self.parts for one in part.elements)]
        return any(one.size == SIZES_2000[one.kind] for one in every)

    @classmethod
    def parse(cls, data, tolerant=False):
        if not is_ours(data):
            raise FormatError("It isn't a drawing or a part from Aegis Draw")
        document = cls(data=data)
        reader = _Reader(data)
        document.is_part = MAGICS[reader.token()]
        try:
            _read(reader, document)
        except (ValueError, OverflowError) as error:
            document.problem = f"It can't be read after byte {reader.place}"
            if not tolerant:
                raise DamagedFile(document.problem) from error
        return document

    def to_bytes(self):
        if self.is_part:
            return PART + b" " + self.parts[0].to_bytes()
        head = b"%s %s 0 %s %s\n" % (DRAWING, _numbers(self.sheet), _number(self.scale), _quoted(self.name))
        parts = b"".join(b"0 " + part.to_bytes() for part in self.parts)
        return head + parts + b"-1 \n" + b"".join(one.to_bytes() for one in self.elements) + b"-1 "


def is_ours(data):
    found = _START.match(data[:64])
    if not found or found[1] not in MAGICS:
        return False
    # A part has a whole number and then its name, and a drawing has 6 numbers before that.
    numbers = 1 if MAGICS[found[1]] else 6
    return bool(re.match(rb'(?:[-+.\deE]+\s+){%d}"' % numbers, data[found.end() :].lstrip()[:400]))


class _Reader:
    def __init__(self, data):
        self.data, self.place = data, 0

    def _next(self):
        found = _TOKEN.match(self.data, self.place)
        if not found:
            raise ValueError("It ends here")
        self.place = found.end()
        return found

    def token(self):
        found = self._next()
        if found[2] is None:
            raise ValueError("It should be a number")
        return found[2]

    def string(self):
        found = self._next()
        if found[1] is None:
            raise ValueError("It should be a text")
        return _ESCAPED.sub(rb"\1", found[1])

    def whole(self):
        return int(self.token())

    def real(self):
        value = float(self.token())
        if not math.isfinite(value):
            raise ValueError("It isn't a number")
        return value

    def reals(self, count):
        return tuple(self.real() for _ in range(count))


def _read(reader, document):
    if document.is_part:
        document.parts.append(Part(b"", ()))
        _read_part(reader, document.parts)
        return
    document.sheet = reader.reals(4)
    reader.whole()
    document.scale, document.name = reader.real(), reader.string()
    while reader.whole() != END:
        document.parts.append(Part(b"", ()))
        _read_part(reader, document.parts)
    document.elements.extend(_elements(reader))


def _read_part(reader, parts):
    """The last of some parts, which is there even if only the start of it can be read."""
    state, name, box = reader.whole(), reader.string(), reader.reals(4)
    parts[-1] = Part(name, (), box, state)
    found = []
    try:
        found.extend(_elements(reader))
    finally:
        parts[-1] = replace(parts[-1], elements=tuple(found))


def _elements(reader):
    while (kind := reader.whole()) != END:
        if kind != PATH and kind not in NUMBERS:
            raise ValueError("It isn't a kind of thing that there is")
        size, box = reader.whole(), reader.reals(4)
        looks = [reader.whole() for _ in range(5)]
        text = reader.string() if kind == COPY else b""
        if kind == PATH:
            numbers = []
            while (step := reader.whole()) != 0:
                if step != 1:
                    raise ValueError("It isn't the next point")
                numbers.append(reader.reals(2))
        else:
            numbers = reader.reals(NUMBERS[kind])
        text = reader.string() if kind == TEXT else text
        yield Element(kind, tuple(numbers), *looks, text, size, box)


def _number(value):
    """A number as the programs write it, with one more digit."""
    if not value:
        return b"0.00000"
    places = DIGITS - 1 - math.floor(math.log10(abs(value)))
    if places < 1:
        return b"%d.0" % round(value)
    return f"{value:.{min(places, 20)}f}".rstrip("0").ljust(3, "0").encode() if places <= 20 else b"0.00000"


def _numbers(values):
    return b" ".join(map(_number, values))


def _quoted(text):
    return b'"' + text.replace(b"\\", rb"\\").replace(b'"', rb"\"") + b'"'
