"""Makes ST-CAD's own dimensions from those of any drawing.

The file says what's measured, and where the line and the number go. The program draws the rest, and works out the
number. If that would be another one than it was, the words are a text that goes with the dimension. Everything here is
in the unit of the drawing, and all its places are points of the new shape, so that they move together.
"""

import math
import re
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.formats.stcadkrutz import document as raw
from oldcad.formats.stcadkrutz import figures, tables
from oldcad.model.shapes import Dimension, Line, Pen, Text, named
from oldcad.shared import dimensions

HEADS = {"arrow": figures.INSIDE, "open": figures.INSIDE, "slash": figures.INSIDE, "dot": figures.DOTTED}
HEADS |= {"circle": figures.DOTTED, "bullet": figures.DOTTED}
NUMBER = re.compile(r"\d+(?:[.,](\d+))?")
MOST_PLACES = 3
NOTHING = "-"  # the number of a dimension that hasn't got one
ALIKE = 1.15  # how many times bigger a number can be than the others, before it's a text of its own
WAY_OFF = math.radians(3)


@dataclass(frozen=True)
class Made:
    """Which of the program's dimensions something is."""

    kind: int
    ends: tuple
    style: int
    numbers: tuple = ()  # what a radius has besides its points


def look_of(item, usual):
    """How a dimension looks, if it's one that the program could have."""
    drawn = item.drawn
    if drawn and not any(isinstance(part, Text) for part in drawn):
        # One without a number looks as if it had one in the middle of its line.
        measure = dimensions.measure_of(item.shapes[0])
        if not measure or measure.type == dimensions.ORDINATE:
            return None
        place = [sum(values) / 2 for values in zip(*(tip[:2] for tip in measure.tips), strict=True)]
        item = replace(item, drawn=[*drawn, Text(tuple(place), NOTHING, height=usual, width=usual)])
    look = dimensions.look_of(item, usual)
    return look if look and look.text.strip() and "\n" not in look.text else None


def usual(looks, size):
    """How high the numbers of a drawing are, and whether they're in their lines, going by most of them."""
    heights = Counter(round(look.height * size, 2) for look in looks)
    straight = [look for look in looks if look.straight]
    inside = sum(abs(dimensions.beside(look.middle, *look.measure.tips)[1]) < look.height * 0.6 for look in straight)
    return heights.most_common(1)[0][0], 2 * inside > len(straight)


def made(item, look, settings, size, factor, note):
    """An object with a dimension of the program for another one, or None if there's no such thing.

    `settings` is what the drawing has for all of them, with a height in the drawing's unit. `size` is how many
    millimetres there are in that, and `factor` how many times longer things really are.
    """
    measure, drawn = look.measure, item.drawn or []
    if measure.type == dimensions.ORDINATE:
        return None
    if look.straight:
        found = _straight(look, drawn)
    elif measure.type == dimensions.DIAMETER:
        found = _across(look, drawn)
    elif measure.type == dimensions.RADIUS:
        found = _radius(look, drawn)
    else:
        found = _angle(look, drawn)
    if not found:
        return None
    kind, points, ends, numbers, others, way = found
    value = measure.value if kind == raw.ANGLE else measure.value * size
    style = None
    if look.text != NOTHING and factor == 1 and 1 / ALIKE < look.height / settings.height < ALIKE:
        style = _style(kind, value, look.text, settings)
        if style is not None and abs(math.remainder(look.angle - way, math.pi)) > WAY_OFF:
            note("dimension-changed: The numbers of dimensions go along their lines")
    colour = next((part.pen.colour for part in drawn if isinstance(part, Line)), look.colour)
    shapes = []
    if look.text == NOTHING:
        style = raw.NO_NUMBER
    elif style is None:
        style = raw.NO_NUMBER
        place = figures.at(look.middle, look.angle - math.pi / 2, look.height / 2)
        wide = look.length / tables.letters(look.text)
        pen = Pen(colour=look.colour)
        shapes = [
            Text(
                place, look.text, look.font, look.height, wide, look.angle, align="centre", pen=pen, length=look.length
            )
        ]
    # A number is at the line that it's above, or in the middle of it.
    up = 0 if settings.in_line else (0.5 - tables.UP[tables.UNDER]) * settings.height
    points.append(figures.at(look.middle, figures.readable(way) - math.pi / 2, up))
    if "slash" in (kind for kind, _ in look.heads):
        note("dimension-changed: The lines of dimensions end in arrows or dots")
    shape = Dimension(
        "", named(("",) * len(points), points), pen=Pen(colour=colour), style=Made(kind, ends, style, numbers)
    )
    return replace(
        item, shapes=[shape, *shapes, *(Line(list(pair), Pen(colour=colour)) for pair in others)], drawn=None
    )


