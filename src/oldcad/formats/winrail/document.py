"""The parts of a WinRail 5 track plan, as they're stored.

A file has settings, the names of 256 layers, and then an area with everything that was placed on the board, the
ground under it and the printer. Each thing in the area is a record: two bytes for its kind, four for the place in
the file where it ends, and what's in it, which can be more records. As those ends count from the start of the
file, a record that moves has to have them changed.

Numbers have their low byte first. Lengths are millimetres of the model, with y going up, and the board is below 0.
Most are in the ten bytes that Intel's processors work with, which is more than Python's numbers can hold. So the
bytes of a record are kept, and are only made new if something has changed.
"""

import math
import struct
from contextlib import contextmanager
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

NAME = b"SWVer"
START = b"SWVer323\x1a\0\xcd\xab"
SETTINGS = 0x193  # how many bytes there are before the names of the layers
LAYERS = 256
AREA = 0x2AF8
GROUND = b"vers"
BEFORE_GROUND = 20  # bytes between the last element and that
VERSION = 0x0A14  # of every element
LIST = 3  # the version of a list, and then how many there's room for, and how many there are

# Where some of the settings are.
NUMBERS, SHORT, NAMES, DISPLAY = 0x13, 0x14, 0x15, 0x16
HEIGHTS = 0x18
SIZE = 0x1E
NO_RULES = 0x32
SHOWN = 0x46  # one bit for each layer
FILLED = 0x18A
ONE_LINE, TWO_LINES, FULL = range(3)  # the ways to display a track

# The kinds of elements.
HOUSE, TRACK, TEXT, WIRE, FLEX, FLEX_ARC, PICTURE, FLEX_LINE, DIMENSION, RAMP = (
    *(0x2716, 0x2717, 0x271F, 0x2725, 0x2729),
    *(0x272A, 0x272C, 0x272E, 0x272F, 0x2730),
)
TRACKS = TRACK, FLEX, FLEX_ARC, FLEX_LINE
KINDS = HOUSE, TEXT, WIRE, PICTURE, DIMENSION, RAMP, *TRACKS

# The kinds of records in those.
CONNECTOR, LINE, ARC, TRACK_LINE, TRACK_ARC, CIRCLE = 0x2711, 0x2713, 0x2714, 0x2719, 0x271A, 0x271D
NOTHING, LABEL = 0x271B, 0x271E
POLYGON, POINTS, DISC = 0x2726, 0x2727, 0x2728
AREAS = 0x32
FACES, BOX = 0x2743, 0x2748
SPHERE, DISK, PART_DISK, CYLINDER = 0x2744, 0x2745, 0x2746, 0x2747
OVAL, PART_OVAL, EGG, OVAL_CYLINDER = 0x2749, 0x274A, 0x274B, 0x274C
# What each round solid has after its three turns. Lengths and angles are d, and how many sides it has are I.
ROUND = {
    DISK: "ddI",  # the radius of the hole and its own
    OVAL: "ddId",  # the other radius is always the last
    PART_DISK: "ddIdd",  # where it starts and how far it goes, in degrees
    PART_OVAL: "ddIddd",
    SPHERE: "dII",
    EGG: "dIIdd",
    CYLINDER: "dddII",  # the radius at the bottom and at the top, and its height
    OVAL_CYLINDER: "dddIId",
}
STROKES = {LINE: 43, TRACK_LINE: 132, TRACK_ARC: 162, ARC: 73, CIRCLE: 73}  # how long each is

VERTEX = 32  # bytes in a corner of a solid
DIMENSION_END = 69  # bytes after what every element has
FLEX_SIZES = 65  # the same, between a flexible track and its course
MOST_ELEMENTS = 200000
MOST_NUMBERS = 1 << 24
CUT = "The file is cut short"
DAMAGED = "Something in it is damaged"


# What a new plan has in its settings, by where that is. Nobody knows what all of it is for.
SET = {
    0xE: "81 01 00 00 00 01 00 00 01 01",
    0x1C: "01 00 a0 0f 00 00 d0 07 00 00 01 06",
    0x2F: "fa 08 40 01",
    0x46: "01",
    0x66: "0a 00 00 00 0a",
    0x75: "c0 00 40",
    0x18B: "01 00 00 ff 00 00 00 01",
}
# What the program last used for a flexible track.
AFTER = bytes.fromhex(
    "09000000466c6578676c6569730300000030303000000000000000000000000000000000"
    "00c8064000000000000000fa074005000101000000000000"
)
BEFORE = b"\x01\x24" + bytes(18)
NO_PRINTER = bytes(4 + 240 + 4)  # the length of its name, some more names, and the length of its settings


