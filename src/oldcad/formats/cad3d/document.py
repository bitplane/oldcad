"""What's in a file of CAD-3D 1.0: a model, which is triangles with three lights, or an animation.

Numbers have the high byte first. In a model x goes right and y goes up in the view from the top, and z comes towards
you there. An animation has finished triangles in dots of the screen, from the top left.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"=="
HEAD = struct.Struct(">2sH15H")
NAME = 9  # bytes, with the zero after it
FACE = struct.Struct(">3HBB")
LIGHTS = (1, 0, 0, 7, 4, 3, 0, 2, 1, 1, 2, 0, 2, 1, 0)  # as the program starts
MOST = 20  # objects
WIRES, HIDDEN, SOLID, OUTLINED = range(4)  # the ways of drawing
FILM = struct.Struct(">2H16H")
START, TRIANGLE, END = 0, 3, 0xFF


@dataclass
class Solid:
    name: bytes
    points: list
    faces: list  # three numbers of points, the sides that show, and the colour
    data: bytes = field(default=b"", repr=False)

    def to_bytes(self):
        if self.data:
            return self.data
        found = [self.name.ljust(NAME, b"\0"), struct.pack(">H", len(self.points))]
        found += [real(point[axis]) for axis in range(3) for point in self.points]
        found.append(struct.pack(">H", len(self.faces)))
        return b"".join([*found, *(FACE.pack(*face) for face in self.faces)])


@dataclass
class Document:
    lights: tuple = LIGHTS
    solids: list = field(default_factory=list)
    end: bytes = b""
    problem: str = ""
    original: bytes = field(default=b"", repr=False)

    def to_bytes(self):
        start = HEAD.pack(MAGIC, len(self.solids), *self.lights)
        return b"".join([start, *(solid.to_bytes() for solid in self.solids), self.end])


@dataclass
class Film:
    """An animation. Each picture is a list of triangles: the sides that show, the colour and the corners."""

    screen: int
    way: int
    colours: tuple
    pictures: list
    original: bytes = field(default=b"", repr=False)
    problem: str = ""


def real(value):
    """A number as the program keeps it: 24 bits of fraction, the sign, and an exponent with 64 added."""
    fraction, power = math.frexp(abs(value))
    fraction = round(fraction * (1 << 24))
    if fraction == 1 << 24:
        fraction, power = fraction >> 1, power + 1
    if not fraction or power < -64:
        return bytes(4)
    if power > 63:
        raise FormatError("Something is too far away for CAD-3D")
    return struct.pack(">I", fraction << 8 | (value < 0) << 7 | power + 64)


def number(whole):
    """What those four bytes are."""
    value = math.ldexp(whole >> 8, (whole & 0x7F) - 64 - 24)
    return -value if whole & 0x80 else value


def accepts(data):
    """Whether something is a model or an animation from this program."""
    if data[:2] == MAGIC:
        return _is_model(data)
    return _is_film(data)


def _is_model(data):
    if len(data) < HEAD.size:
        return False
    _, count, *lights = HEAD.unpack_from(data)
    return 1 <= count <= MOST and max(lights[:3]) <= 1 and max(lights[3:6]) <= 7 and max(lights[6:]) <= 2


def _is_film(data):
    if len(data) < FILM.size + 2 or data[-1] != END or data[FILM.size] != START:
        return False
    try:
        return not _film(data).problem
    except FormatError:
        return False


def parse(data, tolerant=False):
    if data[:2] == MAGIC and _is_model(data):
        found = _model(data)
    elif data[:2] != MAGIC and len(data) > FILM.size:
        try:
            found = _film(data)
        except FormatError:
            raise UnknownFormat("Not a model from CAD-3D 1.0") from None
        if found.problem:
            raise UnknownFormat("Not a model from CAD-3D 1.0")
    else:
        raise UnknownFormat("Not a model from CAD-3D 1.0")
    if found.problem and not tolerant:
        raise FormatError(found.problem)
    return found


def _model(data):
    _, count, *lights = HEAD.unpack_from(data)
    new = Document(tuple(lights), original=data)
    place = HEAD.size
    for _ in range(count):
        try:
            solid, place = _solid(data, place)
        except (struct.error, IndexError):
            new.problem = f"The file ends in the middle of object {len(new.solids) + 1} of {count}"
            return new
        if any(max(face[:3]) >= len(solid.points) for face in solid.faces):
            new.problem = f"Object {len(new.solids) + 1} has a triangle with a point that isn't there"
            solid.faces = [face for face in solid.faces if max(face[:3]) < len(solid.points)]
            solid.data = b""
        new.solids.append(solid)
    new.end = data[place:]
    return new


def _solid(data, start):
    name = data[start : start + NAME]
    place = start + NAME
    (count,) = struct.unpack_from(">H", data, place)
    values = [number(whole) for whole in struct.unpack_from(f">{3 * count}I", data, place + 2)]
    points = list(zip(values[:count], values[count : 2 * count], values[2 * count :], strict=True))
    place += 2 + 12 * count
    (count,) = struct.unpack_from(">H", data, place)
    place += 2
    end = place + count * FACE.size
    if end > len(data):
        raise IndexError
    return Solid(name, points, list(FACE.iter_unpack(data[place:end])), data[start:end]), end


def _film(data):
    screen, way, *colours = FILM.unpack_from(data)
    if screen not in (0, 2) or way > 3 or max(colours) > 0x777:
        raise FormatError("Not an animation from CAD-3D")
    new = Film(screen, way, tuple(colours), [], data)
    numbers = struct.Struct(">8h" if way == WIRES else ">10h")
    place = FILM.size
    while place < len(data) and data[place] != END:
        if data[place] == START:
            new.pictures.append([])
            place += 1
        elif data[place] == TRIANGLE and new.pictures and place + 2 + numbers.size <= len(data):
            found = numbers.unpack_from(data, place + 2)[-8:]
            look = data[place + 1]
            new.pictures[-1].append((look >> 4, look & 15, list(zip(found[::2], found[1::2], strict=True))))
            place += 2 + numbers.size
        else:
            break
    if place != len(data) - 1:
        new.problem = "The animation isn't whole"
    return new
