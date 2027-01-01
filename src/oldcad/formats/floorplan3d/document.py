"""The records of a FloorPlan 3D 7 plan, as they're stored.

A file starts with a small picture of each view. Then comes the plan itself, which is usually packed: settings and views,
a type for each kind of wall, door or chair that's used, the storeys with what's on them, and more settings. Numbers have
their low byte first. Lengths are in millimetres, whatever the program shows, with y going up.

In a packed plan, a number comes after each record that says where in the file it is itself, counted as if nothing was
packed. In one that isn't packed, each record says near its start where it ends. So the end of a record can be found even
if what's in it isn't known. Bytes that the program doesn't use are whatever was in its memory.
"""

import struct
import zlib
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

VERSION = 8
MAKER = b"FloorPlan3D (cr: "
MOST_BYTES = 1 << 28  # when it's unpacked
MOST_RECORDS = 200000
MOST_VIEWS = 10000
MOST_SETTINGS = 1 << 20  # bytes
MOST_LETTERS = 1 << 16
MOST_NUMBER = 1 << 24

# The families of records, and the sorts in some of them. A single number below 65536 is a family of its own.
WALLS, COLUMNS, ROOFS, STAIRS, CABINETS, BALUSTRADES, WINDOWS, DOORS, ROOMS, DRIVEWAYS, FENCES = (
    1,
    4,
    6,
    8,
    10,
    17,
    18,
    19,
    20,
    27,
    32,
)
WALL, NODE, ROOM, ROOF, ROOF_FACE, FLIGHT, SPIRAL = (2, 1), (4, 1), (1, 20), (2, 6), (3, 6), (1, 8), (3, 8)
WALL_TYPE, SLAB_TYPE, BALCONY_TYPE, DECK_TYPE = (1, 1), (5, 1), (6, 1), (7, 1)
OPEN_TYPES = SLAB_TYPE, BALCONY_TYPE, DECK_TYPE  # whose walls are only the edges of something
SURFACES = {(2, 20): 0, (4, 20): 1, (6, 20): 2, (10, 20): 3}  # of rooms, with how many more sorts each says it is
STOREY, GRAPH, OPENING, TEXT, LOT, IMPORTED, IMPORT, LABEL, SITE = (
    (7, 0),
    (11, 0),
    (12, 0),
    (10, 0),
    (18, 0),
    (21, 0),
    (22, 0),
    (25, 0),
    (26, 0),
)
MATERIAL = 107  # bytes for each
NAME = 63  # bytes that there's room for in the name of a type
FILTERS = 36  # what each storey can show or hide, and which of them is the dimensions
DIMENSIONS = 24
OWN_WINDOWS = 82  # the family of those with a 3DS file
SHAPES = struct.pack("<I28x", 9)  # what the sizes of a type start with if it has its own shapes
LIBRARIES = 9, 11, 12, 13, 15, 21, 23  # furniture, kitchens, bathrooms, lamps and so on
LIBRARY = 160  # where the shapes of those start
CORNERS = {6: 3, 8: 4}
FURTHEST = 1e9  # millimetres
COLOUR, WORDS = 0x20, 0x40  # what each part of some imported lines does
SHOWN_SIZE = 22 + 2 * FILTERS  # bytes that say what to show of each storey
MODEL = struct.pack("<6I", 5, 3, 1, 5, 0x10001, FILTERS)  # how the window starts, after the next free number
START, LINE, LETTERS = (0x80, 0x81), (0x81, 0x82), (0x82, 0x84)  # which changed between 7.0.286 and 7.0.289


@dataclass
class Material:
    """The colour of one part of something."""

    name: str
    rgb: tuple
    texture: int


@dataclass
class Type:
    """What a library says about one kind of wall, door or chair."""

    number: int
    kind: tuple
    name: str = ""
    materials: list = field(default_factory=list)
    data: bytes = b""  # the sizes, which are after the materials
    solids: list = field(default_factory=list)
    start: int = 0
    end: int = 0


@dataclass
class Solid:
    """Faces that go with one of the materials, or each with its own."""

    points: list
    faces: list  # the places in the points
    shown: list = field(default_factory=list)  # for each, bits for the sides of a triangle that show
    materials: list = field(default_factory=list)  # for each, the place in the list of them
    flat: bool = False  # it's the sign on the plan


