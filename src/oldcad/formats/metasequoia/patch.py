"""The curved surfaces that the program makes from an object with four cornered faces.

Each face is a cubic B-spline patch, with the corners of the faces beside it as the other points that pull on it. Where
four faces meet there's one for each place around it. Anywhere else there are too few or too many, and the program uses
something between two of them, which changes from one edge to the next. What's here was worked out from
what the program makes of some cages when one corner is moved.
"""

from itertools import product

PULLED_IN = 1  # the type of patch that doesn't reach its open edges


def surface(points, faces, segments, kind):
    """The points and faces of the surface. Faces without four corners have none in the program either."""
    return _Surface(points, faces, segments, kind).run()


class _Surface:
    def __init__(self, points, faces, segments, kind):
        self.points, self.segments, self.pulled = points, segments, kind == PULLED_IN
        self.faces = [face for face in faces if len(set(face[0])) == 4 == len(face[0])]
        self.beside = {}
        for number, (corners, *_) in enumerate(self.faces):
            for side in range(4):
                self.beside.setdefault(frozenset((corners[side], corners[side - 1])), []).append(number)
        self.sums, self.places = {}, {}

    def run(self):
        steps, made = range(self.segments + 1), []
        rows = [_weights(step / self.segments) for step in steps]
        for number, (corners, look, spots) in enumerate(self.faces):
            pulls = [self.corner(number, side) for side in range(4)]
            keys = {}
            for i, j in product(steps, steps):
                keys[i, j] = self.key(number, corners, i, j)
                self.add(keys[i, j], self.point(corners, pulls, rows[i], rows[j], i / steps[-1], j / steps[-1]))
            for j, i in product(steps[:-1], steps[:-1]):
                square = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)
                places = [_between(spots, *(step / self.segments for step in at)) for at in square] if spots else []
                made.append(([keys[at] for at in square], look, places))
        return [tuple(value / count for value in total) for *total, count in self.sums.values()], made

    def key(self, number, corners, i, j):
        """The number of a point, which faces share along their edges."""
        last = self.segments
        a, b, c, d = corners
        if i in (0, last) and j in (0, last):
            key = {(0, 0): a, (last, 0): b, (last, last): c, (0, last): d}[i, j]
        elif i in (0, last) or j in (0, last):
            start, end, at = (a, b, i) if j == 0 else (d, c, i) if j == last else (a, d, j) if i == 0 else (b, c, j)
            key = (start, end, at) if start < end else (end, start, last - at)
        else:
            key = "inside", number, i, j
        return self.places.setdefault(key, len(self.places))

    def add(self, place, point):
        x, y, z, count = self.sums.get(place, (0, 0, 0, 0))
        self.sums[place] = x + point[0], y + point[1], z + point[2], count + 1

    def point(self, corners, pulls, across, along, u, v):
        """A point of a patch, where each corner has its quarter of the sixteen points that pull on it."""
        total = [0, 0, 0]
        for side, (here, pull) in enumerate(zip(corners, pulls, strict=True)):
            # How far it is from this corner to the next one, and to the one before.
            out, in_ = ((u, v), (v, 1 - u), (1 - u, 1 - v), (1 - v, u))[side]
            first = (across, along, across[::-1], along[::-1])[side]
            second = (along, across[::-1], along[::-1], across)[side]
            self.pull(total, self.points[here], first[1] * second[1])
            like = (1 + _nearer(out, in_)) / 2
            over, back, beyond = pull
            for (near, far), weight, share in (
                (over, first[1] * second[0], like),
                (back, first[0] * second[1], 1 - like),
                (beyond, first[0] * second[0], 1),
            ):
                self.pull(total, near, weight * share)
                self.pull(total, far, weight * (1 - share))
        return total

    @staticmethod
    def pull(total, point, weight):
        for axis in range(3):
            total[axis] += point[axis] * weight

    def corner(self, number, side):
        """The three points outside a corner of a face: over the edge after it, over the one before it, and beyond both.

        There are two of each, for the edge that it's over or behind and for the other edge.
        """
        corners = self.faces[number][0]
        points = self.points
        here, after, before = corners[side], corners[(side + 1) % 4], corners[side - 1]
        one, closed = self.around(number, here, after)
        two, _ = self.around(number, here, before)
        at, next_, last = points[here], points[after], points[before]
        if not closed:
            over = points[one[0][0]] if one else self.past(at, last)
            back = points[two[0][0]] if two else self.past(at, next_)
            if one and two:
                beyond = _sum((over, 1), (back, 1), (at, -1))
            elif one or two:
                (_, far), side = (one or two)[0], over if one else back
                beyond = self.past(side, points[far])
            else:
                beyond = at if self.pulled else _sum((at, 3), (next_, -1), (last, -1))
            return [(point, point) for point in (over, back, beyond)]
        count = len(one) + 1
        over, back = points[one[0][0]], points[two[0][0]]
        if count == 4:
            return [(point, point) for point in (over, back, points[one[1][1]])]
        if count < 4:
            return [
                (over, _sum((over, 1 / 3), (next_, 2 / 3))),
                (back, _sum((back, 1 / 3), (last, 2 / 3))),
                (_mean(over, next_, last),) * 2,
            ]
        left, right = points[one[1][1]], points[two[1][1]]  # the corners opposite this one in the faces after the next
        return [(over, left), (back, right), (_mean(left, right),) * 2]

    def past(self, at, inside):
        """A point over an open edge."""
        return at if self.pulled else _sum((at, 2), (inside, -1))

    def around(self, number, here, edge):
        """The next corner and the far one of each face round a corner, starting over an edge, and if it's closed."""
        found, face = [], number
        while len(found) < len(self.faces):
            others = [other for other in self.beside[frozenset((here, edge))] if other != face]
            if not others:
                return found, False
            face = others[0]
            if face == number:
                return found, True
            corners = self.faces[face][0]
            at = corners.index(here)
            edge = next(corner for corner in (corners[at - 1], corners[(at + 1) % 4]) if corner != edge)
            found.append((edge, corners[(at + 2) % 4]))
        return found, False


def _between(spots, u, v):
    """Where a point of a patch is on its texture, from where its corners are."""
    a, b, c, d = ((1 - u) * (1 - v), u * (1 - v), u * v, (1 - u) * v)
    return tuple(p * a + q * b + r * c + s * d for p, q, r, s in zip(*spots, strict=True))


def _nearer(out, in_):
    """From 1 beside an edge to -1 beside the other one, by how far along each of them a point is."""
    one, two = _nearness(out), _nearness(in_)
    return (one - two) / (1 - one * two) if out != in_ else 0


def _nearness(at):
    return 1 - (2 * (1 - at) / (2 - at)) ** 3


def _weights(at):
    """How much each of four points in a row pulls on a cubic B-spline."""
    left = 1 - at
    middle = (3 * at**3 - 6 * at**2 + 4) / 6
    return left**3 / 6, middle, 1 - middle - (left**3 + at**3) / 6, at**3 / 6


def _sum(*parts):
    return tuple(sum(point[axis] * weight for point, weight in parts) for axis in range(3))


def _mean(*points):
    return _sum(*((point, 1 / len(points)) for point in points))
