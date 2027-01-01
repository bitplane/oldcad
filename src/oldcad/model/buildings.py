"""Walls, rooms, storeys and roofs.

What each one is goes in its object's `trade`, and what it looks like in the object's
shapes, which are the same kinds as in any other drawing. So only something that wants
to know about buildings has to look in here. Sizes are in the drawing's units, and
angles in radians.
"""

import itertools
import math
from dataclasses import dataclass, field, replace

from oldcad.model.drawing import Object
from oldcad.model.shapes import Fill, Line, Pen, Place, Text
from oldcad.model.solids import SEAM, Mesh


@dataclass(frozen=True)
class Swing:
    """Which way the leaves of a door go. Left, right and the ends are those of its wall, seen from the wall's start."""

    right: bool  # the side of the wall that it opens to
    hinges: tuple = ()  # for each leaf, whether it's at the far end of the doorway. Empty if it has none, or nobody knows
    opened: float | None = None  # how far it's open, in radians, if that's known

    @property
    def reversed(self):
        """The same one, for a wall that goes the other way."""
        return replace(self, right=not self.right, hinges=tuple(sorted(not far for far in self.hinges)))


@dataclass
class Opening:
    """A door, a window or only a hole."""

    kind: str
    along: float  # how far its nearer side is from the start of the wall
    width: float
    height: float
    sill: float = 0  # how far it is above the bottom of the wall
    opens: str = ""  # "hinged", "sliding", "folding" or "garage" for a door, if it's known
    swing: Swing | None = None  # of a door that comes out of its wall, if it's known. A garage's has no hinges


@dataclass
class Wall:
    """A straight wall, with half its thickness on each side of a line."""

    start: tuple
    end: tuple
    thickness: float
    height: float
    openings: list = field(default_factory=list)

    @property
    def length(self):
        return math.dist(self.start, self.end)

    @property
    def reversed(self):
        """The same wall from its other end. Everything in it stays where it is."""
        holes = [
            replace(hole, along=self.length - hole.along - hole.width, swing=hole.swing and hole.swing.reversed)
            for hole in self.openings
        ]
        return replace(self, start=self.end, end=self.start, openings=holes)

    def moved(self, place):
        """The wall where a place puts it, which can be turned, mirrored or another size, but has to be level."""
        if not place.level or not place.even or place.eye or place.z[0] or place.z[1] or place.z[2] <= 0:
            raise ValueError("a wall stays upright, and as thick for its length as it was")
        size, high = place.scale[0], place.z[2]
        holes = []
        for hole in self.openings:
            swing = hole.swing
            if swing and place.mirrored:
                swing = replace(swing, right=not swing.right)
            sizes = {"along": hole.along * size, "width": hole.width * size}
            holes.append(replace(hole, **sizes, height=hole.height * high, sill=hole.sill * high, swing=swing))
        start, end = place.point(self.start), place.point(self.end)
        return replace(
            self, start=start, end=end, thickness=self.thickness * size, height=self.height * high, openings=holes
        )


@dataclass
class Room:
    name: str
    outline: list

    @property
    def area(self):
        sides = zip(self.outline, [*self.outline[1:], self.outline[0]], strict=True)
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in sides)) / 2


@dataclass
class Storey:
    name: str
    level: float  # of its floor
    height: float


@dataclass
class Roof:
    """A roof over a rectangle, whose ridge goes along its length."""

    kind: str  # "flat", "lean-to", "gable" or "hip"
    corner: tuple
    length: float
    width: float
    pitch: float = 0
    angle: float = 0  # of its length
    level: float = 0  # of its eaves

    @property
    def rise(self):
        across = {"flat": 0, "lean-to": self.width}.get(self.kind, self.width / 2)
        return across * math.tan(self.pitch)


