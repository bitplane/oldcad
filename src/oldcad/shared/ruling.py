"""Draws the lines that an area is hatched with, for any way that a program says them."""

import itertools
import math
from dataclasses import replace
from functools import lru_cache

from oldcad.model.shapes import Hatch, Line, Mark, Pen, Rule
from oldcad.shared import geometry

MOST_STEPS = 60  # to look for a mark again along its own line
FIGURES = 12  # after the decimal point, that are more than noise
NEAR = 1e-6  # of the distance between two marks


def rules_of(fill):
    """All the rules of a fill, also the ones that are still said in an older way."""
    lines = tuple(Rule(angle, spacing, on_paper=True) for angle, spacing in fill.lines)
    return (*fill.rules, *lines, *filter(None, map(rule_of, fill.marks)))


def at_real_size(rule, boundaries, millimetre):
    """A rule with every length as it is in the drawing, and a place that one of its lines really goes through."""
    points = [point[:2] for edge in boundaries for point in edge]
    cos, sin = math.cos(rule.angle), math.sin(rule.angle)
    if rule.origin is None and not rule.dashes:
        origin = min(points, key=lambda point: point[1] * cos - point[0] * sin)
    elif rule.on_paper or rule.origin is None:
        corner = min(x for x, _ in points), min(y for _, y in points)
        origin = tuple(a + b * millimetre for a, b in zip(corner, rule.origin or (0, 0), strict=True))
    else:
        origin = rule.origin
    size = millimetre if rule.on_paper else 1
    dashes = tuple(length * size for length in rule.dashes)
    return replace(
        rule, spacing=rule.spacing * size, shift=rule.shift * size, dashes=dashes, origin=origin, on_paper=False
    )


@lru_cache(maxsize=4096)
def rule_of(mark):
    """The rule for a mark that's repeated over an area, or None if its rows never line up with it."""
    (ax, ay), (bx, by), step, row = mark.start, mark.end, mark.step, mark.row
    long, turn = math.dist(mark.start, mark.end), abs(step[0] * row[1] - step[1] * row[0])
    if not turn:
        return None
    # A dot has no way of its own, so it's a dash with no length along its steps.
    way = ((bx - ax) / long, (by - ay) / long) if long else tuple(value / math.hypot(*step) for value in step)
    size, best = max(math.hypot(*step), math.hypot(*row)), None
    for i in range(MOST_STEPS + 1):
        for j in range(-MOST_STEPS, MOST_STEPS + 1):
            x, y = i * step[0] + j * row[0], i * step[1] + j * row[1]
            along, aside = x * way[0] + y * way[1], y * way[0] - x * way[1]
            if abs(aside) < NEAR * size and abs(along) > NEAR * size and (not best or abs(along) < best):
                best = abs(along)
    if not best:
        return None
    spacing, shift = turn / best, None
    # The nearest of them is the one with the least noise in its last figures.
    for i, j in sorted(
        itertools.product(range(-MOST_STEPS, MOST_STEPS + 1), repeat=2), key=lambda ij: (abs(ij[0]) + abs(ij[1]), ij)
    ):
        x, y = i * step[0] + j * row[0], i * step[1] + j * row[1]
        if abs(y * way[0] - x * way[1] - spacing) < NEAR * size:
            shift = round((x * way[0] + y * way[1]) % best, FIGURES)
            break
    if shift is None:
        return None
    shift = 0 if min(shift, best - shift) < NEAR * size else shift
    dashes = (long, best - long) if best - long > NEAR * size else ()
    return Rule(math.atan2(way[1], way[0]), spacing, None, dashes, shift, (ax, ay), True)


def is_ruled(fill):
    """Whether an area only has lines on it, and isn't filled."""
    return bool(fill.rules or fill.lines or fill.marks)


def pen_of(rule, fill):
    """The pen for the lines of a rule."""
    return rule.pen or Pen(colour=fill.colour)


def as_hatches(area):
    """An area with rules, as the separate things that most formats have: a plain area, hatches and its outline."""
    fill, found = area.fill, []
    if fill.back:
        found.append(replace(area, fill=replace(fill, colour=fill.back, back=None, rules=()), pen=None))
    for rule in fill.rules:
        pen = pen_of(rule, fill)
        if rule.dashes:
            pen = replace(pen, dashes=rule.dashes, on_paper=rule.on_paper)
        found.append(Hatch(area.boundaries, rule.spacing, rule.angle, pen, layer=area.layer))
    for edge in area.boundaries if area.pen else ():
        line = Line(edge, area.pen, not area.open) if isinstance(edge, list) else replace(edge, pen=area.pen)
        found.append(replace(line, layer=area.layer))
    return found


def lines(boundaries, rule, millimetre, most=geometry.MOST_CORNERS):
    """The lines of a rule across an area with some edges. `millimetre` is how long one on paper is."""
    size = millimetre if rule.on_paper else 1
    if not rule.dashes and rule.origin is None:
        return geometry.hatch_lines(boundaries, rule.spacing * size, rule.angle, most)
    cos, sin = math.cos(rule.angle), math.sin(rule.angle)
    edges = [point for points in boundaries for point in points]
    left, bottom = min(x for x, _ in edges), min(y for _, y in edges)
    if not rule.dashes:
        return _unbroken(boundaries, rule, size, (left, bottom), most)
    x, y = rule.origin or (0, 0)
    if not rule.on_paper and rule.origin:
        x, y = x - left, y - bottom
    step = sum(map(abs, rule.dashes))
    row = rule.shift * cos - rule.spacing * sin, rule.shift * sin + rule.spacing * cos
    marks, along = [], 0
    for place, dash in enumerate(rule.dashes):
        if not place % 2:
            ends = ((x + far * cos, y + far * sin) for far in (along, along + dash))
            marks.append(Mark(*ends, (step * cos, step * sin), row))
        along += dash
    return geometry.repeated_marks(boundaries, [_clean(mark) for mark in marks], size, most)


def _clean(mark):
    """A mark without the noise in its last figures, which would put some of them in the next dot of a picture."""
    ends = mark.start, mark.end, mark.step, mark.row
    return Mark(*(tuple(round(value, FIGURES) + 0.0 for value in pair) for pair in ends))


def _unbroken(boundaries, rule, size, corner, most):
    """Whole lines, of which one goes through the origin."""
    cos, sin = math.cos(rule.angle), math.sin(rule.angle)
    spacing = rule.spacing * size
    x, y = (value * size + (start if rule.on_paper else 0) for value, start in zip(rule.origin, corner, strict=True))
    heights = [b * cos - a * sin for points in boundaries for a, b in points]
    if not spacing > 0:
        return []
    # Another lowest corner puts them where they should be, as they're measured from that.
    first = math.ceil((min(heights) - (y * cos - x * sin)) / spacing) * spacing + y * cos - x * sin
    return geometry.hatch_lines(boundaries, spacing, rule.angle, most, first)
