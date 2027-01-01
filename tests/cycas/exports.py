"""The strokes in the EPS files that CYCAS exports, to compare with ours."""

import itertools
import math
import re
from collections import defaultdict

from oldcad.model.shapes import Area, Text
from oldcad.shared import curves, lettering

POINT = 25.4 / 72  # millimetres
CELL = 5


def exported(path):
    """The straight strokes in an EPS and some points on its arcs, in millimetres."""
    lines, points, stack, at = [], [], [], None
    for word in path.read_text("latin-1").split("newpath", 1)[1].split("showpage")[0].split():
        if re.fullmatch(r"-?\d+(\.\d*)?", word):
            stack.append(float(word) * POINT)
            continue
        if word == "m":
            at = stack[-2:]
        elif word == "l":
            lines.append((at, stack[-2:]))
            at = stack[-2:]
        elif word == "c":
            at = stack[-2:]
        elif word == "a":
            x, y, radius = stack[-5:-2]
            angles = [math.radians(value / POINT) for value in stack[-2:]]
            points += [(x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in angles]
        stack = []
    return lines, points


def drawn(new):
    """The strokes of everything that has lines, in millimetres at 1:100."""
    found = []
    for shape in new.find():
        if isinstance(shape, Text):
            shape = lettering.lines(shape)
        if isinstance(shape, Area) and not shape.pen:
            continue
        for stroke in curves.strokes(shape, 0.0005):
            stroke = [(point[0] * 10, point[1] * 10) for point in stroke]
            if getattr(shape, "closed", False) or isinstance(shape, Area):
                stroke.append(stroke[0])
            found += itertools.pairwise(stroke)
    return found


def away(point, line):
    (x, y), (ax, ay), (bx, by) = point, *line
    size = math.dist(*line) ** 2
    part = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / size)) if size else 0
    return math.dist(point, (ax + part * (bx - ax), ay + part * (by - ay)))


def _cell(place):
    return tuple(int(value // CELL) for value in place)


def same_plan(path, new):
    """Whether all of its strokes are on ours, once the longest one is on one of the same size."""
    lines, points = exported(path)
    ours = drawn(new)
    longest = max(lines, key=lambda line: math.dist(*line))
    places = {tuple(end) for line in lines for end in line} | set(points)
    found = []
    for line in [way for one in ours for way in (one, one[::-1])]:
        x, y = (line[0][axis] - longest[0][axis] for axis in (0, 1))
        if math.dist(line[1], (longest[1][0] + x, longest[1][1] + y)) < 0.05:
            found.append((round(x, 2), round(y, 2)))
    cells = defaultdict(list)
    for line in ours:
        (left, low), (right, high) = (
            _cell([side(end[axis] for end in line) + more for axis in (0, 1)])
            for side, more in ((min, -0.1), (max, 0.1))
        )
        for cell in itertools.product(range(left, right + 1), range(low, high + 1)):
            cells[cell].append(line)
    for x, y in dict.fromkeys(found):
        if all(
            any(away(at, line) < 0.05 for line in cells[_cell(at)]) for at in ((px + x, py + y) for px, py in places)
        ):
            return True
    return False
