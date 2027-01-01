"""The sections of an ArCon project, and the records in them.

A table near the start says where each section is, and has the sum of its bytes. There's a list of storeys for each
building, and everything else names the storey that it's on. Numbers have their low byte first. Places and lengths are
in metres, and the settings of roofs, stairs and dormers are in centimetres and degrees. Every height is from the floor
that people walk on, apart from those of the storeys themselves.
"""

import math
import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

NAME = b"ArCon - Projekt\0"
TABLE, PLACE = 36, 16
EXTRA = 4  # places after the ones that are counted
MOST_PLACES = 20000
MOST_RECORDS = 100000
MOST_POINTS = 1000  # in an outline
MOST_WALL_SIDES = 100
FURTHEST = 1e5  # metres from the middle

OBJECTS, STOREYS, GUIDELINES, DIMENSIONS, TEXTS = 3, 4, 6, 8, 9
STAIRS, ROOFS, SUPPORTS, CHIMNEYS, OPENINGS, CEILING_CUTOUTS, WALL_CUTOUTS = 16, 17, 18, 19, 20, 22, 23
SKYLIGHTS, ROOMS, BUILDINGS, VIEW, PLOT, SECTIONS = 25, 26, 28, 31, 32, 36
BEAMS, DORMERS, DORMER_WINDOWS, BLOCKS = 40, 41, 46, 53
BUILDING, LAST_BUILDING = 16, 0xFFFE  # between the numbers of two, and the one that the blocks of the first are for

WALL_SIZES = (103, 107, 147, 159, 210)
DOOR_SIZES = (86, 90, 142, 394, 470)
DOOR, WINDOW = 2, 3
FULL_DOOR, FULL_WINDOWS = 394, range(481, 483)  # the sizes of the records whose settings are known
VIRTUAL = 68  # bytes before each virtual wall
SIDE, FACES = 241, (44, 91, 138)  # bytes of a side of a wall, and where its surfaces are, the last of which shows
PICTURE = 36  # in a surface, which is not 0 if it has one
DESIGNED = b"Fenster-V00.99"
ROOF, DORMER = b"Dach-V05.00", b"GAUBEN-V01.00"
OLD_ROOF = b"Dach-V"
LIBRARY = re.compile(rb"[^\x00-\x1f]+\.aco\0", re.IGNORECASE)


class Damaged(FormatError):
    pass


LARGE, LARGEST = 4096, 1 << 17  # bytes, more than any stairs or dormer has, and any roof


class Bytes:
    """Numbers at places in some bytes. Anything that isn't there, or that can't be a size, raises Damaged."""

    def __init__(self, data, at=0):
        self.data = data
        self.at = at  # where they are in the file

    def __eq__(self, other):
        return isinstance(other, Bytes) and (self.at, self.data) == (other.at, other.data)

    __hash__ = None

    def __len__(self):
        return len(self.data)

    def _get(self, form, place):
        if place < 0 or place + struct.calcsize(form) > len(self.data):
            raise Damaged("Part of it ends too early")
        return struct.unpack_from(form, self.data, place)

    def byte(self, place):
        return self._get("<B", place)[0]

    def number(self, place):
        return self._get("<I", place)[0]

    def signed(self, place):
        return self._get("<i", place)[0]

    def _sizes(self, form, place):
        found = self._get(form, place)
        if not all(abs(value) < FURTHEST for value in found):
            raise Damaged("One of its numbers can't be right")
        return found

    def length(self, place):
        return self._sizes("<f", place)[0]

    def lengths(self, place, count):
        return self._sizes(f"<{count}f", place)

    def points(self, place, count):
        if count > MOST_POINTS:
            raise Damaged("An outline has too many points")
        values = self.lengths(place, 2 * count)
        return list(zip(values[::2], values[1::2], strict=True))

    def setting(self, place):
        return self._sizes("<d", place)[0]

    def about(self, start, most):
        """What starts at a place, when its size isn't known but can't be more than this."""
        return self.part(start, min(most, max(0, len(self.data) - start)))

    def part(self, start, size=None):
        end = len(self.data) if size is None else start + size
        if not 0 <= start <= end <= len(self.data):
            raise Damaged("Part of it ends too early")
        return Bytes(self.data[start:end], self.at + start)

    def colour(self, place):
        """The red, green and blue of a surface, or None if it has a picture on it."""
        return None if self.byte(place + PICTURE) else tuple(round(255 * part) for part in self.lengths(place + 2, 3))

    def words(self, place, most=None):
        """Letters up to a zero."""
        end = len(self.data) if most is None else place + most
        return self.data[place:end].partition(b"\0")[0].decode("cp1252", "replace")


