"""Finds the rows in the table of colours that give a map the same things on top as another drawing has.

OCAD draws colour by colour, and others draw object by object. So something that lies on another colour needs a row
that's higher up, and a colour can be in the table more than once. What only crosses as thin lines can be in any order.
"""

import itertools
import math

CELLS = 256  # that the drawing is cut into each way


class Rows:
    """The colours from the lowest to the highest, and which cells of the map each of them has something in."""

    def __init__(self, box, most):
        left, bottom, right, top = box
        self.corner = left, bottom
        self.size = max(right - left, top - bottom, 1) / CELLS
        self.most = most
        self.colours, self.every, self.broad = [], [], []
        self.mixed = False  # there were too many rows, so some things can be in the wrong order

    def add(self, colour):
        """One more on top."""
        self.colours.append(colour)
        self.every.append(0)
        self.broad.append(0)
        return len(self.colours) - 1

    def put(self, row, cells, broad):
        self.every[row] |= cells
        if broad:
            self.broad[row] |= cells

    def find(self, colour, cells, broad, lowest=0):
        """The lowest row of a colour that's above everything in some cells, and put something there."""
        below = self.every if broad else self.broad
        for row in range(len(self.colours) - 1, lowest - 1, -1):
            if below[row] & cells:
                lowest = row + (self.colours[row] != colour)
                break
        row = next((n for n in range(lowest, len(self.colours)) if self.colours[n] == colour), None)
        if row is None and len(self.colours) < self.most:
            row = self.add(colour)
        elif row is None:
            self.mixed = True
            row = self.nearest(colour)
        self.put(row, cells, broad)
        return row

    def nearest(self, colour):
        """The highest row with the colour, or with the one that's most like it."""
        rows = range(len(self.colours) - 1, -1, -1)
        return min(rows, key=lambda row: math.dist(self.colours[row], colour))

    def cells(self, lines, inside=False):
        """The cells that some lines go through, or all that are between their edges too."""
        rows = {}
        for line in lines:
            for a, b in itertools.pairwise(line if len(line) > 1 else line * 2):
                (ax, ay), (bx, by) = (
                    ((p[0] - self.corner[0]) / self.size, (p[1] - self.corner[1]) / self.size)
                    for p in ((a, b) if a[1] <= b[1] else (b, a))
                )
                first, last = (min(max(math.floor(y), 0), CELLS - 1) for y in (ay, by))
                for row in range(first, last + 1):
                    low, high = max(ay, row), min(by, row + 1)
                    ends = [ax + (bx - ax) * (y - ay) / (by - ay) for y in (low, high)] if by > ay else [ax, bx]
                    left, right = (min(max(math.floor(x), 0), CELLS - 1) for x in (min(ends), max(ends)))
                    if inside:
                        was = rows.get(row, (left, right))
                        rows[row] = min(was[0], left), max(was[1], right)
                    else:
                        rows[row] = rows.get(row, 0) | _run(left, right)
        found = 0
        for row, what in rows.items():
            found |= (_run(*what) if inside else what) << row * CELLS
        return found


def _run(left, right):
    return ((1 << right - left + 1) - 1) << left
