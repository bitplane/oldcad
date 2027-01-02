"""Makes dimensions from other programs into lines that MicroCAD writes the length beside.

It works that out itself from how many dots a line is long, so a line only gets one if it says the same.
"""

import math
import re
from dataclasses import dataclass, replace

from oldcad.formats.microcad import sizes
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

LETTERS = 8  # dots, for the text of a dimension that has none
AWAY = 4  # heights of its letters that a text can be from where the program writes it
LEAST = 20  # dots, for a line with two arrows that you can still see
FEET = re.compile(r"(\d+)'[ -]*(?:(\d+)\")?")
ENDINGS = {"": (), "in": ('"', "in", '."'), "ft": ("'", "ft"), "mm": ("mm",), "cm": ("cm",), "m": ("m",)}


@dataclass
class Ours:
    """One that the program shows. Its points are the ends of the line, which is as long as it says: in the unit of the
    drawing, or in that of the file."""

    lengths: tuple

    def fits(self, shape):
        long = math.dist(*(point[:2] for point in shape.places))
        return any(math.isclose(long, length, rel_tol=1e-6) for length in self.lengths)


def has_any(drawing):
    return any(isinstance(shape, Dimension) for item in drawing.everything() for shape in item.shapes)


def remade(original, same, screen, unit):
    """A drawing with this program's dimensions, for a screen that's known. `unit` is what a whole one is then."""
    long = UNITS[original.unit] / UNITS[unit] if original.unit in UNITS and unit in UNITS else 1
    return dimensions.remade(original, same, lambda item: _ours(item, long, screen, original.unit))


def _ours(item, long, screen, unit):
    """`long` is how long the drawing's own unit is in that of the file."""
    step = screen.step / long
    dot = step * 2.0**screen.view.zoom
    look = dimensions.look_of(item, LETTERS * dot)
    if not look or not look.straight or not look.head:
        return None
    shape, (a, b) = item.shapes[0], look.measure.tips
    if math.dist(a, b) < LEAST * dot or not _says(look, step, unit):
        return None
    across, up = (
        sizes.LEVEL if abs(a[1] - b[1]) < step / 2 else sizes.UPRIGHT if abs(a[0] - b[0]) < step / 2 else sizes.SLOPING
    )
    size = max(LETTERS * dot, look.height)
    middle = (a[0] + b[0]) / 2 + across * dot, (a[1] + b[1]) / 2 + up * dot
    if math.dist(middle, look.middle) > AWAY * size + look.length / 2:
        return None
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, shape.pen)
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    style = Ours((math.dist(a, b), math.dist(a, b) * long))
    made = Dimension("aligned", named(("first", "second"), [a, b]), 0, shape.text, pen, style, layer=shape.layer)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [(a, b)])]
    return replace(item, shapes=[made, *others], drawn=None)


def _says(look, step, unit):
    """Whether the program would say the same as it does now, which is a length with nothing else."""
    a, b = ([round(value / step) for value in tip[:2]] for tip in look.measure.tips)
    shown, said = int(math.dist(a, b)) * step, look.text.strip()
    if feet := FEET.fullmatch(said):
        size = UNITS["in"] / UNITS.get(unit, UNITS["in"])
        return math.isclose((int(feet[1]) * 12 + int(feet[2] or 0)) * size, shown, abs_tol=size / 100)
    found = dimensions.reading(said, look.measure)
    if not found or found.before.strip() or found.after.strip().lower() not in ("", *ENDINGS.get(unit, ())):
        return False
    part = found.number.partition("/")[2]
    least = 1 / int(part) if part else 10 ** -dimensions.places_of(found.number)
    return abs(shown - look.measure.value) < 0.51 * least
