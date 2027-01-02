"""Says what any program's dimension is in the model's own words: points with names, and a `DimensionStyle`."""

import math
import re
from dataclasses import replace

from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, DimensionStyle, Line, Numbers, Pen, Text
from oldcad.shared import dimensions
from oldcad.shared.dimensions import (
    ALIGNED,
    ANGULAR,
    DIAMETER,
    ORDINATE,
    RADIUS,
    ROTATED,
    SIDES,
    THREE_POINT,
    towards,
    way_to,
)

NAMES = {
    ROTATED: {13: "first", 14: "second", 10: "line"},
    ALIGNED: {13: "first", 14: "second", 10: "line"},
    ANGULAR: SIDES,
    DIAMETER: {10: "far", 15: "edge"},
    RADIUS: {10: "centre", 15: "edge"},
    THREE_POINT: {13: "start", 14: "end", 15: "corner", 10: "line"},
    ORDINATE: {10: "origin", 13: "first", 14: "second"},
}
LIMIT = re.compile(r"\s*([+-]?[\d.,]+)?\s*")  # of two that say how far off something can be
SIGNS = {"arrow": "arrow", "open": "open", "slash": "slash", "dot": "dot", "circle": "circle", "bullet": "dot"}


def points_of(measure):
    """The points of a measure by their names."""
    names = NAMES[measure.type]
    points = {names[code]: point for code, point in measure.points.items() if code in names}
    if measure.type == ROTATED:
        points["line end"] = towards(points["line"], measure.angle, measure.value or 1)
    elif measure.type == ORDINATE:
        x, y = points["origin"][:2]
        points["way"] = (x + 1, y) if measure.across else (x, y + 1)
    return points


def dimension_of(measure, text="", pen=None, style=None, middle=None):
    """A dimension for a measure, which says what its points are."""
    points = points_of(measure)
    if middle:
        points["text"] = middle
    round_one = {RADIUS: 1, DIAMETER: 0.5}.get(measure.type, 0)
    more = {"pen": pen} if pen else {}
    return Dimension(dimensions.KINDS[measure.type], points, measure.value * round_one, text, style=style, **more)


def style_of(look, millimetre, name=""):
    """The style that something was drawn with. Its sizes are in millimetres on paper, each as long as is given."""
    gaps = [found[0] for found in look.extensions if found]
    pasts = [found[1] for found in look.extensions if found]
    kinds = tuple(SIGNS.get(kind, "") for kind, _ in look.heads)
    line = look.measure.on if look.measure.type in (ANGULAR, THREE_POINT) else None
    above = _above(look, line)
    return DimensionStyle(
        name=name,
        arrows=kinds,
        arrow_size=max((size for _, size in look.heads), default=0) / millimetre,
        arrow_width=look.thin,
        font=look.font,
        height=look.height / millimetre,
        text="above" if above > 0.25 * look.height else "below" if above < -0.25 * look.height else "in line",
        level=abs(look.angle) < 1e-9 and not _is_level(look),
        gap=max(0, abs(above) - _half(look, line)) / millimetre,
        offset=max(gaps, default=0) / millimetre,
        past=max(pasts, default=0) / millimetre,
        sides=tuple(found is not None for found in look.extensions) or (True, True),
        numbers=numbers_of(look.text),
    )


def _is_level(look):
    start, end = look.measure.tips
    return abs(math.sin(dimensions.way_to(start, end))) < 1e-9


def _above(look, line):
    """How far the middle of the text is over the line, the way that the text is turned."""
    start, end = look.measure.tips
    if line:
        centre = look.measure.arc[0]
        return math.dist(centre, look.middle) - math.dist(centre, line)
    if math.dist(start, end) < 1e-12:
        return 0
    up = look.angle + math.pi / 2
    away = dimensions.beside(look.middle, start, end)[1]
    way = dimensions.way_to(start, end) + math.pi / 2
    return away if math.cos(up - way) >= 0 else -away


def _half(look, line):
    """How far the text goes from its middle towards the line, which is further if it's level beside one that isn't."""
    way = way_to(look.measure.arc[0], look.middle) if line else way_to(*look.measure.tips) + math.pi / 2
    words = Text((0, 0), look.text, height=look.height, length=look.length)
    return dimensions.reach_of(words, look.angle, way)


