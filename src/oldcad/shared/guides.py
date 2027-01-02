"""Draws guide lines, for somebody who wants to see them."""

import math

from oldcad.model.shapes import Arc, Ellipse, Line, Pen

DOTS = (1, 3)


def drawn(guide, reach):
    """A guide as something that can be drawn. A line goes on for `reach` from the middle of its two points."""
    pen = Pen(dots=DOTS, colour=guide.colour)
    points = [point[:2] for point in guide.points]
    a, b = points[:2]
    long = math.dist(a, b)
    if guide.kind == "circle":
        return Arc(a, long, pen=pen)
    if guide.kind == "ellipse":
        return Ellipse(a, (long, math.dist(a, points[2])), math.atan2(b[1] - a[1], b[0] - a[0]), pen=pen)
    if not long:
        return None
    middle = [(p + q) / 2 for p, q in zip(a, b, strict=True)]
    way = [(q - p) / long * (reach + long) for p, q in zip(a, b, strict=True)]
    return Line([tuple(m + side * w for m, w in zip(middle, way, strict=True)) for side in (-1, 1)], pen)