def _settings():
    found = bytearray(START.ljust(SETTINGS, b"\0"))
    for place, numbers in SET.items():
        numbers = bytes.fromhex(numbers)
        found[place : place + len(numbers)] = numbers
    return bytes(found)


NEW_SETTINGS = _settings()


def extended(data, place=0):
    """A number in ten bytes."""
    fraction, power = struct.unpack_from("<QH", data, place)
    size = power & 0x7FFF
    if size == 0x7FFF:
        raise FormatError(DAMAGED)
    try:
        value = math.ldexp(fraction, size - 16383 - 63)
    except OverflowError:
        raise FormatError(DAMAGED) from None
    return -value if power & 0x8000 else value


def packed(value):
    """The ten bytes of a number."""
    sign = 0x8000 if math.copysign(1, value) < 0 else 0
    if not value:
        return struct.pack("<QH", 0, sign)
    part, power = math.frexp(abs(value))
    return struct.pack("<QH", int(part * (1 << 53)) << 11, sign | power + 16382)


@dataclass
class Stroke:
    """A line, or a track between two places. They're from the element's own place, and already turned."""

    kind: int
    start: tuple
    end: tuple
    hidden: int = 0
    wide: float = 0  # from one side of a track to the other
    ticks: int = 0  # which of its ends have a line across them
    across: int = 0  # how far those go to each side
    sweep: float = 0  # anticlockwise
    radius: float = 0
    heading: float = 0  # the way it goes at its start


@dataclass
class Label:
    text: str = ""
    shown: bool = True
    place: tuple = (0, 0)


@dataclass
class Patch:
    """A filled area, in whole millimetres from the element's place."""

    colour: int
    points: list = field(default_factory=list)
    radius: int = 0  # for a disc, whose middle is the only point


@dataclass
class Connector:
    """The end of a track, where another can go."""

    at: tuple
    heading: float  # the way out of the track
    end: int = -1  # of the other track, if there's one here
    element: int = -1  # the number of that, counted from 0 in the order of the file
    height: float = 0
    cut: int = 0  # 1 if electricity can't pass, and 2 or 3 if that's only so for one of the rails


@dataclass
class Solid:
    kind: int
    corners: list  # or only its middle, if it's round
    colours: list
    mode: int = 0  # how faces are made from corners, with the numbers that OpenGL has for that
    sizes: tuple = ()
    turns: tuple = ()  # in degrees about x first, then y and then z
    back: int = 0  # 0 if it's filled, 1 for only lines and 2 if it isn't there
    front: int = 0


@dataclass
class Font:
    name: str
    height: int
    angle: int = 0  # tenths of a degree, clockwise
    weight: int = 400
    italic: bool = False
    underlined: bool = False


@dataclass
class Element:
    """Something that was placed on the board."""

    kind: int
    number: int = 0
    data: bytes = b""  # all of it, with the ends of its records counted from its own start
    ends: tuple = ()  # where those are
    links: tuple = ()  # where its connectors say what they're joined to
    width: int = 0
    layer: int = 0
    at: tuple = (0, 0)
    strokes: list = field(default_factory=list)
    price: float = 0
    name: Label = field(default_factory=Label)
    article: Label = field(default_factory=Label)  # its number, or the name of a wire's colour
    heights: Label = field(default_factory=Label)
    angle: float = 0
    colour: int = 0
    filled: bool = True
    patches: list = field(default_factory=list)
    loose: bool = True  # it can be moved
    pack: int = 1  # how many are sold together
    groups: tuple = ()
    height: float = 0
    solids: list = field(default_factory=list)
    connectors: list = field(default_factory=list)
    wide: float = 0  # from one side of a track to the other
    bed: int | None = None  # its colour, if it has one
    sleepers: int | None = None  # the colour of those, if they're shown
    course: list = field(default_factory=list)  # along the middle of a flexible track, in whole millimetres
    pad: int = 0  # how big the dots at the ends of a wire are
    font: Font | None = None
    text_colour: int = 0
    text: str = ""
    flipped: bool = False
    size: tuple = ()  # of a picture, in millimetres
    picture: bytes = b""
    picture_name: str = ""
    rest: int = 0  # how many bytes at its end nobody knows
    problem: str = ""

    def to_bytes(self, start, moved=None):
        """What goes into a file at some place. `moved` has the new numbers of elements by the old ones."""
        found = bytearray(self.data)
        for place in self.ends:
            (end,) = struct.unpack_from("<I", found, place)
            struct.pack_into("<I", found, place, (end + start) & 0xFFFFFFFF)
        if moved is not None:
            for place in self.links:
                end, element = struct.unpack_from("<2i", found, place)
                if element >= 0:
                    there = moved.get(element, -1)
                    struct.pack_into("<2i", found, place, end if there >= 0 else -1, there)
        return bytes(found)


