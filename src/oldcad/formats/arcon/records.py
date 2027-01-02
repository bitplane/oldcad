"""The records of what the writer adds to a project. Places and lengths are in metres, and angles in radians."""

import math
import struct

from oldcad.formats.arcon import document as raw
from oldcad.formats.arcon import template

WALL_SURFACE, WALL_JOINTS, WALL_PLACE, WALL_NUMBER, SIDE_NUMBER = 36, 91, 139, 143, 205
BLOCK_HEAD, BLOCK_EDGE, OUTLINE, CORNERS = 399, 29, 82, 104  # the last two are in the outline of a block
BLOCK_SURFACES = 60, 107, 154, 201, 248
CLEAR = 0.2  # metres of a storey's height that the window says isn't open, for its floor and ceiling
WINDOW, MARK = 40, 80  # where its record is, and its settings
DOOR_OPENED, DOOR_SWING, DOOR_LABEL, DOOR_NAMES = 76, 92, 166, 418
DOOR_FILES = b"aztr01.aco", b"azt01.aco"  # the frame and the leaf of a plain one in the program's library
GUIDE_REACH = 4.0  # that the program gives every guideline, in metres
LABEL_ANGLE = 8  # in the record of a font
GABLE, LEAN_TO, HIP = 0, 1, 2
ROOF_OUTLINE, ROOF = 116, 148
COVER = 24  # centimetres that the program has from the line that it measures the height of a roof at to the top


class Record:
    """Bytes with some of the numbers changed."""

    def __init__(self, data):
        self.data = bytearray(data)

    def put(self, place, form, *values):
        struct.pack_into(f"<{form}", self.data, place, *values)
        return self

    def paint(self, place, colour):
        self.put(place + 2, "3f", *(part / 255 for part in colour))
        self.data[place + 35 : place + raw.PICTURE + 1] = bytes(2)
        return self

    def font(self, place, size, angle, face):
        name = face.encode("cp1252", "replace")[:31].ljust(32, b"\0")
        self.put(place, "3i", -size, 0, round(math.degrees(angle) * 10) % 3600)
        self.data[place + 28 : place + 60] = name
        return self

    def __bytes__(self):
        return bytes(self.data)


def wall(number, start, end, thickness, sides, colour, like=b""):
    """A wall with its sides, each of which has its ends, its own number, that of the room by it, and its old record.

    The sides have to go all the way round. They don't say which walls they meet, and the program finds that by itself.
    """
    record = Record(like or template.WALL).put(8, "4f", *start, *end).put(24, "2I", 0, 0).put(32, "f", thickness)
    record.put(WALL_JOINTS, "3I", 1, 1, 1).put(WALL_PLACE, "2I", 0, number)
    if colour:
        record.paint(WALL_SURFACE, colour)
    found = [bytes(record)]
    for one, other, own, beside, face in sides:
        side = Record(face or template.SIDE).put(8, "I", beside).put(SIDE_NUMBER, "I", own)
        side.put(12, "2f2I2f2I", *one, 0, 0, *other, 0, 0)
        for place in raw.FACES if colour else ():
            side.paint(place, colour)
        found.append(bytes(side))
    return b"".join(found)


def cutout(number, storey, middle, width, sill, height):
    record = Record(template.CUTOUT).put(8, "I", storey).put(12, "2f", *middle)
    record.put(24, "2f", sill, height).put(40, "2f", sill, height).put(56, "f", width)
    return bytes(record.put(119, "I", number))


def window(number, storey, middle, angle, width, sill, height, thickness, high):
    """A plain one of the sort that the program's own designer makes."""
    record = Record(template.WINDOW).put(28, "2f", thickness, high - CLEAR)
    record.put(WINDOW + 4, "I", storey).put(WINDOW + 8, "2f", *middle)
    for place, value in ((23, height), (31, width), (39, 0), (351, sill)):
        record.put(MARK + place, "d", 100 * value)
    record.put(1372, "I", number)
    # Its label goes beside the wall, where it can be read from below or from the right.
    angle = math.remainder(angle, math.pi)
    angle += math.pi if angle <= -math.pi / 2 + 1e-9 else 0
    font = record.data.find(b'\3\2\1"') - 24
    down, along = thickness / 2 + 0.1, -0.9
    place = (
        middle[0] + along * math.cos(angle) + down * math.sin(angle),
        middle[1] + along * math.sin(angle) - down * math.cos(angle),
    )
    return bytes(record.put(font + LABEL_ANGLE, "i", round(math.degrees(angle) * 10)).put(font + 68, "2f", *place))


def door(number, storey, middle, angle, width, sill, height, outwards=False, turned=False, opened=None):
    """One with a single leaf, which the program gets from its library by name."""
    record = Record(template.DOOR).put(20, "I", storey).put(24, "2f", *middle).put(84, "2f", width, height)
    record.put(DOOR_SWING, "2B", outwards, turned).put(98, "I", number).put(154, "f", sill)
    if opened is not None:
        record.put(DOOR_OPENED, "f", min(max(opened, 0), math.pi))
    record.put(DOOR_LABEL, "i", round(math.degrees(math.remainder(angle, math.pi)) * 10)).put(226, "2f", *middle)
    record.put(DOOR_NAMES, "2I", *(len(name) + 1 for name in DOOR_FILES))
    return bytes(record.data) + b"\0".join(DOOR_FILES) + bytes(2)


