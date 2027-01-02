"""Roughly how big a drawing and what's in it are."""

import math
from dataclasses import replace

from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Dimension,
    Ellipse,
    Guide,
    Lines,
    Marker,
    Picture,
    Place,
    Reference,
    Table,
    Text,
)
from oldcad.model.solids import SOLIDS, mesh
from oldcad.shared import curves, geometry
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import PAGE

FINE = 1e-5  # how far off a curve may be, for each of its size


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
    if isinstance(shape, Picture):
        return shape.corners
    if isinstance(shape, Text) and shape.on_paper:
        return [shape.position[:2]]  # as it has no size until the scale is known
    if isinstance(shape, Text):
        length = max(map(len, shape.text.splitlines()), default=0) * shape.width
        away = {"left": 0, "centre": -length / 2, "right": -length}[shape.align]
        (x, y), cos, sin = shape.position[:2], math.cos(shape.angle), math.sin(shape.angle)
        return [(x + along * cos, y + along * sin) for along in (away, away + length)]
    if isinstance(shape, (Area, Hatch)):
        return [point for edge in shape.boundaries if edge for point in curves.flatten(edge, math.inf)]
    if isinstance(shape, SOLIDS):
        return mesh(shape, math.inf).points
    if isinstance(shape, Guide):
        return []  # as it goes on for ever, or isn't a part of the drawing
    if isinstance(shape, Dimension):
        return shape.places
    if isinstance(shape, Marker):
        return shape.points
    if isinstance(shape, Lines):
        return [point for points in shape.lines for point in points]
    if isinstance(shape, Table):
        return [shape.position]
    return curves.flatten(shape, math.inf)


def settled(original, seen):
    """The shapes of things that are seen, where they're seen and on the layers that they're really on."""
    real = _real_sizes(original)
    for found in seen:
        shape = found.shape
        if found.place:
            shape = curves.moved(shape, found.place, _size(shape) * max(found.place.scale) * FINE or FINE)
        yield replace(real(shape, found), layer=found.layer)


def _real_sizes(original):
    """A function that gives a shape its size in the drawing, if it's a text with a size on paper."""
    usual = None

    def real(shape, found):
        nonlocal usual
        if not isinstance(shape, Text) or not shape.on_paper:
            return shape
        view, layer = original.views.get(found.view), original.layers.get(found.layer)
        scale = found.scale or layer and layer.scale or view and view.scale
        if scale:
            size = scale / drawing.UNITS.get((view and view.unit) or original.unit, 1)
        else:
            size = usual = usual or millimetre(original)
        sizes = {name: getattr(shape, name) * size for name in ("height", "width", "length")}
        return replace(shape, **sizes, on_paper=False)

    return real


def _size(shape):
    """Roughly how big a shape is, or 1 if it has no size."""
    points = [point[:2] for point in points_of(shape) if all(map(math.isfinite, point))]
    return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0) or 1


def _round(shape):
    """The ends of an arc or part of an ellipse, and the places between them where it goes furthest each way."""
    radii, turn = (shape.radii, shape.angle) if isinstance(shape, Ellipse) else ((shape.radius, shape.radius), 0)
    (wide, high), cos, sin = radii, math.cos(turn), math.sin(turn)
    low, top = sorted((shape.start, shape.end))
    angles = [low, top]
    for most in (math.atan2(-high * sin, wide * cos), math.atan2(high * cos, wide * sin)):
        first = math.ceil((low - most) / math.pi)
        angles += [most + half * math.pi for half in range(first, first + 3) if most + half * math.pi <= top]
    x, y = shape.centre[:2]
    spots = [(wide * math.cos(angle), high * math.sin(angle)) for angle in angles]
    return [(x + a * cos - b * sin, y + a * sin + b * cos, *shape.centre[2:]) for a, b in spots]


def edges(shape):
    """Points that show how far a shape goes, as closely as its curves allow."""
    if isinstance(shape, Text):
        rows = shape.text.count("\n") * shape.line_spacing
        place = Place.at(shape.position[:2], angle=shape.angle, mirrored=shape.mirrored)
        across = points_of(replace(shape, position=(0, 0), angle=0))
        return [place.point((left, height)) for left, _ in across for height in (-rows * shape.height, shape.height)]
    if isinstance(shape, (Arc, Ellipse)):
        return _round(shape) if all(map(math.isfinite, (shape.start, shape.end))) else []
    if isinstance(shape, Table):
        x, y = shape.position[:2]
        return [(x, y - sum(shape.heights)), (x + sum(shape.widths), y)]
    return curves.flatten(shape, _size(shape) * FINE) if isinstance(shape, curves.CURVES) else points_of(shape)


def corners(original):
    """The lowest and highest corner of what there is to see, in the drawing's unit. They have heights if it does."""
    found = [point for shape in original.find() for point in edges(shape) if all(map(math.isfinite, point))]
    if not found:
        return None
    flat = all(len(point) == 2 for point in found)
    sides = [*zip(*(point if flat else (*point, 0)[:3] for point in found), strict=True)]
    return tuple(map(min, sides)), tuple(map(max, sides))


def millimetre(original):
    """How long a millimetre on paper is in the drawing, which is a guess if it doesn't say what scale it's at."""
    unit = 1 / drawing.UNITS.get(original.unit, 1)
    if original.front and original.views:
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
    seen, boxes, real = list(original.walk()), [], _real_sizes(original)
    turn = way_to_face(original, seen) if any(map(has_depth, seen)) else None
    for found in seen:
        shape, view = found.shape, original.views.get(found.view)
        if isinstance(shape, Text) and shape.on_paper:
            shape = real(curves.moved(shape, found.place, FINE) if found.place else shape, found)
            points = points_of(shape)
        else:
            points = points_of(shape)
            points = [found.place.point(point) for point in points] if found.place else points
        turned = (view and view.turn) or turn
        points = [turned.point(point) for point in points] if turned else points
        points = [point[:2] for point in points if all(map(math.isfinite, point))]
        if points:
            unit = drawing.UNITS.get((view and view.unit) or original.unit, 1)
            xs, ys = ([value * unit for value in values] for values in zip(*points, strict=True))
            boxes.append((min(xs), min(ys), max(xs), max(ys)))
    return geometry.without_strays(boxes)[0] if boxes else (0, 0, 0, 0)
