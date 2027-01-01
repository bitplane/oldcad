"""The faces of roofs and dormers, which aren't in the file, worked out from their settings. Everything is in centimetres.

The file gives the height of the boards on the rafters at the edge of each side, and wherever its slope changes. The
faces are those boards, without the tiles on them.
"""

import math
from dataclasses import dataclass, field
from itertools import pairwise

from oldcad.formats.arcon.document import ROOF, Damaged
from oldcad.formats.arcon.planes import area, cut, height, is_inside, less, lowest, rising, unit

SIDES = 1236  # from the text that the settings start with
SIDE, EACH = 208, 152  # bytes for a side, and for each further slope that it has
UPRIGHT = 89.9  # degrees
MOST_SLOPES = 50
MOST_CORNERS = 12  # of an outline that isn't convex
DEPTH = 24  # of a dormer's rafters
ARCH = 12  # flat parts that stand for the round roof of a dormer
FLAT, PITCHED, TRIANGULAR, TRAPEZIUM, HIPPED, BARREL, BAT, TERRACE = range(1, 9)
DORMERS = {
    FLAT: "flat",
    PITCHED: "pitched",
    TRIANGULAR: "triangular",
    TRAPEZIUM: "trapezium",
    HIPPED: "hipped",
    BARREL: "barrel",
    BAT: "bat",
    TERRACE: "terrace",
}


@dataclass
class Side:
    start: tuple
    overhang: float
    slopes: list  # pairs of a pitch in degrees, and the height that it starts at


@dataclass
class Roof:
    sides: list
    edge: list = field(default_factory=list)  # with the overhang
    faces: list = field(default_factory=list)  # pairs of an outline and its slope

    def slope_at(self, point):
        for outline, slope in self.faces:
            if is_inside(point, outline):
                return slope
        return None


def sides_of(settings, count):
    """The sides of a roof, whose corners are in centimetres."""
    if settings.data[: len(ROOF)] != ROOF:
        raise Damaged("The settings of an older roof aren't known")
    place, sides = SIDES, []
    for _ in range(count):
        slopes = settings.number(place + 8)
        if not 1 <= slopes <= MOST_SLOPES:
            raise Damaged("A roof isn't as expected")
        start = settings.setting(place + 16), settings.setting(place + 24)
        each = [
            (settings.setting(at), settings.setting(at + 8))
            for at in range(place + 104, place + 104 + EACH * slopes, EACH)
        ]
        sides.append(Side(start, settings.setting(place), each))
        place += SIDE + EACH * (slopes - 1)
    return sides


def roof(sides, level):
    """The faces of a roof on a storey whose floor is at a level."""
    corners = [side.start for side in sides]
    if len({tuple(round(value, 2) for value in corner) for corner in corners}) != len(corners) or len(corners) < 3:
        raise Damaged("A roof has two corners in one place")
    if area(corners) < 0:
        # Each side goes from its own corner to the next one's, so the corners move along when they're turned round.
        corners = [*corners[1:], corners[0]][::-1]
        sides = [Side(start, side.overhang, side.slopes) for start, side in zip(corners, sides[::-1], strict=True)]
    lines, slopes = [], []
    for side, end in zip(sides, [*corners[1:], corners[0]], strict=True):
        x, y = unit(side.start, end)
        way = -y, x
        edge = tuple(a - b * side.overhang for a, b in zip(side.start, way, strict=True))
        lines.append((edge, (x, y), way))
        own, across = [], 0
        for index, (pitch, start_height) in enumerate(side.slopes):
            if not 0 <= pitch < UPRIGHT:
                break
            steepness = math.tan(math.radians(pitch))
            line = tuple(a + b * across for a, b in zip(edge, way, strict=True))
            own.append(rising(line, way, start_height + level, steepness))
            if index + 1 < len(side.slopes) and steepness:
                across += (side.slopes[index + 1][1] - start_height) / steepness
        slopes.append(own)
    edge = _edge(lines)
    result = Roof(sides, edge)
    flat = [slope for own in slopes for slope in own]
    if not flat:
        raise Damaged("A roof has no slopes")
    turns = [_cross(a, b) for (_, a, _), (_, b, _) in pairwise([lines[-1], *lines])]
    if all(turn > -1e-6 for turn in turns):
        result.faces = list(lowest(edge, flat))
    elif len(lines) <= MOST_CORNERS:
        result.faces = _bent(edge, lines, slopes, turns)
    return result


