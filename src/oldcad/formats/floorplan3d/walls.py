"""The lines and the solids of walls, whose ends depend on what they meet."""

import math
import struct
from itertools import pairwise

from oldcad.formats.floorplan3d import document as raw
from oldcad.formats.floorplan3d.solid import Builder

USUAL = 101.6, 101.6  # millimetres from the middle to each side, if the type doesn't say


class Gap:
    """A hole for a door or a window, in millimetres from the start and the bottom of the wall."""

    def __init__(self, start, end, low, high):
        self.start, self.end, self.low, self.high = min(start, end), max(start, end), min(low, high), max(low, high)


def sides_of(kind):
    """How far its left and its right sides are from the line that a wall was drawn along."""
    if kind and kind.kind == raw.WALL_TYPE and len(kind.data) >= 16:
        right, left = struct.unpack("<2d", kind.data[-16:])
        if -5000 < right < left < 5000:
            return left, -right
    return USUAL


def _without(start, end, gaps):
    """The parts of a length that are between the gaps."""
    for gap in sorted(gaps, key=lambda gap: gap.start):
        if gap.end <= start or gap.start >= end:
            continue
        if gap.start > start:
            yield start, gap.start
        start = max(start, gap.end)
    if start < end:
        yield start, end


def lines_of(wall, sides, gaps, ends):
    """The lines round a wall on the plan. `ends` has the nodes where nothing else meets it."""
    builder = Builder(wall.place, wall.angle)
    left, right = sides[0], -sides[1]
    found = []
    for piece in wall.pieces:
        for side, off in enumerate((left, right)):
            for a, b in _without(piece.starts[side], piece.ends[side], gaps):
                found.append([builder.at(a, off), builder.at(b, off)])
        for node, end in zip(piece.nodes, (piece.starts, piece.ends), strict=True):
            if node in ends:
                found.append([builder.at(end[0], left), builder.at(end[1], right)])
    for gap in gaps:
        found += [[builder.at(place, left), builder.at(place, right)] for place in (gap.start, gap.end)]
    return found


def solid_of(wall, sides, gaps, colour, pen):
    """The wall itself, with holes in it."""
    builder = Builder(wall.place, wall.angle)
    left, right = sides[0], -sides[1]
    for piece in wall.pieces:
        low, high = min(piece.starts), max(piece.ends)
        mine = [gap for gap in gaps if gap.end > low and gap.start < high and gap.low < piece.top]
        # It's cut into cells at the sides of each hole, but the slanting ends stay whole.
        inner = max(piece.starts), min(piece.ends)
        cuts = sorted({place for gap in mine for place in (gap.start, gap.end) if inner[0] < place < inner[1]})
        across = [piece.starts, *((cut, cut) for cut in cuts), piece.ends]
        heights = {place for gap in mine for place in (gap.low, gap.high) if piece.bottom < place < piece.top}
        up = [piece.bottom, *sorted(heights), piece.top]
        solid = set()
        for i, (a, b) in enumerate(pairwise(across)):
            middle = (sum(a) + sum(b)) / 4
            for j, (bottom, top) in enumerate(pairwise(up)):
                level_of = (bottom + top) / 2
                if not any(gap.start < middle < gap.end and gap.low < level_of < gap.high for gap in mine):
                    solid.add((i, j))

        def corner(i, side, j, across=across, up=up):
            return across[i][side], (left, right)[side], up[j]

        for i, j in sorted(solid):
            builder.face(corner(i, 1, j), corner(i + 1, 1, j), corner(i + 1, 1, j + 1), corner(i, 1, j + 1))
            builder.face(corner(i, 0, j), corner(i, 0, j + 1), corner(i + 1, 0, j + 1), corner(i + 1, 0, j))
            # The other sides only show where there's nothing beside them.
            if (i - 1, j) not in solid:
                builder.face(corner(i, 1, j), corner(i, 1, j + 1), corner(i, 0, j + 1), corner(i, 0, j))
            if (i + 1, j) not in solid:
                far = i + 1
                builder.face(corner(far, 1, j), corner(far, 0, j), corner(far, 0, j + 1), corner(far, 1, j + 1))
            if (i, j - 1) not in solid:
                builder.face(corner(i, 1, j), corner(i, 0, j), corner(i + 1, 0, j), corner(i + 1, 1, j))
            if (i, j + 1) not in solid:
                top = j + 1
                builder.face(corner(i, 1, top), corner(i + 1, 1, top), corner(i + 1, 0, top), corner(i, 0, top))
    return builder.mesh(colour, pen)


def length_of(wall):
    """Where a wall starts and ends, along the line that it was drawn on."""
    if not wall.pieces:
        return 0, 0
    return sum(wall.pieces[0].starts) / 2, sum(wall.pieces[-1].ends) / 2


def is_sane(values):
    return all(math.isfinite(value) and abs(value) < 1e9 for value in values)
