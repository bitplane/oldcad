"""What's in an Easymodel file: the names of its pictures, then triangles, then the objects that they're in.

Numbers are little-endian. X goes right, Y goes down and Z comes towards you, in pixels of the front view at 100%.
An object that's saved by itself, as an `.obq`, only has the triangles.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError
from oldcad.shared.beside import nothing

COUNT = struct.Struct("<i")
CORNER = struct.Struct("<5fB3x")  # its place, its place on the picture, and whether it's selected
LOOK = struct.Struct("<4BiBB2xii")
FACE = 3 * CORNER.size + LOOK.size
RECORD = struct.Struct("<3i9f12x24s")
NAME = 255  # bytes for the name of a picture, where the first is its length

SHINIEST, NORMAL, DULLEST, NO_LIGHT = range(4)  # how much light a face throws back
MOST_FACES = 250000  # in a file, which is far more than the program's computers could show
MOST_PICTURES = 1000
FURTHEST = 1e9  # that a number can be from 0
ENOUGH = 200  # faces to look at, to know whose file it is
FEWEST = 2  # of them that a file which is cut short needs


@dataclass(slots=True)
class Face:
    """A triangle. Its corners go round clockwise, when you see it from outside."""

    corners: list
    colour: tuple = (255, 0, 0)
    number: int = 0  # of its object
    smooth: bool = True
    picture: int = 0  # 1 is the first of them, and 0 is none
    light: int = SHINIEST
    places: list = field(default_factory=lambda: [(0.0, 0.0)] * 3)  # of its corners on the picture, in pixels
    chosen: list = field(default_factory=lambda: [0] * 3)  # whether each of its corners is selected
    selected: int = 0
    data: bytes = field(default=bytes(FACE), compare=False, repr=False)  # as it was, with a few bytes that mean nothing

    @classmethod
    def parse(cls, data):
        corners = [CORNER.unpack_from(data, place * CORNER.size) for place in range(3)]
        red, green, blue, _, number, selected, smooth, picture, light = LOOK.unpack_from(data, 3 * CORNER.size)
        return cls(
            [corner[:3] for corner in corners],
            (red, green, blue),
            number,
            bool(smooth),
            picture,
            light,
            [corner[3:5] for corner in corners],
            [corner[5] for corner in corners],
            selected,
            data,
        )

    def to_bytes(self):
        found = bytearray(self.data)
        for place, (corner, there, chosen) in enumerate(zip(self.corners, self.places, self.chosen, strict=True)):
            struct.pack_into("<5fB", found, place * CORNER.size, *corner, *there, chosen)
        look = struct.pack("<3B", *self.colour)
        found[3 * CORNER.size : 3 * CORNER.size + 3] = look
        struct.pack_into("<iBB", found, 3 * CORNER.size + 4, self.number, self.selected, self.smooth)
        struct.pack_into("<ii", found, 3 * CORNER.size + 12, self.picture, self.light)
        return bytes(found)


@dataclass
class Record:
    """An object, which is a run of faces."""

    first: int
    last: int
    selected: int = 0
    least: tuple = (0, 0, 0)  # the lowest of each of its numbers
    most: tuple = (0, 0, 0)
    middle: tuple = (0, 0, 0)  # which stays where it was when the object is mirrored
    words: bytes = b""  # the colour that it was made with

    @classmethod
    def parse(cls, data):
        first, last, selected, *places, words = RECORD.unpack(data)
        return cls(first, last, selected, tuple(places[:3]), tuple(places[3:6]), tuple(places[6:]), words)

    def to_bytes(self):
        return RECORD.pack(self.first, self.last, self.selected, *self.least, *self.most, *self.middle, self.words)


def words_for(colour):
    """What the program writes about a new object."""
    text = "COL:R:{} G:{} B:{}".format(*colour).encode()
    return bytes([len(text)]) + text


@dataclass
class Document:
    faces: list
    records: list = field(default_factory=list)
    pictures: list = field(default_factory=list)  # the names of their files
    alone: bool = False  # it's an object that was saved by itself
    problem: str = ""
    data: bytes = field(default=b"", compare=False, repr=False)  # the whole file
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the files of its pictures

    @classmethod
    def parse(cls, data, tolerant=False):
        """Everything in a file. A damaged one raises FormatError, or a tolerant read gives what there is."""
        return _Parser(bytes(data), tolerant).run()

    def to_bytes(self):
        faces = COUNT.pack(len(self.faces)) + b"".join(face.to_bytes() for face in self.faces)
        if self.alone:
            return faces
        found = [COUNT.pack(len(self.pictures) + 1)]
        for name in self.pictures:
            name = name.encode("cp1252", "replace")[: NAME - 1]
            found.append((bytes([len(name)]) + name).ljust(NAME, b"\0"))
        return b"".join([*found, faces, COUNT.pack(len(self.records)), *(one.to_bytes() for one in self.records)])


def accepts(data):
    """Whether the sizes of its parts add up, and its first faces make sense.

    It can also be cut short, if there are a few faces. An empty model is only three numbers, which could be anything.
    """
    return bool(_starts(data, 0, True) or _names_end(data) and _starts(data, _names_end(data), False))


def _names_end(data):
    """Where the faces start in a whole model, or 0 if it can't be one."""
    if len(data) < COUNT.size:
        return 0
    (count,) = COUNT.unpack_from(data)
    end = COUNT.size + (count - 1) * NAME
    if not 1 <= count <= MOST_PICTURES or end > len(data):
        return 0
    lengths = [data[place] for place in range(COUNT.size, end, NAME)]
    names = (data[place + 1 : place + 1 + length] for place, length in zip(range(COUNT.size, end, NAME), lengths))
    return end if all(name and min(name) >= 32 for name in names) and NAME not in lengths else 0


