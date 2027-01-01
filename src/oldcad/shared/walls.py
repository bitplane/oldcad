"""Walls that meet each other."""

from dataclasses import replace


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
