"""Turns shapes into plain lines, and moves them."""

import math
from dataclasses import replace
from functools import singledispatch

from oldcad.model import shapes as kinds
from oldcad.shared import geometry, ruling


@singledispatch
def flatten(shape, tolerance):
    """The points along a boundary or any shape that's one line or curve. A closed one ends where it starts."""
    raise TypeError(f"A {type(shape).__name__} isn't one line")


@flatten.register(list)
def _(points, tolerance):
    return [*points, points[0]] if points and points[0] != points[-1] else points


@flatten.register
def _(shape: kinds.Line, tolerance):
    return flatten(shape.points, tolerance) if shape.closed else shape.points


@flatten.register
def _(shape: kinds.Arc, tolerance):
    radii = shape.radius, shape.radius
    return geometry.flatten_ellipse(shape.centre, radii, 0, shape.start, shape.end, tolerance)


@flatten.register
def _(shape: kinds.Ellipse, tolerance):
    return geometry.flatten_ellipse(shape.centre, shape.radii, shape.angle, shape.start, shape.end, tolerance)


@flatten.register
def _(shape: kinds.Spline, tolerance):
    return geometry.flatten_spline(shape.points, shape.closed, tolerance)


@flatten.register
def _(shape: kinds.Bezier, tolerance):
    points, degree = shape.points, max(1, shape.degree)
    curve = list(points[:1])
    for place in range(0, len(points) - degree, degree):
        curve += geometry.flatten_bezier(points[place : place + degree + 1], tolerance)[1:]
    return curve


@flatten.register
def _(shape: kinds.BSpline, tolerance):
    return geometry.flatten_b_spline(shape.points, shape.degree, shape.knots, shape.weights, tolerance)


@flatten.register
def _(shape: kinds.Conic, tolerance):
    knots = 0, 0, 0, 1, 1, 1
    points = shape.start, shape.corner, shape.end
    return geometry.flatten_b_spline(points, 2, knots, (1, shape.weight, 1), tolerance)


@flatten.register
def _(shape: kinds.Outline, tolerance):
    points = []
    for part in shape.parts:
        found = flatten(part, tolerance)
        points += found[1:] if points and found and _meet(points[-1], found[0], tolerance) else found
    if not shape.closed:
        return points
    ended = len(points) > 2 and _meet(points[-1], points[0], tolerance)
    return flatten(points[:-1] if ended else points, tolerance)


def _meet(one, other, tolerance):
    """Whether two ends are the same but for rounding, as a joint between them would face any way."""
    return math.dist(one[:2], other[:2]) <= tolerance / 1000


def strokes(shape, tolerance):
    """What the pen draws for a shape: lists of points."""
    if isinstance(shape, kinds.Lines):
        return shape.lines
    if isinstance(shape, ruling.Hatch):
        return geometry.hatch_lines(boundaries(shape, tolerance), shape.spacing, shape.angle, geometry.MOST_CORNERS)
    if isinstance(shape, kinds.Area):
        return [
            boundary if shape.open and isinstance(boundary, list) else flatten(boundary, tolerance)
            for boundary in shape.boundaries
        ]
    return [flatten(shape, tolerance)]


def boundaries(shape, tolerance):
    """The corners of each boundary of an area, without the first one again at the end."""
    found = [flatten(boundary, tolerance) for boundary in shape.boundaries if boundary]
    return [points[:-1] if points[0] == points[-1] else points for points in found if points]


CURVES = (kinds.Arc, kinds.Ellipse, kinds.Spline, kinds.Bezier, kinds.BSpline, kinds.Conic, kinds.Outline)
STROKES = (kinds.Line, kinds.Lines, ruling.Hatch, *CURVES)


def moved(shape, place, tolerance):
    """A shape somewhere else. Curves stay curves if they can, and are lines to within a tolerance if they can't."""
    if isinstance(shape, list):
        return [place.point(point) for point in shape]
    if place.eye:
        shape, place = _seen(shape, place, tolerance)
    changes = {}
    if getattr(shape, "pen", None):
        changes["pen"] = _moved_pen(shape.pen, place)
    changes |= _moved(shape, place, tolerance)
    if "instead" in changes:
        shape, changes = changes.pop("instead"), {}
    return replace(shape, **changes)