@dataclass
class Path:
    """Lines and texts from a DXF file, in its own units."""

    scale: float  # from those to millimetres, after they're moved
    move: tuple
    colour: int  # of its layer, as AutoCAD counts them
    points: list
    lines: list  # a colour, and the places in the points
    texts: list  # a colour, where its bottom left and its top left are, and its words


@dataclass
class Record:
    """Something on a storey. What's known of it depends on its kind."""

    number: int
    kind: tuple
    start: int = 0  # where it is in the body
    end: int = 0  # after its mark
    parts: list = field(default_factory=list)  # other records inside it
    known: bool = True

    type: int = 0  # the number of it
    place: tuple = (0, 0, 0)
    angle: float = 0  # in radians for a wall, and otherwise in degrees
    lift: float = 0  # from the floor
    materials: list = field(default_factory=list)
    data: bytes = b""  # the sizes, which are after the materials

    pieces: list = field(default_factory=list)  # of a wall
    name: str = ""  # or the words of a text
    font: str = ""
    style: int = 0  # 1 is slanted, 2 is bold, and 3 is both
    colour: tuple = (0, 0, 0)  # of a text
    hidden: bool = False
    height: float = 0
    parent: int = 0  # the room that this one is in
    children: list = field(default_factory=list)  # and the numbers of the ones in it
    area: float = 0
    corners: list = field(default_factory=list)
    path: Path | None = None
    wall: int = 0  # which one it's in, or that it goes with
    opened: int = 0  # percent


@dataclass
class Piece:
    """A part of a wall between two places where others meet it."""

    number: int
    rooms: tuple
    slopes: list  # of a roof: the angle of each, its overhang, and how high it goes
    nodes: tuple
    starts: tuple  # how far along the left and the right side are
    ends: tuple
    bottom: float
    top: float
    materials: list = field(default_factory=list)  # if they aren't the wall's


@dataclass
class Storey:
    number: int
    kind: tuple
    name: str
    level: float = 0
    heights: tuple = (0, 0, 0)  # of its walls, its doors and its ceiling
    records: list = field(default_factory=list)
    start: int = 0
    end: int = 0
    dimensions: bool = False  # whether the plan shows them