class Builder:
    """Puts an element together, whose records have their ends counted from its own start."""

    def __init__(self):
        self.data = bytearray()

    def add(self, form, *values):
        self.data += struct.pack(f"<{form}", *values)

    def reals(self, *values):
        for value in values:
            self.data += packed(value)

    @contextmanager
    def record(self, kind):
        self.add("HI", kind, 0)
        place = len(self.data)
        yield
        struct.pack_into("<I", self.data, place - 4, len(self.data))

    def count(self, number):
        """The start of a list."""
        self.add("3I", LIST, -(-number // 4) * 4, number)

    def label(self, role, text, shown=True):
        """One of the three labels that every element has: its description, its article and its height."""
        text = text.encode("cp1252", "replace")
        with self.record(LABEL):
            self.add("HI", 4, len(text))
            self.data += text
            self.add("B2iIBI", shown, 0, 53 if role == 0 else 3, role, 0, 18 if role == 2 else 17)

    def element(self):
        return _Reader(bytes(self.data)).element()


@dataclass
class Ground:
    """How high the board is at each crossing of two sets of lines, with y going down here."""

    across: list
    down: list
    heights: list  # for each x, one for each y
    colours: list
    flags: list

    @classmethod
    def flat(cls, wide, high):
        """What a new plan has: four corners, in green."""
        return cls([0, wide], [0, high], [[0, 0], [0, 0]], [[0x8000] * 2, [0x8000] * 2], [[1, 1], [1, 1]])

    def to_bytes(self):
        found = GROUND
        for lines in (self.across, self.down):
            found += struct.pack(f"<I{len(lines)}i", len(lines), *lines)
        cells = zip(self.heights, self.colours, self.flags, strict=True)
        return found + b"".join(struct.pack("<i2I", *cell) for column in cells for cell in zip(*column, strict=True))


@dataclass
class Document:
    settings: bytes
    names: list  # of the layers, as bytes
    elements: list = field(default_factory=list)
    room: int = 4  # how many elements the program had made room for
    before_ground: bytes = bytes(BEFORE_GROUND)
    ground: Ground | None = None
    printer: bytes = b""
    after: bytes = b""  # what there is behind the area
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a WinRail track plan")
        if data[: len(START)] != START:
            raise UnknownFormat("This is from another version of WinRail, and only files from version 5 can be read")
        document = _Reader(data).document(tolerant)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    @property
    def size(self):
        """Of the board."""
        return struct.unpack_from("<2I", self.settings, SIZE)

    def shows(self, layer):
        return layer >= LAYERS or bool(self.settings[SHOWN + layer // 8] >> layer % 8 & 1)

    def to_bytes(self, moved=None):
        found = bytearray(self.settings)
        for name in self.names:
            found += struct.pack("<I", len(name)) + name
        end = len(found) + 2
        found += struct.pack("<HI3I", AREA, 0, LIST, max(self.room, len(self.elements)), len(self.elements))
        for element in self.elements:
            found += element.to_bytes(len(found), moved)
        found += self.before_ground + (self.ground.to_bytes() if self.ground else b"") + self.printer
        struct.pack_into("<I", found, end, len(found))
        return bytes(found) + self.after


def accepts(data):
    """Whether it's a track plan. Those of other versions count too, as nothing else can say what's wrong with one."""
    return data[:5] == NAME and data[5:8].isdigit() and data[8:12] == START[8:]


class _Reader:
    """Takes a file apart from its start, up to an end that gets nearer inside a record."""

    def __init__(self, data):
        self.data = data
        self.place = 0
        self.end = len(data)
        self.ends = []
        self.links = []

    def take(self, size):
        start = self.place
        if not 0 <= size <= self.end - start:
            raise FormatError(CUT if self.end == len(self.data) else DAMAGED)
        self.place += size
        return self.data[start : self.place]

    def unpack(self, form):
        return struct.unpack(f"<{form}", self.take(struct.calcsize(f"<{form}")))

    def number(self, form="I"):
        return self.unpack(form)[0]

    def real(self):
        return extended(self.take(10))

    def point(self):
        return self.real(), self.real()

    def string(self):
        return self.take(self.number()).decode("cp1252", "replace")

    def record(self, kind=None):
        """Go into a record. It gives the kind, and the end of what this one is in."""
        found = self.number("H")
        if kind is not None and found != kind:
            raise FormatError(DAMAGED)
        self.ends.append(self.place)
        end, outer = self.number(), self.end
        if end > len(self.data):
            raise FormatError(CUT)
        if not self.place <= end <= outer:
            raise FormatError(DAMAGED)
        self.end = end
        return found, outer

    def leave(self, outer):
        """Go out of a record, to what's after it."""
        self.place, self.end = self.end, outer

    def several(self):
        """How many things there are in a list, and how many it has room for."""
        version, room, count = self.unpack("3I")
        if version != LIST or count > self.end - self.place:
            raise FormatError(DAMAGED)
        return count, room

    def document(self, tolerant):
        settings = self.take(SETTINGS)
        new = Document(settings, [self.take(self.number()) for _ in range(LAYERS)])
        try:
            area = self.place
            if self.number("H") != AREA:
                raise FormatError(DAMAGED)
            end = self.number()
            if area + 6 <= end <= self.end:
                self.end = end
            else:
                new.problem = CUT if end > self.end else DAMAGED
            count, new.room = self.several()
            if count > MOST_ELEMENTS:
                raise FormatError("There are too many things on the board")
            for _ in range(count):
                new.elements.append(self.element())
                broken = new.elements[-1].problem
                new.problem = new.problem or broken
                if broken and not tolerant:
                    return new
            new.before_ground = self.take(BEFORE_GROUND)
            new.ground = self.ground()
            new.printer = self.take(self.end - self.place)
            new.after = self.data[self.end :]
        except FormatError as error:
            new.problem = new.problem or str(error)
        return new

    def ground(self):
        if self.take(len(GROUND)) != GROUND:
            raise FormatError(DAMAGED)
        lines = []
        for _ in range(2):
            count = self.number()
            lines.append(list(self.unpack(f"{min(count, MOST_NUMBERS)}i")))
        across, down = lines
        if len(across) * len(down) * 12 > self.end - self.place:
            raise FormatError(CUT)
        columns = [[self.unpack("i2I") for _ in down] for _ in across]
        heights, colours, flags = ([[cell[part] for cell in column] for column in columns] for part in range(3))
        return Ground(across, down, heights, colours, flags)

    # The things on the board.

    def element(self):
        start = self.place
        self.ends, self.links = [], []
        kind, outer = self.record()
        new, end = Element(kind), self.end
        try:
            self.common(new)
            special = {
                **dict.fromkeys(TRACKS, self.track),
                WIRE: self.wire,
                TEXT: self.text,
                DIMENSION: self.dimension,
                PICTURE: self.picture,
            }.get(kind)
            if special:
                special(new)
        except FormatError:
            new.problem, self.end = DAMAGED, end
        new.rest = self.end - self.place
        self.leave(outer)
        data = bytearray(self.data[start : self.place])
        for place in self.ends:
            (end,) = struct.unpack_from("<I", self.data, place)
            struct.pack_into("<I", data, place - start, (end - start) & 0xFFFFFFFF)
        new.data = bytes(data)
        new.ends = tuple(place - start for place in self.ends)
        new.links = tuple(place - start for place in self.links)
        return new

    def common(self, new):
        """What every element has."""
        if self.number("H") != VERSION:
            raise FormatError(DAMAGED)
        new.number, new.width, new.layer = self.unpack("3I")
        new.at = self.point()
        for _ in range(self.several()[0]):
            stroke = self.stroke()
            if stroke:
                new.strokes.append(stroke)
        new.price = self.real()
        new.name, new.article = self.label(), self.label()
        new.angle = self.real()
        self.take(4)
        new.colour = self.number()
        self.leave(self.record(NOTHING)[1])
        new.filled = bool(self.number("B"))
        _, outer = self.record(AREAS)
        for _ in range(self.several()[0]):
            new.patches.append(self.patch())
        self.leave(outer)
        self.take(4)
        new.loose = bool(self.number("B"))
        new.pack = self.number()
        groups = self.number()
        new.groups = self.unpack(f"{groups}I") if groups <= (self.end - self.place) // 4 else self.take(-1)
        new.height = self.real()
        new.heights = self.label()
        self.take(4)
        for _ in range(self.number()):
            solid = self.solid()
            if solid:
                new.solids.append(solid)

    def label(self):
        _, outer = self.record(LABEL)
        self.take(2)
        text, shown = self.string(), bool(self.number("B"))
        label = Label(text, shown, self.unpack("2i"))
        self.leave(outer)
        return label

    def stroke(self):
        kind, outer = self.record()
        new = None
        if kind in STROKES:
            self.take(2)
            new = Stroke(kind, self.point(), self.point(), self.number("B"))
            if kind in (ARC, CIRCLE):
                new.sweep, new.radius, new.heading = self.real(), self.real(), self.real()
            elif kind != LINE:
                # These are followed by the corners of the track and its bed, in whole millimetres.
                self.take(64)
                new.wide, new.ticks, new.across = self.real(), self.number("B"), self.number()
                new.radius = self.real()  # or its length
                if kind == TRACK_ARC:
                    new.sweep, new.radius, new.heading = self.real(), self.real(), self.real()
        self.leave(outer)
        return new

    def patch(self):
        kind, outer = self.record()
        self.take(2)
        new = Patch(self.number())
        if kind == POLYGON:
            _, inner = self.record(POINTS)
            count, _ = self.several()
            places = self.unpack(f"{count}i")
            new.points = list(zip(places[::2], places[1::2], strict=False))
            self.leave(inner)
        elif kind == DISC:
            x, y, new.radius = self.unpack("3i")
            new.points = [(x, y)]
        self.leave(outer)
        return new

    def solid(self):
        kind, outer = self.record()
        new = None
        if kind in (FACES, BOX):
            _, mode, last = self.unpack("3I")
            if last >= (self.end - self.place) // VERTEX:
                raise FormatError(DAMAGED)
            corners = [self.vertex() for _ in range(last + 1)]
            new = Solid(kind, *map(list, zip(*corners, strict=True)), mode)
            new.back, new.front = self.unpack("2B")
        elif kind in ROUND:
            self.take(12)
            corner, colour = self.vertex()
            new = Solid(kind, [corner], [colour])
            new.back, new.front = self.unpack("2B")
            new.turns, new.sizes = self.finite("3d"), self.finite(ROUND[kind])
        self.leave(outer)
        return new

    def finite(self, form):
        values = self.unpack(form)
        if not all(map(math.isfinite, values)):
            raise FormatError(DAMAGED)
        return values

    def vertex(self):
        """A corner of a solid, with its colour, or None if it has the same one as the corner before it."""
        place = self.finite("3d")
        colour, own = self.number(), self.number()
        return place, colour if own & 0xFF else None

    # What only some of them have.

    def wire(self, new):
        new.pad = self.number()

    def text(self, new):
        height, _, angle, _, weight = self.unpack("5i")
        italic, underlined = self.unpack("2B6x")
        name = self.take(32).split(b"\0")[0].decode("cp1252", "replace")
        new.font = Font(name, height, angle, weight, bool(italic), bool(underlined))
        new.text_colour, new.text = self.number(), self.string()

    def dimension(self, new):
        new.flipped = bool(self.take(DIMENSION_END)[-1])

    def picture(self, new):
        *new.size, _, _, _ = self.unpack("2i3B")
        new.picture_name = self.string()
        new.picture = self.take(self.number())

    def track(self, new):
        for _ in range(self.several()[0]):
            new.connectors.append(self.connector())
        new.wide, _ = self.real(), self.real()
        _, bed, new.bed, _, shown, sleepers = self.unpack("IBI2BI")
        new.bed = new.bed if bed else None
        new.sleepers = sleepers if shown else None
        if new.kind == FLEX:
            self.take(FLEX_SIZES)
            count, size = self.unpack("IH")
            if size != 8 * count & 0xFFFF or 8 * count > self.end - self.place:
                raise FormatError(DAMAGED)
            places = self.unpack(f"{2 * count}i")
            new.course = list(zip(places[::2], places[1::2], strict=True))

    def connector(self):
        _, outer = self.record(CONNECTOR)
        self.take(2)
        x, y, heading = self.real(), self.real(), self.real()
        self.links.append(self.place)
        end, element = self.unpack("2i")
        self.take(12)
        new = Connector((x, y), heading, end, element, self.real(), self.unpack("2B")[1])
        self.leave(outer)
        return new
