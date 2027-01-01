"""Makes the records of walls, with their doors and windows, from the ones of a drawing."""

import itertools
import math
import struct
from dataclasses import dataclass, field, replace

from oldcad.formats.floorplan3d import document as raw
from oldcad.formats.floorplan3d import template
from oldcad.model.buildings import Wall
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Place
from oldcad.model.solids import Mesh
from oldcad.shared import curves
from oldcad.shared.extent import edges
from oldcad.shared.walls import joined

USUAL_HEIGHT, USUAL_DOOR, USUAL_WINDOW, USUAL_SILL = 2438.4, 2050, 1219.2, 800  # millimetres, if a drawing has none
CLOSE = 2  # millimetres between the ends of two walls that meet
THINNEST, THICKEST = 1, 4000
SHARPEST = math.sin(math.radians(10))  # of a corner that the sides of two walls are made to meet at
DOUBLE = 1300  # millimetres of a door that has two leaves
OPENED = 15  # percent, which is how far the program has a new door
PLASTER, BRICK, WHITE, WOOD, GLASS = (227, 207, 172), (190, 149, 103), (164, 128, 66), (194, 173, 146), (255, 255, 255)
PARTS = "Interior", "Exterior", "Baseboard", "Trim", "Wainscot", "Chair rail"
FITTINGS = "door", "window"

NO_HEIGHT = "building-changed: Walls, doors and windows without a height got the program's usual one"
PLAIN = "building-changed: Doors and windows are all of one plain kind, in the right sizes"


@dataclass
class Planned:
    """A wall that's going to be in the plan, in millimetres."""

    wall: Wall
    level: float  # of its bottom
    colour: tuple | None
    layer: int | None


@dataclass
class Piece:
    """A part of a wall between two places where others meet it."""

    wall: object  # its name
    ends: tuple  # how far along the wall
    nodes: list
    number: int = 0
    sides: list = field(default_factory=lambda: [None, None])  # at each end, as it's stored


def find(original, note):
    """The walls of a drawing that the program can have, and the ids of the objects that they take the place of."""
    size = UNITS.get(original.unit, 1)
    found, signs = {}, {}
    for seen in original.walk(hidden=True):
        fitting = next((thing for thing in seen.path if getattr(thing, "word", None) in FITTINGS), None)
        if fitting is not None:
            shape = curves.moved(seen.shape, seen.place, 1 / size) if seen.place else seen.shape
            signs.setdefault(fitting.id, (fitting.word, []))[1].extend(edges(shape))
        item, wall = seen.object, seen.object.trade
        if item.id in found or not isinstance(wall, Wall) or seen.place not in (None, Place()):
            continue
        if not wall.length * size > CLOSE or not THINNEST <= wall.thickness * size <= THICKEST:
            continue
        found[item.id] = _planned(original, item, seen.layer, wall, size, note)
    walls = joined({name: planned.wall for name, planned in found.items()}, CLOSE)
    found = {name: replace(planned, wall=walls[name]) for name, planned in found.items() if walls[name].length > CLOSE}
    taken = {name for name, (word, points) in signs.items() if _is_in(word, points, size, found.values())}
    if any(planned.wall.openings for planned in found.values()):
        note(PLAIN)
    return found, taken


def _planned(original, item, layer, wall, size, note):
    solids = [shape for shape in item.shapes if isinstance(shape, Mesh)]
    fill = next((shape.fill for shape in solids if shape.fill), None)
    points = [point for shape in solids for point in shape.points if len(point) > 2]
    bottom = min((point[2] for point in points), default=(*wall.start, 0)[2])
    height = wall.height * size or USUAL_HEIGHT
    holes = []
    for hole in wall.openings:
        high, sill = hole.height * size, hole.sill * size
        if not high:
            high = USUAL_WINDOW if hole.kind == "window" else USUAL_DOOR
            sill = sill or USUAL_SILL * (hole.kind == "window")
        high = min(high, height - sill)
        if high > 0 and hole.width > 0:
            holes.append(replace(hole, along=hole.along * size, width=hole.width * size, height=high, sill=sill))
    if not wall.height or any(not hole.height for hole in wall.openings):
        note(NO_HEIGHT)
    start, end = (tuple(value * size for value in point[:2]) for point in (wall.start, wall.end))
    return Planned(
        Wall(start, end, wall.thickness * size, height, holes),
        bottom * size,
        original.rgb(fill.colour, layer) if fill else None,
        layer,
    )