@dataclass
class Font:
    """The program writes with the same record that Windows has for a font."""

    size: float  # in points, on paper
    angle: float  # in degrees
    face: str
    position: tuple  # the top left of the first letter

    SIZE = 60

    @classmethod
    def at(cls, record, place, position):
        size, _, angle = (record.signed(place + step) for step in (0, 4, 8))
        return cls(min(abs(size), 1000), angle / 10, record.words(place + 28, 32), record.points(position, 1)[0])


@dataclass
class Wall:
    start: tuple
    end: tuple
    thickness: float
    sides: list  # of its two faces, and its ends if nothing joins them. Each is a pair of points, with the wall on its left
    virtual: bool = False  # it only divides a room, and has no body
    at: int = 0  # where its record is in the file
    colour: tuple | None = None  # of its first face, or None if that has a picture


@dataclass
class Storey:
    number: int  # that everything on it names
    name: str
    bottom: float  # of the floor's lower face, above the ground
    top: float  # the same of the storey above
    covering: float  # on top of the slab
    ceiling: float
    suspended: float
    walking: float  # height above its bottom that people walk at
    height: float
    walls: list = field(default_factory=list)

    @property
    def level(self):
        return self.bottom + self.walking


@dataclass
class Hole:
    """A door, a window or a cutout in a wall."""

    kind: str
    storey: int
    position: tuple  # its middle, on the middle line of the wall
    width: float = 0  # or 0 if the record is of a sort whose sizes aren't known
    sill: float = 0
    height: float = 0
    right: tuple | None = None  # the sill and height of its other end, if they aren't the same
    swing: tuple = (False, False)  # if a door opens outwards, and if its hinge is at the other side from usual
    opened: float | None = None  # how far its leaf is open, in radians, if it has one
    label: Font | None = None
    library: str = ""  # the first of the program's own shapes that it's made with
    at: int = 0  # where its record is in the file


@dataclass
class Building:
    place: int  # which has all its sections
    name: str
    storeys: list
    found: dict = field(default_factory=dict)  # a list of records for each kind of section


