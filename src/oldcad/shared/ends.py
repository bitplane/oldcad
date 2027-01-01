"""What the Atari draws on the ends of lines, whose size is in dots."""

import itertools
import math
from dataclasses import replace

from oldcad.model.shapes import Arc, Area, Fill, Line, Pen
from oldcad.shared import curves, parts

ARROW, ROUND, FLAT = 1, 2, 3  # as the programs count them. Anything else is flat too
ARROW_LENGTH, ARROW_HALF, LEAST_ARROW = 3, 1.5, 3  # in widths of the line, which counts as three dots if it's thinner


def arrow_size(weight, dot):
    """How long an arrow is, and half of how wide."""
    return tuple((share * max(weight, LEAST_ARROW) + 1) * dot for share in (ARROW_LENGTH, ARROW_HALF))


def with_ends(shape, ends, dot):
    """A line or an arc with something on its ends, given how long a dot is, and the shapes that it's drawn with.

    There aren't any of those if there's nothing on it.
    """
    pen = shape.pen
    length, half = arrow_size(pen.weight, dot)
    whole = shape
    if isinstance(shape, (Line, Arc)) and ARROW in ends:
        names = tuple("arrow" if end == ARROW else "" for end in ends)
        whole = replace(shape, ends=names, end_sizes=tuple(length if name else 0 for name in names))
    flat = curves.strokes(shape, dot / 10)
    if not flat or len(flat[0]) < 2:
        return whole, None
    points, extra, thin = flat[0], [], Pen(colour=pen.colour)
    if sum(itertools.starmap(math.dist, itertools.pairwise(points))) < length:
        # There's no room for an arrow, and the Atari makes the end round instead.
        ends = [ROUND if end == ARROW else end for end in ends]
    for end in ends:
        tip = points[0]
        if end == ROUND and pen.weight > 1:
            extra.append(Area([Arc(tip, pen.weight * dot / 2, 0, math.tau, thin)], Fill(pen.colour)))
        elif end == ARROW:
            place = next((n for n, point in enumerate(points) if math.dist(point, tip) >= length), len(points) - 1)
            tail = points[place]
            angle = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
            extra.append(parts.arrow(tip, angle, length, half, "delta", thin))
            inside = min(length, math.dist(tip, tail)) / 2
            points = [(tip[0] + inside * math.cos(angle), tip[1] + inside * math.sin(angle)), *points[place:]]
        points = points[::-1]
    return whole, [Line(points, pen), *extra] if extra or whole is not shape else None
