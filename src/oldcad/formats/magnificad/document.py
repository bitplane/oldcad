"""The parts of a MagnifiCAD 1.2 file, as they're stored.

It's all text, with one value on each line. A drawing has some settings, its saved views, and then
its layers with the elements that are on them. A symbol file only has elements.
"""

import math
import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

DRAWING, SYMBOL = (b"MCAD12", b"2D"), (b"MCAD1", b"2D_SYMBOL")
POLYLINE, RECTANGLE, CIRCLE, ELLIPSE, TEXT, ARC, CURVE, INSERT, POLYGON, LINE, POINT, GROUP = range(1, 13)
LEAST = {CIRCLE: 1, ELLIPSE: 1, ARC: 2, POINT: 1}  # points that mean something, in the ones where the rest don't
END, POINTS_END, GROUP_END, LAYER = b"EOF", b"XYEND", b"END_GROUP", b"LAYER"
NO_FONT = b"NOFONT"  # which has no size, style and flags after it
START = 9  # lines before the settings, with the one that says they start
CREATED, AREA = 2, 4  # where the time and the edges of the work area are in those
UNIT = 4  # where that is in the settings
DEEPEST = 100  # groups inside groups
FURTHEST = 1e30
WHOLE = re.compile(rb"\s*[+-]?\d{1,18}\s*")


@dataclass
class Element:
    """One thing in the drawing. What the two sizes mean depends on its kind."""

    kind: int
    sizes: tuple = (0.0, 0.0)
    colour: int = 0
    dashes: int = 0xFFFF  # 16 bits, for dots of the screen
    weight: int = 1
    fill: int = 0
    points: list = field(default_factory=list)
    text: bytes = b""  # or the file that a symbol is in
    font: bytes = NO_FONT
    font_size: int = 0
    style: int = 0
    flags: int = 0
    members: list = field(default_factory=list)
    lines: list = field(default_factory=list)  # as they were in the file, without the ones of its members

    def rows(self):
        """Its lines in a file."""
        looks = self.colour, self.dashes, self.weight, self.fill
        found = [_whole(self.kind), *map(_real, self.sizes), *map(_whole, looks)]
        if self.kind == GROUP:
            *found, last = self.lines or [*found, GROUP_END]
            return [*found, *(row for member in self.members for row in member.rows()), last]
        if self.lines:
            return self.lines
        points = [_real(value) for point in self.points for value in point]
        if self.kind == INSERT:
            return [*found, self.text, *points]
        if self.kind == TEXT:
            look = () if self.font == NO_FONT else (self.font_size, self.style, self.flags)
            return [*found, self.text, self.font, *map(_whole, look), *points]
        return [*found, *points, POINTS_END]


@dataclass
class Layer:
    number: int
    name: bytes
    state: int = 1  # or 0 if it's hidden
    elements: list = field(default_factory=list)
    lines: list = field(default_factory=list)  # that it starts with

    def rows(self):
        found = self.lines or [LAYER, _whole(self.number), self.name, _whole(self.state)]
        return [*found, *(row for element in self.elements for row in element.rows())]


@dataclass
class Document:
    start: list = field(default_factory=list)  # the lines before the settings, or what a symbol file starts with
    settings: list = field(default_factory=list)
    views: list = field(default_factory=list)  # the lines of the saved views, which are 4 each
    layers: list = field(default_factory=list)  # one without a number in a symbol file
    end: list = field(default_factory=lambda: [END, b""])
    is_symbol: bool = False
    problem: str = ""
    damaged: bytes = b""  # the whole file, if there's a problem with it

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a MagnifiCAD drawing")
        document = cls(end=[])
        try:
            document._read(_Lines(data))
        except FormatError as error:
            document.problem, document.damaged = str(error), data
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, lines):
        self.is_symbol = lines.peek() == SYMBOL[0]
        if self.is_symbol:
            self.start = lines.take(2)
            self.layers.append(Layer(0, b""))
        else:
            self.start = lines.take(START)
            self.settings = lines.until(b"ENDPREFS")
            lines.expect(b"VIEWS")
            self.views = lines.until(b"ENDVIEWS")
        while (row := lines.peek()) != END:
            if row == LAYER and not self.is_symbol:
                first = lines.place
                lines.take(1)
                number, name, state = lines.whole(), lines.take(1)[0].rstrip(b"\r"), lines.whole()
                self.layers.append(Layer(number, name, state, lines=lines.since(first)))
            elif self.layers:
                lines.element(self.layers[-1].elements)
            else:
                raise FormatError("There's something that isn't on a layer")
        self.end = lines.rest()

    @property
    def unit(self):
        """The number of its unit, or None if it doesn't say."""
        row = self.settings[UNIT] if UNIT < len(self.settings) else b""
        return int(row) if WHOLE.fullmatch(row) else None

    @property
    def area(self):
        """The left, right, bottom and top edges of the work area, which a symbol doesn't have."""
        return tuple(map(_number, self.start[AREA : AREA + 4]))

    def to_bytes(self):
        if self.damaged:
            return self.damaged
        found = list(self.start)
        if not self.is_symbol:
            found += [*self.settings, b"ENDPREFS", b"VIEWS", *self.views, b"ENDVIEWS"]
        for layer in self.layers:
            found += [row for element in layer.elements for row in element.rows()] if self.is_symbol else layer.rows()
        return b"\n".join([*found, *self.end])


