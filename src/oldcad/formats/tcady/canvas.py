"""Draws lines and areas as the pixels of T-CAD-Y's sheet, which are either on or off."""

import itertools
import math

from oldcad.formats.tcady.convert import BLACK, TALL, WHITE
from oldcad.shared import geometry

# How dark each pixel of a square has to be before it's drawn, so that greys are an even pattern.
_ORDER = (0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5)
SIDE = len(_ORDER)
ALMOST = 1e-6  # of a pixel, for numbers that aren't quite whole
THIN = 1.5  # pixels across, for an area that could fall between them


class Canvas:
    """A picture to draw on. Places are in pixels, with y going down from the top, and can be between two of them."""

    def __init__(self, picture):
        self.width, self.height = picture.width, picture.height
        self.rows = [bytearray(row) for row in picture.rows]

    def dot(self, x, y, colour):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.rows[y][x] = colour

    def line(self, points, colour, across=1):
        """A line this many pixels across. Whoever looks at the screen sees it as wide each way."""
        if across > THIN and any(one != points[0] for one in points):
            self.wide(points, colour, across)
            return
        box = -1, -1, self.width + 1, self.height + 1
        points = points if len(points) > 1 else [*points, *points]
        for part in geometry.clip_line(points, box) if not _within(points, box) else [points]:
            for a, b in itertools.pairwise(part):
                self.thin(_pixel(a), _pixel(b), colour)

    def thin(self, a, b, colour):
        """Bresenham's line, from one pixel to another."""
        (x, y), (right, low) = a, b
        across, down = abs(right - x), -abs(low - y)
        step_x, step_y = 1 if right > x else -1, 1 if low > y else -1
        error = across + down
        while True:
            self.dot(x, y, colour)
            if (x, y) == (right, low):
                return
            twice = 2 * error
            if twice >= down:
                error += down
                x += step_x
            if twice <= across:
                error += across
                y += step_y

    def wide(self, points, colour, across):
        flat = [(x, y * TALL) for x, y in points]
        for a, b in itertools.pairwise(flat):
            edge = geometry.widen([a, b], across)
            if edge:
                self.area([[(x, y / TALL) for x, y in edge]], lambda x, y: colour)
        for x, y in flat[1:-1]:
            # So that there's no gap on the outside of a corner.
            disc = geometry.disc((x, y), across / 2, 0.25)
            self.area([[(x, y / TALL) for x, y in disc]], lambda x, y: colour)

    def area(self, edges, ink):
        """Fill what's inside an odd number of edges. `ink` says which colour a pixel gets, or None to leave it."""
        crossings = {}
        for points in edges:
            for (ax, ay), (bx, by) in zip(points, [*points[1:], points[0]], strict=True):
                if ay > by:
                    ax, ay, bx, by = bx, by, ax, ay
                # The rows whose middles are between the two ends.
                first, last = max(0, math.ceil(ay - 0.5 - ALMOST)), min(self.height, math.ceil(by - 0.5 - ALMOST))
                for y in range(first, last):
                    crossings.setdefault(y, []).append(ax + (bx - ax) * (y + 0.5 - ay) / (by - ay))
        for y, places in crossings.items():
            places.sort()
            for left, right in zip(places[::2], places[1::2], strict=False):
                first, last = max(0, math.ceil(left - 0.5 - ALMOST)), min(self.width, math.ceil(right - 0.5 - ALMOST))
                for x in range(first, last):
                    colour = ink(x, y)
                    if colour is not None:
                        self.rows[y][x] = colour


def grey(dark, behind):
    """An ink for how dark something is, from 0 to 1. `behind` is the colour between its dots."""
    if dark >= 1:
        return lambda x, y: BLACK
    if dark <= 0:
        return lambda x, y: WHITE
    return lambda x, y: BLACK if (_ORDER[y % SIDE][x % SIDE] + 0.5) / SIDE**2 < dark else behind


def dotted(rows):
    """An ink for a pattern of 8 rows of 8 dots, or 16 of 16."""
    side = 8 if len(rows) == 8 else 16
    bits = [int.from_bytes(bytes(rows[start : start + side // 8]), "big") for start in range(0, len(rows), side // 8)]
    return lambda x, y: BLACK if bits[y % side] >> (side - 1 - x % side) & 1 else None


def is_thin(edges):
    """Whether an area is so narrow that it could miss the middles of the pixels, and isn't made of whole ones."""
    if all(abs(value - round(value)) < 1e-3 for points in edges for point in points for value in point):
        return False
    size = around = 0
    for points in edges:
        for a, b in zip(points, [*points[1:], points[0]], strict=True):
            size += a[0] * b[1] - a[1] * b[0]
            around += math.dist(a, b)
    return abs(size) < THIN * around / 2


def _pixel(point):
    return tuple(math.floor(value + ALMOST) for value in point)


def _within(points, box):
    return all(box[0] <= x <= box[2] and box[1] <= y <= box[3] for x, y in points)
