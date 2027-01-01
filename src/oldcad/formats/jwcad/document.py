"""The parts of a Jw_cad file, as they're stored.

A drawing has a head with its settings, then its lines, arcs, texts, the letters of those
texts, points and the names of its layers. A figure, which is what it calls a symbol, has a
shorter head and no names. Numbers have their low byte first, and letters are in Shift JIS.

Places are on the paper, whatever the scale is. In a drawing they count the dots of the
program's own screen, with the sheet's width across it. In a figure they're real millimetres.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

DRAWING, FIGURE = b"jw_cad(c)data", b"jw_cad(c)sym"
LETTERS = "cp932"
SETTINGS, SETTING = 200, 200  # where the three lines of settings start, and how long each is
DOTS = 518  # across a sheet, on the usual screen
HELPERS, MOST_HELPERS = 800, 100  # points for building up a drawing, which are in the head. The first place isn't used
PENS = 1709  # the pen of each of the 11 sizes of letters
SIZES = 1731  # the widths of the 11 sizes of letters, then their heights, then the gaps between letters
SCALES = 1797
FRACTIONS = 22  # a byte that's "f" when the scales are floats, which take up more room
LARGEST_SCALE = 65535
STATES = 1829  # which groups and layers can be used, and then which are shown
GROUPS = LAYERS = 16  # and each group has as many layers
STATE = GROUPS * (LAYERS + 1)
CURRENT = STATES + 2 * STATE  # the current layer of each group
HEAD = CURRENT + GROUPS
LAYER_NAME, GROUP_NAME = 8, 16  # bytes
NAMES = GROUPS * LAYERS * LAYER_NAME + GROUPS * GROUP_NAME
MEMO, MEMOS = 32, 5
FIGURE_HEAD = 400
PREVIEW, PREVIEW_MARGIN = (88, 88), 4  # the room that a figure has in the list that it's picked from, in dots
ANGLE = 65536  # to a degree
FURTHEST = 1e30
MOST = 1 << 16  # of one kind of thing, as the program counts them in 16 bits

LINE = struct.Struct("<4f6B")
ARC = struct.Struct("<3fH3i6B")
TEXT = struct.Struct("<4f2H4B")
POINT = struct.Struct("<2f4B")


@dataclass
class Line:
    start: tuple
    end: tuple
    style: int
    pen: int
    layer: int  # 16 times the group, plus the layer in that
    memory: int = 0  # left over from the program's other work
    marks: tuple = (0, 0)  # what it's part of

    def to_bytes(self):
        return LINE.pack(*self.start, *self.end, self.style, self.pen, self.layer, self.memory, *self.marks)


@dataclass
class Arc:
    """Part of an ellipse, or all of it if it ends where it starts."""

    centre: tuple
    radius: float  # the longer one
    flatness: int  # the other radius, in 10,000ths of that
    angles: tuple  # its start, its end and how far it's turned
    style: int
    pen: int
    layer: int
    mark: int = 0
    memory: tuple = (0, 0)

    def to_bytes(self):
        look = self.style, self.pen, self.layer, self.memory[0], self.mark, self.memory[1]
        return ARC.pack(*self.centre, self.radius, self.flatness, *self.angles, *look)


@dataclass
class Text:
    start: tuple
    end: tuple
    letters: bytes
    size: int  # 0 is the free size, and 1 to 10 are the usual ones
    layer: int
    marks: tuple = (0, 0)
    place: tuple = (0, 0)  # where the letters were in memory, which only means something in the file

    def to_bytes(self):
        return TEXT.pack(*self.start, *self.end, *self.place, self.size, self.layer, *self.marks)


@dataclass
class Point:
    place: tuple
    layer: int
    pen: int
    mark: int = 0
    memory: int = 0

    def to_bytes(self):
        return POINT.pack(*self.place, self.layer, self.pen, self.mark, self.memory)


@dataclass(frozen=True)
class Helper:
    """A point that's only there to snap to, and isn't printed."""

    place: tuple
    layer: int


@dataclass
class Document:
    head: bytes = b""
    lines: list = field(default_factory=list)
    arcs: list = field(default_factory=list)
    texts: list = field(default_factory=list)
    points: list = field(default_factory=list)
    names: bytes = b""  # of the layers, and then of the groups. There are none in a figure
    strings: bytes = b""  # the letters of all the texts, with a 0 after each
    rest: bytes = b""  # anything that a later version put after all that
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Jw_cad drawing")
        document = cls()
        try:
            document._read(_Bytes(data))
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data):
        figure = data.whole.startswith(FIGURE)
        self.head = data.take(FIGURE_HEAD if figure else HEAD)
        if self.fractions:
            self.head += data.take(GROUPS * 2)
        lines, arcs, texts, points = self.counts
        for _ in range(lines):
            x1, y1, x2, y2, *look = data.unpack(LINE)
            self.lines.append(Line((x1, y1), (x2, y2), *look[:4], tuple(look[4:])))
        for _ in range(arcs):
            x, y, radius, flatness, *angles, style, pen, layer, first, mark, last = data.unpack(ARC)
            arc = Arc((x, y), radius, flatness, tuple(angles), style, pen, layer, mark, (first, last))
            self.arcs.append(arc)
        if figure:
            self._points(data, points)
        for _ in range(texts):
            x1, y1, x2, y2, place, segment, size, layer, *marks = data.unpack(TEXT)
            self.texts.append(Text((x1, y1), (x2, y2), b"", size, layer, tuple(marks), (place, segment)))
        start, size = self.memory
        self.strings = data.take(size, "The letters of the texts are cut short")
        for text in self.texts:
            place = _address(*text.place[::-1]) - start
            if not 0 <= place < size:
                raise FormatError("A text doesn't say where its letters are")
            text.letters = self.strings[place:].split(b"\0", 1)[0]
        if not figure:
            self._points(data, points)
            self.names = data.take(NAMES, "The names of the layers are missing")
        self.rest = data.whole[data.place :]

    def _points(self, data, count):
        for _ in range(count):
            x, y, *look = data.unpack(POINT)
            self.points.append(Point((x, y), *look))

    @property
    def figure(self):
        return self.head.startswith(FIGURE)

    @property
    def fractions(self):
        """Whether the scales are floats."""
        return not self.figure and self.head[FRACTIONS : FRACTIONS + 1] == b"f"

    def settings(self, line):
        """The parts of one of the lines of settings, as text."""
        return settings_in(self.head, line)

    @property
    def counts(self):
        """How many lines, arcs, texts and points there are."""
        first = self.settings(0)
        lines, arcs, third, fourth = (_whole(first, place, MOST) for place in range(4))
        return (lines, arcs, fourth, third) if self.figure else (lines, arcs, third, fourth)

    @property
    def memory(self):
        """Where the letters of the texts were in the program's memory, and how many bytes they take."""
        if self.figure:
            return 0, _whole(self.settings(0), 7, MOST)
        try:
            start, end = (_address(*(int(part, 16) for part in place.split(b":"))) for place in self.settings(2)[:2])
        except (ValueError, TypeError):
            raise FormatError("The settings don't say how many letters there are") from None
        if not 0 <= end - start < MOST:
            raise FormatError("The settings don't say how many letters there are")
        return start, end - start

    @property
    def sheet(self):
        """The program's number for the size of the sheet."""
        return _whole(self.settings(0), 11, 256)

    @property
    def helpers(self):
        if self.figure:
            return []
        first = self.settings(0)
        count = min(_whole(first, 4, MOST), MOST_HELPERS)
        room = MOST_HELPERS + 1
        numbers = struct.unpack_from(f"<{2 * room}f{room}B", self.head, HELPERS)
        found = zip(numbers[1:], numbers[room + 1 :], numbers[2 * room + 1 :], strict=False)
        points = [Helper((x, y), layer) for (x, y, layer), _ in zip(found, range(count), strict=False)]
        if not all(abs(value) <= FURTHEST for point in points for value in point.place):
            raise FormatError("There's a number that can't be right")
        return points

    @property
    def dots(self):
        """How many dots there are across the sheet. The oldest files don't say."""
        first = self.settings(0)
        return _whole(first, 30, MOST) or DOTS if len(first) > 30 else DOTS

    @property
    def scales(self):
        """How many times smaller each group is on paper."""
        return struct.unpack_from("<16f" if self.fractions else "<16H", self.head, SCALES)

    @property
    def figure_scale(self):
        """The scale of the group that a figure was made in."""
        return _whole(self.settings(0), 8, MOST)

    @property
    def sizes(self):
        """The width, height and gap of each size of letters, in tenths of a millimetre."""
        found = struct.unpack_from("<33H", self.head, SIZES)
        return list(zip(found[:11], found[11:22], found[22:], strict=True))

    @property
    def pens(self):
        """The pen that each size of letters is drawn with."""
        return struct.unpack_from("<11H", self.head, PENS)

    def _after_scales(self, place):
        return place + (GROUPS * 2 if self.fractions else 0)

    def shown(self, layer):
        """Whether a layer can be seen, which its group has a say in too."""
        start = self._after_scales(STATES) + STATE
        return bool(self.head[start + layer // LAYERS] and self.head[start + GROUPS + layer])

    @property
    def current(self):
        """The layer that was being drawn on."""
        return _whole(self.settings(0), 10, 256)

    def layer_name(self, number):
        start = number * LAYER_NAME
        return self.names[start : start + LAYER_NAME].split(b"\0")[0]

    def group_name(self, number):
        start = GROUPS * LAYERS * LAYER_NAME + number * GROUP_NAME
        return self.names[start : start + GROUP_NAME].split(b"\0")[0]

    @property
    def memos(self):
        """The lines that the program asks for when it saves."""
        if self.figure:
            return []
        places = range(40, 40 + MEMO * MEMOS, MEMO)
        return [self.head[place : place + MEMO].split(b"\0")[0].decode(LETTERS, "replace") for place in places]

    def to_bytes(self):
        lines, arcs, texts, points = (
            b"".join(item.to_bytes() for item in items) for items in (self.lines, self.arcs, self.texts, self.points)
        )
        if self.figure:
            return b"".join((self.head, lines, arcs, points, texts, self.strings, self.rest))
        return b"".join((self.head, lines, arcs, texts, self.strings, points, self.names, self.rest))


class _Bytes:
    """Takes a file apart from its start."""

    def __init__(self, whole):
        self.whole = whole
        self.place = 0

    def take(self, size, problem="The file is cut short"):
        found = self.whole[self.place : self.place + size]
        if len(found) < size:
            raise FormatError(problem)
        self.place += size
        return found

    def unpack(self, kind):
        found = kind.unpack(self.take(kind.size))
        if not all(abs(value) <= FURTHEST for value in found if isinstance(value, float)):
            raise FormatError("There's a number that can't be right")
        return found


def settings_in(head, line):
    """The parts of one of the lines of settings, which can have older ones after its end."""
    start = SETTINGS + line * SETTING
    return bytes(head[start : start + SETTING]).split(b"\0")[0].split(b"\n")[0].split(b",")


def _whole(parts, place, limit):
    """One of the settings that has to be a whole number."""
    try:
        value = int(parts[place])
    except (IndexError, ValueError):
        raise FormatError("The settings at the start are damaged") from None
    if not 0 <= value < limit:
        raise FormatError("The settings at the start are damaged")
    return value


def _address(segment, offset):
    """The place in memory that a DOS program's two numbers mean."""
    return segment * 16 + offset


def accepts(data):
    """Whether it could be one, from the start of it."""
    if not data.startswith((DRAWING, FIGURE)):
        return False
    first = settings_in(data, 0)
    return len(first) > 8 and all(part.isdigit() for part in first[:4])