def moved(record, kind, number, middle):
    """A door, window or cutout in another place."""
    place = 24 if kind == raw.OPENINGS and record[8] == raw.DOOR else WINDOW + 8 if kind == raw.OPENINGS else 12
    return bytes(Record(record).put(place, "2f", *middle))


def block(number, storey, outline, height, base, colour=None):
    """Something upright. With only two corners it's a line, which the program shows as one."""
    count = len(outline)
    size = CORNERS + BLOCK_EDGE * count + 24
    record = Record(template.BLOCK).put(4, "2I", BLOCK_HEAD + size, size).put(44, "2f", height, base)
    record.put(299, "2I", storey, number).put(BLOCK_HEAD + 4, "I", size)
    record.put(BLOCK_HEAD + 18, "3I", OUTLINE, size - 24, size - 8)
    for place in BLOCK_SURFACES if colour else ():
        record.paint(place, colour)
    sides = [(min(values), max(values)) for values in zip(*outline, strict=True)]
    x, y = (sum(ends) / 2 for ends in sides)
    far = 0.6 * max(0.01, *(high - low for low, high in sides))
    record.put(BLOCK_HEAD + 96, "2f", x, y)
    edges = []
    for index, corner in enumerate(outline):
        after = 0 if index + 1 == count else CORNERS + BLOCK_EDGE * (index + 1)
        edges.append(struct.pack("<B2I5f", 1, after, 20, *corner, *outline[(index + 1) % count], 0))
    return b"".join([bytes(record), *edges, struct.pack("<6f", x - far, y + far, x + far, y - far, x, y)])


def text(number, storey, words, size, place, angle, face):
    data = words.encode("cp1252", "replace").replace(b"\0", b" ")
    record = Record(template.TEXT).font(4, size, angle, face).put(72, "2f", *place)
    return bytes(record.put(80, "B", storey & 0xFF).put(85, "2I", len(data), 1).put(93, "I", number)) + data + b"\0"


def guideline(number, storey, ends):
    """A line to draw by, through two points."""
    return struct.pack("<BI4fBfBBI", 32, 0, *ends, 0, GUIDE_REACH, 0, storey & 0xFF, number)


def dimension(number, storey, start, end, off, size, place, angle, face):
    record = Record(template.DIMENSION).put(22, "4f", *start, *end).put(38, "f", off).put(42, "B", storey & 0xFF)
    return bytes(record.font(48, size, angle, face).put(124, "2f", *place).put(156, "I", number))


def room(number, storey, name, place):
    data = name.encode("cp1252", "replace").replace(b"\0", b" ") + b"\0"
    record = Record(template.ROOM).put(8, "I", storey).put(12, "3I", len(data), 1, number).put(96, "2f", *place)
    return bytes(record.put(140, "I", number)) + data + b"\0"


def post(kind, number, storey, middle, sizes, height, angle, colour=None):
    """A pillar, which can be round, or a chimney."""
    record = Record(template.SUPPORT if kind == raw.SUPPORTS else template.CHIMNEY)
    round_ = kind == raw.SUPPORTS and len(sizes) == 1
    wide, deep = sizes[0], sizes[-1]
    record.put(8, "I", storey).put(12, "2f", *middle).put(20, "I", 0 if round_ or kind == raw.CHIMNEYS else 1)
    record.put(24, "4f", wide, deep, height, angle).put(40, "B", 0).put(88, "I", number)
    if colour:
        record.paint(41, colour)
    return bytes(record)


def roof(storey, kind, corners, pitches, eaves):
    """A roof over a rectangle. An upright end has a pitch of 90 degrees, and no side goes further than its wall."""
    record = Record(template.ROOF).put(8, "I", storey).put(44, "I", kind)
    record.put(ROOF_OUTLINE, "8f", *(value for corner in corners for value in corner))
    steep = [round(math.degrees(pitch), 6) for pitch in pitches]
    under = [
        100 * eaves - COVER / math.cos(pitch) if degrees < 90 else 0
        for pitch, degrees in zip(pitches, steep, strict=True)
    ]
    for place, side in enumerate((0, 2, 1, 3)):
        record.put(ROOF + 756 + 24 * place, "3d", 0, steep[side], under[side])
    for side, corner in enumerate(corners):
        place = ROOF + 1236 + 208 * side
        x, y = (100 * value for value in corner)
        record.put(place, "d", 0).put(place + 16, "4d", x, y, x, y)
        record.put(place + 104, "2d", steep[side], 100 * eaves if steep[side] < 90 else 0)
    return bytes(record)


def name(number, words):
    """A building's name in the list of them."""
    data = words.encode("cp1252", "replace").replace(b"\0", b" ") + b"\0"
    return struct.pack("<7I", 28, 0, len(data), 1, 0, 3, number) + data + b"\0"