def _is_in(word, points, size, walls):
    """Whether what's drawn for a door or a window is for one that's in a wall."""
    if not points:
        return True
    for planned in walls:
        wall = planned.wall
        way = [(b - a) / wall.length for a, b in zip(wall.start, wall.end, strict=True)]
        places = [(x * size - wall.start[0], y * size - wall.start[1]) for x, y, *_ in points]
        along = [x * way[0] + y * way[1] for x, y in places]
        across = [y * way[0] - x * way[1] for x, y in places]
        room = wall.thickness
        near = min(across) <= room and max(across) >= -room
        if near and any(
            hole.kind == word and hole.along - room <= min(along) and max(along) <= hole.along + hole.width + room
            for hole in wall.openings
        ):
            return True
    return False


def without(objects, gone):
    """Objects without the ones that are gone, which still have any others that are in them."""
    found = []
    for item in objects:
        if item.id not in gone:
            found.append(replace(item, children=without(item.children, gone)) if item.children else item)
        elif item.children and (left := without(item.children, gone)):
            found.append(replace(item, shapes=[], drawn=None, trade=None, children=left))
    return found


# Where they meet


def pieces_of(walls):
    """The pieces of walls, in the order of the walls, and how many places there are where they meet or end."""
    nodes, cuts = [], {name: {} for name in walls}

    def node(x, y):
        for number, place in enumerate(nodes):
            if math.dist(place, (x, y)) <= CLOSE:
                return number
        nodes.append((x, y))
        return len(nodes) - 1

    for name, wall in walls.items():
        cuts[name] = {node(*wall.start): 0, node(*wall.end): wall.length}
    for (name, wall), (other_name, other) in itertools.combinations(walls.items(), 2):
        place = _crossing(wall, other)
        if place:
            number = node(*place)
            for which, one in ((name, wall), (other_name, other)):
                cuts[which].setdefault(number, math.dist(one.start, nodes[number]))
    found = []
    for name, places in cuts.items():
        ordered = sorted(places.items(), key=lambda pair: pair[1])
        for (one, start), (other, end) in itertools.pairwise(ordered):
            found.append(Piece(name, (start, end), [one, other]))
    _meet(walls, found, len(nodes))
    return found, len(nodes)


def _crossing(one, other):
    """Where two walls cross or touch, if they do."""
    (ax, ay), (bx, by) = one.start, other.start
    a, b = ([(q - p) / wall.length for p, q in zip(wall.start, wall.end, strict=True)] for wall in (one, other))
    turn = a[0] * b[1] - a[1] * b[0]
    if abs(turn) < SHARPEST:
        return None
    along = ((bx - ax) * b[1] - (by - ay) * b[0]) / turn
    far = ((bx - ax) * a[1] - (by - ay) * a[0]) / turn
    if -CLOSE <= along <= one.length + CLOSE and -CLOSE <= far <= other.length + CLOSE:
        return ax + a[0] * along, ay + a[1] * along
    return None


