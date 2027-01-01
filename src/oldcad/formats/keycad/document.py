"""The parts of a Key CAD Complete 6.0 file, as they're stored.

After its header, a file is a list of records that each say what kind they are and how long. First come the
settings, the layers and the views, then the symbols with everything that's in them, and then the drawing's own
objects. A library has only the symbols.

Numbers have their low byte first. Lengths are Turbo Pascal's 6-byte numbers, in metres whatever the drawing's
unit is, and y goes up. Angles of circles go clockwise, and other angles go anticlockwise.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.draftchoice.document import Look, pack_real, real

HEADER = b"\x0fKeyCad Drawing\x1a"
VERSION = bytes((0, 0, 201, 0))
FURTHEST = 1e12
REAL = 6  # bytes

END, VIEW, SAVED, SYMBOL, LAYER, NAMED_VIEW, DEFAULTS, CHOICES, SWITCHES = 1, 2, 3, 6, 11, 12, 13, 14, 15
LINE, CIRCLE, TEXT, BEZIER, ARC, POLYGON, COPY, DIMENSION, PATH = 17, 19, 20, 22, 23, 24, 25, 28, 30
SPLINE, COORDINATE, ANGLE, LEADER, TAPE = 33, 34, 35, 38, 40
SETTINGS = VIEW, SAVED, LAYER, NAMED_VIEW, DEFAULTS, CHOICES, SWITCHES  # which come before any symbol or object
SIZES = {VIEW: 48, LAYER: 17, DEFAULTS: 150, CHOICES: 66, SYMBOL: 3}  # the least that can be read
LOOKS = struct.Struct("<4H6s")  # what every object starts with
# How many numbers there are after that, in the objects that always have as many.
NUMBERS = {
    LINE: 4,
    CIRCLE: 6,
    TEXT: 6,
    BEZIER: 6,
    ARC: 6,
    POLYGON: 6,
    COPY: 6,
    DIMENSION: 6,
    COORDINATE: 6,
    ANGLE: 6,
    LEADER: 6,
}
# It opens some that it doesn't make itself, but DraftChoice does.
NUMBERS |= {18: 5, 21: 5, 29: 5, 31: 2}  # an arrow, a box, a picture and a mark
OBJECTS = {*NUMBERS, PATH, SPLINE, TAPE}
LABELS = {COORDINATE, ANGLE, DIMENSION, LEADER}
POINTS = {PATH: 28, SPLINE: 28, TAPE: 34}  # where the number of steps is, for the ones with any number of points
PAPER = 134  # where the defaults have the height of the paper that can be drawn on, in inches
NAME = 12  # letters, for a layer
HIDDEN = 6  # bytes at the end of a tape that its size leaves out
NOTHING = 0xFF  # the thickness of a line that isn't drawn
FEET_AND_INCHES, FEET = 5, 6  # units, where the program starts with the second
LETTERS = "cp437"


@dataclass
class Layer:
    name: str
    visible: bool
    protected: bool
    colour: int


@dataclass
class Record:
    kind: int
    data: bytes = b""

    def word(self, place):
        return struct.unpack_from("<H", self.data, place)[0]

    def real(self, place):
        return real(self.data, place)

    def reals(self, place, count):
        """Some numbers one after another. The ones that aren't there raise an error."""
        if place + REAL * count > len(self.data):
            raise FormatError("There's a record that's too short")
        return [real(self.data, place + REAL * number) for number in range(count)]

    def string(self, place):
        size = self.data[place]
        return self.data[place + 1 : place + 1 + size]

    @property
    def numbers(self):
        """The ones that an object always has, which start with its place."""
        return self.reals(LOOKS.size, NUMBERS.get(self.kind, 2))

    @property
    def steps(self):
        """How far it is from each point to the next, for an object that can have any number of them."""
        start = POINTS[self.kind]
        found = self.reals(start + 2, 2 * self.word(start))
        return list(zip(found[::2], found[1::2], strict=True))

    @property
    def fault(self):
        """What's wrong with it, if anything is."""
        size = len(self.data)
        if size < SIZES.get(self.kind, 0):
            return "There's a record that's too short"
        if self.kind == SYMBOL:
            return "" if size > 2 + self.data[2] else "The name of a symbol is cut short"
        if self.kind in SETTINGS or self.kind not in NUMBERS and self.kind not in POINTS:
            return ""
        if size < LOOKS.size + REAL * NUMBERS.get(self.kind, 2):
            return "There's an object that's too short"
        values = self.numbers
        if self.kind in POINTS:
            start = POINTS[self.kind]
            if size < start + 2 or size < start + 2 + 2 * REAL * self.word(start):
                return "There's an object that has lost some of its points"
            values = [*values, *(value for step in self.steps for value in step)]
        elif self.kind == TEXT and (size < 51 or size < 51 + self.data[50]):
            return "There's a text that's cut short"
        elif self.kind == COPY and size < 52:
            return "There's an object that's too short"
        return "" if all(abs(value) <= FURTHEST for value in values) else "There's a number that can't be right"

    def to_bytes(self):
        size = len(self.data) - (HIDDEN if self.kind == TAPE else 0)
        return struct.pack("<HH", self.kind, size) + self.data


