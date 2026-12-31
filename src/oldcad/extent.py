"""Roughly how big a drawing and what's in it are."""

import math

from oldcad import curves, drawing
from oldcad.shapes import Arc, Area, Dimension, Ellipse, Hatch, Lines, Marker, Reference, Table, Text
from oldcad.simplify import PAGE
from oldcad.solids import SOLIDS, mesh


def points_of(shape):
    """Points that show about how far something goes."""
    if isinstance(shape, Arc):
        (x, y), reach = shape.centre[:2], shape.radius
        return [(x - reach, y - reach), (x + reach, y + reach)]
    if isinstance(shape, Ellipse):
        (x, y), reach = shape.centre[:2], max(map(abs, shape.radii))
        return [(x - reach, y - reach), (x + reach, y + reach)]
    if isinstance(shape, Reference):
        return [shape.place.origin[:2]]
    if isinstance(shape, Text):
        length = max(map(len, shape.text.splitlines()), default=0) * shape.width
        away = {"left": 0, "centre": -length / 2, "right": -length}[shape.align]
        (x, y), cos, sin = shape.position[:2], math.cos(shape.angle), math.sin(shape.angle)
        return [(x + along * cos, y + along * sin) for along in (away, away + length)]
    if isinstance(shape, (Area, Hatch)):
        return [point for edge in shape.boundaries if edge for point in curves.flatten(edge, math.inf)]
    if isinstance(shape, SOLIDS):
        return mesh(shape, math.inf).points
    if isinstance(shape, (Marker, Dimension)):
        return shape.points
    if isinstance(shape, Lines):
        return [point for points in shape.lines for point in points]
    if isinstance(shape, Table):
        return [shape.position]
    return curves.flatten(shape, math.inf)


def millimetre(original):
    """How long a millimetre on paper is in the drawing, which is a guess if it doesn't say what scale it's at."""
    unit = 1 / drawing.UNITS.get(original.unit, 1)
    if original.sheet and original.views:
        return unit  # as what's written is the sheet
    scales = [thing.scale for thing in (*original.layers.values(), *original.views.values()) if thing.scale]
    scales += [item.scale for item in original.everything() if item.scale]
    if scales:
        return unit * scales[0]
    points = []
    for found in original.walk():
        some = [point for point in points_of(found.shape) if all(map(math.isfinite, point))]
        points += [found.place.point(point) for point in some] if found.place else some
    size = max((max(values) - min(values) for values in zip(*(p[:2] for p in points), strict=True)), default=0)
    return max(unit, size / PAGE)
