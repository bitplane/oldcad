"""The parts of a TurboCAD file, as they're stored.

It's a compound file, and the drawing is all in the stream called Contents. That's a list of
sections, and each of those a list of properties: a byte for which one it is, a byte for the type
of its value, and the value. An object is some properties, a byte that opens it, what's in it and a
byte that closes it. A property stays the way it is for all objects after it, until there's another
value for it, so what's stored of an object is only how it's different from the one before.
"""

import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared import compound
from oldcad.shared.compound import Folder

# Sections. The ones of later versions that aren't here are kept as they are.
SETTINGS, HEAD, LAYERS, STYLES, MODEL, BLOCKS, DRAWING = 1, 2, 4, 5, 7, 9, 0x0A
VIEWS, LOOKS, TOOLS, LIBRARIES, LINKS, PATTERNS, CAMERAS = 0x0B, 0x0C, 0x0D, 0x0E, 0x0F, 0x11, 0x12
UNKNOWN = 8, 0x10, 0x14, 0x15  # which have always been empty
PAIRS = SETTINGS, VIEWS, TOOLS, LIBRARIES, LINKS, CAMERAS, *UNKNOWN  # sections of names that have a value each
# Properties, which mean this in an object.
LAYER, COLOUR, WIDTH, STYLE, DASHES, FILL_COLOUR, FILL_ANGLE, FILL, FILL_SCALE = range(1, 10)
CLOSED, TOOL, KIND, SPACE, FLAGS, TEXT, POINT_KIND, TEXT_BITS = 0x0A, 0x0B, 0x0C, 0x0D, 0x0E, 0x0F, 0x10, 0x11
DATA, POINT, BOX, OPEN, CLOSE, NUMBER, ALIGN, FONT, REFERENCE = 0x12, 0x13, 0x14, 0x15, 0x16, 0x17, 0x18, 0x19, 0x1B
MODE, SLANT, FILL_BITS, FILL_X, FILL_Y, LONG_TEXT, SCALE = 0x20, 0x21, 0x22, 0x23, 0x24, 0x28, 0x2C
END = 0xFF
TEXTS = {TEXT: LONG_TEXT, LONG_TEXT: TEXT}  # only one of them is in force
# In the tables they mean something else.
NAME, VALUE = 1, 2
VISIBLE, LOCKED, FROZEN, LAYER_COLOUR, LAYER_STYLE, ORDER = 2, 3, 4, 5, 6, 7
# Kinds of object.
NOTHING, SHEET, CIRCLE, WINDOW, BLOCK, LETTERS, GROUP, PATH = 0, 1, 2, 4, 5, 6, 7, 11
TOOL_DATA, EXTENDED, INSERT = 14, 16, 17
# Types of value. Some have numbers of 4 or 8 bytes, as the head says.
STRING, BYTE, WORD, LONG, FLOAT, REAL, BOX4, BOX6, PAIR, TRIPLE, LONG_STRING = (
    1,
    5,
    6,
    7,
    8,
    0x0A,
    0x0D,
    0x0E,
    0x10,
    0x11,
    0x19,
)
FIXED = {0: "", 3: "f", 5: "B", 6: "H", 7: "i", 8: "f", 0x0D: "4f", 0x0E: "6f", 0x13: "4f", 0x14: "16d"}
SIZED = {0x0A: 1, 0x0B: 2, 0x10: 2, 0x11: 3, 0x12: 3}  # and how many numbers they have
NUMBERED = 0x1B  # the number of a name in one of the tables, which has the name itself after it there
BARE = 0x50, 0x51, 0x64  # properties of later versions without any value
LAYOUT, WIDE, NEXT = 1, 2, 3  # in the head: the version, the size of numbers and the number for the next object
VERSIONS = {0x270: "3", 0x280: "3", 0x290: "4", 0x300: "5", 0x310: "6", 0x320: "7"}
KNOWN = 0x290
START = re.compile(rb"\x02..\0\0\x01\x06(..)\x02\x06(..)\x03\x07", re.DOTALL)  # of Contents
OBJECTS = re.compile(rb"[\x07\x0a]....\x0c\x05\x01\x0e\x07", re.DOTALL)  # where the drawing begins
FIRST_CODE = b"\x06\xe9\x03\x06"  # which extended data from a DXF file begins with
DEEPEST = 60  # objects in objects
INTERNAL, TEXT_TOOL = b"Internal", b"TCW40TEXT"
INNER = 0x80  # a flag of what a tool has drawn
OPENING, CLOSING = bytes([OPEN]), bytes([CLOSE])
INSIDE = BOX, DATA, REFERENCE  # properties of what's open, and not of what comes after
CONTENTS = "Contents"


