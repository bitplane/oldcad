"""The contours that QuikGrid draws on a grid.

Each cell is four triangles, which meet in the middle at the average of its corners, and every contour is straight
across a triangle.
"""

import itertools
import math

STEPS = 1, 1.2, 1.4, 1.6, 1.8, 2, 4, 6, 8, 10  # times a power of ten, for how far apart contours are
PART = 0.09  # of the way from the lowest height to the highest, which is about how far apart it wants them
BOLD = 5  # every fifth one is bold
# It writes their heights on the bold ones. These are in parts of how far the grid is across, or up if that's more.
EARLIEST = 200 / 6000  # from the start of a line to its first number
APART = 1200 / 6000  # from one number to the next on lines of the same height
CLEAR = 350 / 6000  # from a number to any other
INSIDE = 4  # what comes after the four sides


def step(lowest, highest):
    """How far apart the program puts contours on a grid that it has just opened, or 0 if it's level."""
    size = (highest - lowest) * PART
    if not size > 0 or not math.isfinite(size):
        return 0
    power = 10.0 ** math.floor(math.log10(size))
    # The nearest one, or the lower if it's halfway.
    return min(STEPS, key=lambda part: (round(abs(part - size / power), 9), part)) * power


def levels(lowest, highest):
    """The height of each contour, and whether it's bold.

    It starts from a bold one, or the next towards 0 if there isn't one at the lowest height. That one is never bold.
    """
    apart = step(lowest, highest)
    if not apart or apart < 1e-12 * max(abs(lowest), abs(highest)):
        return []
    start = BOLD * math.trunc(lowest / apart / BOLD + math.copysign(1e-9, lowest))
    first, last = max(start, math.ceil(lowest / apart - 1e-9)), math.floor(highest / apart + 1e-9)
    return [
        (float(f"{number * apart:.12g}"), number % BOLD == 0 and number != start) for number in range(first, last + 1)
    ]


def trace(grid, cells, level):
    """The lines at one height, as points with that height. A closed one ends where it starts.

    They're in the order that the program draws them in, and go the same way, which has the higher ground on the right.
    """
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
        if len(line) > 1:
            found.append(_in_order(grid, line, places))
    lines = []
    for _, line in sorted(found, key=lambda pair: pair[0]):
        points = [places[edge][0] for edge in line]
        points = [point for point, before in zip(points, [None, *points], strict=False) if point != before]
        if len(points) > 1:
            lines.append([(*point, level) for point in points])
    return lines


def _in_order(grid, line, places):
    """When the program gets to a line, and the line from where it starts.

    It looks along the bottom, up the right, back along the top and down the left, and then along each row.
    """
    if not _rises_on_the_right(line, places):
        line = line[::-1]
    columns, rows = len(grid.columns), len(grid.columns[0])
    if line[0] != line[-1] and "middle" not in _flat(line[0]):
        (a, b), (c, d) = sorted(line[0])
        sides = b == d == 0, a == c == columns - 1, b == d == rows - 1, a == c == 0
        if any(sides):
            side = sides.index(True)
            return (side, (a, b, -a, -b)[side], 0), line
    starts = [(edge, number) for number, edge in enumerate(line) if _level_and_rising(grid, edge)]
    if not starts:
        return (INSIDE, 0, 0), line
    edge, number = min(starts, key=lambda pair: min(pair[0])[::-1])
    if line[0] == line[-1]:
        line = [*line[number:-1], *line[: number + 1]]
    return (INSIDE, *min(edge)[::-1]), line


def _flat(edge):
    return [part for name in edge for part in name]


def _level_and_rising(grid, edge):
    """Whether an edge goes along a row, and is higher on its right."""
    if "middle" in _flat(edge):
        return False
    (a, b), (c, d) = sorted(edge)
    return b == d and grid.columns[c][d] > grid.columns[a][b]


def _rises_on_the_right(line, places):
    for one, other in itertools.pairwise(line):
        (x, y), (high_x, high_y) = places[one]
        x2, y2 = places[other][0]
        turn = (x2 - x) * (high_y - y) - (y2 - y) * (high_x - x)
        if turn:
            return turn < 0
    return True


def numbers(lines, size, others):
    """Where the program writes the height on lines that all have it, given the places of the numbers before it."""
    found = []
    for line in lines:
        last, least = line[0], EARLIEST * size
        for point in line[1:]:
            apart = [math.dist(point[:2], other[:2]) for other in found]
            if (
                math.dist(point[:2], last[:2]) >= least
                and all(length >= max(least, CLEAR * size) for length in apart)
                and all(math.dist(point[:2], other[:2]) >= CLEAR * size for other in others)
            ):
                found.append(point)
                last, least = point, APART * size
    return found


def without(line, boxes):
    """The parts of a line that are outside some boxes, which are each a centre and half of their width and height."""
    pieces = [[]]
    for one, other in itertools.pairwise(line):
        cuts = {0, 1}
        for (x, y), half in boxes:
            for start, end, middle, reach in ((one[0], other[0], x, half[0]), (one[1], other[1], y, half[1])):
                if start != end:
                    cuts |= {(side - start) / (end - start) for side in (middle - reach, middle + reach)}
        cuts = sorted(cut for cut in cuts if 0 <= cut <= 1)
        for first, last in itertools.pairwise(cuts):
            ends = [tuple(a + (b - a) * part for a, b in zip(one, other, strict=True)) for part in (first, last)]
            x, y = ((a + b) / 2 for a, b in zip(*(end[:2] for end in ends), strict=True))
            if any(abs(x - at[0]) < half[0] and abs(y - at[1]) < half[1] for at, half in boxes):
                if pieces[-1]:
                    pieces.append([])
            elif pieces[-1] and math.dist(pieces[-1][-1], ends[0]) < 1e-9 * (1 + math.hypot(*ends[0])):
                pieces[-1].append(ends[1])
            else:
                pieces.append(ends)
    return [piece for piece in pieces if piece]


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
                    places[edge] = _between(one, other, level), max(one, other, key=lambda corner: corner[2])[:2]
                crossed.append(edge)
        if crossed:
            yield crossed


def _between(one, other, level):
    part = (level - one[2]) / (other[2] - one[2])
    return tuple(a + (b - a) * part for a, b in zip(one[:2], other[:2], strict=True))