class Reader:
    """Takes numbers from the body, one after the other."""

    def __init__(self, data, base=0, place=0, packed=True):
        self.data, self.base, self.place, self.packed = data, base, place, packed
        self.count = 0  # of records

    def take(self, layout):
        layout = struct.Struct("<" + layout)
        if self.place < 0 or self.place + layout.size > len(self.data):
            raise FormatError("The file is cut short")
        found = layout.unpack_from(self.data, self.place)
        self.place += layout.size
        return found if len(found) > 1 else found[0]

    def whole(self):
        return self.take("I")

    def real(self):
        return self.take("d")

    def raw(self, size):
        if not 0 <= size <= len(self.data) - self.place:
            raise FormatError("The file is cut short")
        found = self.data[self.place : self.place + size]
        self.place += size
        return found

    def words(self):
        size = self.whole()
        if size > MOST_LETTERS:
            raise FormatError("There's a name that can't be right")
        return letters(self.raw(size))

    def kind(self):
        return self.take("HH")

    def reference(self):
        """The number of another record, or 0. Its kind is only there if there is one."""
        number = self.whole()
        if number:
            self.kind()
        return number

    def numbers(self):
        """Other records that go with this one."""
        return [self.whole() for _ in range(self.size(self.whole(), 4))]

    def size(self, count, each):
        """A number of things, if there's room for them."""
        if count * each > len(self.data) - self.place:
            raise FormatError("The file is cut short")
        return count

    def open(self):
        """Where the record that starts here ends, if it says so."""
        if self.packed:
            return None
        end = self.whole() - self.base
        if not self.place <= end <= len(self.data):
            raise FormatError("There's a record that doesn't end where it should")
        return end

    def close(self, end):
        """Go past the end of a record."""
        if not (self.at_mark() if end is None else self.place == end):
            raise FormatError("There's a record that doesn't end where it should")
        self.place += 4 * self.packed

    def skip(self, end):
        """What's left of a record."""
        end = self.find_mark() if end is None else end
        found = self.raw(end - self.place)
        return found

    def at_mark(self):
        end = self.place + 4
        return end <= len(self.data) and self.data[self.place : end] == struct.pack("<I", self.base + self.place)

    def find_mark(self):
        """Where the next mark is. Some other number can have the same bytes, so what's after it has to make sense too."""
        place = self.place
        while (place := self.next_mark(place)) >= 0:
            after = Reader(self.data, self.base, place + 4)
            if after.place == len(self.data) or after.starts():
                return place
            place += 1
        raise FormatError("The file is cut short")

    def starts(self):
        """Whether this could be another record, or the end of a list."""
        try:
            number, place = self.whole(), self.place
            first, second = self.take("2I")
        except FormatError:
            return False
        if not number:
            # The end of a list is before another mark, or a storey, or the last settings, which start with one's number.
            return first == self.base + place or bool(first) and (second, 0) in (STOREY, SITE, IMPORTED)
        return number < MOST_NUMBER and 0 < first and first >> 16 < 1000 and bool(first >> 16 or first < 100)

    def next_mark(self, place):
        """Where the bytes of a mark are next, or -1."""
        while place + 4 <= len(self.data):
            # The upper three bytes of it are the same for 256 places.
            high = (self.base + place) >> 8
            stop = min((high + 1 << 8) - self.base, len(self.data) - 3)
            upper, at = struct.pack("<I", high)[:3], place + 1
            while (at := self.data.find(upper, at, stop + 3)) >= 0:
                if self.data[at - 1] == (self.base + at - 1) & 0xFF:
                    return at - 1
                at += 1
            place = max(stop, place + 1)
        return -1

    def points(self, count):
        return [self.take("3d") for _ in range(self.size(count, 24))]

    def triples(self, count):
        """Points in less detail."""
        found = self.raw(12 * self.size(count, 12))
        return list(struct.iter_unpack("<3f", found))

    def counted(self):
        """Another record, as there's only room for so many."""
        self.count += 1
        if self.count > MOST_RECORDS:
            raise FormatError("There's too much in the file")


def letters(data):
    return data.split(b"\0")[0].decode("cp1252", "replace")


def materials(reader):
    found = []
    for _ in range(reader.size(reader.whole(), MATERIAL)):
        data = reader.raw(MATERIAL)
        name = letters(data[78:95])
        found.append(Material(name, tuple(data[95:98]), struct.unpack_from("<I", data, 99)[0]))
    return found


