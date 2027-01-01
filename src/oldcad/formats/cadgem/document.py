"""What's in a CAD GEM file, which is a list of numbers and names with a line for each.

First it has how many points, lines and figures there are. Then come the names of the figures, which points and lines
are in each, the places of the points, and the two points that each line goes between, counted from 0. A place is how
far it is to the right, how far it's down, and how far it's away from you. (0, 0) is in the middle of the screen.
"""

import math
import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

END = b"\r"
WHOLE = re.compile(rb" \d{1,5} \Z")  # how the program's BASIC writes a number to a disk
NUMBER = re.compile(rb"[ -](\d+\.?\d*|\.\d+)(E[+-]\d\d)?\Z")  # and how it makes a text of one
COUNTS = 3
RANGES = 4
CUT = "The file is cut short"
DAMAGED = "The file is damaged"


@dataclass
class Figure:
    name: bytes
    points: tuple  # the numbers of the first and last
    lines: tuple


@dataclass
class Point:
    values: list
    texts: list = field(compare=False, repr=False)  # as they were written

    @classmethod
    def made(cls, values):
        return cls(list(values), [_written(value) for value in values])


@dataclass
class Document:
    figures: list = field(default_factory=list)
    points: list = field(default_factory=list)
    lines: list = field(default_factory=list)
    counts: tuple = ()  # of the points, lines and figures, if it's damaged and doesn't have that many
    rest: bytes = field(default=b"", repr=False)
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        found = _start(data)
        if found is None:
            raise UnknownFormat("Not a CAD GEM drawing")
        counts, figures, at = found
        document = cls(figures)
        try:
            for _ in range(counts[0]):
                texts, after = _rows(data, at, 3, NUMBER)
                values = [float(text) for text in texts]
                if not all(map(math.isfinite, values)):
                    raise FormatError(DAMAGED)
                document.points.append(Point(values, texts))
                at = after
            for _ in range(counts[1]):
                texts, at = _rows(data, at, 2, WHOLE)
                document.lines.append(tuple(map(int, texts)))
        except FormatError as error:
            if not tolerant:
                raise
            document.problem, document.counts = str(error), counts
        document.rest = data[at:]
        return document

    def to_bytes(self):
        counts = self.counts or (len(self.points), len(self.lines), len(self.figures))
        rows = [*map(_whole, counts), *(figure.name for figure in self.figures)]
        rows += [_whole(number) for figure in self.figures for number in (*figure.points, *figure.lines)]
        rows += [text for point in self.points for text in point.texts]
        rows += [_whole(number) for line in self.lines for number in line]
        return b"".join(row + END for row in rows) + self.rest


def _whole(number):
    return b" %d " % number


def _written(value):
    """A number as the program's BASIC writes it, with up to 9 digits."""
    value = float(f"{value:.9g}")
    text = f"{abs(value):.9f}".rstrip("0").rstrip(".") if abs(value) < 1 else f"{abs(value):.9g}"
    if abs(value) < 0.01:
        text = "0"  # as smaller ones would be written with an exponent
    sign = "-" if value < 0 and text != "0" else " "
    return (sign + (text.removeprefix("0") if text != "0" else text)).encode("ascii")


def _rows(data, at, count, kind):
    """So many lines of the file that have to look like something, and where they end."""
    rows = []
    for _ in range(count):
        end = data.find(END, at, at + 80)
        if end < 0:
            raise FormatError(CUT if len(data) - at < 80 else DAMAGED)
        row = data[at:end]
        if kind and not kind.match(row):
            raise FormatError(DAMAGED)
        rows.append(row)
        at = end + 1
    return rows, at


def _start(data):
    """How much there is, the figures, and where the points start. Or None if it isn't one of these."""
    try:
        counts, at = _rows(data, 0, COUNTS, WHOLE)
        counts = tuple(map(int, counts))
        if not counts[2] or counts[2] > len(data) // 10:
            return None
        names, at = _rows(data, at, counts[2], None)
        figures = []
        for name in names:
            values, at = _rows(data, at, RANGES, WHOLE)
            first, last, start, end = map(int, values)
            if first > last or start > end or end >= counts[1]:
                return None
            figures.append(Figure(name, (first, last), (start, end)))
        # Something has to come after that, too.
        _rows(data, at, 3, NUMBER)
    except FormatError:
        return None
    return counts, figures, at


def accepts(data):
    """Whether something is a CAD GEM file, going by what's at its start."""
    return _start(data) is not None