def _seen(shape, place, tolerance):
    """A shape to move to a place with an eye. Something that's all as far away doesn't need the eye any more."""
    if isinstance(shape, (kinds.Text, kinds.Table)):
        return shape, place.seen_at(shape.position)
    if isinstance(shape, (kinds.Arc, kinds.Ellipse)) and place.level:
        return shape, place.seen_at(shape.centre)
    if isinstance(shape, kinds.Picture):
        return shape, place.seen_at(shape.place.point((0.5, 0.5)))  # roughly, if some of it's further off
    if isinstance(shape, ruling.Hatch):
        return kinds.Lines(strokes(shape, tolerance), shape.pen, layer=shape.layer), place
    if isinstance(shape, (kinds.Spline, kinds.Bezier, kinds.BSpline, kinds.Conic)):
        return kinds.Line(flatten(shape, tolerance / (max(place.scale) or 1)), shape.pen, layer=shape.layer), place
    return shape, place


def _moved_pen(pen, place):
    size = math.sqrt(math.prod(place.scale))
    if pen.repeat:
        sizes = {name: getattr(pen.repeat, name) * size for name in ("step", "start", "scale")}
        pen = replace(pen, repeat=replace(pen.repeat, **sizes))
    if pen.on_paper or not (pen.width or pen.dashes):
        return pen
    return replace(pen, width=pen.width * size, dashes=tuple(dash * size for dash in pen.dashes))


@singledispatch
def _moved(shape, place, tolerance):
    """What to change about a shape to move it, or a different shape to use `instead`."""
    raise TypeError(f"Can't move a {type(shape).__name__}")


def _moved_ends(shape, place):
    size = math.sqrt(math.prod(place.scale))
    return {"end_sizes": tuple(length * size for length in shape.end_sizes)} if any(shape.end_sizes) else {}


def _as_line(shape, place, tolerance):
    size = max(place.scale) or 1
    points = [place.point(point) for point in flatten(shape, tolerance / size)]
    return {"instead": kinds.Line(points, _moved_pen(shape.pen, place), layer=shape.layer)}


@_moved.register
def _(shape: kinds.Line, place, tolerance):
    hidden = [tuple(place.point(point) for point in pair) for pair in shape.hidden]
    return {"points": moved(shape.points, place, tolerance), "hidden": hidden} | _moved_ends(shape, place)


@_moved.register
def _(shape: kinds.Lines, place, tolerance):
    return {"lines": [moved(points, place, tolerance) for points in shape.lines]}


@_moved.register
def _(shape: kinds.Arc, place, tolerance):
    if place.level and place.even:
        turn = place.angle
        start, end = (turn - angle if place.mirrored else turn + angle for angle in (shape.start, shape.end))
        centre = place.point(shape.centre)
        changes = {"centre": centre, "radius": shape.radius * place.scale[0], "start": start, "end": end}
        return changes | _moved_ends(shape, place)
    radii = shape.radius, shape.radius
    ellipse = kinds.Ellipse(shape.centre, radii, 0, shape.start, shape.end, shape.pen, layer=shape.layer)
    return {"instead": moved(ellipse, place, tolerance)}


@_moved.register
def _(shape: kinds.Ellipse, place, tolerance):
    if not place.level:
        return _as_line(shape, place, tolerance)
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    # Where the two axes go. They may not be square to each other any more, so find the pair that is.
    u = place.direction((cos * shape.radii[0], sin * shape.radii[0]))
    v = place.direction((-sin * shape.radii[1], cos * shape.radii[1]))
    size = u[0] ** 2 + u[1] ** 2 - v[0] ** 2 - v[1] ** 2
    both = 2 * (u[0] * v[0] + u[1] * v[1])
    turn = math.atan2(both, size) / 2 if abs(both) > 1e-12 * max(abs(length) for length in (*u, *v)) ** 2 else 0
    cos, sin = math.cos(turn), math.sin(turn)
    a = u[0] * cos + v[0] * sin, u[1] * cos + v[1] * sin
    b = v[0] * cos - u[0] * sin, v[1] * cos - u[1] * sin
    way = 1 if a[0] * b[1] - a[1] * b[0] >= 0 else -1
    return {
        "centre": place.point(shape.centre),
        "radii": (math.hypot(*a), math.hypot(*b)),
        "angle": math.atan2(a[1], a[0]),
        "start": (shape.start - turn) * way,
        "end": (shape.end - turn) * way,
    }


@_moved.register
def _(shape: kinds.Spline, place, tolerance):
    if not (place.level and place.even):
        return _as_line(shape, place, tolerance)
    return {"points": moved(shape.points, place, tolerance)}


@_moved.register(kinds.Bezier)
@_moved.register(kinds.BSpline)
@_moved.register(kinds.Marker)
@_moved.register(kinds.Guide)
def _(shape, place, tolerance):
    return {"points": moved(shape.points, place, tolerance)}


