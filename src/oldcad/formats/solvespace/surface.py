"""Faces for the trimmed surfaces of a solid, with the corners that the program worked out along their edges."""

import math

from oldcad.model.shapes import Colour, Fill
from oldcad.model.solids import Mesh
from oldcad.shared import geometry, triangles

NEAR = 1e-5  # in millimetres, for points that are the same
MEET = 1e-3  # for the ends of curves that follow on from each other
FINE = 1e-6  # the same, for places on a surface, which go from 0 to 1
MOST_STRIPS = 24  # of a curved surface, each way
USUAL_STRIPS = 8
TRIES = 20  # to find where a point is on a surface
START = 8  # places each way to start from


def meshes(document, pen, smooth):
    """A mesh for each colour of the solid."""
    found = {}
    for surface in document.surfaces:
        builder = found.setdefault(surface.colour, _Builder())
        _Face(surface, document.curves, builder).build()
    beside = {}
    for face, colour, points in document.triangles:
        builder = found.setdefault(colour, _Builder())
        builder.add(points, [False] * 3)
        for a, b in zip(points, points[1:] + points[:1], strict=True):
            beside.setdefault((colour, face, frozenset((builder.place(a), builder.place(b)))), []).append(None)
    for colour, builder in found.items():
        if document.triangles:
            # The sides between two triangles of one face don't show.
            inside = {pair for (of, _, pair), uses in beside.items() if of == colour and len(uses) > 1}
            builder.hidden = [
                [frozenset(pair) in inside for pair in zip(face, face[1:] + face[:1], strict=True)]
                for face in builder.faces
            ]
    return [
        Mesh(builder.points, builder.faces, pen, Fill(colour_of(colour)), smooth, builder.hidden)
        for colour, builder in found.items()
        if builder.faces
    ]


def colour_of(value):
    return Colour(rgb=(value & 255, value >> 8 & 255, value >> 16 & 255))


class _Builder:
    def __init__(self):
        self.points, self.faces, self.hidden, self.places = [], [], [], {}

    def place(self, point):
        key = tuple(round(value / NEAR) for value in point)
        if key not in self.places:
            self.places[key] = len(self.points)
            self.points.append(tuple(point))
        return self.places[key]

    def add(self, points, hidden):
        """A face, without the sides that have no length."""
        places = [self.place(point) for point in points]
        sides = [
            (place, hide)
            for place, after, hide in zip(places, places[1:] + places[:1], hidden, strict=True)
            if place != after
        ]
        if len(sides) > 2:
            self.faces.append([place for place, _ in sides])
            self.hidden.append([hide for _, hide in sides])


