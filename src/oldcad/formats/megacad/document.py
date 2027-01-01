"""The parts of a MegaCAD file, as they're stored.

It starts with its version and some settings. Then there are two lists of names, and the rest is one record after
another. Each of those has its kind, how it looks, its layer and its group, and then its numbers.

Places are in millimetres, whatever unit somebody types them in. They're measured to the right and up. Numbers have
four bytes each, and eight in version 12.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"MegaCad"
NEWEST = 11  # of the versions that it can be written in
LONG = 12  # the version whose numbers have eight bytes
# What older files start with, and the number that they have here. Those that start with "struktur" have one byte for
# the kind of a record and not two.
OLDER = {
    b"Struktur1": 1,
    b"struktur2": 2,
    b"Struktur2": 2,
    b"struktur3": 3,
    b"Struktur3": 3,
    b"Vers 2.10": 5,
    b"Vers 3.10": 5,
}
NAMED = 8  # the first version that has the names of layers and groups
FONTS_NAMED = 11  # and the first that has the names of fonts
SETTINGS = 432  # how long they are, from 12 on
NAMES = 444
BOX, UNIT, DECIMALS, OWN_SCALE, LAYERS_SHOWN, GROUPS_SHOWN = 144, 274, 276, 278, 380, 412
MOST = 256  # layers, and groups
MILLIMETRES = 1  # of the units
ALL_SHOWN = b"\xff" * 32
FURTHEST = 1e12  # millimetres
# Version 1 has the same size for everything that's plain, and only a few kinds. Its colours have other numbers.
FIRST_NAMES, FIRST_SIZE, FIRST_TEXT = 36, 26, 30
FIRST_COLOURS = {1: 4, 4: 6, 6: 3}
PLACED = 32  # is added to the kind of what's in a symbol

SYMBOL_HEAD, TEXT, POINT, LINE, CIRCLE, ARC = range(6)
ACROSS, UP, ALONG, ANGLE, DIAMETER, RADIUS, LABEL = range(6, 13)  # dimensions, and then a text in a frame
CURVE, ROWS, BLOCK, SYMBOL = range(13, 17)
HATCH, ELLIPSE, ELLIPSE_PART, LINES, OUTLINE, PICTURE = range(18, 24)
MEASURED = range(ACROSS, LABEL + 1)
WORDS = TEXT, BLOCK
PLAIN = {POINT: 2, LINE: 4, CIRCLE: 3, ARC: 5, ELLIPSE: 5, ELLIPSE_PART: 7}  # how many numbers they have
NEW_EDGE = b"\xff" * 4
# The looks of letters, as bits.
ITALIC, STRUCK, UNDERLINED, BOLD, DOWN = 0x100, 0x200, 0x400, 0x800, 0x1000


@dataclass(frozen=True)
class Item:
    """One record."""

    data: bytes
    version: int = NEWEST

    @property
    def code(self):
        return self.data[0] if self.version < 5 else self.data[0] | self.data[1] << 8

    @property
    def kind(self):
        if self.version == 1 and self.code in (ACROSS, FIRST_TEXT):
            return TEXT if self.code == FIRST_TEXT else UP if self.data[1] & 1 else ACROSS
        return self.code & 31

    @property
    def placed(self):
        """Whether it's a part of a symbol, or the start of one."""
        return bool(self.code & PLACED)

    @property
    def look(self):
        """Its style of line, pen, width and colour, which all start from 1, and then its layer and its group."""
        style, colour, layer, group = self.data[1:5] if self.version < 5 else self.data[2:6]
        ink = colour & 15
        if self.version == 1:
            # The style of a dimension is something else.
            style, ink = 1 if self.kind in MEASURED else style, FIRST_COLOURS.get(ink, ink)
        return style & 15, (style >> 4) + 1, (colour >> 4) or 1, ink, layer, group

    @property
    def layer(self):
        return self.look[4]

    @property
    def group(self):
        return self.look[5]

    @property
    def start(self):
        """Where its numbers start."""
        return 8 if self.version == LONG and self.kind not in (CURVE, LINES) else 6

    @property
    def wide(self):
        """How many bytes a number has."""
        return 8 if self.version == LONG else 4

    def u16(self, place):
        return struct.unpack_from("<H", self.data, place)[0]

    def numbers(self, count, place=None):
        """Some of its numbers, without the figures that there's no room for."""
        place = self.start if place is None else place
        found = struct.unpack_from(f"<{count}{'d' if self.version == LONG else 'f'}", self.data, place)
        return found if self.version == LONG else tuple(float(f"{value:.7g}") for value in found)

    @property
    def points(self):
        """The points of a curve, or the ends of some lines."""
        count = self.u16(6) * (2 if self.kind == LINES else 1)
        return pairs(self.numbers(count * 2, 8))

    @property
    def measured(self):
        """The four points of a dimension. Version 1 only has two, and where the line is."""
        if self.version > 1:
            return pairs(self.numbers(8))
        a, b, c, d, line = self.numbers(5)
        return [(a, b), (c, d), *([(line, b), (line, d)] if self.kind == UP else [(a, line), (c, line)])]

    @property
    def edges(self):
        """The edges of a hatching or an outline. Each is a list of how high the arc to a point is, and the point."""
        place, found = 6 if self.kind == OUTLINE else 46, []
        for number in range(self.u16(place)):
            at = place + 2 + 12 * number
            high, *point = self.numbers(3, at)
            if self.data[at : at + 4] == NEW_EDGE or not found:
                found.append([])
                high = 0
            found[-1].append((high, tuple(point)))
        return found

    @property
    def rows(self):
        """The lines of the older kind of hatching."""
        found, place = [], 18
        if self.version < 5:
            return found
        for _ in range(self.u16(16)):
            count = self.u16(place + 2)
            found += pairs(pairs(self.numbers(count * 4, place + 4)))
            place += 4 + 16 * count
        return found

    @property
    def words(self):
        """What a text or a dimension says, and how."""
        return Words.parse(self)

    @property
    def sizes(self):
        """The sizes of the arrows of a dimension, its pointer and what it measured."""
        if self.version == 1:
            high = self.words.numbers[3]
            return high, high * 0.4, high * 0.6, high * 0.3, high * 5, 0
        if self.version < 5:
            arrow, half, long, value = *self.numbers(3, self.start + 8 * self.wide), *self.numbers(1, 108)
            return arrow, 2 * half, half, half, long, value
        arrow, *sizes, long, value = self.numbers(4 if self.version < FONTS_NAMED else 6, self.start + 8 * self.wide)
        if len(sizes) == 1:
            sizes = [2 * sizes[0], sizes[0], sizes[0]]
        return arrow, *sizes, long, value

    @property
    def switches(self):
        """How a dimension is drawn, as the bytes that newer files have for that."""
        if self.version < FONTS_NAMED:
            if self.version == 1:
                ink = self.data[28]
                return _new_switches(ink & 0xF0 | FIRST_COLOURS.get(ink & 15, ink & 15), 0, 1, 0x19)
            if self.version < 5:
                return _new_switches(self.data[2], *self.data[99:102])
            return _new_switches(self.data[3], *self.data[103:106])
        place = len(self.data) - 2 - self.u16(DIMENSION_TEXT[self.version >= LONG] - 2) - 6
        return self.data[place : place + 6]

    @property
    def texts(self):
        """The parts of a symbol's texts, or of a dimension's."""
        if self.kind == SYMBOL_HEAD:
            place = 16
        elif self.kind == SYMBOL:
            place = 194 if self.version == LONG else 104
        elif self.version < FONTS_NAMED:
            place = {1: 76, 2: 112, 3: 112}.get(self.version, 108)
        else:
            place = DIMENSION_TEXT[self.version >= LONG]
        return self.data[place:].split(b"\0")[:-1]

    @property
    def sound(self):
        """Whether its numbers could be right."""
        count = (8 if self.version > 1 else 5) if self.kind in MEASURED else PLAIN.get(self.kind, 0)
        if self.kind == SYMBOL and self.version >= 5:
            count = 4
        values = self.numbers(count)
        if self.kind in (CURVE, LINES):
            values = [value for point in self.points for value in point]
        elif self.kind in (HATCH, OUTLINE):
            values = [value for edge in self.edges for high, point in edge for value in (high, *point)]
            values += self.numbers(8) if self.kind == HATCH else ()
        elif self.kind in WORDS:
            values = self.words.numbers
        return all(abs(value) <= FURTHEST for value in values)