@dataclass
class Symbol:
    record: Record
    parts: list

    @property
    def name(self):
        return self.record.string(2).decode(LETTERS)

    def to_bytes(self):
        """It says how many parts it has, so that has to be put right if some went or came."""
        count = struct.pack("<H", len(self.parts))
        return b"".join(part.to_bytes() for part in (Record(SYMBOL, count + self.record.data[2:]), *self.parts))


@dataclass
class Document:
    settings: list = field(default_factory=list)
    symbols: list = field(default_factory=list)
    objects: list = field(default_factory=list)
    version: bytes = VERSION
    rest: bytes = b""  # that comes after the end
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a Key CAD Complete file")
        document = cls(version=data[len(HEADER) : len(HEADER) + 4])
        try:
            document._read(data, len(HEADER) + 4)
        except FormatError as error:
            if not tolerant:
                raise
            document.problem = str(error)
        return document

    def _read(self, data, place):
        missing = 0  # parts of the last symbol that haven't come yet
        while True:
            if place + 4 > len(data):
                raise FormatError("The file is cut short")
            kind, size = struct.unpack_from("<HH", data, place)
            if kind == END:
                self.rest = data[place + 4 + size :]
                if missing:
                    raise FormatError("A symbol has lost some of its parts")
                return
            size += HIDDEN if kind == TAPE else 0
            record = Record(kind, data[place + 4 : place + 4 + size])
            if len(record.data) < size:
                raise FormatError("The file is cut short")
            if fault := record.fault:
                raise FormatError(fault)
            place += 4 + size
            if kind in SETTINGS:
                self.settings.append(record)
            elif kind == SYMBOL:
                if missing:
                    raise FormatError("A symbol has lost some of its parts")
                missing = record.word(0)
                self.symbols.append(Symbol(record, []))
            elif missing:
                self.symbols[-1].parts.append(record)
                missing -= 1
            else:
                self.objects.append(record)

    def records(self):
        """Everything that's drawn, and what's in the symbols."""
        return [*(part for symbol in self.symbols for part in symbol.parts), *self.objects]

    def first(self, kind):
        """The first record of a kind that's in the settings, or None in a library."""
        return next((record for record in self.settings if record.kind == kind), None)

    @property
    def is_library(self):
        return not self.settings

    @property
    def layers(self):
        found = []
        for record in self.settings:
            if record.kind == LAYER:
                name = record.string(0)[:NAME].decode(LETTERS).rstrip()
                found.append(Layer(name, bool(record.data[13]), bool(record.data[14]), record.word(15)))
        return found

    @property
    def frame(self):
        """The edge of the paper, which is always the first object. None if that's something else."""
        first = self.objects[0] if self.objects else None
        if self.is_library or first is None or first.kind != PATH or first.numbers != [0, 0]:
            return None
        steps = first.steps
        if len(steps) != 4:
            return None
        (across, _), (_, up) = steps[:2]
        return first if steps == [(across, 0), (0, up), (-across, 0), (0, -up)] and across > 0 < up else None

    @property
    def unit(self):
        """The number of the unit that the program shows, and how many decimals it has."""
        choices = self.first(CHOICES)
        return (choices.word(12), choices.word(10)) if choices else (FEET, 3)

    @property
    def text_size(self):
        """The height and width of the text for angles."""
        defaults = self.first(DEFAULTS)
        return (defaults.real(92), defaults.real(42)) if defaults else (0.0762, 0.06096)

    @property
    def scale(self):
        """How many times smaller it is on paper, going by how high the sheet is in both. None if it doesn't say."""
        defaults, frame = self.first(DEFAULTS), self.frame
        inches = defaults.real(PAPER) if defaults else 0
        return float(f"{frame.steps[1][1] / (inches * 0.0254):.4g}") if frame and inches > 0 else None

    real_version = 201  # for what's the same in DraftChoice, which grew out of this
    look_size = LOOKS.size

    @staticmethod
    def look(record):
        """What an object looks like."""
        style, width, font, fill, _, layer, spacing = struct.unpack_from("<HBBBBH6s", record.data)
        return Look(style, width, font, fill, layer, real(spacing))

    def to_bytes(self):
        parts = [*self.settings, *self.symbols, *self.objects, Record(END)]
        return HEADER + self.version + b"".join(part.to_bytes() for part in parts) + self.rest


def accepts(data):
    return len(data) >= len(HEADER) + 4 and data.startswith(HEADER)


def pack(*values):
    """Numbers as they're stored."""
    return b"".join(map(pack_real, values))
