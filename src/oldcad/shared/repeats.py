"""Lines with a symbol that goes along them over and over, for what can only draw each copy of it."""

import bisect
import itertools
import math
from dataclasses import replace

from oldcad.model.shapes import Place, Reference
from oldcad.shared import curves

FINE = 1e-3  # how far short lines can be from a curve, in steps
MOST = 20000  # copies along one line
LOST = "line-changed: A line with too many symbols along it only has the line"


def of(shape):
    """How a symbol goes along a shape, if one does."""
    pen = getattr(shape, "pen", None)
    return pen.repeat if pen else None


def shown(original):
    """The drawing with copies of the symbols where a file doesn't say what such a line looks like."""
    if not any(map(_is_bare, original.everything())):
        return original
    new = replace(original, notes=[*original.notes])

    def changed(item):
        drawn = [part for shape in item.shapes for part in drawn_as(shape, names, new.note)] if _is_bare(item) else None
        return replace(item, drawn=item.drawn if drawn is None else drawn, children=list(map(changed, item.children)))

    names = {item.id: item.name for item in original.symbols}
    new.objects, new.symbols = list(map(changed, original.objects)), list(map(changed, original.symbols))
    return new


def _is_bare(item):
    return item.drawn is None and any(map(of, item.shapes))


def drawn_as(shape, names, note):
    """A line without its symbol, and then each copy of that. `names` has those of the symbols."""
    repeat = of(shape)
    if not repeat:
        return [shape]
    plain = replace(shape, pen=replace(shape.pen, repeat=None))
    places = None
    if repeat.target in names and repeat.step > 0:
        places = along(curves.strokes(shape, repeat.step * FINE), repeat)
    if places is None:
        note(LOST)
        return [plain]
    copies = [
        Reference(names[repeat.target], place, repeat.target, shape.pen.colour, layer=shape.layer) for place in places
    ]
    return copies if repeat.alone else [plain, *copies]


def along(lines, repeat):
    """The place of each copy, or None if there are too many."""
    found = []
    for points in lines:
        points = [point for point, _ in itertools.groupby(tuple(point[:2]) for point in points)]
        ends = [0, *itertools.accumulate(math.dist(a, b) for a, b in itertools.pairwise(points))]
        count = math.floor((ends[-1] - repeat.start) / repeat.step + 1e-9) + 1
        if len(points) < 2 or count <= 0:
            continue
        if len(found) + count > MOST:
            return None
        for number in range(count):
            at = repeat.start + number * repeat.step
            piece = min(max(bisect.bisect_right(ends, at), 1), len(points) - 1)
            (ax, ay), (bx, by) = points[piece - 1 : piece + 1]
            part = min((at - ends[piece - 1]) / (ends[piece] - ends[piece - 1]), 1)
            origin = ax + (bx - ax) * part, ay + (by - ay) * part
            found.append(Place.at(origin, (repeat.scale, repeat.scale), math.atan2(by - ay, bx - ax)))
    return found
