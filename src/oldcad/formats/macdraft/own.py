"""Makes dimensions from other programs into MacDraft's.

Its own is a line with two arrows and a level label in the middle, and it works out what that says. So the lines up to
what's measured are loose ones beside it.
"""

import math
import re
from dataclasses import replace

from oldcad.formats.macdraft import tables
from oldcad.model.shapes import Dimension, Line, named
from oldcad.shared import dimensions

LETTERS = 9  # points, for those of a dimension that has none
SIZES = 9, 10, 12  # points, for the letters of a label, whose box has no room for more
AWAY = 3  # heights of its letters that a text can be from the middle of the line
ARROW = 9  # points, for its length with a thin line
LEAST_PART = 64  # no fractions of an inch smaller than this, as nobody writes those
ENDINGS = {"mm": ("mm",), "cm": ("cm",), "m": ("m",), "in": ('"', "in"), "ft": ("'", "ft")}
METRIC = ("mm", "cm", "dm", "m")


def has_decimals(original):
    """Whether the lengths in a drawing are written with a decimal point."""
    texts = [shape.text for item in original.everything() for shape in item.shapes if isinstance(shape, Dimension)]
    return any(re.search(r"\d\.\d", text) for text in texts) and not any("/" in text for text in texts)


def remade(original, same, paper):
    """A drawing with this program's dimensions, for a paper whose scale is known."""
    return dimensions.remade(original, same, lambda item: _ours(item, paper, paper.step, original.unit))


def _ours(item, paper, size, unit):
    look = dimensions.look_of(item, LETTERS * paper.point / size)
    if not look or not look.straight or not look.head or look.measure.value <= 0:
        return None
    shape, (a, b) = item.shapes[0], look.measure.tips
    drawn = item.drawn or dimensions.picture(look.measure, shape.text, look.height, shape.pen)
    middle, way = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), math.atan2(b[1] - a[1], b[0] - a[0])
    if math.dist(middle, look.middle) > AWAY * look.height:
        return None
    pen = replace(shape.pen, dashes=(), dots=())
    tall = look.height * size / paper.point / tables.CAPITALS
    letters = min(SIZES, key=lambda known: abs(known - tall))
    label = _label(look, [[value * size for value in point] for point in (a, b)], letters, paper, unit)
    if not label or not _has_room(*label, math.dist(a, b) * size / paper.point, way):
        return None
    text, style = label
    made = Dimension("linear", named(("first", "second"), [a, b]), text=text, pen=pen, style=style, layer=shape.layer)
    others = [Line(list(pair), pen, layer=shape.layer) for pair in dimensions.other_lines(look, drawn, [(a, b)])]
    return replace(item, shapes=[made, *others], drawn=None)


def _label(look, points, letters, paper, unit):
    """What the program would say, and to how many places, or None if that's another number or has other words."""
    said = look.text.strip()
    found = dimensions.reading(said, look.measure)
    places = dimensions.places_of(found.number) if found and "." in found.number else tables.Label.places
    shape = Dimension("linear", named(("first", "second"), points), style=tables.Label(min(places, 4), letters))
    if paper.kind != tables.METRIC:
        text = paper.label(shape, 0)
    elif "." in (text := paper.label(shape, METRIC.index(unit) if unit in METRIC else 0)):
        return None  # as the program garbles most of those
    if " ".join(said.split()) == " ".join(text.split()):
        return text, shape.style
    if not found or found.before.strip() or found.after.strip().lower() not in ("", *ENDINGS.get(unit, ())):
        return None
    if (part := re.search(r"/(\d+)", text)) and int(part[1]) > LEAST_PART:
        return None
    return text, shape.style


def _has_room(text, style, long, way):
    """Whether the label leaves enough of a line to see, in points."""
    wide, high = style.size * tables.room_for(text, False) + 6, 18
    cos, sin = abs(math.cos(way)), abs(math.sin(way))
    hidden = min(wide / cos if cos > 1e-9 else math.inf, high / sin if sin > 1e-9 else math.inf)
    return long > hidden + 2 * ARROW