def said(measure, numbers, unit):
    """What a measurement is in some numbers, without the words around it."""
    if measure.type in (ANGULAR, THREE_POINT):
        return _decimals(math.degrees(measure.value), numbers)
    feet = numbers.unit == "ft in"
    to = "in" if feet else numbers.unit or unit
    value = measure.value * numbers.times * UNITS.get(unit, 1) / UNITS.get(to, 1)
    if not feet:
        return _parts(value, numbers.fraction) if numbers.fraction else _decimals(value, numbers)
    # The inches are rounded first, as 11.99 of them can be one more foot.
    finest = numbers.fraction or 10 ** (4 if numbers.decimals is None else numbers.decimals)
    whole, inches = divmod(round(value * finest) / finest, 12)
    return f"{whole:.0f}'-{_parts(inches, numbers.fraction) if numbers.fraction else _decimals(inches, numbers)}\""


def unit_of(look, unit):
    """The unit of what a dimension says, or "" if it's the drawing's or nobody can tell."""
    measure = look.measure
    if measure.type in (ANGULAR, THREE_POINT) or not unit or dimensions.reading(look.text, measure):
        return ""
    for other, size in UNITS.items():
        times = UNITS[unit] / size
        points = {code: tuple(value * times for value in point) for code, point in measure.points.items()}
        if times != 1 and dimensions.reading(look.text, replace(measure, points=points)):
            return other
    return ""


def _decimals(value, numbers):
    text = f"{value:.{4 if numbers.decimals is None else numbers.decimals}f}"
    if "." in text and not (numbers.zeros and numbers.decimals is not None):
        text = text.rstrip("0").rstrip(".")
    return text.replace(".", numbers.point)


def _parts(value, finest):
    """A number with a fraction, such as 6 1/2."""
    whole, above = divmod(round(value * finest), finest)
    if not above:
        return str(whole)
    common = math.gcd(above, finest)
    return f"{whole} " * bool(whole) + f"{above // common}/{finest // common}"


def numbers_of(text):
    """How a number is written, from one that was."""
    if (feet := dimensions.FEET.search(text)) and text[feet.start() : feet.end()].endswith('"'):
        _, inches, _, below = feet.groups()
        decimals = len((inches or "").partition(".")[2])
        before, after = text[: feet.start()].strip(), text[feet.end() :].strip()
        return Numbers("ft in", None if below else decimals, False, int(below or 0), before=before, after=after)
    found = dimensions.NUMBER.search(text)
    if not found:
        return Numbers()
    number, before, after = found.group(), text[: found.start()].strip(), text[found.end() :].strip()
    if "/" in number:
        return Numbers(fraction=int(number.rpartition("/")[2]), before=before, after=after)
    point = "," if "," in number else "."
    _, _, decimals = number.replace(",", ".").partition(".")
    return Numbers(decimals=len(decimals), zeros=decimals.endswith("0"), point=point, before=before, after=after)


def settled(item, usual, millimetre):
    """An object whose dimension says all about how it looks, in the words that any writer can use. What was drawn
    that isn't a part of that comes after it, as texts and lines.

    `usual` is how high the text is if nothing was drawn, and `millimetre` how long one on paper is. It's None if it
    doesn't measure anything, or has more than one line of text.
    """
    look = dimensions.look_of(item, usual)
    if not look or "\n" in look.text:
        return None
    drawn, measure = item.drawn or [], look.measure
    style = style_of(look, millimetre)
    given = item.shapes[0].style
    if isinstance(given, DimensionStyle):
        style = replace(style, name=given.name, numbers=given.numbers)
    colour = next((part.pen.colour for part in drawn if isinstance(part, Line)), look.colour)
    shape = dimension_of(measure, look.text, Pen(colour=colour), style, look.middle)
    shape.points["text end"] = towards(look.middle, look.angle, (look.length or look.height) / 2)
    limits, others = limits_of(item, look)
    if limits:
        numbers = replace(style.numbers, more=value_of(limits[0]), less=-value_of(limits[1]))
        style = replace(style, numbers=numbers)
    if look.straight:
        known, style = _straight(look, style, drawn)
    elif measure.type in (RADIUS, DIAMETER):
        known, style = _round(look, style, drawn, shape.points)
    else:
        known, style = _turned(look, style, drawn, shape.points)
    shape.style = style
    left = [
        Line(list(pair), Pen(colour=colour))
        for pair in dimensions.other_lines(look, drawn, known)
        if not any(
            kind == "slash" and max(math.dist(point, tip) for point in pair) < 1.1 * size
            for (kind, size), tip in zip(look.heads, measure.tips, strict=True)
        )
    ]
    return replace(item, shapes=[shape, *others, *left], drawn=None)


