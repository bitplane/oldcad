"""The parts of a CAD Vantage 1.00 drawing, as they're stored.

There's a header, then everything that was drawn, in that order, then the fonts. Nothing says how many there are
of either. Numbers have their low byte first, and most of them are doubles. Angles are in radians, anticlockwise.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

SIGNATURE = b"CAD Vantage "
VERSION = b"1.00c"
HEADER = struct.Struct("<30s5d32s")
LINE, ARC, CIRCLE, POINT, TEXT = 1, 2, 6, 7, 8
FONTS, FONT = 5, 13  # what the list of fonts and each one in it start with
MAIN = struct.pack("<h7s", 4, b"MAIN\0\0l")
END = struct.pack("<h7s", FONTS, b"FONT\0\0l")
HEAD = struct.Struct("<hhI2d")  # what every element starts with
BODIES = {
    LINE: struct.Struct("<h3d"),  # line type, width, the other end
    ARC: struct.Struct("<h4d"),  # line type, width, start, end, radius
    CIRCLE: struct.Struct("<h2d"),  # line type, width, radius
    POINT: struct.Struct("<hd"),  # shape, size
    TEXT: struct.Struct("<h3d2h"),  # font, height, angle, orientation, alignment, length
}
PLUS, CROSS, ROUND, BOX = 1, 2, 3, 4  # shapes of a point
LEFT, RIGHT, CENTRE = 0, 2, 6  # alignments of a text, as Windows has them
TOP, BOTTOM, BASELINE = 0, 8, 24
NO_FONT = -1
LOGFONT = struct.Struct("<hh5h8B32s")
CUT = "The file is cut short"


@dataclass
class Header:
    version: bytes = SIGNATURE + VERSION
    scale: float = 100.0  # drawing units to an inch of paper
    view: tuple = (0.0, 0.0, 133.88429752066116, 100.0)  # the left, bottom, right and top of what was on the screen
    unused: bytes = bytes(32)

    def to_bytes(self):
        return HEADER.pack(self.version.ljust(30), self.scale, *self.view, self.unused)


@dataclass
class Element:
    """Something that was drawn. What `values` means depends on its kind."""

    kind: int
    x: float
    y: float
    values: tuple
    colour: int = 0  # blue, green and red, in that order from the highest byte that's used
    text: bytes = b""  # with the zero at its end
    unused: int = 0

    def to_bytes(self):
        head = HEAD.pack(self.kind, self.unused, self.colour, self.x, self.y)
        return head + BODIES[self.kind].pack(*self.values) + self.text


@dataclass
class Font:
    number: int
    name: bytes  # with whatever is left over after its zero
    weight: int = 400
    italic: int = 0
    underlined: int = 0
    struck: int = 0
    looks: tuple = (0, 0, 0, 0, 0)  # the character set, two kinds of precision, the quality and the family
    sizes: tuple = (0, 0, 0, 0)  # which each text has instead

    @classmethod
    def parse(cls, data):
        _, number, *rest = LOGFONT.unpack(data)
        sizes, (weight, italic, underlined, struck, *looks), name = rest[:4], rest[4:13], rest[13]
        return cls(number, name, weight, italic, underlined, struck, tuple(looks), tuple(sizes))

    def to_bytes(self):
        flags = self.weight, self.italic, self.underlined, self.struck
        return LOGFONT.pack(FONT, self.number, *self.sizes, *flags, *self.looks, self.name)

    @property
    def face(self):
        return self.name.partition(b"\0")[0].decode("cp1252", "replace")

    @property
    def look(self):
        """All that there is to choose about one, with the name in small letters."""
        return self.face.lower(), self.weight, bool(self.italic), bool(self.underlined), bool(self.struck)


@dataclass
class Document:
    header: Header = field(default_factory=Header)
    elements: list = field(default_factory=list)
    fonts: list = field(default_factory=list)
    lost: bytes = b""  # what couldn't be read between the elements and the fonts
    rest: bytes = b""  # and after everything
    problem: str = ""
    complete: bool = True  # it has a list of fonts, even an empty one

    @classmethod
    def parse(cls, data, tolerant=False):
        data = bytes(data)
        if not accepts(data):
            raise UnknownFormat("Not a CAD Vantage drawing")
        start = HEADER.size + len(MAIN)
        if data[HEADER.size : start] != MAIN:
            raise FormatError(CUT if len(data) < start else "The start of a CAD Vantage drawing is damaged")
        version, scale, *view, unused = HEADER.unpack_from(data)
        found = cls(Header(version, scale, tuple(view), unused))
        found._read(data, start)
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found

    def _read(self, data, place):
        while data[place : place + len(END)] != END:
            size = self._element(data, place)
            if size:
                place += size
                continue
            # There's no telling where the next one starts, but the fonts can still be found.
            fonts = data.find(END, place)
            if fonts < 0:
                self.rest, self.complete = data[place:], False
                return
            self.lost, place = data[place:fonts], fonts
        place += len(END)
        while place < len(data):
            font = data[place : place + LOGFONT.size]
            if len(font) < LOGFONT.size or font[:2] != struct.pack("<h", FONT):
                self.problem = self.problem or (CUT if len(font) < LOGFONT.size else "The list of fonts is damaged")
                self.rest = data[place:]
                return
            self.fonts.append(Font.parse(font))
            place += LOGFONT.size

    def _element(self, data, place):
        """Read one, and give its size, or 0 if it can't be read."""
        if len(data) < place + HEAD.size:
            self.problem = CUT
            return 0
        kind, unused, colour, x, y = HEAD.unpack_from(data, place)
        if kind not in BODIES:
            self.problem = f"There's a kind of object that oldcad doesn't know, {kind}"
            return 0
        body, size = BODIES[kind], HEAD.size + BODIES[kind].size
        if len(data) < place + size:
            self.problem = CUT
            return 0
        values = body.unpack_from(data, place + HEAD.size)
        long = values[-1] if kind == TEXT else 0
        if long < 0 or len(data) < place + size + long:
            self.problem = CUT if long > 0 else "There's a text with a length that can't be right"
            return 0
        text = data[place + size : place + size + long]
        self.elements.append(Element(kind, x, y, values, colour, text, unused))
        return size + long

    def to_bytes(self):
        parts = [self.header.to_bytes(), MAIN, *(element.to_bytes() for element in self.elements), self.lost]
        if self.complete:
            parts += [END, *(font.to_bytes() for font in self.fonts)]
        return b"".join([*parts, self.rest])


def accepts(data):
    """Whether it's one, from its first few bytes. No other program's files start with its name."""
    return bytes(data[: len(SIGNATURE)]) == SIGNATURE
