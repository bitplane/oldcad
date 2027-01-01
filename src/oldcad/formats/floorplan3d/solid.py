"""Puts boxes and other simple shapes together into one solid."""

import math

from oldcad.model.shapes import Fill, Pen
from oldcad.model.solids import SEAM, Mesh


class Builder:
    """Faces that are in the directions of one thing, at the place where that is."""

    def __init__(self, place=(0, 0), angle=0, level=0):
        self.place, self.level = place, level
        self.cos, self.sin = math.cos(angle), math.sin(angle)
        self.points, self.numbers, self.faces = [], {}, []

    def at(self, x, y):
        """Where a point is on the plan."""
        return self.place[0] + x * self.cos - y * self.sin, self.place[1] + x * self.sin + y * self.cos

    def face(self, *corners):
        kept = []
        for corner in corners:
            if corner not in self.numbers:
                self.numbers[corner] = len(self.points)
                self.points.append((*self.at(*corner[:2]), self.level + corner[2]))
            if self.numbers[corner] not in kept:
                kept.append(self.numbers[corner])
        if len(kept) > 2:
            self.faces.append(kept)

    def prism(self, outline, low, high):
        """An outline that goes up."""
        corners = list(outline)
        sides = zip(corners, [*corners[1:], corners[0]], strict=True)
        if sum(a[0] * b[1] - a[1] * b[0] for a, b in sides) < 0:
            corners.reverse()
        self.face(*((x, y, low) for x, y in reversed(corners)))
        self.face(*((x, y, high) for x, y in corners))
        for a, b in zip(corners, [*corners[1:], corners[0]], strict=True):
            self.face((*a, low), (*b, low), (*b, high), (*a, high))

    def box(self, xs, ys, zs):
        (left, right), (front, back) = sorted(xs), sorted(ys)
        self.prism([(left, front), (right, front), (right, back), (left, back)], *sorted(zs))

    def mesh(self, colour, pen=None):
        """What there is so far, in one colour. The next one starts with nothing."""
        points, faces = self.points, self.faces
        self.points, self.numbers, self.faces = [], {}, []
        return Mesh(points, faces, pen or Pen(0.5), Fill(colour), SEAM)