@dataclass(frozen=True)
class Extended:
    """What a DXF file had about an object for some other program."""

    count: int
    data: bytes


@dataclass
class Item:
    """An object. Each value is with its type."""

    look: dict  # of every property that's in force when it opens. It can be the same one for many objects
    number: int | None = None
    # Other items, and properties with their type and value, in order. Points have their kind too, or None.
    inside: list = field(default_factory=list)

    def get(self, key, default=None):
        """What a property is as it opens."""
        return self.look[key][1] if key in self.look else default

    def own(self, key, default=None):
        """A property that's given inside it."""
        return next((part[2] for part in self.inside if isinstance(part, tuple) and part[0] == key), default)

    @property
    def kind(self):
        return self.get(KIND, NOTHING)

    @property
    def points(self):
        """The kind and place of each."""
        return [(part[3], part[2]) for part in self.inside if isinstance(part, tuple) and part[0] == POINT]

    @property
    def children(self):
        return [part for part in self.inside if isinstance(part, Item)]


@dataclass
class Section:
    kind: int
    count: int
    entries: list = field(default_factory=list)


@dataclass
class Document:
    folder: Folder  # everything in the compound file
    sections: list = field(default_factory=list)
    data: bytes = b""  # of the whole file
    wide: bool = True  # numbers have 8 bytes
    whole: bool = True  # all of it is understood, so that it can be written again
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        folder = _open(data)
        if not folder:
            raise UnknownFormat("Not a TurboCAD drawing")
        contents = folder.stream(CONTENTS)
        document = cls(folder, data=data, wide=bool(START.match(contents)[2][0] & 1))
        document.whole = False
        reader = Reader(contents, document.wide)
        try:
            reader.sections(document.sections)
            document.whole = not reader.skipped
        except FormatError as error:
            document.problem = str(error)
        except (struct.error, IndexError):
            document.problem = "The file ends too early"
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def entries(self, kind):
        """What's in all sections of a kind."""
        return [entry for section in self.sections if section.kind == kind for entry in section.entries]

    @property
    def layout(self):
        return next((value for key, _, value in self.entries(HEAD) if key == LAYOUT), 0)

    @property
    def settings(self):
        """Their names and values, which are all text."""
        found = ({part[0]: part[2] for part in entry} for entry in self.entries(SETTINGS))
        return {entry[NAME]: entry.get(VALUE, b"") for entry in found if NAME in entry}


def _open(data):
    """The folder of a file, if it's one of TurboCAD's."""
    if not compound.is_compound(data):
        return None
    try:
        folder = compound.read(data)
    except FormatError:
        return None
    return folder if START.match(folder.stream(CONTENTS) or b"") else None


def accepts(data):
    return _open(data) is not None


# The order that the program writes them in.
WRITTEN = (KIND, FLAGS, NUMBER, CLOSED, SPACE, COLOUR, WIDTH, DASHES, STYLE, FILL_COLOUR, FILL_ANGLE, FILL_SCALE)
WRITTEN += (FILL, FILL_BITS, FILL_X, FILL_Y, TEXT_BITS, MODE, SLANT, ALIGN, FONT, LAYER, TEXT, LONG_TEXT, TOOL)