def _cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def _edge(lines):
    """Where the edge of each side meets the next one's."""
    points = []
    for (one, way, _), (other, next_way, _) in pairwise([lines[-1], *lines]):
        turn = _cross(way, next_way)
        if abs(turn) < 1e-6:
            points.append(other)
            continue
        along = _cross(tuple(b - a for a, b in zip(one, other, strict=True)), next_way) / turn
        points.append(tuple(a + b * along for a, b in zip(one, way, strict=True)))
    return points


def _bent(edge, lines, slopes, turns):
    """The faces over an outline with a corner that goes in, where a side only counts as far as the valley beside it.

    The area is cut along every line where two slopes could meet, and each of the pieces is under one of them.
    """
    limits = []
    for index, (_, way, _) in enumerate(lines):
        after = (index + 1) % len(lines)
        mine = []
        for place, turn, other, outward in ((index, turns[index], index - 1, -1), (after, turns[after], after, 1)):
            x, y = (way[0] * outward, way[1] * outward)
            if turn < -1e-6 and slopes[other] and slopes[index]:
                # The valley, which the side reaches across to.
                valley = less(slopes[other][0], slopes[index][0])
                behind = height(valley, tuple(a - 10 * b for a, b in zip(edge[place], (x, y), strict=True)))
                mine.append(valley if behind > 0 else tuple(-value for value in valley))
            else:
                mine.append((-x, -y, x * edge[place][0] + y * edge[place][1]))
        limits.append(mine)
    every = [(slope, limits[index]) for index, own in enumerate(slopes) for slope in own]
    cuts = [limit for mine in limits for limit in mine]
    cuts += [less(a, b) for i, (a, _) in enumerate(every) for b, _ in every[:i]]
    pieces = _convex(edge, lines)
    seen = set()
    for line in cuts:
        size = math.hypot(*line[:2])
        if size < 1e-9:
            continue
        line = tuple(value / size for value in line)
        line = line if line > (0, 0, 0) else tuple(-value for value in line)
        name = tuple(round(value, 4) for value in line)
        if name in seen:
            continue
        seen.add(name)
        away = tuple(-value for value in line)
        pieces = [part for piece in pieces for part in (cut(piece, line), cut(piece, away)) if part]
    faces = []
    for piece in pieces:
        middle = tuple(sum(values) / len(piece) for values in zip(*piece, strict=True))
        over = [slope for slope, mine in every if all(height(limit, middle) > -1e-6 for limit in mine)]
        over = over or [slope for slope, _ in every]
        faces.append((piece, min(over, key=lambda slope: height(slope, middle))))
    return faces


def _convex(edge, lines):
    """An outline cut along all its sides, so that no piece has a corner that goes in."""
    box = [min(x for x, _ in edge), min(y for _, y in edge), max(x for x, _ in edge), max(y for _, y in edge)]
    pieces = [[(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])]]
    for point, _, way in lines:
        line = *way, -way[0] * point[0] - way[1] * point[1]
        away = tuple(-value for value in line)
        pieces = [part for piece in pieces for part in (cut(piece, line), cut(piece, away)) if part]
    return [
        piece
        for piece in pieces
        if is_inside(tuple(sum(values) / len(piece) for values in zip(*piece, strict=True)), edge)
    ]


@dataclass
class Dormer:
    kind: str
    corners: list  # the two ends of its front
    way: tuple  # into the roof
    wall: float  # how thick its walls are
    faces: list = field(default_factory=list)
    body: list = field(default_factory=list)  # the same without the overhang, for the walls
    under: tuple = ()  # the slope of the roof that it stands on
    plan: list = field(default_factory=list)  # round its walls


