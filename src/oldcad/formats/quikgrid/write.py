"""Turns the surfaces in a general drawing into a QuikGrid grid, which has one height at each of its nodes.

If all the corners are on a grid already, that's the one. Otherwise it gets a new one, with the height of whatever is
on top at each node.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.quikgrid.convert import CONTOUR, PROGRAM, convert
from oldcad.formats.quikgrid.document import GRID, Document
from oldcad.model import solids
from oldcad.model.shapes import Area, Marker
from oldcad.shared import curves
from oldcad.shared.triangles import face as triangles
from oldcad.shared.writer import Writer

NODES = 101  # along the longer side of a new grid. The older version of the program has room for 125
SMOOTH = 0.002  # of the size of the drawing, that a curve can be away from its flat sides
SAME = 1e-9  # of the size, for places that are the same
FEWEST = 3  # nodes each way, for the program to draw anything
MOST_FACES = 250000


def write(original):
    """The bytes of a `.qg`, and notes on what it couldn't hold."""
    return _Writer(original).run()


class _Writer(Writer):
    """Makes one grid of everything, so there aren't any objects to put in a file one by one."""

    document = Document

    def convert(self, source):
        return convert(source)

    def as_it_was(self):
        return self.source.data

    def simplified(self):
        return replace(self.original, notes=[])  # as solids and curves are as good as what they'd become

    def file(self):
        def note(text, count=1):
            if count:
                self.new.note(text, count=count)

        faces, loose, others, holes = _faces(self.new)
        if not faces:
            raise FormatError("QuikGrid only has surfaces, and nothing in the drawing has any height to make one from")
        note("solid-lost: Everything that isn't a surface was left out", others)
        note("fill-changed: A hole in an area was filled in", holes)
        grid = _as_it_is(faces, loose)
        if not grid:
            note("solid-lost: A point that isn't part of a surface was left out", len(loose))
            grid = _as_it_is(faces, [])
        if not grid:
            grid = _from_above(faces)
            across, up = len(grid.across), len(grid.up)
            note(
                f"solid-changed: It's now a grid of {across} by {up} heights, and only has what can be seen from above"
            )
        heights = [height for column in grid.columns for height in column if height is not None]
        if not heights:
            raise FormatError("There's nothing of the surface to see from above")
        grid = replace(grid, added=-min(heights), degrees=bool(self.source and self.source.degrees))
        if self.new.unit:
            note("unit-lost: The file doesn't say what unit its numbers are in")
        return grid.to_bytes()


def _faces(original):
    """The corners of every face, the heights that are only points, and how many other things and holes there are.

    There are no faces if everything is flat.
    """
    found, loose = [], []
    others = 0
    for seen in original.walk():
        shape = seen.shape
        if isinstance(shape, Marker) and len(shape.places[0]) == 3:
            loose += [seen.place.point(point) if seen.place else point for point in shape.places]
        elif isinstance(shape, (Area, *solids.SOLIDS)):
            found.append((shape, seen.place))
        elif not (original.program == PROGRAM and seen.object.word == CONTOUR):
            others += 1  # the program makes the contours again by itself
    size = max((_size(shape) for shape, _ in found), default=0)
    faces = []
    holes = 0
    for shape, place in found:
        if place:
            shape = curves.moved(shape, place, size * SMOOTH)
        if isinstance(shape, Area):
            edges = [[(*point, 0)[:3] for point in edge] for edge in curves.boundaries(shape, size * SMOOTH)]
            faces += [edge for edge in edges[:1] if len(edge) > 2]
            holes += len(edges) - 1 if edges else 0
            continue
        flat = solids.mesh(shape, size * SMOOTH or 1)
        faces += [[flat.points[corner] for corner in face] for face in flat.faces]
        if len(faces) > MOST_FACES:
            raise FormatError(f"A surface for QuikGrid can't be made from more than {MOST_FACES} faces")
    if not any(point[2] for face in faces for point in face):
        faces = []
    return faces, loose, others, holes


