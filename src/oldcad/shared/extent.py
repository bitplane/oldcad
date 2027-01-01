"""Roughly how big a drawing and what's in it are."""

import math

from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Hatch, Lines, Marker, Reference, Table, Text
from oldcad.model.solids import SOLIDS, mesh
from oldcad.shared import curves, geometry
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.simplify import PAGE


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


def around(original):
    """The left, bottom, right and top of a drawing at its real size, in millimetres.

    It's only rough, and a few things that are very far from the rest aren't in it.
    """
    seen, boxes = list(original.walk()), []
    turn = way_to_face(original, seen) if any(map(has_depth, seen)) else None
    for found in seen:
        points, view = points_of(found.shape), original.views.get(found.view)
        points = [found.place.point(point) for point in points] if found.place else points
        turned = (view and view.turn) or turn
        points = [turned.point(point) for point in points] if turned else points
        points = [point[:2] for point in points if all(map(math.isfinite, point))]
        if points:
            unit = drawing.UNITS.get((view and view.unit) or original.unit, 1)
            xs, ys = ([value * unit for value in values] for values in zip(*points, strict=True))
            boxes.append((min(xs), min(ys), max(xs), max(ys)))
    return geometry.without_strays(boxes)[0] if boxes else (0, 0, 0, 0)
