"""The parts of a RiscCAD file, as they're stored.

There are three kinds. A drawing has a header, 32 layers and a list of objects. The short kind, for
symbols, has no layers. The old kind is from before version 8, with 16 layers that only have a colour and a style.
Their objects are all the same. Lengths are in micrometres on the paper, from its bottom left corner.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

DRAWING, SHORT, OLD = b"RCAD", b"QCAD", b"RiscCAD\r310\r"
START = {DRAWING: 0x4C8, SHORT: 0x10, OLD: 0x64}  # of the objects
OLD_END, OLD_PAPER, OLD_COLOURS, OLD_STYLES = 0x14, 0x24, 0x2D, 0x3D
OLD_LAYERS = 16
# The layer that version 8 puts an object on, by the number in an old file. All the others go on layer 1.
OLD_PLACES = {5: 3, 9: 2, 15: 0, 16: 5}

PAPER, ORIGIN, UNIT, SCALE, UPRIGHT, PAPER_COLOUR = 0x10, 0x18, 0x20, 0x38, 0x40, 0x41
HIDDEN = 0x51  # a byte for each kind of object that isn't shown
STYLES_SHOWN, WEIGHTS_SHOWN, CROSSED_ZERO, CURRENT_LAYER = 0x58, 0x59, 0x5F, 0x64
LAYERS, LAYER_SIZE, LAYER_NAME, LAYER_COUNT = 0xC8, 32, 24, 32
THICKNESS, COLOUR, ACTIVE, VISIBLE, STYLE = range(27, 32)  # in a layer

RECORD_HEAD = 24
END = 0xFF
DEEPEST = 100  # groups in groups

POINT, LINE, CIRCLE, ARC, TEXT, SYMBOL = range(1, 7)
GROUP = 0xC8
SELECTED, ITALIC, UNDERLINED, BOXED, CENTRED, RIGHT = 1, 0x100, 0x200, 0x400, 0x1000, 0x2000


@dataclass
class Layer:
    name: str
    thickness: int  # in tenths of a millimetre, where 0 is as thin as can be
    colour: int
    visible: bool
    style: int


@dataclass
class Record:
    """An object, or a group with more of them in it."""

    kind: int
    layer: int
    flags: int
    box: tuple  # its left, bottom, right and top
    data: bytes = b""  # what's in it, or what comes after the members of a group
    members: list = field(default_factory=list)

    def to_bytes(self):
        inside = b"".join(member.to_bytes() for member in self.members) + self.data
        head = struct.pack("<BBH4iI", self.kind, self.layer, self.flags, *self.box, RECORD_HEAD + len(inside))
        return head + inside

    def numbers(self, count, start=0):
        if start + 4 * count > len(self.data):
            raise FormatError("An object is cut short")
        return struct.unpack_from(f"<{count}i", self.data, start)

    def string(self, start, size=None):
        """The letters up to a return, as what's after that is only left over."""
        end = None if size is None else start + size
        return self.data[start:end].split(b"\r")[0].decode("latin-1")


@dataclass
class Document:
    kind: bytes
    head: bytes
    records: list = field(default_factory=list)
    tail: bytes = b""  # the mark at the end, and anything after it
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        kind = next((kind for kind in START if data.startswith(kind)), None)
        if kind is None:
            raise UnknownFormat("Not a RiscCAD drawing")
        document = cls(kind, data[: START[kind]])
        try:
            if len(data) < START[kind]:
                raise FormatError("The file is cut short")
            end = len(data)
            if kind == OLD:
                end = min(end, max(START[kind], struct.unpack_from("<I", data, OLD_END)[0]))
            document._read(data, START[kind], end)
        except FormatError as error:
            document.problem = document.problem or str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data, start, end):
        """Read the objects, where each group is a list that ends where its record does."""
        open_groups = [(self.records, end, None)]
        place = start
        while open_groups:
            found, last, group = open_groups[-1]
            if place >= last or data[place] == END:
                open_groups.pop()
                if group is None:
                    self.tail = data[place:]
                    if place >= len(data):
                        self.problem = self.problem or "The file is cut short"
                else:
                    group.data = data[place:last]
                    place = last
                continue
            if place + RECORD_HEAD > last:
                raise FormatError("The file is cut short")
            kind, layer, flags, *box, size = struct.unpack_from("<BBH4iI", data, place)
            if size < RECORD_HEAD:
                raise FormatError("An object has the wrong size")
            after = place + size
            if after > last:
                self.problem = self.problem or "The file is cut short"
                if kind != GROUP:
                    raise FormatError(self.problem)
                after = last
            record = Record(kind, layer, flags, tuple(box))
            found.append(record)
            place += RECORD_HEAD
            if kind != GROUP:
                record.data = data[place:after]
                place = after
            elif len(open_groups) > DEEPEST:
                raise FormatError("There are too many groups in groups")
            else:
                open_groups.append((record.members, after, record))

    def to_bytes(self):
        return self.head + b"".join(record.to_bytes() for record in self.records) + self.tail

    def number(self, place):
        return struct.unpack_from("<I", self.head, place)[0]

    @property
    def is_whole(self):
        """Whether its header has all that a drawing can have."""
        return self.kind == DRAWING and len(self.head) == START[DRAWING]

    @property
    def paper(self):
        """The width and height of the paper, or None if it hasn't any."""
        if self.is_whole:
            size = self.number(PAPER), self.number(PAPER + 4)
            size = size[::-1] if self.head[UPRIGHT] else size
        elif self.kind == OLD and len(self.head) == START[OLD]:
            size = self.number(OLD_PAPER + 4), self.number(OLD_PAPER)
        else:
            return None
        return size if all(size) else None

    @property
    def origin(self):
        return struct.unpack_from("<2i", self.head, ORIGIN) if self.is_whole else (0, 0)

    @property
    def unit(self):
        """How many micrometres there are in one."""
        return self.is_whole and self.number(UNIT) or 1000

    @property
    def scale(self):
        """The two numbers of a scale, such as 1 and 50."""
        scale = (self.number(SCALE), self.number(SCALE + 4)) if self.is_whole else (1, 1)
        return scale if all(scale) else (1, 1)

    def layer_of(self, record):
        """The number of the layer that an object is on."""
        return OLD_PLACES.get(record.layer, 1) if self.kind == OLD else record.layer

    @property
    def layers(self):
        """The layers by their numbers, or none if the file doesn't have them."""
        found = {}
        if self.kind == OLD and len(self.head) == START[OLD]:
            for number in range(LAYER_COUNT):
                old = number < OLD_LAYERS
                colour, style = (self.head[OLD_COLOURS + number], self.head[OLD_STYLES + number]) if old else (7, 0)
                found[number] = Layer(f"Layer_{number}", 0, colour & 15, True, style)
        for place in range(LAYERS, START[DRAWING] if self.is_whole else 0, LAYER_SIZE):
            record = self.head[place : place + LAYER_SIZE]
            name = record[:LAYER_NAME].split(b"\r")[0].split(b"\0")[0].decode("latin-1")
            found[len(found)] = Layer(
                name, record[THICKNESS], record[COLOUR] & 15, bool(record[VISIBLE]), record[STYLE]
            )
        return found


def accepts(data):
    """Whether it could be one, from as much of the start of it as there is."""
    return bytes(data[:4]) in (DRAWING, SHORT) or data[: len(OLD)] == OLD