def _size(shape):
    """About how big a shape is, which is enough to know how smooth its curves have to be."""
    if isinstance(shape, solids.Mesh):
        points = shape.places
    else:
        points = [(*point, 0)[:3] for edge in curves.strokes(getattr(shape, "outline", shape), 1) for point in edge]
    return max((max(side) - min(side) for side in zip(*points, strict=True)), default=0)


def _places(values, same):
    """Different places in order, where the ones that are nearly the same are one."""
    found = []
    for value in sorted(values):
        if not found or value - found[-1] > same:
            found.append(value)
    return found


def _as_it_is(faces, loose):
    """The grid that a surface already has, or None if it isn't one."""
    points = {tuple(point) for face in faces for point in face} | {tuple(point) for point in loose}
    size = max(max(side) - min(side) for side in list(zip(*points, strict=True))[:2])
    across, up = (_places({point[axis] for point in points}, size * SAME) for axis in (0, 1))
    if min(len(across), len(up)) < FEWEST or len(across) * len(up) > 4 * len(points):
        return None
    columns = [[None] * len(up) for _ in across]
    where = [{}, {}]
    for axis, places in enumerate((across, up)):
        number = 0
        for value in sorted({point[axis] for point in points}):
            while number + 1 < len(places) and value >= places[number + 1]:
                number += 1
            where[axis][value] = number
    corners = {}
    for point in points:
        place = where[0][point[0]], where[1][point[1]]
        if corners.setdefault(place, point[2]) != point[2]:
            return None  # it has a wall, or something under it
        columns[place[0]][place[1]] = point[2]
    # Each face has to be one cell, or half of it. Any bigger and the nodes inside it would be empty.
    drawn = set()
    for face in faces:
        columns_of = {where[0][point[0]] for point in face}
        rows_of = {where[1][point[1]] for point in face}
        if max(columns_of) - min(columns_of) != 1 or max(rows_of) - min(rows_of) != 1:
            return None
        drawn.add((min(columns_of), min(rows_of)))
    full = {
        (a, b)
        for a, b in itertools.product(range(len(across) - 1), range(len(up) - 1))
        if all((a + c, b + d) in corners for c in (0, 1) for d in (0, 1))
    }
    return Document(GRID, across, up, columns) if full <= drawn else None


def _from_above(faces):
    """A new grid over everything, with the highest thing at each node."""
    sides = list(zip(*(point for face in faces for point in face), strict=True))[:2]
    (left, right), (low, high) = ((min(side), max(side)) for side in sides)
    longest = max(right - left, high - low)
    if not min(right - left, high - low) > longest * SAME:
        raise FormatError("The surface is a line from above, so there's nothing for QuikGrid to draw")
    counts = [max(FEWEST, round((NODES - 1) * size / longest) + 1) for size in (right - left, high - low)]
    steps = [size / (count - 1) for size, count in zip((right - left, high - low), counts, strict=True)]
    columns = [[None] * counts[1] for _ in range(counts[0])]
    for face in faces:
        for three in triangles(face, (0, 0, 1)) if len(face) > 3 else [face]:
            _cover(columns, [((x - left) / steps[0], (y - low) / steps[1], z) for x, y, z in three])
    across = [left + steps[0] * place for place in range(counts[0])]
    up = [low + steps[1] * place for place in range(counts[1])]
    return Document(GRID, across, up, columns)


def _cover(columns, three):
    """Put the height of a triangle at each node that it's over, if nothing there is higher."""
    a, b, c = three
    size = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
    if abs(size) < SAME:
        return
    spare = 1e-7
    xs, ys, _ = zip(*three, strict=True)
    for column in range(max(0, math.ceil(min(xs) - spare)), min(len(columns) - 1, math.floor(max(xs) + spare)) + 1):
        heights = columns[column]
        for row in range(max(0, math.ceil(min(ys) - spare)), min(len(heights) - 1, math.floor(max(ys) + spare)) + 1):
            second = ((column - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (row - a[1])) / size
            third = ((b[0] - a[0]) * (row - a[1]) - (column - a[0]) * (b[1] - a[1])) / size
            if min(second, third, 1 - second - third) < -spare:
                continue
            height = a[2] + second * (b[2] - a[2]) + third * (c[2] - a[2])
            if heights[row] is None or height > heights[row]:
                heights[row] = height
