"""The arrows and text of a measured line, as the program draws them."""

import math
from dataclasses import dataclass

from oldcad.formats.thinking2d import tables
from oldcad.model.shapes import Line, Pen, Text


@dataclass(frozen=True)
class Style:
    """Says that a dimension is one of the program's own. They all look the same."""


def draw(ends, words, pen):
    """A line with an arrow on each end, and a level text in the middle that hides some of it."""
    (ax, ay), (bx, by) = ends
    long, middle = tables.width(words), ((ax + bx) / 2, (ay + by) / 2)
    pen = Pen(colour=pen.colour)
    lines = _around(ends, middle, long / 2, tables.LABEL_SPACE / 2 if words else 0)
    found = [Line(list(points), pen) for points in lines]
    angle = math.atan2(by - ay, bx - ax)
    for (x, y), way in ((ends[0], angle), (ends[1], angle + math.pi)):
        cos, sin = math.cos(way), math.sin(way)
        long_way, side = tables.ARROW, tables.HALF_ARROW
        corners = [(x + long_way * cos - up * sin, y + long_way * sin + up * cos) for up in (side, -side)]
        found.append(Line([(x, y), *corners], pen, True))
    if words.strip():
        place = middle[0] - long / 2, middle[1] - tables.LABEL_HEIGHT / 2
        letter = long / len(words)
        found.append(
            Text(place, words, "", tables.LABEL_HEIGHT, letter, slant=tables.LABEL_SLANT, pen=pen, length=long)
        )
    return found


def _around(ends, middle, across, up):
    """The parts of a line that aren't in a box round its middle."""
    (ax, ay), (bx, by) = ends
    x, y = abs(bx - ax) / 2, abs(by - ay) / 2
    share = min(across / x if x else math.inf, up / y if y else math.inf) if across and up else 0
    if not share:
        return [ends]
    if share >= 1:
        return []
    left, right = ((middle[0] + side * (bx - ax) / 2, middle[1] + side * (by - ay) / 2) for side in (-share, share))
    return [(ends[0], left), (right, ends[1])]