def _meet(walls, pieces, count):
    """Where the sides of each piece end: at the side of whatever is next to it, going round the place they meet."""
    around = [[] for _ in range(count)]
    for piece in pieces:
        wall = walls[piece.wall]
        angle = math.atan2(wall.end[1] - wall.start[1], wall.end[0] - wall.start[0])
        for end, number in enumerate(piece.nodes):
            around[number].append((math.remainder(angle + math.pi * end, math.tau), wall.thickness / 2, piece, end))
    for meeting in around:
        meeting.sort(key=lambda one: one[0])
        for place, (angle, half, piece, end) in enumerate(meeting):
            after, before = meeting[(place + 1) % len(meeting)], meeting[place - 1]
            left = _corner(half, after[1], after[0] - angle)
            right = _corner(half, before[1], angle - before[0])
            straight = len(meeting) > 2 and any(
                abs(math.sin(other[0] - angle)) < SHARPEST and math.cos(other[0] - angle) < 0 for other in meeting
            )
            way = -1 if end else 1
            ends = left, right, *((0, 0) if straight else (left, right))
            piece.sides[end] = tuple(piece.ends[end] + way * value for value in ends)


def _corner(half, other, turn):
    """How far along a wall its side meets the side of the next one, which is turned from it by an angle."""
    sin, cos = math.sin(turn), math.cos(turn)
    return (other + half * cos) / sin if abs(sin) > SHARPEST else 0


# Their records


def _kind(number, kind):
    return struct.pack("<IHH", number, *kind)


def _reference(number, kind):
    return _kind(number, kind) if number else bytes(4)


def _name(text):
    data = text.encode("cp1252", "replace")
    return struct.pack("<I", len(data)) + data


def _materials(parts):
    found = [struct.pack("<I", len(parts))]
    for name, rgb in parts:
        found.append(template.MATERIAL_HEAD + name.encode()[:16].ljust(17, b"\0") + bytes(rgb) + bytes(9))
    return b"".join(found)