@dataclass
class Document:
    head: bytes  # everything before the body
    body: bytes
    packed: bool = True
    types: dict = field(default_factory=dict)  # by number
    storeys: list = field(default_factory=list)
    rooms: list = field(default_factory=list)  # the one that's everywhere outside, which isn't on a storey
    settings: int = 0  # where the types start in the body, after the settings and views
    storeys_start: int = 0
    storeys_end: int = 0  # where the last settings start
    current: int = 0  # the number of the storey that the program shows
    problem: str = ""
    original: bytes = b""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a FloorPlan 3D plan")
        packed, place = read_head(data)
        body, problem = data[place:], ""
        if packed:
            try:
                unpacker = zlib.decompressobj()
                body = unpacker.decompress(body, MOST_BYTES)
                if unpacker.unconsumed_tail:
                    problem = "There's too much in the file"
                elif not unpacker.eof:
                    problem = "The file is cut short"
            except zlib.error:
                body, problem = unpack_some(data[place:]), "The file is damaged"
        document = cls(data[:place], body, bool(packed), original=data)
        try:
            document.read_body()
        except FormatError as error:
            problem = problem or str(error)
        document.problem = problem
        if problem and not tolerant:
            raise FormatError(problem)
        return document

    @property
    def base(self):
        return len(self.head)

    def read_body(self):
        reader = Reader(self.body, self.base, packed=self.packed)
        reader.place = self.settings = self.find_types(reader)
        while (number := reader.whole()) != 0:
            reader.counted()
            kind = read_type(reader, number)
            self.types[kind.number] = kind
        self.storeys_start = reader.place
        while (number := reader.whole()) != 0:
            reader.counted()
            self.read_storey(reader, number)
        self.storeys_end = reader.place - 4
        self.current = reader.whole() if reader.place < len(self.body) else 0

    def find_types(self, reader):
        """Where the types start, which is after settings and views that have no fixed length."""
        if self.packed:
            reader.place = 0
            while (place := reader.next_mark(reader.place)) >= 0:
                after = Reader(self.body, self.base, place + 8)
                if self.body[place + 4 : place + 8] == bytes(4) and after.starts():
                    return place + 8
                reader.place = place + 1
        place = -1
        while not self.packed and 0 <= (place := self.body.find(bytes(4), place + 1)) < MOST_SETTINGS:
            # Each type says where the next one is, and the storeys come after a 0.
            at = place + 4
            while at + 12 <= len(self.body):
                number, kind, end = struct.unpack_from("<3I", self.body, at)
                if not 0 < number < MOST_NUMBER or not kind or not at + 12 < end - self.base <= len(self.body) - 4:
                    break
                at = end - self.base
                if not struct.unpack_from("<I", self.body, at)[0]:
                    return place + 4
        raise FormatError("There's nothing in the plan")

    def read_storey(self, reader, number):
        start, kind = reader.place - 4, reader.kind()
        if kind == ROOM:
            self.rooms.append(read_record(reader, number, kind, start))
            return
        if kind not in (STOREY, SITE, IMPORTED):
            raise FormatError("There's a storey of a kind that oldcad doesn't know")
        end = reader.open()
        reader.raw(4 if kind == IMPORTED else 8)
        reader.whole()
        storey = Storey(number, kind, reader.words(), start=start)
        # It's there already, for when something on it is damaged.
        self.storeys.append(storey)
        if kind == STOREY:
            storey.level, *heights = reader.take("4d")
            storey.heights = tuple(heights)
            storey.dimensions = self.shows_dimensions(number)
        elif kind == SITE:
            reader.reference()
        read_list(reader, storey.records)
        while not (self.ends_well(reader, kind) if end is None else reader.place == end):
            reader.close(None)
            read_list(reader, storey.records)
        reader.close(end)
        storey.end = reader.place

    def ends_well(self, reader, kind):
        """Whether a list ended because it's the end of the storey, and not of something unknown that's on it."""
        if not reader.at_mark():
            return True  # which is wrong, and it will say so
        after = Reader(self.body, self.base, reader.place + 4)
        number = after.whole()
        if not number:
            # If it's another end of a list, there was more inside something.
            return not after.at_mark()
        return after.kind() in (STOREY, SITE, IMPORTED, *[ROOM] * (kind == SITE))

    @property
    def newer(self):
        """Whether it's from a version that has other numbers for what imported lines do."""
        return b'mod: "7.0.286"' not in self.head[:80]

    @property
    def free_at(self):
        """Where the first number is that nothing has, or -1."""
        place = self.body.find(MODEL, 8, self.settings)
        return place - 8 if place >= 0 else -1

    @property
    def free(self):
        return struct.unpack_from("<I", self.body, self.free_at)[0] if self.free_at >= 0 else None

    def with_body(self, body):
        """The bytes of a file with the same start as this one."""
        return self.head + (zlib.compress(body, 9) if self.packed else body)

    @property
    def seen_at(self):
        """Where the window says which storeys and layers it shows, or -1."""
        return self.free_at + 8 + len(MODEL) + 2 * FILTERS + 1 if self.free_at >= 0 else -1

    @property
    def seen(self):
        """Whether the window shows each storey and layer. The ones that it doesn't know are shown."""
        found = {}
        if self.seen_at < 0:
            return found
        reader = Reader(self.body[: self.settings], place=self.seen_at)
        try:
            for _ in range(reader.size(reader.whole(), SHOWN_SIZE)):
                reader.raw(4)
                shown, number = reader.take("HI")
                reader.raw(SHOWN_SIZE - 10)
                found[number] = bool(shown)
        except FormatError:
            return {}
        return found

    def shows_dimensions(self, number):
        """What the views say about a storey, if they say what to show of it."""
        words, place = struct.pack("<IHHI", number, *STOREY, FILTERS), 0
        while (place := self.body.find(words, place, self.settings)) >= 0:
            flag = place + len(words) + 2 * DIMENSIONS
            if self.body[flag : flag + 1] == b"\1":
                return True
            place += 1
        return False

    def to_bytes(self):
        return self.original