@dataclass
class Document:
    data: bytes = field(repr=False)
    buildings: list = field(default_factory=list)
    shared: dict = field(default_factory=dict)  # sections that aren't of one building
    current: int = 0  # the number of the storey that the program opens it at
    problem: str = ""
    missing: set = field(default_factory=set)  # kinds of sections where something couldn't be read

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not an ArCon project")
        document = cls(data)
        try:
            document._read(Bytes(data))
        except Damaged as error:
            document.problem = document.problem or str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def _read(self, data):
        if data.number(20) > len(data):
            self.problem = "The file is cut short"
        count = data.number(28) + EXTRA
        if count > MOST_PLACES:
            raise Damaged("The table has too many places")
        table = data.part(TABLE, count * PLACE)
        if sum(table.data) != data.number(32):
            self.problem = self.problem or "The table of the file is damaged"
        sections = {}
        for place in range(0, count * PLACE, PLACE):
            building, kind = struct.unpack_from("<2H", table.data, place)
            start, size, total = (table.number(place + step) for step in (4, 8, 12))
            if not start or not size:
                continue
            try:
                section = data.part(start, size)
            except Damaged:
                self.problem = self.problem or "Part of the file is missing"
                continue
            if sum(section.data) & 0xFFFFFFFF != total:
                self.problem = self.problem or "Part of the file is damaged"
            sections[building, kind] = section
        names = self._some(BUILDINGS, sections.get((0, BUILDINGS)), _names) or []
        places = sorted(building for building, kind in sections if kind == STOREYS)
        for index, place in enumerate(places):
            storeys = self._some(STOREYS, sections[place, STOREYS], lambda section: self._storeys(data, section))
            name = names[index] if index < len(names) else ""
            building = Building(place, name, storeys or [])
            for kind, reader in READERS.items():
                section = sections.pop((place, kind), None)
                building.found[kind] = self._some(kind, section, reader) or []
            self.buildings.append(building)
        for (place, kind), section in sections.items():
            if kind > BLOCKS and place == LAST_BUILDING + BUILDING * (kind - BLOCKS) - 0x10000:
                kind = BLOCKS  # of another building
            if kind in SHARED:
                self.shared.setdefault(kind, []).extend(self._some(kind, section, SHARED[kind]) or [])
        view = sections.get((0, VIEW))
        if view and len(view) >= 40:
            self.current = view.number(36)

    def _some(self, kind, section, reader):
        """What a reader finds in a section. If it stops early, what there was before that."""
        found = []
        if section is None or len(section) <= 12:
            return found
        try:
            for item in reader(section):
                if len(found) >= MOST_RECORDS:
                    raise Damaged("There's too much in the file")
                found.append(item)
        except Damaged:
            self.missing.add(kind)
        return found

    def _storeys(self, data, section):
        for place in range(section.number(0)):
            start, size, total = (section.number(8 + PLACE * place + step) for step in (0, 4, 8))
            part = data.part(start, size)
            if sum(part.data) & 0xFFFFFFFF != total:
                self.problem = self.problem or "Part of the file is damaged"
            yield self._storey(part)

    def _storey(self, part):
        size = part.number(0)
        bottom, top, covering, ceiling, suspended, walking, height = part.lengths(10, 7)
        name = part.words(424, 101)
        storey = Storey(part.byte(9), name, bottom, top, covering, ceiling, suspended, walking, height)
        try:
            for wall in _walls(part, size):
                storey.walls.append(wall)
        except Damaged:
            self.missing.add(STOREYS)
        return storey


def accepts(data):
    return data[: len(NAME)] == NAME and len(data) > TABLE and data[18:20] == b"\1\0"


def _walls(part, start):
    """The walls after the storey itself, and then the virtual ones."""
    head = part.number(start)
    first = start + head
    end, virtual = len(part), 0
    if head >= 20:
        size, virtual = part.number(start + 12), part.number(start + 16)
        end = first + size
    yield from _run(part, first, end)
    if virtual:
        place = end + 12
        for _ in range(part.number(end + 8)):
            size = part.number(place + 4)
            if part.number(place) != VIRTUAL or size <= VIRTUAL:
                raise Damaged("A virtual wall isn't as expected")
            yield from _run(part, place + VIRTUAL, place + size, True)
            place += size


def _run(part, place, end, virtual=False):
    wall = None
    while place < end:
        size = part.number(place)
        record = part.part(place, size)
        if size in WALL_SIZES:
            if wall:
                yield wall
            wall = Wall(*record.points(8, 2), record.length(32), [], virtual, record.at - VIRTUAL * virtual)
        elif wall is None or size < 36:
            raise Damaged("A wall isn't as expected")
        elif len(wall.sides) < MOST_WALL_SIDES:
            if not wall.sides and size == SIDE:
                wall.colour = record.colour(FACES[-1])
            wall.sides.append((record.points(12, 1)[0], record.points(28, 1)[0]))
        place += size
    if wall:
        yield wall


