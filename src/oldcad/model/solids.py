"""Shapes with some depth, and how to turn them into flat faces."""

import math
from dataclasses import dataclass, field

from oldcad.model.shapes import Fill, Line, Pen, Shape
from oldcad.shared import curves, geometry
from oldcad.shared.hiding import normal_of

SEAM = 1e-5  # radians between two faces that are really one
SMOOTH = 0.35  # radians between two of the flat sides that stand for a curve


@dataclass
class Mesh(Shape):
    """Flat faces that share their corners. An `Area` whose points have heights does for a single face."""

    points: list
    faces: list  # the numbers of its corners, for each
    pen: Pen | None = field(default_factory=Pen)
    fill: Fill | None = None  # without one, you can see through it
    smooth: float = 0  # the pen leaves out a side where two faces turn by less than this
    hidden: list = field(default_factory=list)  # for each face, whether the pen leaves out each of its sides
    # For each face, where its corners are on the texture of the fill: from (0, 0) at the bottom left of that to (1, 1)
    # at the top right, and past those on the next copies of it. A face without them has the texture's average colour.
    on_texture: list = field(default_factory=list)

    def _along(self):
        """The way that the faces on each side of every edge look."""
        beside = {}
        for face in self.faces:
            normal = normal_of([self.points[place] for place in face]) or (0, 0, 0)
            for a, b in zip(face, [*face[1:], face[0]], strict=True):
                beside.setdefault((min(a, b), max(a, b)), []).append(normal)
        return beside

    def sides(self):
        """For each face, whether the pen draws each of its sides."""
        if self.hidden:
            return [[not left_out for left_out in face] for face in self.hidden]
        if not self.smooth:
            return [[True] * len(face) for face in self.faces]
        sharp = {edge: _turn(normals) >= self.smooth for edge, normals in self._along().items()}
        return [
            [sharp[min(a, b), max(a, b)] for a, b in zip(face, [*face[1:], face[0]], strict=True)]
            for face in self.faces
        ]

    @property
    def edges(self):
        """Each side of a face once, as two points, apart from seams in something flat."""
        seam = min(self.smooth, SEAM)
        shown = {edge: not seam or _turn(normals) >= seam for edge, normals in self._along().items()}
        if self.hidden:
            # Two faces can share a side that only one of them leaves out.
            shown = dict.fromkeys(shown, False)
            for face, sides in zip(self.faces, self.sides(), strict=True):
                for a, b, side in zip(face, [*face[1:], face[0]], sides, strict=True):
                    shown[min(a, b), max(a, b)] |= side
        return [[self.points[a], self.points[b]] for (a, b), seen in shown.items() if seen]


def _turn(normals):
    """The angle between the faces on each side of an edge, which is as big as can be if there aren't two."""
    if len(normals) != 2:
        return math.inf
    return math.acos(min(1, abs(sum(p * q for p, q in zip(*normals, strict=True)))))


@dataclass
class Extrusion(Shape):
    """An outline pushed in a straight line. A closed one gives a solid, and an open one a wall with no thickness."""

    outline: Shape
    push: tuple  # which way and how far
    pen: Pen | None = field(default_factory=Pen)
    fill: Fill | None = None

    def mesh(self, tolerance):
        points, closed = _corners(self.outline, tolerance)
        count = len(points)
        moved = [tuple(a + b for a, b in zip(point, self.push, strict=True)) for point in points]
        sides = range(count if closed else count - 1)
        faces = [[side, (side + 1) % count, (side + 1) % count + count, side + count] for side in sides]
        if closed:
            faces += [list(range(count))[::-1], list(range(count, 2 * count))]
        smooth = 0 if isinstance(self.outline, Line) else SMOOTH
        return Mesh(points + moved, faces, self.pen, self.fill, smooth, layer=self.layer)