def unpack_some(data):
    """What there is before the damage."""
    unpacker, found = zlib.decompressobj(), []
    try:
        for place in range(0, len(data), 64):
            found.append(unpacker.decompress(data[place : place + 64], MOST_BYTES))
    except zlib.error:
        pass
    return b"".join(found)


def read_head(data):
    """Whether the body is packed, and where it starts."""
    reader = Reader(data, place=4)
    reader.words()
    packed, count = reader.take("2I")
    if packed > 1 or count > MOST_VIEWS:
        raise FormatError("The start of the file is damaged")
    for _ in range(count):
        reader.whole()
        reader.words()
        reader.raw(20)
        reader.raw(reader.whole())
    return packed, reader.place


def read_type(reader, number):
    """One kind of thing. Only the name and the materials are in the same way in all of them."""
    start, sort = reader.place - 4, reader.kind()
    end = reader.open()
    inner = Reader(reader.data, reader.base, reader.place)
    data = reader.skip(end)
    stop = reader.place
    reader.close(end)
    found = Type(number, sort, data=data, start=start, end=reader.place)
    try:
        if sort in OPEN_TYPES:
            inner.raw(4 * {SLAB_TYPE: 1, BALCONY_TYPE: 2, DECK_TYPE: 3}[sort])
        inner.raw(4)
        found.name = letters(inner.raw(NAME))
        if sort not in OPEN_TYPES:
            inner.raw(38)
            for _ in range(2):
                inner.words()  # what the library says about it
            inner.raw(12)
            found.materials = materials(inner)
        found.data = reader.data[inner.place : stop]
        if found.data[:32] == SHAPES:
            found.solids = read_solids(Reader(found.data, place=len(SHAPES)))
        elif sort[1] in LIBRARIES and len(found.data) > LIBRARY:
            found.solids = read_library(Reader(found.data))
    except FormatError:
        # Something of a kind that isn't known can be in another way.
        found.materials = []
    return found


def read_solids(reader):
    """The shapes of a type, in millimetres."""
    reader.raw(20)
    _, *scale = reader.take("4f")
    reader.words()  # the file that it was
    for _ in range(reader.size(reader.whole(), 31)):
        reader.words()
        reader.raw(23)
        if reader.words():
            reader.raw(20)  # how its picture goes on
    found = []
    for _ in range(reader.size(reader.whole(), 74)):
        reader.whole()
        reader.words()
        points = reader.whole()
        faces = reader.take("H")
        points = reader.triples(points)
        places, corners = reader.take("2I")
        reader.raw(2 * (places + corners))  # of the picture
        faces = list(struct.iter_unpack("<5H", reader.raw(10 * faces)))
        reader.raw(48)  # the axes that it had, which its points aren't along
        points = [tuple(size * value for size, value in zip(scale, point, strict=True)) for point in points]
        if any(place >= len(points) for face in faces for place in face[:3]):
            raise FormatError("There's a shape with corners that aren't there")
        each = [face[:3] for face in faces], [face[3] for face in faces], [face[4] for face in faces]
        found.append(Solid(points, *each))
    return in_reach(found)


def in_reach(solids):
    if not all(abs(value) < FURTHEST for solid in solids for point in solid.points for value in point):
        raise FormatError("There's a shape of an impossible size")
    return solids


def read_library(reader):
    """The shapes of a type that the program has of its own."""
    reader.raw(100)
    up = reader.real() / 2  # as their middles are at 0
    reader.raw(LIBRARY - reader.place)
    reader.raw(8)
    reader.words()
    found, places = [], {True: 0, False: 0}
    for _ in range(reader.size(reader.whole(), 13)):
        reader.whole()
        flat = bool(reader.take("B"))
        reader.words()
        solid, numbers = Solid([], [], flat=flat), {}
        for _ in range(reader.size(reader.whole(), 148)):
            corners = CORNERS.get(reader.whole())
            if not corners:
                raise FormatError("There's a face of a kind that oldcad doesn't know")
            corners = [reader.take("6d")[3:] for _ in range(corners)]
            solid.faces.append([numbers.setdefault(corner, len(numbers)) for corner in corners])
        solid.points = [(x, y, z + up) for x, y, z in numbers]
        # There's one for each material, in the same order.
        solid.materials = [places[flat]] * len(solid.faces)
        places[flat] += 1
        found.append(solid)
    return in_reach(found)


