"""What the first QCad has in its DXF files that no other program does."""

import math
from dataclasses import replace

from oldcad.dxf import dimensions, tables

SMALL = 0.5  # how tall a tolerance is, in heights of the number before it


def wording(value, measure, rounding, angle_places):
    """What a dimension says, and its upper and lower tolerances, from what's to go in place of the number and those."""
    label, upper, lower = (*(part.strip() for part in value.split(";", 2)), "", "")[:3]
    if label in ("", "ø"):
        angle = measure.type in (dimensions.ANGULAR, dimensions.THREE_POINT)
        places = angle_places if angle else -math.floor(math.log10(rounding)) if rounding > 0 else 4
        number = dimensions.written(measure, min(max(places, 0), 8))
        label = f"Ø{number}" if label else number
    return label, upper, lower


def measured(entity, measure):
    """The measure of a radius, whose second point is where its text is and not on the circle."""
    centre, on, radius = *measure.points.values(), abs(entity.number(40))
    away = math.dist(centre, on)
    if not radius or not away:
        return measure
    on = tuple(a + (b - a) * radius / away for a, b in zip(centre, on, strict=True))
    return replace(measure, points=dict(zip(measure.points, (centre, on), strict=True)))


def with_tolerances(text, upper, lower):
    """A dimension's text with its tolerances after it, one above the other and smaller."""
    if not upper and not lower:
        return [text]
    height = text.height * SMALL
    gap = height / 2
    longest = max(map(tables.length_of, (upper, lower))) * height
    cos, sin = math.cos(text.angle), math.sin(text.angle)

    def at(along, up):
        x, y = text.position[:2]
        return x + along * cos - up * sin, y + along * sin + up * cos

    start = (text.length - gap - longest) / 2 + gap
    found = [replace(text, position=at(-(gap + longest) / 2, 0))]
    for words, up in ((upper, 0.6 * text.height), (lower, -0.1 * text.height)):
        if words:
            length = tables.length_of(words) * height
            found.append(
                replace(text, position=at(start, up), text=words, height=height, width=text.width * SMALL,
                        align="left", length=length)
            )  # fmt: skip
    return found
