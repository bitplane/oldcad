"""Puts the faces of solids in order, so that each can be painted over the ones behind it."""

import math

MOST_FACES = 30000  # to put in their exact order. More are sorted by their middles
MOST_CUTS = 200000  # pieces to end up with
NEAR = 1e-7  # how far from a plane still counts as on it, for a drawing about 1 across
EDGE_ON = 1e-6  # how little a face can be turned towards you, before it's only a line
LIGHT = (-0.35, 0.45, 0.82)  # which way it is to the light, from things that face you
GLOSS = 0.18, 8  # how much of a shine is only near the brightest place, and how near
SHADE = 0.43  # how much darker the inside of something with a shine is


class Piece:
    """A flat face, or a line if it only has two points. `sides` says which of its sides to draw a line along."""

    __slots__ = ("look", "normal", "points", "sides")

    def __init__(self, points, sides, look, normal=None):
        self.points = points
        self.sides = sides
        self.look = look
        self.normal = normal if normal or len(points) < 3 else normal_of(points)


def normal_of(points):
    """Which way a face looks, or None if it has no size. Corners that aren't quite flat are averaged."""
    x = y = z = 0
    for (ax, ay, az), (bx, by, bz) in zip(points, [*points[1:], points[0]], strict=True):
        x += (ay - by) * (az + bz)
        y += (az - bz) * (ax + bx)
        z += (ax - bx) * (ay + by)
    size = math.hypot(x, y, z)
    return (x / size, y / size, z / size) if size > 1e-14 else None


def lit(rgb, shine, normal):
    """The colour of a face that looks some way, given the shine of its fill."""
    x, y, z = normal
    if shine is None:
        facing = 1 if z >= 0 else -1
        light = 0.6 + 0.4 * max(0, facing * (x * LIGHT[0] + y * LIGHT[1] + z * LIGHT[2]))
        return tuple(round(level * light) for level in rgb)
    if z < 0:
        return tuple(round(level * (1 + z * SHADE * (shine > 0))) for level in rgb)
    share, power = GLOSS
    paler = shine * z * (1 - share + share * z**power)
    return tuple(round(level + (255 - level) * paler) for level in rgb)


def _split(piece, normal, away):
    """The parts of a piece that are behind and in front of a plane. Something on the plane is in front."""
    depths = [normal[0] * x + normal[1] * y + normal[2] * z - away for x, y, z in piece.points]
    least, most = min(depths), max(depths)
    if least >= -NEAR:
        return None, piece
    if most <= NEAR:
        return piece, None
    halves = []
    closed = len(piece.points) > 2
    for way in (-1, 1):
        points, sides = [], []
        count = len(piece.points)
        for place in range(count if closed else count - 1):
            after = (place + 1) % count
            here, there = depths[place] * way, depths[after] * way
            a, b = piece.points[place], piece.points[after]
            if here >= 0:
                points.append(a)
                # The next one is along the cut if this corner is right on it.
                sides.append(piece.sides[place] and not (here == 0 and there < 0 and closed))
            if (here > 0 and there < 0) or (here < 0 and there > 0):
                part = here / (here - there)
                points.append(tuple(p + (q - p) * part for p, q in zip(a, b, strict=True)))
                # The cut itself isn't one of its sides.
                sides.append(piece.sides[place] if here < 0 else False)
            if not closed and there >= 0:
                points.append(b)
                sides.append(False)
        halves.append(Piece(points, sides, piece.look, piece.normal) if len(points) >= (3 if closed else 2) else None)
    return halves


def back_to_front(pieces):
    """Pieces in the order to paint them, when you look down on them with z towards you.

    Each face in turn splits what's left into what's behind it and what's in front, and cuts
    anything that goes through it.
    """
    pieces = [piece for piece in pieces if len(piece.points) == 2 or piece.normal]
    if len(pieces) > MOST_FACES:
        return _by_middle(pieces)
    done, count = [], len(pieces)
    left = [pieces]
    while left:
        group = left.pop()
        if isinstance(group, Piece):
            done.append(group)
            continue
        if not group:
            continue
        faces = [piece for piece in group if piece.normal]
        if len(group) < 2 or not faces or count > MOST_CUTS:
            done += _by_middle(group)
            continue
        # The biggest face is likely to be a wall or a floor, which cuts the least.
        # A face that's edge on has no front or back to paint in order, so its lines would go over half of what hides it.
        faces = [piece for piece in faces if abs(piece.normal[2]) > EDGE_ON] or faces
        chosen = max(faces[:: max(1, len(faces) // 16)], key=_size)
        normal = chosen.normal
        away = sum(a * b for a, b in zip(normal, chosen.points[0], strict=True))
        behind, on, front = [], [], []
        for piece in group:
            if piece is chosen or _on(piece, normal, away):
                on.append(piece)
                continue
            back, fore = _split(piece, normal, away)
            count += bool(back and fore)
            if back:
                behind.append(back)
            if fore:
                front.append(fore)
        # Lines go over the faces that they're on.
        on.sort(key=lambda piece: len(piece.points) == 2)
        first, last = (behind, front) if normal[2] >= 0 else (front, behind)
        left += [last, *reversed(on), first]
    return done


def _on(piece, normal, away):
    return all(abs(normal[0] * x + normal[1] * y + normal[2] * z - away) <= NEAR for x, y, z in piece.points)


def _size(piece):
    xs, ys, zs = zip(*piece.points, strict=True)
    return max(xs) - min(xs) + max(ys) - min(ys) + max(zs) - min(zs)


def _by_middle(pieces):
    return sorted(pieces, key=lambda piece: sum(point[2] for point in piece.points) / len(piece.points))