def read_list(reader, found):
    """Put records in a list, until the 0 at the end of it."""
    while (number := reader.whole()) != 0:
        start = reader.place - 4
        found.append(read_record(reader, number, reader.kind(), start))


def read_record(reader, number, kind, start):
    reader.counted()
    record, end = Record(number, kind, start), reader.open()
    after = reader.place
    try:
        KINDS.get(kind, read_placed)(reader, record, end)
        reader.close(end)
    except (FormatError, RecursionError):
        # Whatever it is, its end can still be found.
        record = Record(number, kind, start, known=False)
        reader.place = after
        record.data = reader.skip(end)
        reader.close(end)
    record.end = reader.place
    return record


def read_head_of(reader, record):
    """What most records have first."""
    reader.raw(17)
    record.children = reader.numbers()


def read_wall(reader, record, _):
    read_head_of(reader, record)
    reader.raw(1)
    record.materials = materials(reader)
    reader.raw(20)
    record.type = reader.reference()
    *place, record.angle = reader.take("4d")
    record.place = tuple(place)
    reader.raw(12)
    number, more = reader.reference(), True
    while more:
        reader.counted()
        reader.raw(84)
        own = materials(reader)
        rooms, slopes = (reader.reference(), reader.reference()), []
        if reader.take("B"):
            reader.whole()
            slopes = [reader.take("I3d")[1:] for _ in range(reader.size(reader.whole(), 28))]
        reader.reference()
        following = reader.reference()
        ends, nodes = [], []
        for _ in range(2):
            nodes.append(reader.reference())
            for _ in range(2):
                reader.reference()
                reader.raw(1)
            ends.append(reader.take("4d"))
        bottom, top = reader.take("2d")
        reader.raw(24)
        # Each end has its sides as they are if you look away from it.
        starts, stops = ends[0][:2], ends[1][1::-1]
        record.pieces.append(Piece(number, rooms, slopes, tuple(nodes), starts, stops, bottom, top, own))
        number = more = following
    openings = reader.size(reader.whole(), 8)
    for _ in range(openings):
        reader.reference()
    for _ in range(openings):
        record.parts.append(read_opening(reader))
    read_list(reader, record.parts)


def read_opening(reader):
    """A door or a window, which is somewhere along a wall."""
    reader.counted()
    found = Record(reader.whole(), reader.kind(), reader.place - 8)
    end = reader.open()
    reader.raw(6)
    found.opened = reader.whole()
    reader.raw(2)
    found.type, *kind = reader.take("IHH")
    found.kind = tuple(kind)
    along, across, up, found.angle = reader.take("4d")
    found.place = along, across, up
    found.wall = reader.reference()
    start = reader.place
    try:
        reader.raw(12)
        found.materials = materials(reader)
        reader.close(end)
    except FormatError:
        reader.place = start
        reader.skip(end)
        reader.close(end)
    found.end = reader.place
    return found


def read_hole(reader, record, end):
    """A hole in a floor and in the ceiling under it, for some stairs."""
    reader.raw(12)
    if reader.whole():
        raise FormatError
    *place, record.angle = reader.take("4d")
    record.place = tuple(place)
    reader.reference()
    record.corners = reader.points(reader.whole())
    record.data = reader.skip(end)


def read_graph(reader, record, _):
    """Texts. The corners of the walls go with it too, but come after it."""
    reader.whole()
    read_list(reader, record.parts)


def read_node(reader, record, _):
    """Where walls meet, with the parts of them that do."""
    reader.whole()
    for _ in range(reader.whole()):
        record.children.append(reader.reference())
        reader.raw(1)


def read_text(reader, record, _):
    reader.whole()
    record.hidden = bool(reader.take("B")) and record.kind == LABEL
    record.angle, *place = reader.take("4d")
    record.place = tuple(place)
    red, green, blue, _, record.style, record.height = reader.take("4B2I")
    record.colour = red, green, blue
    reader.raw(4)
    record.font = letters(reader.raw(32))
    reader.raw(33)
    record.name = reader.words()


