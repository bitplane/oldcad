"""The parts of a 3D Studio object or animation, as they're stored.

An object is a text that BASIC wrote: eight counts, then the points with their names, the edges, and the corners of
the faces. Edges and faces have the numbers of points, from 1. The disk has whole records of 128 bytes, and what
comes after the object in the last one is left over from something else.

An animation has AMSDOS's header. It's a list of finished pictures, and doesn't have the object that they're of.
"""

import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

RECORD = 128
END = b"\x1a"
NEW_LINE = b"\r\n"
COLUMN = 13  # letters between the numbers on a line
MAXIMA = 30, 40, 20, 8  # of points, edges, faces and corners, which the program starts with
NUMBER = re.compile(rb"[+-]?(\d+\.?\d*|\.\d+)(E[+-]?\d{1,2})?")
WHOLE = re.compile(rb"\d{1,5}")
CUT = "The file ends too early"
WRONG = "The file is damaged"

HEADER = 128  # bytes of AMSDOS's
BINARY = 2
LOADS_AT = 0x8000
NEXT_LINE, NEXT_PICTURE = 0xFF, 0xFE
START = 3  # bytes before the first picture


@dataclass
class Point:
    name: str  # one letter, and a small one isn't the same as a capital
    place: tuple


@dataclass
class Document:
    """An object."""

    points: list = field(default_factory=list)
    edges: list = field(default_factory=list)  # of two numbers of points
    faces: list = field(default_factory=list)  # of three numbers or more
    maxima: tuple = MAXIMA
    problem: str = ""
    original: bytes = field(default=b"", repr=False)  # the whole file

    @classmethod
    def parse(cls, data, tolerant=False):
        found = cls._parse(data)
        if found is None:
            raise UnknownFormat("Not a 3D Studio object")
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found

    @classmethod
    def _parse(cls, data):
        """What there is up to any damage, or None if it isn't an object."""
        lines = _Lines(data)
        try:
            counts = lines.whole(8)
        except _Damaged:
            return None
        maxima, (points, edges, faces, corners) = tuple(counts[:4]), counts[4:]
        if not points or any(count > most for count, most in zip(counts[4:], maxima, strict=True)):
            return None
        found = cls(maxima=maxima, original=data)
        try:
            for _ in range(points):
                name = lines.next()
                if len(name) != 1:
                    raise _Damaged(WRONG)
                found.points.append(Point(name.decode("latin-1"), lines.numbers(3)))
            for _ in range(edges):
                found.edges.append(tuple(found.known(lines.whole(2))))
            for _ in range(faces):
                face = [lines.whole(1)[0] for _ in range(corners)]
                # The program stops at the first 0.
                found.faces.append(found.known(face[: face.index(0)] if 0 in face else face))
        except _Damaged as damage:
            found.problem = str(damage)
            if len(found.points) < min(points, 2):
                return None
        return found

    def known(self, numbers):
        if not all(0 < number <= len(self.points) for number in numbers):
            raise _Damaged("The file is damaged, as something has a point that isn't there")
        return numbers

    @property
    def counts(self):
        return len(self.points), len(self.edges), len(self.faces), max(map(len, self.faces), default=0)

    def to_text(self):
        """All that the program reads of the file."""
        counts = self.counts
        lines = [_row((*self.maxima, *counts))]
        for point in self.points:
            lines += [point.name.encode("latin-1"), _row(point.place)]
        lines += map(_row, self.edges)
        lines += (_row([number]) for face in self.faces for number in [*face, *[0] * (counts[3] - len(face))])
        return b"".join(line + NEW_LINE for line in lines)

    def to_bytes(self):
        text = self.to_text()
        return text + END * (-len(text) % RECORD)


@dataclass
class Animation:
    pictures: list = field(default_factory=list)  # of lines, which are lists of points up to about 200 across and up
    problem: str = ""
    original: bytes = field(default=b"", repr=False)

    @classmethod
    def parse(cls, data, tolerant=False):
        if not _is_animation(data):
            raise UnknownFormat("Not a 3D Studio animation")
        size = int.from_bytes(data[24:26], "little")
        body = data[HEADER : HEADER + size]
        found = cls(original=data, problem=CUT if len(body) < size else "")
        picture, line, at = [], [], START
        while at < len(body):
            if body[at] in (NEXT_LINE, NEXT_PICTURE):
                if line:
                    picture.append(line)
                if body[at] == NEXT_PICTURE:
                    found.pictures.append(picture)
                    picture = []
                line = []
                at += 1
                continue
            pair = tuple(body[at : at + 2])
            if len(pair) < 2 or pair[1] >= NEXT_PICTURE:
                found.problem = found.problem or WRONG
                break
            line.append(pair)
            at += 2
        if line or picture:
            found.pictures.append([*picture, line] if line else picture)
            found.problem = found.problem or WRONG
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found


def _is_animation(data):
    if len(data) < HEADER + START:
        return False
    size = int.from_bytes(data[24:26], "little")
    return (
        data[18] == BINARY
        and int.from_bytes(data[21:23], "little") == LOADS_AT
        and sum(data[:67]) == int.from_bytes(data[67:69], "little")
        and int.from_bytes(data[HEADER : HEADER + 2], "little") == size - START
        and data[HEADER + 2] == NEXT_PICTURE
    )


def accepts(data):
    """Whether it's an object or an animation. An object doesn't say so, but its numbers have to fit each other."""
    data = bytes(data)
    return _is_animation(data) or Document._parse(data) is not None


def parse(data, tolerant=False):
    data = bytes(data)
    return (Animation if _is_animation(data) else Document).parse(data, tolerant)


class _Damaged(Exception):
    pass


class _Lines:
    LONGEST = 255

    def __init__(self, data):
        self.data, self.at = data, 0

    def next(self):
        end = self.data.find(NEW_LINE, self.at, self.at + self.LONGEST + len(NEW_LINE))
        if end < 0 or END in self.data[self.at : end]:
            raise _Damaged(CUT if len(self.data) - self.at <= self.LONGEST else WRONG)
        line = self.data[self.at : end]
        self.at = end + len(NEW_LINE)
        return line

    def whole(self, count):
        return [int(word) for word in self.words(count, WHOLE)]

    def numbers(self, count):
        return tuple(float(word) for word in self.words(count, NUMBER))

    def words(self, count, form):
        words = self.next().split()
        if len(words) != count or not all(map(form.fullmatch, words)):
            raise _Damaged(WRONG)
        return words


def _row(values):
    """A line as BASIC prints it, with a number in every 13 letters, or 26 if it's long."""
    *most, last = (f"{number_of(value)} " for value in values)
    return "".join([*(word.ljust((len(word) // COLUMN + 1) * COLUMN) for word in most), last]).encode("ascii")


def number_of(value):
    """A number as BASIC prints it, which has nine digits."""
    digits, _, power = f"{abs(value):.8E}".partition("E")
    digits, power = digits.replace(".", "").rstrip("0") or "0", int(power)
    sign = "-" if value < 0 else " "
    if digits == "0":
        return " 0"
    if power >= 9 or power < -8:
        rest = f".{digits[1:]}" if digits[1:] else ""
        return f"{sign}{digits[0]}{rest}E{power:+03d}"
    if power < 0:
        return f"{sign}0.{'0' * (-power - 1)}{digits}"
    whole, rest = digits[: power + 1].ljust(power + 1, "0"), digits[power + 1 :]
    return f"{sign}{whole}.{rest}" if rest else sign + whole