def _new_switches(colour, side, place, heads):
    """How an older file says how a dimension is drawn, as the six bytes of newer ones."""
    both = heads >> 4 & 7
    ends = both | both << 3 | (heads & 4) << 4
    more = 0x10 | (heads & 1) << 5 | (heads & 8) << 4 | (heads & 2) << 5 | (side & 1) << 3 | place >> 4 & 7
    return bytes((colour, (place & 15) << 4 | side >> 4 & 3, ends, more, heads >> 7, 0))


DIMENSION_FONT = 102  # in the versions before 11
DIMENSION_TEXT = 154, 260  # where the texts start, in version 11 and in 12


def pairs(values):
    return list(zip(values[::2], values[1::2], strict=True))


@dataclass(frozen=True)
class Words:
    """What a text says, and how."""

    # In the order that they have in version 11. The sixth is how far the lines are apart, or in a dimension how far the
    # ones from what's measured go past it, where 0 is the usual.
    numbers: tuple
    said: bytes
    font: str = "tfont1.vft"
    bits: int = 0

    @classmethod
    def parse(cls, item):
        measured, version, data = item.kind in MEASURED, item.version, item.data
        place = item.start + (14 * item.wide if measured else 0)
        if version == 1:
            return cls._first(data[32 if measured else 6 :], measured)
        if version < FONTS_NAMED:
            place = item.start + ((12 if version >= 5 else 11) * item.wide if measured else 0)
            x, y, *ways, lean, angle, wide, high, gap, past = item.numbers(12, place)
            # The place is on the line that the letters stand on, and how far apart the lines are isn't said by itself.
            x, y = x + 0.3 * high * math.sin(angle), y - 0.3 * high * math.cos(angle)
            between = math.hypot(*ways[2:]) / high / 1.6 if high and item.kind == BLOCK else 1
            between = past if measured else between
            said = b"" if measured else data[58:]
            font = data[DIMENSION_FONT if version >= 5 else DIMENSION_FONT - 4] if measured else item.u16(54)
            return cls((lean, angle, wide, high, gap, between, x, y, *ways), said, f"tfont{font + 1}.vft")
        # The name of the font comes first in version 11, and last in 12.
        name = place + 96 if version == LONG else place
        numbers = item.numbers(12, place if version == LONG else place + 36)
        said = b"" if measured else data[name + (42 if version == LONG else 90) :]
        font = data[name : name + 32].split(b"\0")[0].decode("cp852")
        return cls(numbers, said, font, item.u16(name + 34))

    @classmethod
    def _first(cls, data, measured):
        """The same for version 1, which has where the line under a text starts and ends."""
        x, y, along, up, *_, size = struct.unpack_from("<8f", data)
        said = data[44:]
        count, high = max(len(said) - 1, 1), 10 * size
        ways = along - x, up - y
        wide = 0.75 * high
        gap = (math.hypot(*ways) - (count + 1) * wide) / max(count - 1, 1)
        numbers = math.pi / 2, math.atan2(ways[1], ways[0]), wide, high, gap, 1 - measured, x, y, *ways, 0, 0
        return cls(numbers, b"" if measured else said)

    @property
    def lines(self):
        return self.said.split(b"\0")[:-1]