def _starts(data, place, alone):
    """Whether there are faces here, and what should come after them."""
    if len(data) < place + COUNT.size:
        return False
    (count,) = COUNT.unpack_from(data, place)
    place += COUNT.size
    end = place + count * FACE
    if not 0 < count <= MOST_FACES:
        return False
    if len(data) >= end + COUNT.size and not alone:
        (records,) = COUNT.unpack_from(data, end)
        if not 0 <= records <= count or len(data) > end + COUNT.size + records * RECORD.size:
            return False
    elif len(data) > end or alone and len(data) < end:
        return False
    there = min(count, (len(data) - place) // FACE)
    if there < min(count, FEWEST):
        return False
    return all(_is_face(data, place + number * FACE) for number in range(min(there, ENOUGH)))


def _is_face(data, place):
    corners = [CORNER.unpack_from(data, place + corner * CORNER.size) for corner in range(3)]
    *_, high, number, selected, smooth, picture, light = LOOK.unpack_from(data, place + 3 * CORNER.size)
    return (
        all(abs(value) <= FURTHEST for corner in corners for value in corner)
        and all(corner[5] < 2 for corner in corners)
        and high == 0
        and number >= 0
        and max(selected, smooth) < 2
        and 0 <= picture <= MOST_PICTURES
        and light in range(4)
    )


class _Parser:
    def __init__(self, data, tolerant):
        self.data, self.tolerant = data, tolerant
        self.place, self.problem = 0, ""

    def run(self):
        alone = _starts(self.data, 0, True)
        pictures = [] if alone else self.pictures()
        faces = self.faces()
        records = [] if alone else self.records()
        if self.place < len(self.data):
            self.wrong("There's something after the end of it")
        return Document(faces, records, pictures, alone, self.problem, self.data)

    def wrong(self, problem):
        if not self.tolerant:
            raise FormatError(problem)
        self.problem = self.problem or problem

    def several(self, size, most, extra=0):
        """Each of the things of one size that come next, after a number that says how many there are."""
        if len(self.data) < self.place + COUNT.size:
            self.place = len(self.data)
            self.wrong("The file is cut short")
            return
        count = COUNT.unpack_from(self.data, self.place)[0] + extra
        self.place += COUNT.size
        if not 0 <= count <= most:
            self.place = len(self.data)
            self.wrong("A number of things in it can't be right")
            return
        there = (len(self.data) - self.place) // size
        for _ in range(min(count, there)):
            self.place += size
            yield self.data[self.place - size : self.place]
        if count > there:
            self.place = len(self.data)
            self.wrong("The file is cut short")

    def pictures(self):
        rows = self.several(NAME, MOST_PICTURES, extra=-1)
        return [row[1 : 1 + min(row[0], NAME - 1)].decode("cp1252", "replace") for row in rows]

    def faces(self):
        found = []
        for data in self.several(FACE, MOST_FACES):
            face = Face.parse(data)
            if all(math.isfinite(value) and abs(value) <= FURTHEST for corner in face.corners for value in corner):
                found.append(face)
            else:
                self.wrong("A corner of something in it is nowhere")
        return found

    def records(self):
        return [Record.parse(data) for data in self.several(RECORD.size, MOST_FACES)]
