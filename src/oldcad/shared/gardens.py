"""What the writers for garden programs share, as those have plots that start at 0 and walls without doors."""

import math
from dataclasses import replace

from oldcad.model.buildings import Wall
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Pen, Text

WALL = "wall "  # and its number, for something that was a wall before it was simplified
MARGIN = 0.05  # of the drawing's size, that's left free round it
CLOSE = 1e-6


def with_walls(item, kept):
    """An object whose walls are lines down the middle of them, with gaps for the doors."""
    if item.id in kept:
        return item
    children = [with_walls(child, kept) for child in item.children]
    wall = item.trade
    if not isinstance(wall, Wall) or not wall.length or not item.shapes:
        return replace(item, children=children) if children else item
    lines, along = [], 0
    for hole in sorted(wall.openings, key=lambda hole: hole.along):
        if not hole.sill:
            lines.append((along, max(along, hole.along)))
            along = max(along, hole.along + hole.width)
    lines.append((along, wall.length))

    def at(length):
        share = length / wall.length
        return tuple(a + (b - a) * share for a, b in zip(wall.start[:2], wall.end[:2], strict=True))

    pen = next((shape.pen for shape in item.shapes if getattr(shape, "pen", None)), None) or Pen()
    pen = Pen(width=wall.thickness, colour=pen.colour)
    shapes = [Line([at(a), at(b)], pen) for a, b in lines if b - a > CLOSE]
    return replace(item, word=f"{WALL}{item.id}", shapes=shapes, drawn=None, children=children)


def pairs(before, after):
    """Each object of a changed drawing that was there before, after what it was."""
    were = {item.id: item for item in before}
    return [(were.get(item.id), item) for item in after if item.id in were]


def corners_of(shape):
    """Points that a shape is between."""
    if isinstance(shape, Text):
        return [shape.position[:2]]
    if isinstance(shape, (Arc, Ellipse)):
        radius = shape.radius if isinstance(shape, Arc) else max(shape.radii)
        x, y = shape.centre[:2]
        return [(x - radius, y - radius), (x + radius, y + radius)]
    edges = shape.boundaries if isinstance(shape, Area) else [shape.points]
    return [point[:2] for edge in edges for point in (edge if isinstance(edge, list) else corners_of(edge))]


def round_corners(curve, count=64):
    """The corners of a polygon that looks like a whole circle or ellipse."""
    radii = (curve.radius, curve.radius) if isinstance(curve, Arc) else curve.radii
    turn = 0 if isinstance(curve, Arc) else curve.angle
    cos, sin = math.cos(turn), math.sin(turn)
    x, y = curve.centre[:2]
    found = []
    for number in range(count):
        a, b = radii[0] * math.cos(number * math.tau / count), radii[1] * math.sin(number * math.tau / count)
        found.append((x + a * cos - b * sin, y + a * sin + b * cos))
    return found


def start_of(box):
    """How far to move a drawing so that it's on a plot that starts at 0, and how much to leave free round it."""
    left, low, right, high = box
    size = max(right - left, high - low)
    free = max(size * MARGIN, 1 / 16)
    return [free - least if least < 0 or least > size else 0 for least in (left, low)], free
