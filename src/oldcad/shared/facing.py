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


def seen_from(eye, look, parallel=False):
    """How to turn the model so that somebody at the eye sees it, with the look point in the middle."""
    away = tuple(a - b for a, b in zip(eye, look, strict=True))
    far = math.hypot(*away)
    if not far:
        return None
    back = tuple(value / far for value in away)
    level = math.hypot(*back[:2])
    right = (-back[1] / level, back[0] / level, 0) if level > 1e-9 else (1, 0, 0)
    up = tuple(back[a] * right[b] - back[b] * right[a] for a, b in ((1, 2), (2, 0), (0, 1)))
    axes = list(zip(right, up, back, strict=True))
    origin = tuple(-sum(a * b for a, b in zip(way, look, strict=True)) for way in (right, up, back))
    return Place(origin, *axes, eye=None if parallel else (0, 0, far))


def from_direction(direction, twist=0, target=(0, 0, 0)):
    """How to turn a drawing to look at it from a direction."""
    x, y, z = direction
    size = math.hypot(x, y, z) or 1
    x, y, z = x / size, y / size, z / size
    level = math.hypot(x, y)
    right = (-y / level, x / level, 0) if level > 1e-9 else (1, 0, 0)
    up = y * right[2] - z * right[1], z * right[0] - x * right[2], x * right[1] - y * right[0]
    if level <= 1e-9:
        up = (0, 1 if z >= 0 else -1, 0)
    cos, sin = math.cos(twist), math.sin(twist)
    right, up = (
        tuple(cos * a - sin * b for a, b in zip(right, up, strict=True)),
        tuple(sin * a + cos * b for a, b in zip(right, up, strict=True)),
    )
    turn = Place((0, 0, 0), *zip(right, up, (x, y, z), strict=True))
    return Place(tuple(-length for length in turn.point(tuple(target))), turn.x, turn.y, turn.z)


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
        several = getattr(shape, name, ())
        for point in several.values() if isinstance(several, dict) else several:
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