def value_of(text):
    return float(text.replace(",", ".") or 0)


def limits_of(item, look):
    """The two small texts after the number, if it has those, and all of its other texts."""
    texts = [part for part in item.drawn or () if isinstance(part, Text) and part.text.strip()]
    others = [part for part in texts[1:] if part.text.strip() not in look.text]
    if len(others) == 2 and all(LIMIT.fullmatch(part.text) and part.height < look.height for part in others):
        middles = [dimensions.middle_of(part) for part in others]
        ups = [dimensions.beside(place, look.middle, towards(look.middle, look.angle, 1)) for place in middles]
        if all(along > 0 for along, _ in ups) and min(up for _, up in ups) < 0 < max(up for _, up in ups):
            order = sorted(zip(ups, others, strict=True), key=lambda found: -found[0][1])
            return tuple(part.text.strip() for _, part in order), []
    return (), others


def _goes_on(look, drawn, start, end):
    way = way_to(start, end)
    return bool(look.head and dimensions.goes_on(drawn, (start, way + math.pi), (end, way), look.head))


def _straight(look, style, drawn):
    start, end = look.measure.tips
    known = [(start, end)]
    for code, tip, reach in zip((13, 14), (start, end), look.extensions, strict=True):
        point = look.measure.points[code][:2]
        if reach and math.dist(point, tip) > 1e-9:
            known.append((point, tip))
    return known, replace(style, outside=_goes_on(look, drawn, start, end))


def _round(look, style, drawn, points):
    """A radius or diameter, whose line can go on past the circle, or turn a corner on its way to the text."""
    start, end = look.measure.tips
    near, known = look.height / 20, [(start, end)]
    if look.measure.type == DIAMETER:
        style = replace(style, outside=_goes_on(look, drawn, start, end))
        for part in drawn:
            if isinstance(part, Line) and len(part.points) == 3 and not part.closed:
                first, corner, last = (point[:2] for point in part.points)
                for a, b in ((start, end), (end, start)):
                    aside = max(abs(dimensions.beside(point, a, b)[1]) for point in (first, corner))
                    if aside < near and math.dist(corner, b) < math.dist(corner, a):
                        points |= {"line": first, "corner": corner, "line end": last}
                        known.append((corner, last))
                        return known, style
        return known, style
    radius, way = math.dist(start, end), way_to(start, end)
    spans = dimensions.along(drawn, start, end, near) or [(0, radius)]
    low, high = min(min(span) for span in spans), max(max(span) for span in spans)
    far = high if high > radius + look.height and high - radius > radius - low else low
    points["line end"] = towards(start, way, far)
    return known, replace(style, arrows=("", style.arrows[1]))


def _turned(look, style, drawn, points):
    """An angle, whose sides start where they do in the picture."""
    measure = look.measure
    centre, start, end = measure.arc
    radius = math.dist(centre, measure.on)
    tips = [towards(centre, way, radius) for way in (start, end)]
    known = [(centre, tip) for tip in tips]
    arms = dimensions.arms(drawn, measure, look.height / 5)
    for name in ("first", "second", "first end", "second end"):
        points.pop(name, None)
    points |= {"corner": centre, "line": towards(centre, (start + end) / 2, radius)}
    for name, way, arm, tip in zip(("start", "end"), (start, end), arms, tips, strict=True):
        points[name] = towards(centre, way, arm[0]) if arm and 0 < arm[0] < radius else tip
    if any(arms):
        known += [(tip, towards(tip, way + math.pi / 2, radius)) for way, tip in zip((start, end), tips, strict=True)]
    past = look.head and dimensions.goes_past(drawn, centre, radius, (start, end), look.head)
    return known, replace(style, sides=tuple(map(bool, arms)), outside=bool(any(arms) and past), offset=0)