class Writer:
    """Puts everything back into a stream."""

    def __init__(self, wide):
        self.parts = []
        self.types = Reader(b"", wide).types

    def add(self, letters, *values):
        self.parts.append(struct.pack("<" + letters, *values))

    def typed(self, kind, value):
        self.add("B", kind)
        if kind in self.types:
            values = value if isinstance(value, tuple) else () if value is None else (value,)
            self.parts.append(self.types[kind].pack(*values))
        elif kind == NUMBERED:
            number, name = value if isinstance(value, tuple) else (value, None)
            self.add("H", number)
            if name is not None:
                self.add("B", len(name))
                self.parts.append(name)
        else:
            self.add("H" if kind == LONG_STRING else "B", len(value))
            self.parts.append(value)

    def property(self, key, kind, value):
        self.add("B", key)
        if kind is None:
            return
        if key == DATA and kind == LONG:
            extended = isinstance(value, Extended)
            self.add("Bi", kind, value.count if extended else len(value))
            self.parts.append(value.data if extended else value)
        elif key in (DATA, SCALE) and isinstance(value, tuple):
            self.typed(kind, value[0])
            self.parts.append(value[1])
        else:
            self.typed(kind, value)

    def sections(self, sections):
        for section in sections:
            self.add("BI", section.kind, section.count)
            for entry in section.entries:
                self.entry(section.kind, entry)
        self.add("B8x", END)
        return b"".join(self.parts)

    def entry(self, kind, entry):
        if kind in (DRAWING, MODEL):
            self.object(entry)
        elif kind == HEAD:
            self.property(*entry)
        elif kind == STYLES:
            self.property(*entry[0])
            self.property(*entry[1])
            for value in entry[2]:
                self.typed(*value)
        elif kind == PATTERNS:
            self.property(*entry[0])
            self.property(*entry[1])
            for value in [entry[2]] if isinstance(entry[2], tuple) else [value for line in entry[2] for value in line]:
                self.typed(*value)
        elif kind in (BLOCKS, LOOKS):
            self.property(*entry[0])
            for item in entry[1]:
                self.object(item)
        else:
            for part in entry:
                self.property(*part)

    def object(self, item):
        state, point_kind = {}, None
        left = [iter([item])]
        while left:
            part = next(left[-1], None)
            if part is None:
                left.pop()
                if left:
                    self.add("B", CLOSE)
            elif isinstance(part, Item):
                self.look(part, state)
                self.add("B", OPEN)
                left.append(iter(part.inside))
            else:
                if part[0] == POINT and part[3] != point_kind:
                    point_kind = part[3]
                    self.property(POINT_KIND, WORD, point_kind)
                self.property(*part[:3])

    def look(self, item, state):
        """What's different from the object before."""
        look = item.look
        for key in (*WRITTEN, *(key for key in look if key not in WRITTEN)):
            if key == NUMBER:
                if item.number is not None:
                    self.property(NUMBER, LONG, item.number)
            elif key in look and state.get(key) != look[key]:
                self.property(key, *look[key])
                state[key] = look[key]
                if key in TEXTS:
                    state.pop(TEXTS[key], None)
            elif key == TOOL and key not in look:
                state.pop(key, None)