class _Lines:
    """Takes a file apart from its start."""

    def __init__(self, data):
        self.all = data.split(b"\n")
        self.place = 0

    def peek(self):
        if self.place >= len(self.all):
            raise FormatError("The file is cut short")
        return self.all[self.place].strip()

    def take(self, count):
        found = self.all[self.place : self.place + count]
        if len(found) < count:
            raise FormatError("The file is cut short")
        self.place += count
        return found

    def since(self, place):
        return self.all[place : self.place]

    def rest(self):
        return self.all[self.place :]

    def expect(self, word):
        if self.peek() != word:
            raise FormatError(f"There's no {word.decode()} where it should be")
        self.place += 1

    def until(self, word):
        """Everything before a line, which is left out."""
        first = self.place
        while self.peek() != word:
            self.place += 1
        self.place += 1
        return self.all[first : self.place - 1]

    def whole(self):
        row = self.peek()
        if not WHOLE.fullmatch(row):
            raise FormatError(f"There's no whole number on line {self.place + 1}")
        self.place += 1
        return int(row)

    def number(self):
        value = _number(self.peek())
        if value is None:
            raise FormatError(f"There's no number on line {self.place + 1}")
        self.place += 1
        return value

    def point(self):
        return self.number(), self.number()

    def element(self, found, deep=0):
        first = self.place
        kind = self.whole()
        if not POLYLINE <= kind <= GROUP:
            raise FormatError(f"There's a kind of element that oldcad doesn't know on line {first + 1}")
        element = Element(kind, self.point(), *(self.whole() for _ in range(4)))
        if kind == GROUP:
            if deep >= DEEPEST:
                raise FormatError("There are too many groups inside each other")
            element.lines = [*self.since(first), GROUP_END]
            found.append(element)
            while self.peek() != GROUP_END:
                self.element(element.members, deep + 1)
            element.lines[-1:] = self.take(1)
            return
        if kind in (TEXT, INSERT):
            element.text = self.take(1)[0].rstrip(b"\r")
            if kind == TEXT:
                element.font = self.take(1)[0].strip()
                if element.font != NO_FONT:
                    element.font_size, element.style, element.flags = self.whole(), self.whole(), self.whole()
            element.points.append(self.point())
        else:
            while self.peek() != POINTS_END:
                element.points.append(self.point())
            self.place += 1
            if len(element.points) < LEAST.get(kind, 0):
                raise FormatError(f"The element on line {first + 1} has too few points")
        element.lines = self.since(first)
        found.append(element)


def _number(row):
    """A number, or not a number if that's what the program wrote. It's None for anything else."""
    if row.startswith(b"NaN"):
        return math.nan
    try:
        value = float(row)
    except ValueError:
        return None
    return value if abs(value) <= FURTHEST else None


def _whole(value):
    return b"%d" % value


def _real(value):
    return b"%.6f" % value


def accepts(data):
    """Whether it could be one, from the start of it."""
    lines = [line.strip() for line in data[:4096].split(b"\n")[: START + 1]]
    if tuple(lines[:2]) == SYMBOL:
        return len(lines) > 2 and (lines[2] == END or lines[2].isdigit() and POLYLINE <= int(lines[2][:3]) <= GROUP)
    if tuple(lines[:2]) != DRAWING or len(lines) < START:
        return False
    edges = [_number(line) for line in lines[AREA : AREA + 4]]
    return lines[START - 1] == b"PREFS" and lines[CREATED].isdigit() and None not in edges
