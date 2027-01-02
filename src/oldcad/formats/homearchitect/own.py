"""Makes dimensions from other programs into 3D Home Architect's.

Its own is a line at one of the angles that a wall can have, with its length in feet and inches, and a line at each end
that goes most of the way to what's measured. It can be for a wall, but doesn't have to be. All the numbers on a plan
have the same height.
"""

import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.formats.homearchitect import tables
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

INCHES = {"in": 1, "ft": 12}  # in the units that it says lengths in
PARTS = 8  # of an inch, that it goes down to
EXACT = 1e-3  # inches
STEP = 15  # degrees between the directions that it has
DRIFT = 0.1  # inches that an end can be away from one
SHORTEST = 12  # inches, so that there's room between the arrows, which always have the same size
NEAR, FAR = 8, 1000  # inches from the line to what's measured, for which it has lines at the ends
ROUGH = 0.07  # inches that those can be out, as they're whole numbers
AWAY = 3  # heights of its letters that a text can be from the middle of the line
BIGGER = 2.5  # times that the letters can get bigger by


@dataclass(frozen=True)
class Ours:
    """A dimension that isn't in a file yet, whose points are the ends of its line."""

    height: float  # inches, of its letters
    length: float  # inches
    sizes: tuple  # how many inches there can be in a unit: the drawing's own, or the file's
    outs: tuple = (0, 0)  # how far each end of what's measured is on the left of the line, in inches

    def fits(self, points):
        """Whether it's still that long, which it isn't in something that was made bigger or smaller."""
        return any(abs(math.dist(*points) * size - self.length) < EXACT for size in self.sizes)


def direction(points):
    """The nearest direction that the program has, in degrees."""
    (ax, ay), (bx, by) = (point[:2] for point in points)
    return round(math.degrees(math.atan2(by - ay, bx - ax)) / STEP) * STEP


def remade(original, same, height=None):
    """A drawing at its real size, with this program's dimensions, and the height of all their numbers.

    The height can be that of a file that there is already. It's what the program calls that, in whole inches.
    """
    if original.unit not in INCHES:
        return original, height  # as the numbers would be other ones
    heights = Counter()

    def find(item):
        found = _look(original, item)
        if found:
            heights[_height(found[0].height * INCHES[original.unit])] += 1

    def make(item):
        found = _look(original, item)
        if not found or height * tables.CAPITAL > BIGGER * found[0].height * INCHES[original.unit]:
            return None
        return _ours(item, original.unit, *found)

    dimensions.remade(original, same, find)
    if not heights:
        return original, height
    height = height or heights.most_common(1)[0][0]
    return dimensions.remade(original, same, make), height


def _height(letters):
    return max(1, round(letters / tables.CAPITAL))


def _look(original, item):
    """What a dimension looks like and the ends of its line, if the program can have one like it."""
    unit = original.unit
    size = INCHES[unit]
    if dimensions.has_another_size(original, item):
        return None
    look = dimensions.look_of(item, 8 / size)
    if not look or not look.straight or dimensions.only_value(look, unit) is None:
        return None
    long = look.measure.value * size
    if long < SHORTEST or abs(long * PARTS - round(long * PARTS)) > EXACT * PARTS:
        return None
    ends = (ax, ay), (bx, by) = look.measure.tips
    off = math.atan2(by - ay, bx - ax) - math.radians(direction(ends))
    if abs(math.sin(off)) * long > DRIFT or math.dist(look.middle, ((ax + bx) / 2, (ay + by) / 2)) > AWAY * look.height:
        return None
    return look, ends


def _ours(item, unit, look, ends):
    shape, size = item.shapes[0], INCHES[unit]
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, pen)
    (ax, ay), (bx, by) = points = [tuple(end[:2]) for end in ends]
    long = math.dist(*points)
    known, outs = [points], (0, 0)
    places = [look.measure.points.get(code) for code in (13, 14)]
    if all(places):
        outs = tuple(
            ((y - v) * (bx - ax) - (x - u) * (by - ay)) / long * size
            for (x, y, *_), (u, v) in zip(places, points, strict=True)
        )
        if all(NEAR < abs(out) < FAR and abs(out - round(out)) < ROUGH for out in outs):
            known += [[place[:2], end] for place, end in zip(places, points, strict=True)]
        else:
            outs = 0, 0
    style = Ours(look.height * size, look.measure.value * size, (size, 1), tuple(map(round, outs)))
    made = Dimension("aligned", named(("first", "second"), points), pen=pen, style=style, layer=shape.layer)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, known)]
    return replace(item, shapes=[made, *others], drawn=None)