@dataclass
class Document:
    version: int
    head: bytes  # everything before the records
    items: list = field(default_factory=list)
    rest: bytes = b""  # what couldn't be read
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        version = _version(data)
        if version is None:
            raise UnknownFormat("Not a MegaCAD file")
        start = _start(data, version)
        if start is None:
            raise FormatError("The file is cut short")
        items, place, problem = _items(data, start, version)
        if problem and not tolerant:
            raise FormatError(problem)
        return cls(version, data[:start], items, data[place:], problem)

    @property
    def symbol(self):
        """Whether it's a file with a symbol, which has its place first."""
        return any(item.kind == SYMBOL_HEAD for item in self.items[:1])

    @property
    def unit(self):
        """The number of the unit that it's typed in."""
        return self.head[UNIT] if self.version > 1 else MILLIMETRES

    @property
    def own_scale(self):
        return struct.unpack_from("<d", self.head, OWN_SCALE)[0]

    @property
    def layers_shown(self):
        return _bits(self.head[LAYERS_SHOWN:][:32] or ALL_SHOWN)

    @property
    def groups_shown(self):
        return _bits(self.head[GROUPS_SHOWN:][:32] or ALL_SHOWN)

    @property
    def names(self):
        """The names of layers and of groups, by their numbers."""
        if self.version < NAMED:
            return {}, {}
        layers, place = _names(self.head, NAMES)
        return layers, _names(self.head, place)[0]

    def to_bytes(self):
        return b"".join((self.head, *(item.data for item in self.items), self.rest))


