"""Shows what's in a file that only has symbols to put in drawings, as there's nothing else in one to see."""

import math

from oldcad.model.drawing import Object
from oldcad.model.shapes import BY_LAYER, Place, Reference

IN_A_ROW = 8
GAP = 0.2  # between them, in sizes of the biggest
SHOWN = "symbol-info: The symbols of a library are only side by side to be seen, as it has no places for them"


def show(new, symbols, numbers, word="symbol", layer=None, colour=BY_LAYER, **more):
    """Put a copy of each symbol in rows. They come with the left, bottom, right and top of each, in the drawing's unit.

    `numbers` gives the copies theirs, and anything else is for the objects that they're in.
    """
    new.is_library = True
    boxes = [_sorted(box) for _, box in symbols]
    wide = max((right - left for left, _, right, _ in boxes), default=0)
    high = max((top - bottom for _, bottom, _, top in boxes), default=0)
    gap = GAP * max(wide, high) or 1
    for number, ((symbol, _), (left, bottom, _, _)) in enumerate(zip(symbols, boxes, strict=True)):
        row, column = divmod(number, IN_A_ROW)
        place = Place.at((column * (wide + gap) - left, -row * (high + gap) - bottom))
        copy = Reference(symbol.name, place, symbol.id, colour)
        new.objects.append(Object(next(numbers), word, layer, shapes=[copy], name=symbol.name, **more))
    if symbols:
        new.note(SHOWN)


def around(points):
    """The box round some points."""
    found = [point[:2] for point in points if all(map(math.isfinite, point[:2]))]
    return (*map(min, zip(*found, strict=True)), *map(max, zip(*found, strict=True))) if found else (0, 0, 0, 0)


def _sorted(box):
    if not all(map(math.isfinite, box)):
        return 0, 0, 0, 0
    left, bottom, right, top = box
    return min(left, right), min(bottom, top), max(left, right), max(bottom, top)