def read_room(reader, record, _):
    reader.raw(17)
    record.parent = reader.whole()
    record.children = reader.numbers()
    record.area = reader.real()
    record.name = reader.words()
    for _ in range(3):
        reader.reference()  # the last is its roof
    for _ in range(reader.whole()):
        reader.reference()
    record.corners = reader.points(reader.whole())
    reader.raw(52)
    read_list(reader, record.parts)


def read_surface(reader, record, end):
    """A floor, a ceiling or a slab, whose outline is the room's, with what stands on it or hangs from it."""
    extra = SURFACES[record.kind]
    reader.raw(4 * extra + 12)
    record.name = reader.words()
    reader.raw(46)
    record.height = reader.real()
    reader.whole()
    record.materials = materials(reader)
    if extra < 2:
        reader.raw(8 * extra)
        read_list(reader, record.parts)
    else:
        # A balcony has a whole type for its rails in it, and a deck one for its stairs too.
        record.data = reader.skip(end)


def read_roof(reader, record, _):
    reader.raw(18)
    record.children = [reader.reference() for _ in range(reader.whole())]
    record.height = reader.real()
    record.materials = materials(reader)
    record.type = reader.reference()
    read_list(reader, record.parts)


def read_face(reader, record, end):
    """One side of a roof, with what's in it."""
    reader.raw(21)
    record.children = reader.numbers()
    record.corners = reader.points(reader.whole())
    reader.reference()
    record.wall = reader.reference()
    record.data = reader.skip(end)


def read_import(reader, record, end):
    """Lines from a DXF file."""
    reader.whole()
    record.name = reader.words()
    scale, *move = reader.take("4d")
    start = reader.place
    record.data = reader.skip(end)
    inner = Reader(reader.data[start : reader.place])
    inner.raw(24)
    colour = inner.whole()
    inner.raw(24)
    points = inner.triples(inner.whole())
    inner.whole()
    record.path = path = Path(scale, tuple(move), colour, points, [], [])
    commands = [inner.whole() for _ in range(inner.size(inner.whole(), 4))]
    newer, now, index = None, colour, 0
    while index < len(commands):
        act, value = commands[index] >> 24, commands[index] & 0xFFFFFF
        index += 1
        if act in (0xFF, COLOUR):
            now = value
            continue
        if newer is None:
            newer = act != START[0] and act != LETTERS[0]
        if value >= len(points):
            raise FormatError("There's a line that can't be right")
        if act == START[newer]:
            path.lines.append((now, [value]))
        elif act == LINE[newer] and path.lines:
            path.lines[-1][1].append(value)
        elif act == LETTERS[newer] and index + 2 <= len(commands) and commands[index + 1] >> 24 == WORDS:
            top, size = (commands[index + place] & 0xFFFFFF for place in (0, 1))
            index += 2
            words = b"".join(struct.pack("<I", part) for part in commands[index : index + size])
            index += size
            if top >= len(points):
                raise FormatError("There's a line that can't be right")
            path.texts.append((now, value, top, letters(words)))
        else:
            raise FormatError("There's a line that can't be right")


def read_placed(reader, record, end):
    """Something that was put down somewhere, such as a column, a chair or some stairs."""
    read_head_of(reader, record)
    reader.raw(5)
    record.lift, record.angle, *place = reader.take("5d")
    record.place = tuple(place)
    record.type = reader.reference()
    record.materials = materials(reader)
    record.data = reader.skip(end)


KINDS = {
    WALL: read_wall,
    OPENING: read_hole,
    GRAPH: read_graph,
    NODE: read_node,
    TEXT: read_text,
    LABEL: read_text,
    ROOM: read_room,
    ROOF: read_roof,
    ROOF_FACE: read_face,
    IMPORT: read_import,
    **dict.fromkeys(SURFACES, read_surface),
}


def accepts(data):
    """Whether it's a plan, from the start of it."""
    return data[:4] == struct.pack("<I", VERSION) and data[8 : 8 + len(MAKER)] == MAKER