def _bits(data):
    return [bool(data[number // 8] >> number % 8 & 1) for number in range(MOST)]


def _names(data, place):
    """A list of names, and what comes after it."""
    size = struct.unpack_from("<H", data, place)[0]
    left, found = data[place + 2 : place + 2 + size], {}
    while len(left) > 1:
        name, _, rest = left[1:].partition(b"\0")
        found[left[0]] = name.decode("cp852")
        left = rest
    return found, place + 2 + size


def _version(data):
    """The version of a file, or None if it's something else."""
    if data[:9] in OLDER and data[9:10] in (b"\0", b" ", b""):
        return OLDER[data[:9]]
    number = data[7:9]
    if data[: len(MAGIC)] != MAGIC or not number.isdigit() or not NAMED <= int(number) <= LONG or data[9:10] != b"\0":
        return None
    return int(number) if data[10:12] == struct.pack("<H", SETTINGS) else None


def _start(data, version):
    """Where the records start, or None if it isn't that long."""
    place = NAMES if version > 1 else FIRST_NAMES
    if version >= NAMED:
        for _ in range(3 if version == LONG else 2):
            if place + 2 > len(data):
                return None
            place += 2 + struct.unpack_from("<H", data, place)[0]
        place += 4 if version == LONG else 0
    return place if place <= len(data) else None


def _items(data, place, version):
    """The records, where the reading stopped, and what went wrong."""
    found = []
    while place < len(data):
        code = data[place] if version < 5 else int.from_bytes(data[place : place + 2], "little")
        try:
            size = None if code & ~0xFF else _size(data, place, code & 31, version)
        except (struct.error, ValueError):
            return found, place, "The file is cut short"
        if size is None:
            return found, place, f"There's something in it that nobody knows, with the number {code}"
        if place + size > len(data):
            return found, place, "The file is cut short"
        item = Item(data[place : place + size], version)
        if not item.sound:
            return found, place, "There's something that can't be right"
        found.append(item)
        place += size
    return found, place, ""


def _size(data, place, kind, version):
    """How long a record is, or None if nobody knows."""

    def u16(at):
        return struct.unpack_from("<H", data, place + at)[0]

    if version == 1:
        # The text of a dimension is a record of its own after it.
        text = 76 if kind in MEASURED else 50 if kind == FIRST_TEXT else 0
        return data.index(b"\0", place + text) + 1 - place if text else FIRST_SIZE if kind in PLAIN else None
    if kind in PLAIN:
        return 8 + 8 * PLAIN[kind] if version == LONG else 6 + 4 * PLAIN[kind]
    if version == LONG:
        return _long_size(u16, kind)
    if kind == SYMBOL_HEAD:
        return 14 if version < NAMED else 16 + u16(14)
    if kind == BLOCK and version < 3:
        end = place + 58
        for _ in range(u16(56)):
            end = data.index(b"\0", end) + 1
        return end - place
    if kind in WORDS:
        return 96 + u16(94) if version >= FONTS_NAMED else 58 + u16(56)
    if kind in MEASURED:
        if version < 5:
            return 112 + u16(102) + u16(104) + u16(106)
        return 154 + u16(152) if version >= FONTS_NAMED else 108 + u16(106)
    if kind == SYMBOL:
        return 6 if version < 5 else 104 + u16(102)
    if kind == ROWS and version < 5:
        return 20  # its lines come after it, as plain ones
    if kind == ROWS:
        size = 18
        for _ in range(u16(16)):
            size += 4 + 16 * u16(size + 2)
        return size
    counted = {CURVE: (8, 8, 6), LINES: (8, 16, 6), OUTLINE: (8, 12, 6), HATCH: (48, 12, 46)}
    if kind in counted:
        start, each, at = counted[kind]
        return start + each * u16(at)
    return 166 if kind == PICTURE else None


def _long_size(u16, kind):
    """The same for version 12, where the numbers have eight bytes."""
    if kind in WORDS:
        return 146 + u16(144)
    if kind in MEASURED:
        return 260 + u16(258)
    if kind == SYMBOL:
        return 194 + u16(192)
    return 8 + {CURVE: 16, LINES: 32}[kind] * u16(6) if kind in (CURVE, LINES) else None


def accepts(data):
    """Whether it's one of these."""
    version = _version(data)
    return version is not None and _start(data, version) is not None


def packed(*values):
    """Some numbers, as version 11 has them."""
    return struct.pack(f"<{len(values)}f", *values)


def is_finite(*values):
    return all(math.isfinite(value) and abs(value) <= FURTHEST for value in values)