class _Face:
    def __init__(self, surface, curves, builder):
        self.surface, self.curves, self.builder = surface, curves, builder
        self.flat = surface.degrees == (1, 1)

    def build(self):
        loops = self.loops()
        if not loops:
            return
        if self.flat:
            self.build_flat(loops)
        else:
            self.build_curved(loops)

    def loops(self):
        """The edges of the surface, each as the points round it."""
        left = [part for part in map(self.part, self.surface.trims) if len(part) > 1]
        found = []
        while left:
            loop = left.pop(0)
            while left and math.dist(loop[0], loop[-1]) > MEET:
                # They're all in the same direction, so one starts where another ends.
                after = min(range(len(left)), key=lambda n: math.dist(left[n][0], loop[-1]))
                if math.dist(left[after][0], loop[-1]) > MEET:
                    break
                loop += left.pop(after)[1:]
            if len(loop) > 3 and math.dist(loop[0], loop[-1]) <= MEET:
                found.append(loop[:-1])
        return found

    def part(self, trim):
        """The points of a curve from one of its points to another."""
        points = self.curves.get(trim.curve) or [trim.start, trim.end]
        points = points[::-1] if trim.backwards else points
        first, last = (
            min(range(len(points)), key=lambda n: math.dist(points[n], end)) for end in (trim.start, trim.end)
        )
        if first >= last:
            return [trim.start, trim.end]
        return points[first : last + 1]

    def build_flat(self, loops):
        a, b, c = (self.surface.points[place] for place in ((0, 0), (1, 0), (0, 1)))
        facing = triangles.normal([a, b, c])
        if not facing:
            return
        plane = triangles.Plane(loops[0], facing)
        flat = [[plane.down(point) for point in loop] for loop in loops]
        known = {
            point: corner
            for ring, loop in zip(flat, loops, strict=True)
            for point, corner in zip(ring, loop, strict=True)
        }
        up = (facing[2] > 0) if math.hypot(*facing[:2]) < 1e-9 else True  # as a level plane always faces up
        # Each part that isn't a hole has its own face, with a slit to each of its holes.
        for group in _nested(flat):
            ring = geometry.join_holes(group)
            real = {frozenset(pair) for loop in group for pair in zip(loop, [*loop[1:], loop[0]], strict=True)}
            if (_turn(ring) > 0) != up:
                ring = ring[::-1]
            hidden = [frozenset(pair) not in real for pair in zip(ring, [*ring[1:], ring[0]], strict=True)]
            self.builder.add([known.get(point) or plane.up(point) for point in ring], hidden)

    def build_curved(self, loops):
        places = [[self.find(point) for point in loop] for loop in loops]
        known = {}
        for ring, loop in zip(places, loops, strict=True):
            known.update(zip(ring, loop, strict=True))
        breaks = [self.breaks([place[way] for ring in places for place in ring], way) for way in (0, 1)]
        whole = len(loops) == 1 and abs(abs(_turn(places[0])) - 1) < 1e-4
        if whole:
            pieces = [[(0, 0), (1, 0), (1, 1), (0, 1)]]
        else:
            pieces = triangles.area(places) or []
        sides = [pair for ring in places for pair in zip(ring, [*ring[1:], ring[0]], strict=True)]
        edge = set(map(frozenset, sides))

        def corner(place):
            """Where part of the surface has a corner, which is on the straight line between two of those of an edge."""
            if place not in known:
                known[place] = next(filter(None, (_between(place, *side, known) for side in sides)), None)
            return known[place] or self.at(*place)

        for low, high in zip(breaks[0], breaks[0][1:], strict=False):
            for under, over in zip(breaks[1], breaks[1][1:], strict=False):
                for piece in pieces:
                    self.cell(geometry.clip_area(list(piece), (low, under, high, over)), corner, edge, whole)

    def cell(self, corners, where, edge, whole):
        if len(corners) < 3 or abs(_turn(corners)) < FINE**2:
            return
        hidden = []
        for a, b in zip(corners, [*corners[1:], corners[0]], strict=True):
            if whole:
                shown = any(a[way] == b[way] and min(a[way], 1 - a[way]) < FINE for way in (0, 1))
            else:
                shown = frozenset((a, b)) in edge
            hidden.append(not shown)
        self.builder.add([where(corner) for corner in corners], hidden)

    def breaks(self, values, way):
        """Where to cut a surface up, which is where the curves along its edges have corners."""
        if self.surface.degrees[way] == 1:
            return [0, 1]
        found = [0]
        for value in sorted(values):
            if found[-1] + 1e-3 < value < 1 - 1e-3:
                found.append(value)
        if len(found) > MOST_STRIPS or len(found) < 2:
            found = [step / USUAL_STRIPS for step in range(USUAL_STRIPS)]
        return [*found, 1]

    # Places on the surface.

    def at(self, u, v):
        return self.slopes(u, v)[0]

    def slopes(self, u, v):
        """A point of the surface, and how fast it moves each way."""
        one, two = (_bernstein(degree, at) for degree, at in zip(self.surface.degrees, (u, v), strict=True))
        sums = [[0.0] * 4 for _ in range(3)]
        for (i, j), point in self.surface.points.items():
            weight = self.surface.weights[i, j]
            for total, pull in zip(
                sums, (one[0][i] * two[0][j], one[1][i] * two[0][j], one[0][i] * two[1][j]), strict=True
            ):
                pull *= weight
                for axis in range(3):
                    total[axis] += point[axis] * pull
                total[3] += pull
        (x, y, z, w), *ways = sums
        place = x / w, y / w, z / w
        return place, *(tuple((way[axis] - place[axis] * way[3]) / w for axis in range(3)) for way in ways)

    def find(self, point):
        """Where a point is on the surface."""
        steps = [[0, 1] if degree == 1 else [n / START for n in range(START + 1)] for degree in self.surface.degrees]
        u, v = min(((u, v) for u in steps[0] for v in steps[1]), key=lambda at: math.dist(self.at(*at), point))
        for _ in range(TRIES):
            here, across, along = self.slopes(u, v)
            off = [b - a for a, b in zip(here, point, strict=True)]
            aa, bb, ab = (sum(map(float.__mul__, a, b)) for a, b in ((across, across), (along, along), (across, along)))
            ao, bo = (sum(map(float.__mul__, way, off)) for way in (across, along))
            size = aa * bb - ab * ab
            if size <= 1e-12 * max(aa, bb, 1e-30) ** 2:
                # It doesn't move one way here, such as at the tip of a cone.
                du, dv = (ao / aa if aa > bb else 0), (bo / bb if bb >= aa and bb else 0)
            else:
                du, dv = (ao * bb - bo * ab) / size, (bo * aa - ao * ab) / size
            u, v = max(0.0, min(1.0, u + du)), max(0.0, min(1.0, v + dv))
            if abs(du) + abs(dv) < FINE / 100:
                break
        return tuple(round(value) if abs(value - round(value)) < FINE else value for value in (u, v))


def _bernstein(degree, at):
    """How much each point pulls at a place along a curve, and how fast that changes."""
    pulls = [1.0]
    before = pulls
    for _ in range(degree):
        before = pulls
        pulls = [a * (1 - at) + b * at for a, b in zip([*pulls, 0.0], [0.0, *pulls], strict=True)]
    return pulls, [degree * (b - a) for a, b in zip([*before, 0.0], [0.0, *before], strict=True)]


def _between(place, a, b, known):
    """The point for a place on a surface that's in line with two others."""
    way, off = (b[0] - a[0], b[1] - a[1]), (place[0] - a[0], place[1] - a[1])
    size = math.hypot(*way)
    if not size or abs(way[0] * off[1] - way[1] * off[0]) > FINE * size:
        return None
    part = (way[0] * off[0] + way[1] * off[1]) / size**2
    if not 0 <= part <= 1:
        return None
    return tuple(p + (q - p) * part for p, q in zip(known[a], known[b], strict=True))


def _nested(loops):
    """Groups of a loop and the holes in it, which go round the other way."""
    loops = sorted(loops, key=lambda loop: -abs(_turn(loop)))
    way = _turn(loops[0]) > 0
    groups = [[loop] for loop in loops if (_turn(loop) > 0) == way]
    for hole in loops:
        if (_turn(hole) > 0) != way:
            around = [group for group in groups if _holds(group[0], hole[0])]
            (around or groups)[-1 if around else 0].append(hole)
    return groups


def _holds(loop, point):
    x, y = point
    inside = False
    for (ax, ay), (bx, by) in zip(loop, [*loop[1:], loop[0]], strict=True):
        if (ay > y) != (by > y) and x < ax + (bx - ax) * (y - ay) / (by - ay):
            inside = not inside
    return inside


def _turn(points):
    """The area inside a line, which is less than nothing if it goes clockwise."""
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, [*points[1:], points[0]], strict=True)) / 2