def _style(kind, value, text, settings):
    """The number that says how a text is written, or None if the program would write something else."""
    found = NUMBER.search(text)
    if not found or len(found[1] or "") > MOST_PLACES:
        return None
    style = len(found[1] or "")
    style |= raw.BRACKETS * text.strip().startswith("(")
    style |= raw.DIAMETER_SIGN * any(sign in text for sign in "ø⌀Ø")
    end = text[found.end() :].strip(" )")
    style |= raw.WITH_UNIT * (bool(end) and kind != raw.ANGLE)
    return style if _plain(figures.written(kind, value, style, settings)) == _plain(text) else None


def _plain(text):
    """What a dimension says, without what makes no difference."""
    text = re.sub(r"\s", "", text).replace("⌀", "ø").replace("Ø", "ø").replace(",", ".").replace('"', "in")
    return re.sub(r"(?<![\d.])0+(?=\d)", "", re.sub(r"(?<!\d)\.", "0.", text.replace("in.", "in")))


def _kind(head, outside):
    kind = HEADS.get(head[0], figures.PLAIN)
    return figures.OUTSIDE if outside and kind == figures.INSIDE else kind


def _straight(look, drawn):
    measure = look.measure
    first, second = (measure.points[code][:2] for code in (13, 14))
    start, end = measure.tips
    if math.dist(start, end) < 1e-9:
        return None
    way = dimensions.way_to(start, end)
    outside = bool(look.head and dimensions.goes_on(drawn, (start, way + math.pi), (end, way), look.head))
    ends = tuple(_kind(head, outside) for head in look.heads)
    others = [
        (point, dimensions.towards(tip, dimensions.way_to(point, tip), reach[1]))
        for point, tip, reach, kind in zip((first, second), (start, end), look.extensions, ends, strict=True)
        if kind == figures.PLAIN and reach and math.dist(point, tip) > 1e-9
    ]
    return raw.LENGTH, [first, second, start, end], ends, (), others, way


def _across(look, drawn):
    """A diameter, which is a length from one side of the circle to the other."""
    start, edge = (look.measure.points[code][:2] for code in (10, 15))
    if math.dist(start, edge) < 1e-9:
        return None
    way = dimensions.way_to(start, edge)
    outside = bool(look.head and dimensions.goes_on(drawn, (start, way + math.pi), (edge, way), look.head))
    ends = tuple(_kind(head, outside) for head in look.heads)
    return raw.LENGTH, [start, edge, start, edge], ends, (), [], way


def _radius(look, drawn):
    centre, edge = (look.measure.points[code][:2] for code in (10, 15))
    radius = math.dist(centre, edge)
    if radius < 1e-9:
        return None
    way = dimensions.way_to(centre, edge)
    spans = dimensions.along(drawn, centre, edge, look.height / 20) or [(0, radius)]
    low, high = min(min(span) for span in spans), max(max(span) for span in spans)
    outside = high > radius + look.height / 20
    whole = low < radius / 20
    kind = _kind(look.heads[1], outside)
    if outside and kind != figures.OUTSIDE:
        whole, outside = True, False
    long = (radius - high) if outside else radius - max(0, low)
    far = dimensions.towards(edge, way, abs(long))
    return raw.RADIUS, [centre, edge, far], (figures.PLAIN if whole else 0, kind), (-1 if outside else 1,), [], way


def _angle(look, drawn):
    measure = look.measure
    centre, start, end = measure.arc
    radius = math.dist(centre, measure.on)
    if not radius > 0:
        return None
    sides = []
    for way, arm in zip((start, end), dimensions.arms(drawn, measure, look.height / 5), strict=True):
        sides.append(dimensions.towards(centre, way, arm[0] if arm and 0 < arm[0] < radius else radius))
    tips = [dimensions.towards(centre, way, radius) for way in (start, end)]
    lean = look.head / radius / 2
    outside = look.head and dimensions.goes_on(
        drawn, (tips[0], start - math.pi / 2 - lean), (tips[1], end + math.pi / 2 + lean), look.head
    )
    ends = tuple(_kind(head, bool(outside)) for head in look.heads)
    aside = dimensions.way_to(centre, look.middle)
    return raw.ANGLE, [centre, *sides, *tips], ends, (), [], aside - math.pi / 2