def wall(number, trade, pen=None, fill=None, **fields):
    """An object for a wall, which is solid apart from its openings."""
    length = trade.length
    if not length:
        raise ValueError("a wall needs two different ends")
    holes = [
        (
            max(0, hole.along),
            min(length, hole.along + hole.width),
            hole.sill,
            min(trade.height, hole.sill + hole.height),
        )
        for hole in trade.openings
    ]
    across = sorted({0, length, *(x for left, right, _, _ in holes for x in (left, right) if 0 <= x <= length)})
    up = sorted({0, trade.height, *(z for *_, low, high in holes for z in (low, high) if 0 <= z <= trade.height)})
    solid = {
        (i, j)
        for i, (left, right) in enumerate(itertools.pairwise(across))
        for j, (low, high) in enumerate(itertools.pairwise(up))
        if not any(a <= left and right <= b and c <= low and high <= d for a, b, c, d in holes)
    }
    place = Place.at(trade.start, angle=math.atan2(trade.end[1] - trade.start[1], trade.end[0] - trade.start[0]))
    points, numbers, faces = [], {}, []

    def face(*corners):
        for corner in corners:
            if corner not in numbers:
                i, side, j = corner
                numbers[corner] = len(points)
                points.append(place.point((across[i], (side - 0.5) * trade.thickness, up[j])))
        faces.append([numbers[corner] for corner in corners])

    for i, j in sorted(solid):
        face((i, 0, j), (i + 1, 0, j), (i + 1, 0, j + 1), (i, 0, j + 1))
        face((i, 1, j), (i, 1, j + 1), (i + 1, 1, j + 1), (i + 1, 1, j))
        # The other sides only show where there's nothing beside them.
        if (i - 1, j) not in solid:
            face((i, 0, j), (i, 0, j + 1), (i, 1, j + 1), (i, 1, j))
        if (i + 1, j) not in solid:
            face((i + 1, 0, j), (i + 1, 1, j), (i + 1, 1, j + 1), (i + 1, 0, j + 1))
        if (i, j - 1) not in solid:
            face((i, 0, j), (i, 1, j), (i + 1, 1, j), (i + 1, 0, j))
        if (i, j + 1) not in solid:
            face((i, 0, j + 1), (i + 1, 0, j + 1), (i + 1, 1, j + 1), (i, 1, j + 1))
    return Object(number, "wall", shapes=[Mesh(points, faces, pen or Pen(), fill, SEAM)], trade=trade, **fields)


def room(number, trade, text_height, pen=None, **fields):
    """An object for a room, which is its outline with its name in the middle."""
    xs, ys = [point[0] for point in trade.outline], [point[1] for point in trade.outline]
    middle = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2 - text_height / 2
    shapes = [Line(list(trade.outline), pen or Pen(), True)]
    if trade.name:
        shapes.append(Text(middle, trade.name, "", text_height, text_height, align="centre", pen=pen or Pen()))
    return Object(number, "room", shapes=shapes, name=trade.name, trade=trade, **fields)


def storey(number, trade, children, **fields):
    """An object with everything on one floor in it, whose heights are from that floor."""
    place = Place((0, 0, trade.level))
    return Object(number, "storey", name=trade.name, children=list(children), place=place, trade=trade, **fields)


def roof(number, trade, pen=None, fill=None, **fields):
    """An object for a roof. A flat one is a single face, and the others are closed underneath."""
    long, wide, rise = trade.length, trade.width, trade.rise
    corners = [(0, 0, 0), (long, 0, 0), (long, wide, 0), (0, wide, 0)]
    if trade.kind == "flat":
        faces = [[0, 1, 2, 3]]
    elif trade.kind == "lean-to":
        corners += [(long, wide, rise), (0, wide, rise)]
        faces = [[3, 2, 1, 0], [0, 1, 4, 5], [2, 3, 5, 4], [1, 2, 4], [3, 0, 5]]
    elif trade.kind in ("gable", "hip"):
        # All four sides of a hip roof have the same slope, so its ridge is shorter by the width.
        inset = wide / 2 if trade.kind == "hip" else 0
        if inset > long / 2:
            raise ValueError("the ridge of a hip roof goes along its longer side")
        if inset == long / 2:
            corners.append((inset, wide / 2, rise))
            faces = [[3, 2, 1, 0], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
        else:
            corners += [(inset, wide / 2, rise), (long - inset, wide / 2, rise)]
            faces = [[3, 2, 1, 0], [0, 1, 5, 4], [2, 3, 4, 5], [1, 2, 5], [3, 0, 4]]
    else:
        raise ValueError(f"there's no {trade.kind} roof")
    place = Place.at((*trade.corner[:2], trade.level), angle=trade.angle)
    shape = Mesh([place.point(corner) for corner in corners], faces, pen or Pen(), fill or Fill())
    return Object(number, "roof", shapes=[shape], trade=trade, **fields)