def _names(section):
    """The names of the buildings, which each have how many letters there are before them."""
    place = 16 + 4 * section.number(8)
    for _ in range(section.number(8)):
        size = section.number(place)
        yield section.words(place + size, 200)
        end = section.data.find(b"\0", place + size)
        place = end + 2


def _records(section, extra=lambda record: 0):
    """Records that start with their own length, with something after each."""
    place = section.number(0)
    for _ in range(section.number(8)):
        size = section.number(place)
        if size < 8:
            raise Damaged("A record is too short")
        size += extra(section.about(place, LARGE))
        yield section.part(place, size)
        place += size


def _searched(section, mark, back=0):
    """Records that are found by something in them, as there's more between them that isn't known."""
    place = section.data.find(mark)
    while place >= 0:
        after = section.data.find(mark, place + 1)
        end = after - back if after >= 0 else len(section)
        yield section.part(place - back, end - place + back)
        place = after


def _openings(section):
    """Doors and windows of every version. What's after each of them is only found by where the next one starts."""
    data, place, count = section.data, section.number(0), 0

    def starts(at):
        kind = data[at + 8]
        size = int.from_bytes(data[at + 12 : at + 16], "little")
        return kind == WINDOW and size == 48 or kind == DOOR and size in DOOR_SIZES

    mark = re.compile(rb"\x0c\0{7}[\2\3]\0\0\0", re.DOTALL)
    places = [found.start() for found in mark.finditer(data, place) if starts(found.start())]
    for start, end in zip(places, [*places[1:], len(data)], strict=False):
        count += 1
        part = section.part(start, end - start)
        hole = _door(part.part(12)) if part.byte(8) == DOOR else _window(part.part(40))
        hole.at = part.at
        yield hole
    if count != section.number(8):
        raise Damaged("Some doors or windows aren't as expected")


def _label(record):
    """The font and place of what the program writes beside a window."""
    at = record.data.find(b'\3\2\1"')
    return Font.at(record, at - 24, at + 44) if at >= 0 else None


def _door(record):
    size = record.number(0)
    [position] = record.points(12, 1)
    hole = Hole("door", record.number(8), position, library=_library(record, size))
    if size == FULL_DOOR:
        hole.width, hole.height = record.lengths(72, 2)
        hole.sill = record.length(142)
        hole.swing = record.byte(80) != 0, record.byte(81) != 0
        [opened] = record.lengths(64, 1)
        if record.number(410) and 0 <= opened <= math.pi:
            hole.opened = opened
    return hole


def _window(record):
    size = record.number(0)
    [position] = record.points(8, 1)
    hole = Hole("window", record.number(4), position)
    mark = record.data.find(DESIGNED, 0, size)
    if mark >= 0:
        sizes = DESIGNS.get(record.number(mark + 15))
        if sizes:
            width, *heights = sizes
            hole.width = record.setting(mark + width) / 100
            hole.height = sum(record.setting(mark + height) for height in heights) / 100
            hole.sill = record.setting(mark + 351) / 100
    elif size in FULL_WINDOWS:
        hole.width, hole.height, hole.sill = record.lengths(56, 3)
        hole.library = _library(record, 0)
    hole.label = _label(record)
    return hole


# For each kind of window from the program's designer, where its width is, and the heights that are on top of each other.
DESIGNS = {3: (31, 23, 39), 5: (39, 23, 47), 6: (23, 119, 151, 47, 55)}


def _library(record, place):
    found = LIBRARY.search(record.data, place)
    return file_name(found[0][:-1].decode("cp1252", "replace")) if found else ""


def file_name(path):
    return re.split(r"[\\/>]", path)[-1]


def _cutouts(section):
    for record in _records(section):
        [position] = record.points(12, 1)
        left, right = record.lengths(24, 2), record.lengths(40, 2)
        yield Hole(
            "cutout",
            record.number(8),
            position,
            record.length(56),
            *left,
            right=None if left == right else right,
            at=record.at,
        )