class Reader:
    """Goes through the stream from start to end."""

    def __init__(self, data, wide):
        self.data, self.place = data, 0
        real = "d" if wide else "f"
        self.types = {number: struct.Struct("<" + letters) for number, letters in FIXED.items()}
        self.types |= {number: struct.Struct(f"<{count}{real}") for number, count in SIZED.items()}
        self.layout = struct.unpack("<H", START.match(data)[1])[0] if data else KNOWN
        self.window = False  # what's open is a window on the drawing
        self.skipped = False  # something that isn't known

    def take(self, count):
        self.place += count
        if self.place > len(self.data):
            raise FormatError("The file ends too early")
        return self.data[self.place - count : self.place]

    def unpack(self, letters):
        [value] = struct.unpack("<" + letters, self.take(struct.calcsize("<" + letters)))
        return value

    def value(self, kind):
        if kind in self.types:
            found = self.types[kind]
            values = found.unpack(self.take(found.size))
            return values[0] if len(values) == 1 else values
        if kind == STRING:
            return self.take(self.unpack("B"))
        if kind == LONG_STRING:
            return self.take(self.unpack("H"))
        raise FormatError(f"There's a type of value that oldcad doesn't know, {kind}")

    def property(self, naming=False):
        """Which one it is, its type and its value. In a table one can have the name that others use the number of."""
        key = self.unpack("B")
        if key in BARE:
            return key, None, None
        kind = self.unpack("B")
        if kind == NUMBERED:
            number = self.unpack("H")
            return key, kind, (number, self.take(self.unpack("B"))) if naming and key == NAME else number
        value = self.value(kind)
        if key == DATA and kind == LONG:
            value = self.more_data(value)
        elif key == DATA and kind == STRING and self.window and self.layout > KNOWN:
            start, count = self.place, self.unpack("I")
            for _ in range(count):
                self.property()  # the name of a layer that's seen in it
            value = value, self.data[start : self.place]
        elif key == DATA and kind == STRING and self.data[self.place : self.place + 1] == bytes([BYTE]):
            value = value, self.take(2)
        elif key == SCALE and self.data[self.place : self.place + 1] == bytes([WORD]):
            value = value, self.take(3)
        return key, kind, value

    def more_data(self, count):
        """Some bytes, or a number of codes with a value each."""
        if count < 0:
            return b""
        if not self.data.startswith(FIRST_CODE, self.place):
            return self.take(count)
        start = self.place
        for _ in range(count):
            self.take(4)
            size = self.unpack("H")
            self.take(size or 5)
        return Extended(count, self.data[start : self.place])

    def sections(self, found):
        while True:
            start = self.place
            kind = self.unpack("B")
            if kind == END:
                return
            try:
                self.section(kind, found)
            except FormatError:
                # Something that only later versions have. The drawing may still be found.
                ahead = OBJECTS.search(self.data, start + 1)
                if kind in (DRAWING, MODEL) or not ahead:
                    raise
                self.skipped, self.place = True, ahead.start()

    def section(self, kind, found):
        section = Section(kind, self.unpack("I"))
        entries, count = section.entries, section.count
        found.append(section)
        if kind in (DRAWING, MODEL):
            self.object(entries)
        elif kind == HEAD:
            entries += (self.property() for _ in range(count))
        elif kind in (LAYERS, STYLES, PATTERNS, BLOCKS, LOOKS, *PAIRS):
            for _ in range(count):
                if self.place >= len(self.data):
                    raise FormatError("The file ends too early")
                self.entry(kind, entries)
        else:
            raise FormatError(f"There's a part of the file that oldcad doesn't know, {kind}")

    def entry(self, kind, entries):
        if kind == LAYERS:
            entries.append([self.property(True)])
            while entries[-1][-1][0] != NAME:
                entries[-1].append(self.property(True))
        elif kind == STYLES:
            name, count = self.property(True), self.property()
            if count[0] != VALUE or not isinstance(count[2], int):
                raise FormatError("A line style is damaged")
            entries.append((name, count, [self.typed() for _ in range(count[2])]))
        elif kind == PATTERNS:
            entries.append((self.property(True), self.property(), self.pattern()))
        elif kind in (BLOCKS, LOOKS):
            name = self.property(True)
            inside = []
            entries.append((name, inside))
            self.object(inside)
        else:
            entries.append([self.property(True), self.property()])

    def typed(self):
        """A value with only a type before it."""
        kind = self.unpack("B")
        return kind, self.value(kind)

    def pattern(self):
        """What a pattern is: one value, or lists of the numbers for each set of lines."""
        first = self.typed()
        if first[0] != REAL:
            return first
        lines = []
        while True:
            line = [first, *(self.typed() for _ in range(4))]
            count = self.typed()
            if not isinstance(count[1], int):
                raise FormatError("A pattern is damaged")
            line += [count, *(self.typed() for _ in range(count[1]))]
            more = self.typed()
            lines.append([*line, more])
            if not more[1]:
                return lines
            first = self.typed()

    def object(self, found):
        """An object and everything in it."""
        state = _State()
        while self.data[self.place : self.place + 1] != OPENING:
            state.change(*self.property())
        self.place += 1
        left = [state.item()]
        found.append(left[0])
        while left:
            item, key = left[-1], self.data[self.place : self.place + 1]
            self.window = item.kind == WINDOW
            if key == CLOSING:
                self.place += 1
                left.pop()
            elif key == OPENING:
                self.place += 1
                if len(left) > DEEPEST:
                    raise FormatError("There are too many objects in each other")
                left.append(state.item())
                item.inside.append(left[-1])
            else:
                part = self.property()
                if part[0] == POINT:
                    item.inside.append((*part, state.point_kind))
                elif part[0] in INSIDE:
                    item.inside.append(part)
                else:
                    state.change(*part)


