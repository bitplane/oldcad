"""Works out where the lines of a pattern go, as TurboCAD does, and turns what many programs say about one into a `Rule`."""

import itertools
import math
from dataclasses import dataclass

from oldcad.model.shapes import Rule

MOST_LINES = 100000  # and dashes, in one area


@dataclass(frozen=True)
class Family:
    """Lines side by side."""

    angle: float
    start: tuple  # a point that one of them goes through, where its dashes begin
    step: tuple  # how far along the next one begins, and how far away it is
    dashes: tuple = ()  # with less than 0 for a gap


def rule_of(family, pen=None):
    """The same lines as a `Rule`, whose dashes and gaps are always in turn. None of them have to be dashes."""
    along, apart = family.step
    parts = []
    for length in family.dashes:
        if parts and parts[-1][0] == (length >= 0):
            parts[-1][1] += abs(length)
        else:
            parts.append([length >= 0, abs(length)])
    first = 0
    if len(parts) > 1 and not parts[0][0]:
        gap = parts.pop(0)
        first = gap[1]
        if parts[-1][0]:
            parts.append(gap)
        else:
            parts[-1][1] += gap[1]
    elif len(parts) % 2 and len(parts) > 1:
        before = parts.pop()[1]
        first = -before
        parts[0][1] += before
    dashes = tuple(length for _, length in parts) if len(parts) > 1 else ()
    way = math.cos(family.angle), math.sin(family.angle)
    origin = tuple(place + first * part for place, part in zip(family.start, way, strict=True))
    return Rule(family.angle, abs(apart), pen, dashes, (along if apart > 0 else -along) if dashes else 0, origin)


def family_of(rule):
    """A rule at its real size in the words of a pattern, where a gap is less than 0."""
    dashes = tuple(-length if place % 2 else length for place, length in enumerate(rule.dashes))
    return Family(rule.angle, rule.origin or (0, 0), (rule.shift, rule.spacing), dashes)


def strokes(edges, families, windings=False):
    """Lines and dashes in an area, given its corners. It's None if there are too many."""
    found = []
    for family in families:
        cos, sin = math.cos(family.angle), math.sin(family.angle)
        x, y = family.start
        along, apart = family.step
        if not apart:
            continue
        crossings = {}
        for points in edges:
            turned = [
                ((p[0] - x) * cos + (p[1] - y) * sin, ((p[1] - y) * cos - (p[0] - x) * sin) / apart) for p in points
            ]
            for (ax, ay), (bx, by) in itertools.pairwise([*turned, turned[0]]):
                low, high = sorted((ay, by))
                if not high - low < MOST_LINES:
                    return None
                way = 1 if by > ay else -1
                for number in range(math.floor(low) + 1, math.floor(high) + 1):
                    crossings.setdefault(number, []).append((ax + (bx - ax) * (number - ay) / (by - ay), way))
                if len(crossings) > MOST_LINES:
                    return None
        for number, places in crossings.items():
            for start, end in _inside(sorted(places), windings):
                for a, b in _dashes(start - number * along, end - number * along, family.dashes):
                    a, b, up = a + number * along, b + number * along, number * apart
                    found.append(
                        [
                            (x + a * cos - up * sin, y + a * sin + up * cos),
                            (x + b * cos - up * sin, y + b * sin + up * cos),
                        ]
                    )
                    if len(found) > MOST_LINES:
                        return None
    return found


def _inside(places, windings):
    """The parts of a line that are in the area, given where it crosses the edges and which way those go."""
    turns = 0
    for (start, way), (end, _) in itertools.pairwise(places):
        turns += way if windings else 1
        if (turns if windings else turns % 2) and end > start:
            yield start, end


def _dashes(start, end, dashes):
    """The dashes between two places on a line whose pattern begins at 0."""
    length = sum(map(abs, dashes))
    if not length or (end - start) / length * len(dashes) > MOST_LINES:
        yield start, end
        return
    place = math.floor(start / length) * length
    while place < end:
        for dash in dashes:
            if dash >= 0 and place <= end and place + dash >= start:
                yield max(place, start), min(place + dash, end)
            place += abs(dash)
