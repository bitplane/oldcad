"""The walls of any drawing, with their doors and windows, and how they meet each other."""

import itertools
import math
from dataclasses import dataclass, field, replace

from oldcad.model.buildings import Wall
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Place
from oldcad.model.solids import Mesh
from oldcad.shared import curves
from oldcad.shared.extent import edges

USUAL_HEIGHT, USUAL_DOOR, USUAL_WINDOW, USUAL_SILL = 2438.4, 2050, 1219.2, 800  # millimetres, if a drawing has none
CLOSE = 2  # millimetres between the ends of two walls that meet
SHARPEST = math.sin(math.radians(10))  # of a corner that the sides of two walls are made to meet at
THINNEST, THICKEST = 1, 4000
FITTINGS = "door", "window"
NO_HEIGHT = "building-changed: Walls, doors and windows without a height got the program's usual one"


def joined(walls, close):
    """The same walls, where the ones that touch end on the middles of each other, which is how most programs keep them.

    `walls` has them by any name, and `close` is how far apart two that meet can be.
    """
    found = {}
    for name, wall in walls.items():
        ends = []
        for end, other_end in ((wall.start, wall.end), (wall.end, wall.start)):
            way = [(a - b) / wall.length for a, b in zip(end[:2], other_end[:2], strict=True)]
            places = []
            for other in walls.values():
                across = [(b - a) / other.length for a, b in zip(other.start[:2], other.end[:2], strict=True)]
                turn = way[0] * across[1] - way[1] * across[0]
                if other is wall or abs(turn) < 0.1:
                    continue
                gap = [a - b for a, b in zip(other.start[:2], end[:2], strict=True)]
                out = (gap[0] * across[1] - gap[1] * across[0]) / turn
                along = (gap[0] * way[1] - gap[1] * way[0]) / turn
                room = wall.thickness / 2 / abs(turn) + close
                if abs(out) <= other.thickness / 2 / abs(turn) + close and -room <= along <= other.length + room:
                    places.append((abs(out), (end[0] + way[0] * out, end[1] + way[1] * out)))
            ends.append(min(places)[1] if places else end[:2])
        before = (ends[0][0] - wall.start[0]) * (wall.end[0] - wall.start[0])
        before += (ends[0][1] - wall.start[1]) * (wall.end[1] - wall.start[1])
        holes = [replace(hole, along=hole.along - before / wall.length) for hole in wall.openings]
        found[name] = replace(wall, start=ends[0], end=ends[1], openings=holes)
    return found


@dataclass
class Planned:
    """A wall that's going to be in the plan, in millimetres."""

    wall: Wall
    level: float  # of its bottom
    colour: tuple | None
    layer: int | None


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
        if item.id in found or not isinstance(wall, Wall):
            continue
        move = seen.place.origin if seen.place else (0, 0, 0)
        if seen.place and replace(seen.place, origin=(0, 0, 0)) != Place():
            continue
        if not wall.length * size > CLOSE or not THINNEST <= wall.thickness * size <= THICKEST:
            continue
        found[item.id] = _planned(original, item, seen.layer, wall, size, move, note)
    walls = joined({name: planned.wall for name, planned in found.items()}, CLOSE)
    found = {name: replace(planned, wall=walls[name]) for name, planned in found.items() if walls[name].length > CLOSE}
    taken = {name for name, (word, points) in signs.items() if _is_in(word, points, size, found.values())}
    return found, taken


def _planned(original, item, layer, wall, size, move, note):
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
    start, end = (
        tuple((value + more) * size for value, more in zip(point[:2], move, strict=False))
        for point in (wall.start, wall.end)
    )
    return Planned(
        Wall(start, end, wall.thickness * size, height, holes),
        (bottom + (*move, 0)[2]) * size,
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


@dataclass
class Piece:
    """A part of a wall between two places where others meet it."""

    wall: object  # its name
    ends: tuple  # how far along the wall
    nodes: list
    number: int = 0
    sides: list = field(default_factory=lambda: [None, None])  # at each end, as it's stored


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


def outlines_of(walls):
    """The four corners of each wall, where its sides meet those of the walls at its ends. The wall is on the left."""
    found = {}
    for piece in pieces_of(walls)[0]:
        found.setdefault(piece.wall, []).append(piece)
    for name, pieces in found.items():
        wall, first, last = walls[name], pieces[0].sides[0], pieces[-1].sides[1]
        x, y = ((b - a) / wall.length for a, b in zip(wall.start, wall.end, strict=True))
        half = wall.thickness / 2
        corners = (first[1], -half), (last[0], -half), (last[1], half), (first[0], half)
        found[name] = [
            (wall.start[0] + x * along - y * off, wall.start[1] + y * along + x * off) for along, off in corners
        ]
    return found