@_moved.register
def _(shape: kinds.Conic, place, tolerance):
    return {name: place.point(getattr(shape, name)) for name in ("start", "corner", "end")}


@_moved.register
def _(shape: kinds.Outline, place, tolerance):
    return {"parts": [moved(part, place, tolerance) for part in shape.parts]}


@_moved.register
def _(shape: kinds.Area, place, tolerance):
    fill = shape.fill
    found = {"boundaries": [moved(boundary, place, tolerance) for boundary in shape.boundaries]}
    if all(rule.on_paper for rule in fill.rules):
        return found
    if place.level:
        rules = tuple(rule if rule.on_paper else _moved_rule(rule, place) for rule in fill.rules)
        return found | {"fill": replace(fill, rules=rules)}
    pens = [ruling.pen_of(rule, fill) for rule in fill.rules]
    if fill.back or shape.pen or any(pen != pens[0] for pen in pens):
        return found
    flat = boundaries(shape, tolerance)
    lines = [line for rule in fill.rules for line in ruling.lines(flat, rule, 1)]
    lines = [moved(points, place, tolerance) for points in lines]
    return {"instead": kinds.Lines(lines, _moved_pen(pens[0], place), layer=shape.layer)}


def _moved_rule(rule, place):
    """Lines that are as far apart as each other still are, however they're stretched."""
    cos, sin = math.cos(rule.angle), math.sin(rule.angle)
    along = place.direction((cos, sin))[:2]
    row = rule.shift * cos - rule.spacing * sin, rule.shift * sin + rule.spacing * cos
    row, size = place.direction(row)[:2], math.hypot(*along)
    if not size:
        return rule
    spacing = (along[0] * row[1] - along[1] * row[0]) / size
    shift = (along[0] * row[0] + along[1] * row[1]) / size
    return replace(
        rule,
        angle=math.atan2(along[1], along[0]),
        spacing=abs(spacing),
        shift=-shift if spacing < 0 else shift,
        dashes=tuple(length * size for length in rule.dashes),
        origin=rule.origin and place.point(rule.origin)[:2],
        pen=rule.pen and _moved_pen(rule.pen, place),
    )


@_moved.register
def _(shape: ruling.Hatch, place, tolerance):
    if not (place.level and place.even):
        lines = [moved(points, place, tolerance) for points in strokes(shape, tolerance)]
        return {"instead": kinds.Lines(lines, _moved_pen(shape.pen, place), layer=shape.layer)}
    return {
        "boundaries": [moved(boundary, place, tolerance) for boundary in shape.boundaries],
        "spacing": shape.spacing * place.scale[0],
        "angle": place.angle + (-shape.angle if place.mirrored else shape.angle),
    }


@_moved.register
def _(shape: kinds.Text, place, tolerance):
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    up = -1 if shape.mirrored else 1
    along, above = place.direction((cos, sin)), place.direction((-sin * up, cos * up))
    wider = math.hypot(*along[:2])
    cross = along[0] * above[1] - along[1] * above[0]
    if not wider or not cross:
        # It's edge on.
        return {"position": place.point(shape.position), "height": 0, "width": 0}
    changes = {
        "position": place.point(shape.position),
        "angle": math.atan2(along[1], along[0]),
        "mirrored": cross < 0,
    }
    lean = (along[0] * above[0] + along[1] * above[1]) / abs(cross)
    if abs(lean) > 1e-9:
        changes["slant"] = math.atan(math.tan(shape.slant) + lean)
    if not shape.on_paper:
        changes |= {
            "length": shape.length * wider,
            "width": shape.width * wider,
            "height": shape.height * abs(cross) / wider,
        }
    if shape.along:
        changes["along"] = moved(shape.along, place, tolerance)
    return changes


@_moved.register
def _(shape: kinds.Table, place, tolerance):
    across, up = place.scale
    return {
        "position": place.point(shape.position),
        "widths": [width * across for width in shape.widths],
        "heights": [height * up for height in shape.heights],
        "text_height": shape.text_height * up,
    }


@_moved.register(kinds.Picture)
@_moved.register(kinds.Reference)
def _(shape, place, tolerance):
    return {"place": shape.place.inside(place)}


@_moved.register
def _(shape: kinds.Dimension, place, tolerance):
    points = {name: place.point(point) for name, point in shape.points.items()}
    style = shape.style
    if isinstance(style, kinds.DimensionStyle) and not style.on_paper:
        size = math.sqrt(math.prod(place.scale))
        sizes = ("arrow_size", "height", "gap", "offset", "past")
        style = replace(style, **{name: getattr(style, name) * size for name in sizes})
    return {"points": points, "radius": shape.radius * place.scale[0], "style": style}
