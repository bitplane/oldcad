"""The contours that QuikGrid draws on a grid.

Each cell is four triangles, which meet in the middle at the average of its corners, and every contour is straight
across a triangle.
"""

import math

STEPS = 1, 1.2, 1.4, 1.6, 1.8, 2, 4, 6, 8, 10  # times a power of ten, for how far apart contours are
PART = 0.09  # of the way from the lowest height to the highest, which is about how far apart it wants them
BOLD = 5  # every fifth one is bold


def step(lowest, highest):
    """How far apart the program puts contours on a grid that it has just opened, or 0 if it's level."""
    size = (highest - lowest) * PART
    if not size > 0 or not math.isfinite(size):
        return 0
    power = 10.0 ** math.floor(math.log10(size))
    # The nearest one, or the lower if it's halfway.
    return min(STEPS, key=lambda part: (round(abs(part - size / power), 9), part)) * power


def levels(lowest, highest):
    """The height of each contour, and whether it's bold."""
    apart = step(lowest, highest)
    if not apart or apart < 1e-12 * max(abs(lowest), abs(highest)):
        return []
    first, last = math.ceil(lowest / apart - 1e-9), math.floor(highest / apart + 1e-9)
    return [(float(f"{number * apart:.12g}"), number % BOLD == 0) for number in range(first, last + 1)]


def trace(grid, cells, level):
    """The lines at one height, as points with that height. A closed one ends where it starts."""
    beside = {}
    places = {}
    for cell in cells:
        for one, other in _across(grid, cell, level, places):
            beside.setdefault(one, []).append(other)
            beside.setdefault(other, []).append(one)
    ends = [edge for edge, others in beside.items() if len(others) == 1]
    found = []
    for start in [*ends, *beside]:
        line = [start]
        while beside[line[-1]]:
            after = beside[line[-1]].pop()
            beside[after].remove(line[-1])
            line.append(after)
        points = [places[edge] for edge in line]
        points = [point for point, before in zip(points, [None, *points], strict=False) if point != before]
        if len(points) > 1:
            found.append([(*point, level) for point in points])
    return found


def _across(grid, cell, level, places):
    """Pairs of edges in a cell that the contour goes between. An edge is the names of its ends."""
    column, row = cell
    names = [(column, row), (column + 1, row), (column + 1, row + 1), (column, row + 1)]
    heights = [grid.columns[a][b] for a, b in names]
    if min(heights) >= level or max(heights) < level:
        return
    corners = [(grid.across[a], grid.up[b], height) for (a, b), height in zip(names, heights, strict=True)]
    centre = tuple(sum(values) / 4 for values in zip(*corners, strict=True))
    middle = (column, row, "middle")
    for side in range(4):
        after = (side + 1) % 4
        three = [(names[side], corners[side]), (names[after], corners[after]), (middle, centre)]
        crossed = []
        for (name, one), (other_name, other) in ((three[0], three[1]), (three[1], three[2]), (three[2], three[0])):
            if (one[2] >= level) != (other[2] >= level):
                edge = frozenset((name, other_name))
                if edge not in places:
                    places[edge] = _between(one, other, level)
                crossed.append(edge)
        if crossed:
            yield crossed


def _between(one, other, level):
    part = (level - one[2]) / (other[2] - one[2])
    return tuple(a + (b - a) * part for a, b in zip(one[:2], other[:2], strict=True))
