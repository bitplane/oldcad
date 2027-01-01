"""Where the two faces of each wall start and end, which depends on the walls that it meets."""

import itertools
import math
from dataclasses import dataclass, field

LEFT, RIGHT = 1, -1
CLOSE = 1e-6
NEAR = 24  # inches from a corner that the faces of walls that meet there can cross
STRAIGHT = 1e-4  # how near to going the same way two walls are, for their faces not to cross


@dataclass
class Run:
    """A wall, or one of the straight parts of a bay window."""

    start: tuple
    way: tuple  # a step of 1 along it
    long: float
    half: float  # of its thickness
    gaps: dict = field(default_factory=lambda: {LEFT: [], RIGHT: []})  # where something else joins each face
    ends: dict = field(default_factory=dict)  # for each face, how far along it starts and stops
    caps: list = field(default_factory=list)  # lines across it where it ends
    look: int = 0  # other walls stop at the ones with 0, and the rest only join the ones that are like them
    shift: float = 0  # how far its middle has been moved to the left

    def __post_init__(self):
        self.ends = self.ends or {LEFT: [0, self.long], RIGHT: [0, self.long]}

    def at(self, along, across=0):
        (x, y), (a, b) = self.start, self.way
        return x + along * a - across * b, y + along * b + across * a

    def along(self, point):
        return (point[0] - self.start[0]) * self.way[0] + (point[1] - self.start[1]) * self.way[1]

    def face(self, side, along):
        return self.at(along, side * self.half)

    def crossing(self, side, other, other_side):
        """How far along one of its faces the line of another's is, or None if they go the same way."""
        (a, b), (c, d) = self.way, other.way
        turn = a * d - b * c
        if abs(turn) < STRAIGHT:
            return None
        x, y = self.face(side, 0)
        u, v = other.face(other_side, 0)
        return ((u - x) * d - (v - y) * c) / turn

    def faces(self, holes=()):
        """The lines of both faces, without the gaps and some other holes that go right through."""
        lines = []
        for side in (LEFT, RIGHT):
            reached, last = self.ends[side]
            for start, end in sorted([*self.gaps[side], *holes]):
                if min(start, last) > reached + CLOSE:
                    lines.append([self.face(side, reached), self.face(side, min(start, last))])
                reached = max(reached, end)
            if last > reached + CLOSE:
                lines.append([self.face(side, reached), self.face(side, last)])
        return lines


@dataclass
class _Ray:
    """A wall, seen from a corner that it starts from, ends at or goes through."""

    run: Run
    forward: bool
    here: float  # how far along the wall the corner is
    through: bool

    @property
    def angle(self):
        a, b = self.run.way
        return math.atan2(b, a) if self.forward else math.atan2(-b, -a)

    def side(self, side):
        return side if self.forward else -side


def go_round(run, parts):
    """Make the faces of a wall go along the parts of a bay window that's in it."""
    line = [run, *parts, run]
    for side in (LEFT, RIGHT):
        edges = [one.crossing(side, other, side) for one, other in itertools.pairwise(line)]
        backs = [other.crossing(side, one, side) for one, other in itertools.pairwise(line)]
        if edges[0] is None or backs[-1] is None:
            return False
        run.gaps[side].append((edges[0], backs[-1]))
        for part, start, end in zip(parts, backs, edges[1:], strict=False):
            part.ends[side] = [0 if start is None else start, part.long if end is None else end]
    return True


def join(corners):
    """Work out the faces of walls, from lists of (run, how far along it) for each corner that any of them have."""
    for meeting in corners:
        rays = []
        for run, here in meeting:
            starts, ends = here < CLOSE, here > run.long - CLOSE
            if not ends:
                rays.append(_Ray(run, True, here, not starts))
            if not starts:
                rays.append(_Ray(run, False, here, not ends))
        solid = [ray for ray in rays if not ray.run.look]
        for ray in rays if solid else ():
            if ray.run.look and not ray.through:
                _stop(ray, solid)
        looks = {ray.run.look for ray in rays}
        for alike in [solid] if solid else [[ray for ray in rays if ray.run.look == look] for look in looks]:
            _join(alike)


def _join(rays):
    """Make the faces of some walls that meet stop where they cross."""
    if len(rays) == 1:
        _cap(rays[0])
        return
    rays.sort(key=lambda ray: ray.angle)
    cuts = []
    for one, other in zip(rays, [*rays[1:], *rays[:1]], strict=True):
        if one.run is other.run and one.through:
            continue
        left, right = one.side(LEFT), other.side(RIGHT)
        first, second = one.run.crossing(left, other.run, right), other.run.crossing(right, one.run, left)
        if first is None:
            first, second = one.here, other.here
            step = [one.run.face(left, first), other.run.face(right, second)]
            if math.dist(*step) > CLOSE:
                one.run.caps.append(step)
        cuts += [(one, left, first), (other, right, second)]
    for run in {id(ray.run): ray.run for ray in rays}.values():
        for side in (LEFT, RIGHT):
            mine = [(ray, cut) for ray, its, cut in cuts if ray.run is run and its == side]
            if any(ray.through for ray, _ in mine):
                places = [cut for _, cut in mine]
                run.gaps[side].append((min(places), max(places)))
            else:
                for ray, cut in mine:
                    run.ends[side][0 if ray.forward else 1] = cut


def _cap(ray):
    ray.run.caps.append([ray.run.face(RIGHT, ray.here), ray.run.face(LEFT, ray.here)])


def _stop(ray, others):
    """End both faces of a wall that isn't really there at the nearest face of the ones that are."""
    way, end = (1, 0) if ray.forward else (-1, 1)
    for side in (LEFT, RIGHT):
        cuts = [ray.run.crossing(side, other.run, its) for other in others for its in (LEFT, RIGHT)]
        cuts = [cut for cut in cuts if cut is not None and (cut - ray.here) * way < NEAR]
        if cuts:
            ray.run.ends[side][end] = max(cuts, key=lambda cut: cut * way)