class Builder:
    """Gives the functions that write some walls, and makes the types that they need."""

    def __init__(self, number_of, types):
        self.number, self.types = number_of, types  # a function that gives the next number, and a list to add to
        self.known = {}

    def type(self, kind, name, head, parts, data):
        """The number of a type with some sizes. There's one of each, however many use it."""
        key = kind, name, data
        if key not in self.known:
            number = self.known[key] = self.number()
            label = name.encode("cp1252", "replace")[: raw.NAME - 1].ljust(raw.NAME, b"\0")

            def write(body):
                body.add(_kind(number, kind), head, label, template.TYPE_SIZES, _materials(parts), data)
                body.mark()

            self.types.append(write)
        return self.known[key]

    def wall_type(self, thickness):
        half = round(thickness, 2) / 2  # as the same one can come out a little different each time
        parts = [*zip(PARTS, (PLASTER, BRICK, *[WHITE] * 4), strict=True)]
        data = template.WALL + struct.pack("<2d", -half, half)
        return self.type(raw.WALL_TYPE, f"Wall {thickness:.0f}", template.WALL_HEAD, parts, data)

    def door_type(self, hole):
        """A door, or only its hole."""
        frame = min(template.FRAME, hole.width / 8, hole.height / 8) if hole.kind == "door" else 0
        wide, high, leaves = hole.width - 2 * frame, hole.height - frame, int(hole.kind == "door")
        both = leaves and wide > DOUBLE
        data = bytearray(template.DOOR)
        struct.pack_into("<3I", data, 8, 1, leaves, 2 if both else 0)
        struct.pack_into("<2d", data, 40, wide, high)
        struct.pack_into("<2d", data, 64, frame, wide / 2)
        name = f"{'Double door' if both else 'Door' if leaves else 'Opening'} {hole.width:.0f} x {hole.height:.0f}"
        parts = ("Door", WOOD), ("Frame", WOOD), ("Glass", GLASS)
        return self.type(template.HINGED, name, template.FITTING_HEAD, parts, bytes(data)), parts

    def window_type(self, hole):
        data = bytearray(template.WINDOW)
        struct.pack_into("<2d", data, 10, hole.width, hole.height)
        name = f"Window {hole.width:.0f} x {hole.height:.0f}"
        parts = [*((part, WOOD) for part in ("Frame", "Sash", "Mullion", "Muntin Bar")), ("Glass", GLASS)]
        return self.type(template.SASHED, name, template.FITTING_HEAD, parts, bytes(data)), parts

    def add(self, walls, floor, graph):
        """What writes some walls on a storey, and what writes the places where they meet, which come later."""
        pieces, count = pieces_of({name: planned.wall for name, planned in walls.items()})
        numbers = [self.number() for _ in range(count)]
        members = [[] for _ in range(count)]
        for piece in pieces:
            piece.number = self.number()
            for end, place in enumerate(piece.nodes):
                members[place].append((piece.number, end))
        written = []
        for name, planned in walls.items():
            mine = [piece for piece in pieces if piece.wall == name]
            written.append(self.wall(planned, mine, numbers, floor, graph))
        return written, [_node(number, found) for number, found in zip(numbers, members, strict=True)]

    def wall(self, planned, pieces, nodes, floor, graph):
        wall, number, kind = planned.wall, self.number(), self.wall_type(planned.wall.thickness)
        angle = math.atan2(wall.end[1] - wall.start[1], wall.end[0] - wall.start[0])
        bottom = planned.level - floor.level
        colours = [planned.colour] * 2 if planned.colour else [PLASTER, BRICK]
        openings = [(self.number(), hole, *self.fitting(hole)) for hole in wall.openings]

        def write(body):
            body.add(_kind(number, raw.WALL), struct.pack("<4IB", graph, 1, 0, 0, 1), struct.pack("<IB", 0, 1))
            body.add(_materials([*zip(PARTS, (*colours, *[WHITE] * 4), strict=True)]), bytes(20))
            body.add(_kind(kind, raw.WALL_TYPE), struct.pack("<4d3I", *wall.start, 0, angle, 0, 0, 1))
            for place, piece in enumerate(pieces):
                following = pieces[place + 1].number if place + 1 < len(pieces) else 0
                if not place:
                    body.add(_kind(piece.number, template.PIECE))
                body.add(template.PIECE_HEAD, struct.pack("<3IB", 0, 0, 0, 0), _kind(number, raw.WALL))
                body.add(_reference(following, template.PIECE))
                for end, (node, sides) in enumerate(zip(piece.nodes, piece.sides, strict=True)):
                    body.add(_kind(nodes[node], raw.NODE), (_kind(piece.number, template.PIECE) + bytes([end])) * 2)
                    body.add(struct.pack("<4d", *sides))
                body.add(struct.pack("<2d", bottom, bottom + wall.height), bytes(24))
            body.words(len(openings))
            for own, *_ in openings:
                body.add(_kind(own, raw.OPENING))
            for own, hole, type_kind, type_number, parts in openings:
                self.opening(body, own, number, wall, bottom, hole, type_kind, type_number, parts)
            body.words(0)
            body.mark()

        return write

    def fitting(self, hole):
        if hole.kind == "window":
            number, parts = self.window_type(hole)
            return template.SASHED, number, parts
        number, parts = self.door_type(hole)
        return template.HINGED, number, parts

    def opening(self, body, own, number, wall, bottom, hole, kind, type_number, parts):
        across = 0 if kind == template.SASHED else -wall.thickness / 2
        body.add(_kind(own, raw.OPENING), struct.pack("<IHIH", 6, 0, OPENED, 1), _kind(type_number, kind))
        body.add(struct.pack("<4d", hole.along, across, bottom + hole.sill, 0), _kind(number, raw.WALL), bytes(12))
        body.add(_materials(parts))
        body.mark()


def _node(number, members):
    def write(body):
        body.add(_kind(number, raw.NODE), struct.pack("<2I", 1, len(members)))
        for piece, end in members:
            body.add(_kind(piece, template.PIECE), bytes([end]))
        body.mark()

    return write