def _stairs(section):
    for place in _found(section, struct.pack("<I", 161)):
        if place + 28 > len(section):
            break
        record = section.about(place, LARGE)
        count = record.number(12)
        if not 3 <= count <= MOST_POINTS or record.number(16) != 12 + 4 * count or record.number(24) > 99:
            continue
        yield record


def _roofs(section):
    for place in _found(section, OLD_ROOF):
        yield _roof(section, place)


def _roof(section, mark):
    """A roof's storey, kind, outline and the text that its settings start with, which the outline is right before."""
    for count in range(3, 200):
        start = mark - 148 + 32 - 8 * count
        if start < 0:
            break
        if section.number(start) == 60 and section.number(start + 20) == count:
            return (
                section.number(start + 8),
                section.number(start + 44),
                section.points(mark - 8 * count, count),
                section.about(mark, LARGEST),
                section.about(start, 148 + 8 * count),
            )
    return 0, -1, [], section.about(mark, LARGEST), None


def _dormers(section):
    for place in _found(section, DORMER):
        if place < 160:
            continue
        yield section.about(place - 160, LARGE)


def _found(section, mark):
    place = section.data.find(mark)
    while place >= 0:
        yield place
        place = section.data.find(mark, place + 1)


def _skylights(section):
    yield from _searched(section, struct.pack("<2I", 120, 0))


def _objects(section):
    """Furniture and whatever else comes from the program's library."""
    yield from _searched(section, struct.pack("<3I", 0x1000, 85, 0))


def _rooms(section):
    yield from _records(section, lambda record: record.number(12) + record.number(16))


def _ceiling_cutouts(section):
    yield from _records(section, lambda record: record.number(12))


def _blocks(section):
    place = 12
    for _ in range(section.number(8)):
        size = section.number(place + 4)
        if size < 500:
            raise Damaged("A block isn't as expected")
        yield section.part(place, size)
        place += size


def _plot(section):
    """The plot and the areas around it, each as an outline, and then the points that the ground was given a height at."""
    mark = struct.pack("<4I", 20, 0, 0xFF00FF, 2)
    for index, place in enumerate(_found(section, mark)):
        if index:  # as the first is the ground that's always there
            yield "outline", section.points(place + 20, section.number(place + 16))
    # Four points are the corners of that ground.
    for place in _found(section, struct.pack("<I", 28)):
        if place + section.data[place + 4] != len(section) or len(section) - place < 28:
            continue
        for point in range(place + 28 + 12 * section.number(place + 16), len(section) - 11, 12):
            yield "high point", [section.lengths(point, 3)]


def _sections(section):
    place = 16
    for _ in range(section.number(12)):
        record = section.part(place, section.number(place + 4))
        ends = record.points(84, 2)
        name = record.data.rstrip(b"\0").rpartition(b"\0")[2].decode("cp1252", "replace")
        yield ends, name
        place += len(record)


def _beams(section):
    """The head has a number for the upper beams and one for the lower ones."""
    place = section.number(0)
    for _ in range(section.number(4) + section.number(8)):
        size = section.number(place)
        if size < 28:
            raise Damaged("A beam isn't as expected")
        yield section.part(place, size)
        place += size


READERS = {
    STAIRS: _stairs,
    ROOFS: _roofs,
    SUPPORTS: _records,
    CHIMNEYS: _records,
    OPENINGS: _openings,
    CEILING_CUTOUTS: _ceiling_cutouts,
    WALL_CUTOUTS: _cutouts,
    SKYLIGHTS: _skylights,
    ROOMS: _rooms,
    BEAMS: _beams,
    DORMERS: _dormers,
    DORMER_WINDOWS: _openings,
    DIMENSIONS: _records,
    GUIDELINES: _records,
    TEXTS: lambda section: _records(section, lambda record: record.number(85) + record.number(89)),
}
SHARED = {OBJECTS: _objects, BLOCKS: _blocks, PLOT: _plot, SECTIONS: _sections}