def dormer(record, main, level):
    """A dormer on the slope of a roof that its front is on."""
    settings = record.part(160)
    kind = settings.number(14)
    if kind not in DORMERS:
        raise Damaged("A dormer is of a kind that isn't known")
    start, end = (tuple(value * 100 for value in point) for point in record.points(28, 2))
    width = settings.setting(310)
    middle = tuple((a + b) / 2 for a, b in zip(start, end, strict=True))
    under = main.slope_at(middle) if main else None
    if under is None or not math.hypot(*under[:2]) or width <= 0:
        raise Damaged("A dormer isn't on a slope")
    size = math.hypot(*under[:2])
    way = under[0] / size, under[1] / size
    along = way[1], -way[0]
    end = tuple(a + b * width for a, b in zip(start, along, strict=True))
    found = Dormer(DORMERS[kind], [start, end], way, settings.setting(206), under=under)
    if kind in (BAT, TERRACE):
        return found
    front, sides = settings.setting(190), [settings.setting(326), settings.setting(334)]
    slopes = _dormer_slopes(kind, settings, found, level, front, sides)
    for name, out, left, right in (("faces", front, *sides), ("body", 0, 0, 0)):
        box = _strip(start, along, way, width, out, left, right, main.edge)
        setattr(found, name, [part for part in _over(box, slopes, under) if part[0]])
    if kind in (FLAT, PITCHED, HIPPED, BARREL):
        found.plan = _round_walls(start, along, way, width, found.wall, slopes, under)
    else:
        found.plan = [start, end]
    return found


def _round_walls(start, along, way, width, wall, slopes, under):
    """The front and the two sides of a dormer, each of them going back to where the roofs meet."""

    def at(across, deep):
        return tuple(a + b * across + c * deep for a, b, c in zip(start, along, way, strict=True))

    def back(across):
        place, far = at(across, 0), []
        for slope in slopes:
            rise = (
                height(under, at(across, 1))
                - height(under, place)
                - height(slope, at(across, 1))
                + height(slope, place)
            )
            if rise > 1e-6:
                far.append((height(slope, place) - height(under, place)) / rise)
        return at(across, max(wall, min(far, default=wall)))

    inner = width - wall
    return [at(0, 0), at(width, 0), back(width), back(inner), at(inner, wall), at(wall, wall), back(wall), back(0)]


def _over(outline, slopes, under):
    for part, slope in lowest(outline, slopes):
        yield cut(part, less(slope, under)), slope


def _strip(start, along, way, width, out, left, right, edge):
    """The area behind the front of a dormer, as far as the roof goes."""
    far = max(math.dist(start, point) for point in edge)

    def at(across, deep):
        return tuple(a + b * across + c * deep for a, b, c in zip(start, along, way, strict=True))

    return [at(-left, -out), at(width + right, -out), at(width + right, far), at(-left, far)]


def _dormer_slopes(kind, settings, found, level, front, sides):
    (start, end), way = found.corners, found.way
    along = way[1], -way[0]
    other = -along[0], -along[1]
    pitch = [settings.setting(place) for place in (166, 342, 350)]
    if not all(0 <= angle < UPRIGHT for angle in pitch[1:]):
        raise Damaged("A dormer is too steep")
    lean, *steep = (math.tan(math.radians(min(angle, 85))) for angle in pitch)
    eaves = [settings.setting(place) + level for place in (358, 366)]
    foot = height(found.under, start)
    if kind in (FLAT, TRAPEZIUM):
        top = settings.setting(174) + level + DEPTH / math.cos(math.radians(min(pitch[0], 85)))
        slopes = [rising(start, way, top, lean)]
    else:
        slopes = []
    if kind in (TRIANGULAR, TRAPEZIUM):
        slopes += [rising(start, along, foot, steep[0]), rising(end, other, foot, steep[1])]
    if kind in (PITCHED, HIPPED):
        edges = (start, along), (end, other)
        for (line, into), low, out, steepness in zip(edges, eaves, sides, steep, strict=True):
            slopes.append(rising(line, into, low + out * steepness, steepness))
    if kind == HIPPED:
        slopes.append(rising(start, way, settings.setting(182) + level + front * lean, lean))
    if kind == BARREL:
        slopes += _arched(start, along, math.dist(start, end), sides, eaves[0], settings.setting(382))
    return slopes


def _arched(start, along, width, sides, low, rise):
    """The flat parts of a round roof, which goes down to its eaves at the end of its overhang."""
    half = width / 2 + sides[0]
    if rise <= 0 or half <= 0:
        raise Damaged("A round dormer has no height")
    radius = (half * half + rise * rise) / (2 * rise)
    turn = math.asin(min(1, half / radius)) if rise <= half else math.pi / 2
    points = []
    for step in range(ARCH + 1):
        angle = -turn + 2 * turn * step / ARCH
        points.append((half + radius * math.sin(angle), low + rise - radius + radius * math.cos(angle)))
    slopes = []
    for (left, one), (right, other) in pairwise(points):
        line = tuple(a + b * (left - sides[0]) for a, b in zip(start, along, strict=True))
        slopes.append(rising(line, along, one, (other - one) / (right - left)))
    return slopes