class _State:
    """The properties that are in force."""

    def __init__(self):
        self.look, self.used = {}, False
        self.point_kind = self.number = None

    def change(self, key, kind, value):
        if key == NUMBER:
            self.number = value
        elif key == POINT_KIND:
            self.point_kind = value
        elif self.look.get(key) != (kind, value):
            if self.used:
                self.look, self.used = dict(self.look), False
            self.look[key] = kind, value
            if key in TEXTS:
                self.look.pop(TEXTS[key], None)

    def item(self):
        """A new item, which shares the look with the one before if that hasn't changed."""
        number, self.number, self.used = self.number, None, True
        if TOOL in self.look:
            # Something without a tool doesn't say so, and the last one may only have been for what's in another object.
            tool, kind = self.look[TOOL][1], self.look.get(KIND, (0, 0))[1]
            inner = self.look.get(FLAGS, (0, 0))[1] & INNER
            if tool == TEXT_TOOL and kind != LETTERS or tool == INTERNAL and not inner:
                self.look = {key: value for key, value in self.look.items() if key != TOOL}
        return Item(self.look, number)


# Types of the values that a tool keeps, and what they're packed as.
VARIANTS = {5: "d", 2: "h", 0x0B: "h", 0x12: "H", 3: "i", 0x13: "I", 4: "f"}
VARIANT_TEXT = 8


def tool_values(data):
    """What a tool has kept about an object, by number."""
    found = {}
    if len(data) < 8:
        return found
    [count] = struct.unpack_from("<I", data, 4)
    place = 8
    while count and place + 12 <= len(data):
        # The number, where the rest is, and the type of the value that's after it.
        number, at, kind = struct.unpack_from("<III", data, place)
        place, count = place + 12, count - 1
        if at != place - 4:
            break
        letters = "I" if kind == VARIANT_TEXT else VARIANTS.get(kind)
        if not letters or place + struct.calcsize(letters) > len(data):
            break
        [value] = struct.unpack_from("<" + letters, data, place)
        place += struct.calcsize(letters)
        if kind == VARIANT_TEXT:
            value, place = data[place : place + value], place + value
        found[number] = value
    return found


def tool_data(values):
    """The other way round, from a number, a type and a value for each thing."""
    parts, place = [], 8
    for number, kind, value in values:
        parts.append(struct.pack("<III" + VARIANTS[kind], number, place + 8, kind, value))
        place += len(parts[-1])
    return struct.pack("<II", place, len(parts)) + b"".join(parts)
