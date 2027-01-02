"""Draws the lines that an area is hatched with, for any way that a program says them."""

import itertools
import math
from dataclasses import dataclass, field, replace
from functools import lru_cache

from oldcad.model.shapes import BY_LAYER, Area, Fill, Line, Lines, Pen, Rule, Shape
from oldcad.shared import geometry

PIECE = 25  # millimetres to cut a whole line into
MOST_STEPS = 60  # to look for a mark again along its own line
FIGURES = 12  # after the decimal point, that are more than noise
NEAR = 1e-6  # of the distance between two marks


@dataclass
class Hatch(Shape):
    """Parallel lines across an area, for a format that has one set of them at a time. In a drawing it's an `Area`."""

    boundaries: list
    spacing: float
    angle: float = 0
    pen: Pen = field(default_factory=Pen)


@dataclass(frozen=True)
class Mark:
    """A short line that's repeated over an area, in millimetres on paper from its bottom left corner.

    Many programs say a pattern like this. In a drawing it's a `Rule` with dashes.
    """

    start: tuple
    end: tuple
    step: tuple  # how far it is to the next one
    row: tuple  # and to the next row of them


def ruled(pairs):
    """Rules for whole lines on paper, from the angle and the spacing of each."""
    return tuple(Rule(angle, spacing, on_paper=True) for angle, spacing in pairs)


def marked(marks):
    """Rules for short lines on paper."""
    return tuple(filter(None, map(rule_of, marks)))


def alike(fill, other):
    """Whether two fills have the same pattern, whatever its size and colour are."""
    rows = []
    for one in (spaced(fill, 1), spaced(other, 1)):
        rules = [(rule.angle, rule.spacing, rule.shift, *rule.dashes, *(rule.origin or ())) for rule in one.rules]
        rows.append((replace(one, colour=BY_LAYER, rules=()), rules))
    (plain, rules), (same, others) = rows
    return (
        plain == same
        and list(map(len, rules)) == list(map(len, others))
        and all(abs(a - b) < NEAR for pair in zip(rules, others, strict=True) for a, b in zip(*pair, strict=True))
    )


def hatched(boundaries, *rules, **more):
    """An area with nothing on it but some lines, which each have a pen."""
    return Area(boundaries, Fill(rules[0].pen.colour, rules=rules), None, **more)


def same_as(rules, known):
    """How far some rules are turned from the same pattern in its usual size, and how many times bigger they are.

    It's None if they're another pattern. Where the first of them starts doesn't matter.
    """
    if not rules or len(rules) != len(known) or not known[0].spacing > 0 or not rules[0].spacing > 0:
        return None
    turn, size = rules[0].angle - known[0].angle, rules[0].spacing / known[0].spacing
    cos, sin, near = math.cos(turn), math.sin(turn), 1e-4 * rules[0].spacing

    def far(rule, first):
        return tuple(a - b for a, b in zip(rule.origin or (0, 0), first.origin or (0, 0), strict=True))

    for rule, other in zip(rules, known, strict=True):
        (x, y), place = far(other, known[0]), far(rule, rules[0])
        ours = rule.spacing, rule.shift, *rule.dashes, *place
        theirs = other.spacing, other.shift, *other.dashes, x * cos - y * sin, x * sin + y * cos
        if len(ours) != len(theirs) or abs(math.sin((rule.angle - other.angle - turn) / 2)) > 1e-4:
            return None
        if any(abs(a - b * size) > near for a, b in zip(ours[:-2], theirs[:-2], strict=True)):
            return None
        if math.dist(place, (theirs[-2] * size, theirs[-1] * size)) > near:
            return None
    return turn, size


def is_on_paper(fill):
    """Whether its rules are only a pattern on paper, without pens of their own."""
    return all(rule.on_paper and not rule.pen for rule in fill.rules)


def _is_whole(rule):
    return rule.origin is None and not rule.dashes


def pairs(fill):
    """The angle and the spacing of each rule that has whole lines, and no place for them."""
    return tuple((rule.angle, rule.spacing) for rule in fill.rules if _is_whole(rule))


def marks(fill):
    """The short lines of all the other rules."""
    return tuple(mark for rule in fill.rules if not _is_whole(rule) for mark in marks_of(rule))


def spacing(fill):
    """How far apart the lines of a fill are, or 0 if it has none."""
    return next((rule.spacing for rule in sorted(fill.rules, key=lambda rule: not _is_whole(rule))), 0)


def spaced(fill, apart):
    """The same with its lines closer together or further apart, and all the rest of its pattern with them."""
    size = apart / spacing(fill) if spacing(fill) else 1

    def sized(values):
        return values and tuple(round(value * size, 9) for value in values)

    return replace(
        fill,
        rules=tuple(
            replace(
                rule,
                spacing=round(rule.spacing * size, 9),
                shift=round(rule.shift * size, 9),
                dashes=sized(rule.dashes),
                origin=sized(rule.origin),
            )
            for rule in fill.rules
        ),
    )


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
    return bool(fill.rules)


def pen_of(rule, fill):
    """The pen for the lines of a rule."""
    return rule.pen or Pen(colour=fill.colour)


def as_hatches(area, flat=None, millimetre=1):
    """An area with rules, as the separate things that most formats have: a plain area, hatches and its outline.

    A hatch can't say where its dashes are, so a pattern that would fall apart without that is lines, if there
    are some `flat` edges for them.
    """
    fill, found = area.fill, []
    if fill.back:
        found.append(replace(area, fill=replace(fill, colour=fill.back, back=None, rules=()), pen=None))
    fixed = flat and any(rule.dashes and (rule.shift or len(fill.rules) > 1) for rule in fill.rules)
    for rule in fill.rules:
        pen = pen_of(rule, fill)
        if fixed and (drawn := lines(flat, rule, millimetre)):
            found.append(Lines([list(line) for line in drawn], pen, layer=area.layer))
            continue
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
    edges = [point for points in boundaries for point in points]
    left, bottom = min(x for x, _ in edges), min(y for _, y in edges)
    if not rule.dashes:
        return _unbroken(boundaries, rule, size, (left, bottom), most)
    origin = rule.origin
    if not rule.on_paper and origin:
        origin = origin[0] - left, origin[1] - bottom
    rule = replace(rule, origin=origin, pen=None)
    return geometry.repeated_marks(boundaries, marks_of(rule), size, most)


@lru_cache(maxsize=4096)
def marks_of(rule):
    """The short lines that a rule is made of."""
    cos, sin = math.cos(rule.angle), math.sin(rule.angle)
    x, y = rule.origin or (0, 0)
    dashes = rule.dashes or (max(rule.spacing, PIECE), 0)  # a whole line is a dash without a gap
    step = sum(map(abs, dashes))
    row = rule.shift * cos - rule.spacing * sin, rule.shift * sin + rule.spacing * cos
    found, along = [], 0
    for place, dash in enumerate(dashes):
        if not place % 2:
            ends = ((x + far * cos, y + far * sin) for far in (along, along + dash))
            found.append(_clean(Mark(*ends, (step * cos, step * sin), row)))
        along += dash
    return tuple(found)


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