@dataclass
class Turned(Shape):
    """An outline turned about a line, as on a lathe."""

    outline: Shape
    centre: tuple  # a point on the line
    axis: tuple  # which way the line goes
    start: float = 0
    end: float = math.tau
    step: float = 0  # the angle of each flat side, if the program makes them
    pen: Pen | None = field(default_factory=Pen)
    fill: Fill | None = None

    def mesh(self, tolerance):
        points, closed = _corners(self.outline, tolerance)
        turn = max(-math.tau, min(math.tau, self.end - self.start))
        whole = math.isclose(abs(turn), math.tau, rel_tol=1e-9)
        if self.step > 0:
            steps = min(geometry.MOST_STEPS, max(1, math.ceil(abs(turn) / self.step - 1e-9)))
        else:
            reach = max(math.dist(point, _deep(self.centre)) for point in points)
            steps = geometry.turn_steps(reach, turn, tolerance)
        steps = max(steps, 3) if whole else steps
        rings = steps if whole else steps + 1
        found = [
            turned(point, self.centre, self.axis, self.start + turn * ring / steps)
            for ring in range(rings)
            for point in points
        ]
        count = len(points)
        faces = []
        for ring in range(steps):
            here, there = ring * count, (ring + 1) % rings * count
            for side in range(count if closed else count - 1):
                after = (side + 1) % count
                faces.append([here + side, here + after, there + after, there + side])
        if closed and not whole:
            faces += [list(range(count))[::-1], list(range(steps * count, (steps + 1) * count))]
        smooth = 0 if self.step else SMOOTH
        return Mesh(found, faces, self.pen, self.fill, smooth, layer=self.layer)


SOLIDS = (Mesh, Extrusion, Turned)


def mesh(shape, tolerance):
    """The faces of anything in this module."""
    return shape if isinstance(shape, Mesh) else shape.mesh(tolerance)


def _deep(point):
    return tuple(point) if len(point) == 3 else (*point, 0)


def _corners(outline, tolerance):
    points = [_deep(point) for point in curves.flatten(outline, tolerance)]
    closed = len(points) > 2 and math.dist(points[0], points[-1]) <= tolerance
    return (points[:-1], True) if closed else (points, False)


def turned(point, centre, axis, angle):
    """A point turned about a line, anticlockwise when the line points at you."""
    size = math.hypot(*axis)
    ax, ay, az = (length / size for length in _deep(axis))
    x, y, z = (a - b for a, b in zip(_deep(point), _deep(centre), strict=True))
    cos, sin = math.cos(angle), math.sin(angle)
    along = (ax * x + ay * y + az * z) * (1 - cos)
    moved = (
        x * cos + (ay * z - az * y) * sin + ax * along,
        y * cos + (az * x - ax * z) * sin + ay * along,
        z * cos + (ax * y - ay * x) * sin + az * along,
    )
    return tuple(a + b for a, b in zip(moved, _deep(centre), strict=True))


def mirrored(mesh, point, normal):
    """The other half of something, on the far side of a flat mirror."""
    size = sum(length * length for length in normal)
    points = []
    for corner in mesh.points:
        away = 2 * sum((a - b) * c for a, b, c in zip(corner, point, normal, strict=True)) / size
        points.append(tuple(a - away * c for a, c in zip(corner, normal, strict=True)))
    # Its faces go round the other way, to still be seen from outside.
    hidden = [[*sides[-2::-1], sides[-1]] for sides in mesh.hidden]
    faces = [face[::-1] for face in mesh.faces]
    spots = [face[::-1] for face in mesh.on_texture]
    return Mesh(points, faces, mesh.pen, mesh.fill, mesh.smooth, hidden, spots, layer=mesh.layer)


@curves._moved.register
def _(shape: Mesh, place, tolerance):
    return {"points": [place.point(_deep(point)) for point in shape.points]}


@curves._moved.register
def _(shape: Extrusion, place, tolerance):
    if place.eye:
        return {"instead": curves.moved(shape.mesh(tolerance / (max(place.scale) or 1)), place, tolerance)}
    return {"outline": curves.moved(shape.outline, place, tolerance), "push": place.direction(shape.push)}


@curves._moved.register
def _(shape: Turned, place, tolerance):
    size = max(place.scale) or 1
    return {"instead": curves.moved(shape.mesh(tolerance / size), place, tolerance)}
