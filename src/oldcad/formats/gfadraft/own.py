"""Makes GFA-Draft's own dimensions from those of any drawing.

They only go along what they measure, and have no lines to that. An end is an arrow, a short line across it or nothing. Everything here is in the unit of the drawing, and all
its places are points of the new shape, so that they move together.
"""

import math
from dataclasses import dataclass, replace

from oldcad.model.shapes import Dimension, Line, Pen, Text, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import towards, way_to

NAMES = {1: b"\x01\0ngth\0\0", 4: b"\x04length\0"}  # of the two groups of one, by their kinds
ARROW = 3.0, 0.4  # millimetres that one is long, and half as wide
SLASH = 2.0  # millimetres that a line across an end goes each way
ARROWS = "arrow", "open"


@dataclass(frozen=True)
class Made:
    """What's at the two ends of a dimension, and how its text looks. That starts at the third point of the shape, and how
    high and how long it is are the ways from there to the last two."""

    heads: tuple
    bold: bool = False


def made(item, usual, paper, note):
    """An object with a dimension of the program for another one, or None if it doesn't have such a thing.

    `usual` is how high the text is if there's none, and `paper` how long a millimetre on the sheet is.
    """
    look = dimensions.look_of(item, usual)
    if not look or "\n" in look.text or not look.straight and look.measure.type != dimensions.DIAMETER:
        return None
    start, end = look.measure.tips
    if math.dist(start, end) < 1e-9:
        return None
    half = math.remainder(look.angle, math.pi / 2)
    if abs(half) > math.radians(1):
        return None  # as its text would be lines, and not one that the program can find
    drawn = item.drawn or []
    if look.head and dimensions.goes_on(drawn, (start, way_to(end, start)), (end, way_to(start, end)), look.head):
        return None  # with arrows from outside
    bold = next((part.bold for part in drawn if isinstance(part, Text) and part.text.strip()), False)
    texts = [part for part in drawn if not isinstance(part, Line) and getattr(part, "text", "").strip()]
    heads = tuple("arrow" if kind in ARROWS else kind and "slash" or "" for kind, _ in look.heads)
    if {kind for kind, _ in look.heads if kind} - {*ARROWS, "slash"}:
        note("dimension-changed: The ends of dimensions are arrows or short lines, as the program has nothing else")
    elif look.head and not 0.8 < look.head / paper / ARROW[0] < 1.25:
        note("dimension-changed: The arrows of dimensions have the size that the program gives them")
    begin = towards(look.middle, look.angle, -look.length / 2)
    begin = towards(begin, look.angle - math.pi / 2, look.height / 2)
    points = [start, end, begin, towards(begin, look.angle, look.height), towards(begin, look.angle, look.length)]
    colour = next((part.pen.colour for part in drawn if isinstance(part, Line)), look.colour)
    left = [
        Line(list(pair), Pen(colour=colour))
        for pair in dimensions.other_lines(look, drawn, [(start, end)])
        if not _crosses(look, pair)
    ]
    shape = Dimension("", named(("",) * 5, points), 0, look.text, Pen(colour=colour), Made(heads, bold))
    return replace(item, shapes=[shape, *texts[1:], *left], drawn=None)


def _crosses(look, pair):
    """Whether a line is the one across an end."""
    middle = [(a + b) / 2 for a, b in zip(*pair, strict=True)]
    heads = zip(look.heads, look.measure.tips, strict=True)
    return any(kind == "slash" and math.dist(middle, tip) < size / 4 for (kind, size), tip in heads)


def drawn(style, start, end):
    """The lines of a dimension in millimetres, and whether each of them is at an end of it."""
    yield [start, end], False
    way = way_to(start, end)
    for head, tip, back in zip(style.heads, (start, end), (way, way + math.pi), strict=True):
        if head == "arrow":
            sides = [
                towards(towards(tip, back, ARROW[0]), back + side, ARROW[1]) for side in (math.pi / 2, -math.pi / 2)
            ]
            yield [sides[0], tip, sides[1], sides[0]], True
        elif head:
            yield [towards(tip, way + math.pi / 4, -SLASH), towards(tip, way + math.pi / 4, SLASH)], True
