"""Which way to look at a drawing that isn't flat."""

import math
from dataclasses import replace

from oldcad.model.shapes import Picture, Place, Shape
from oldcad.model.solids import SOLIDS, Extrusion


def three_quarter():
    """From the front, to the right and above."""
    round_, down = math.radians(-35), math.radians(60)
    cos, sin, across, up = math.cos(round_), math.sin(round_), math.cos(down), math.sin(down)
    return Place(
        x=(cos, sin * across, -sin * up),
        y=(-sin, cos * across, -cos * up),
        z=(0, up, across),
    )


def has_depth(found):
    """Whether something that's seen isn't flat on the paper."""
    return is_deep(found.shape) or bool(found.place and not found.place.flat)


def is_deep(shape):
    """Whether a shape is solid, or has a point that's off the paper."""
    return isinstance(shape, SOLIDS) or any(len(point) == 3 and point[2] for point in _corners(shape))


def _corners(shape):
    """Some of the points of a flat shape, which show if it has any depth."""
    if isinstance(shape, Picture):
        yield from shape.corners
    for name in ("points", "lines", "boundaries", "parts"):
        for point in getattr(shape, name, ()):
            if isinstance(point, Shape):
                yield from _corners(point)
            elif isinstance(point, list):
                yield from point
            else:
                yield point
    for name in ("centre", "position", "start", "corner"):
        if isinstance(point := getattr(shape, name, None), tuple):
            yield point


def in_space(original):
    """The same drawing with the solids that things are, where what's drawn for them is only their plan."""
    objects = [_in_space(item) for item in original.objects]
    symbols = [_in_space(item) for item in original.symbols]
    before = [*original.objects, *original.symbols]
    if all(new is old for new, old in zip([*objects, *symbols], before, strict=True)):
        return original
    return replace(original, objects=objects, symbols=symbols)


def _in_space(item):
    children = [_in_space(child) for child in item.children]
    solid = bool(item.drawn) and not item.exact and any(map(is_deep, item.shapes)) and not any(map(is_deep, item.drawn))
    if not solid and all(new is old for new, old in zip(children, item.children, strict=True)):
        return item
    return replace(item, children=children, drawn=None if solid else item.drawn)


def way_to_face(drawing, seen):
    """How to turn a drawing with some depth to look at it, or None if the file says."""
    if any(view.turn for view in drawing.views.values()):
        return None  # the file knows, and it can be different for each view
    solids = [found for found in seen if isinstance(found.shape, SOLIDS)]
    if any(found.object.trade for found in seen):
        return Place()
    upright = [isinstance(found.shape, Extrusion) and not any(found.shape.push[:2]) for found in solids]
    if solids and all(upright) and len(solids) < len(seen):
        return Place()  # flat things with heights are for reading as a plan
    return three_quarter()
