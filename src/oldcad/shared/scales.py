"""Finds a sheet and a scale for a drawing, for programs whose sheets can have any size and any scale."""

import math
import statistics
from dataclasses import dataclass

from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Text
from oldcad.shared.extent import around
from oldcad.shared.simplify import at_real_size

ROOM = 1.05  # how much bigger than the drawing a sheet has to be
STEPS = 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5, 8, 10  # for a scale, times any power of 10


@dataclass
class Paper:
    size: tuple  # in millimetres
    scale: float  # how many times smaller things are on it
    corner: tuple  # where that is in the drawing, in millimetres
    whole: bool  # whether what's drawn is the sheet itself, with several views, so that everything has its size on that
    chosen: bool = False  # the scale isn't the drawing's own


def paper_for(original, sheets, usual, letters):
    """The drawing's own sheet, or the one that fits it best of some sizes, which have their long side first.

    One without a scale gets one that makes it fit the `usual` sheet. `letters` is how many millimetres high a text usually is on paper.
    """
    real = UNITS.get(original.unit, 1)
    whole = bool(original.front and original.views) and at_real_size(original) is original
    if original.front:
        size, scale, corner = original.millimetres, 1, (0, 0)
        if not whole and original.views:
            ((_, view),) = original.views.items()
            scale, inch = view.scale, UNITS.get(original.front.unit, 1)
            places = zip(view.origin, view.corner, strict=True)
            corner = [-(start * real + place * inch * scale) for start, place in places]
        return Paper(size, scale, tuple(0 if abs(place) < 1e-9 * scale else place for place in corner), whole)
    edges = around(original)
    left, bottom, right, top = edges if all(map(math.isfinite, edges)) else (0, 0, 0, 0)
    wide, high = (right - left) * ROOM, (top - bottom) * ROOM
    scale = _find_scale(original, wide, high, real, letters, usual)
    fits = [
        size[::-1] if high > wide else size
        for size in sorted(sheets)
        if max(wide, high) <= size[0] * scale and min(wide, high) <= size[1] * scale
    ]
    size = fits[1 if len(fits) > 1 else 0] if fits else [max(10, math.ceil(side / scale)) for side in (wide, high)]
    here, corner = [length * scale for length in size], (0, 0)
    if left < 0 or bottom < 0 or right > here[0] or top > here[1]:
        corner = (left + right - here[0]) / 2, (bottom + top - here[1]) / 2
    return Paper(tuple(size), scale, corner, whole, scale != 1)


def _find_scale(original, wide, high, real, letters, sheet):
    """How many times smaller a drawing without a sheet has to be, going by its texts and its size."""
    known = {layer.scale for layer in original.layers.values() if layer.scale}
    known |= {item.scale for item in original.everything() if item.scale}
    if len(known) == 1:
        return known.pop()
    long, short = sheet
    fits = max(max(wide, high) / long, min(wide, high) / short)
    tall = [
        shape.height * real
        for item in original.everything()
        for shape in item.picture
        if isinstance(shape, Text) and shape.height and shape.height > 0 and not shape.on_paper
    ]
    if tall:
        middle = statistics.median(tall) / letters
        scale = min(_scales(), key=lambda step: abs(math.log(step / middle)))
        if fits / 4 <= scale <= fits * 8:
            return scale
    if 0.1 < fits <= 1 or not fits:
        return 1
    return at_least(fits)


def at_least(fits):
    """The nearest of the usual scales that makes things small enough."""
    return next(step for step in _scales() if step >= fits)


def _scales():
    """The scales that a drawing can have if it doesn't say."""
    return (step * 10.0**power for power in range(-9, 13) for step in STEPS)
