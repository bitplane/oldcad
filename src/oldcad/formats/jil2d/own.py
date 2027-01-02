"""Makes JIL2D's own dimensions from those of any drawing.

The file says what's measured, a place for the line or the number, and how to write that. The program works it out and
draws the rest, always the same way: arrows at both ends, and level letters in a gap of the line.
"""

import math
import re
from dataclasses import dataclass, replace

from oldcad.formats.jil2d import figures, letters
from oldcad.model.shapes import Dimension, Pen, Text, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import towards, way_to

ENOUGH = 1e-3  # units that a whole number has to be over, as the program would forget a 32nd part of 32
FURTHEST = 5  # heights of the program's letters that the number can be from where it was
STEEP = 0.4  # how much a line has to go up for letters to be beside it
LEVEL = math.radians(1)  # that a text can lean and still be level


@dataclass(frozen=True)
class Kind:
    """Which of the program's dimensions something is, and how it writes its number."""

    kind: int
    words: str


@dataclass(frozen=True)
class Made(Kind):
    """The same for one that goes into a file."""


def made(item, usual, times, scale, note):
    """An object with a dimension of the program for another one, or None if there's no such thing.

    `usual` is how high the text is if there's none. `times` is how many times bigger the numbers in the file are than
    those of the drawing, as that can have another unit or be at a scale on a sheet. `scale` is how long an inch on paper is in the drawing.
    """
    shape = item.shapes[0]
    if type(shape.style) is Kind and times == 1:
        return replace(item, shapes=[replace(shape, style=Made(shape.style.kind, shape.style.words))], drawn=None)
    look = dimensions.look_of(item, usual)
    if not look or not look.text.strip() or "\n" in look.text:
        return None
    way = {dimensions.ANGULAR: _angle, dimensions.THREE_POINT: _angle}.get(look.measure.type)
    way = way or (_straight if look.straight else _round)
    found = _best(way(look, item.drawn or [], scale), look, scale)
    if not found:
        return None
    kind, points = found
    there = [(x * times, y * times) for x, y in points]
    enough = max(ENOUGH, 4e-7 * max(abs(value) for point in there for value in point))
    words, more = how_written(look.text, figures.measured(kind, there), 1 if kind == figures.ANGLE else times, enough)
    times = 1 if kind == figures.ANGLE else times
    if words is None:
        return None
    if "," in look.text:
        note("dimension-changed: The numbers of dimensions have a point and not a comma")
    points[1 if kind != figures.ANGLE else 2] = _further(kind, points, more / times)
    drawn = figures.draw(kind, points, look.text, scale)
    _compare(look, drawn, item.drawn or [], scale, note)
    roles = ("",) * len(points)
    pen = Pen(colour=look.colour)
    return replace(item, shapes=[Dimension("", named(roles, points), pen=pen, style=Made(kind, words))], drawn=None)


def _best(choices, look, scale):
    """The dimension whose number is nearest to where it was, if that's near enough."""
    found = []
    for kind, points in choices:
        text = next((shape for shape in figures.draw(kind, points, look.text, scale) if isinstance(shape, Text)), None)
        if text:
            found.append((math.dist(dimensions.middle_of(text), look.middle), kind, points))
    off, kind, points = min(found, key=lambda choice: choice[0], default=(math.inf, 0, ()))
    most = FURTHEST * figures.HEIGHT * scale + look.length / 2
    if kind != figures.ANGLE:
        most += look.measure.value  # as there may only be room for it outside
    return (kind, list(points)) if off <= most else None


def _straight(look, drawn, scale):
    measure = look.measure
    first, second = (measure.points[code][:2] for code in (13, 14))
    start, end = measure.tips
    if math.dist(start, end) < 1e-9 * scale:
        return
    middle = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
    along = way_to(start, end)
    if abs(math.sin(along)) < dimensions.STRAIGHTEST:
        kind = figures.LEVEL
    elif abs(math.cos(along)) < dimensions.STRAIGHTEST:
        kind = figures.UPRIGHT
    elif abs(math.sin(along - way_to(first, second))) < dimensions.STRAIGHTEST:
        kind = figures.SLOPING
    else:
        return
    # With arrows outside, the number is beside the first end.
    for a, b in ((first, second), (second, first)):
        yield kind, [a, b, middle]


def _round(look, drawn, scale):
    """A radius or a diameter, with its line to the left or the right of the number."""
    far, edge = (look.measure.points[code][:2] for code in (10, 15))
    whole = look.measure.type == dimensions.DIAMETER
    centre = ((far[0] + edge[0]) / 2, (far[1] + edge[1]) / 2) if whole else far
    radius = math.dist(centre, edge)
    if radius < 1e-9 * scale:
        return
    spans = dimensions.along(drawn, centre, edge, look.height / 20) or [(0, radius)]
    inside = min(min(span) for span in spans) < radius / 20
    kinds = (figures.RADIUS, figures.RADIUS_INSIDE), (figures.DIAMETER, figures.DIAMETER_INSIDE)
    kind = kinds[whole][inside]
    high = figures.HEIGHT * scale
    wide = figures.size_of(look.text, high)[0]
    labels = []
    for side in (1, -1):
        x = look.middle[0] - side * (sum(figures.LANDING) * high + wide / 2)
        if (x > centre[0]) == (side > 0):
            labels.append((x, look.middle[1]))
    # Or else the line goes the way that it did.
    way = way_to(centre, edge)
    labels.append(towards(centre, way, radius + high))
    if abs(math.sin(way)) > STEEP:
        # There's room beside the line. A diameter can go either way.
        labels += [towards(centre, way + turn, high) for turn in (0, math.pi)[: 1 + whole]]
    for label in labels:
        if math.dist(label, centre) > 1e-9 * scale:
            yield kind, [centre, towards(centre, way_to(centre, label), radius), label]


def _angle(look, drawn, scale):
    measure = look.measure
    centre, start, end = measure.arc
    radius = math.dist(centre, measure.on)
    if not radius > 0 or end - start > math.pi:
        return
    sides = []
    for way, arm in zip((start, end), dimensions.arms(drawn, measure, look.height / 5), strict=True):
        near = arm[0] if arm and radius / 100 < arm[0] < radius else radius
        sides.append(towards(centre, way, near))
    lean = look.head / radius / 2
    tips = [towards(centre, way, radius) for way in (start, end)]
    outside = look.head and dimensions.goes_on(
        drawn, (tips[0], start - math.pi / 2 - lean), (tips[1], end + math.pi / 2 + lean), look.head
    )
    label = towards(centre, min(max(_turned(way_to(centre, look.middle), start), start), end), radius)
    first, second = sides if outside else sides[::-1]
    yield figures.ANGLE, [first, centre, second, label]


def _turned(way, start):
    """The same direction, as an angle that's as near as it can be to half a turn on from another."""
    return start + (way - start) % math.tau


def _further(kind, points, more):
    """Where the second point has to be for the measurement to be a bit more."""
    if kind == figures.ANGLE:
        first, corner, second = points[:3]
        ways = way_to(corner, first), way_to(corner, second)
        side = 1 if math.remainder(ways[1] - ways[0], math.tau) >= 0 else -1
        return towards(corner, ways[1] + side * math.radians(more), math.dist(corner, second)) if more else second
    first, second = points[:2]
    if not more:
        return second
    if kind == figures.LEVEL:
        return second[0] + math.copysign(more, second[0] - first[0]), second[1]
    if kind == figures.UPRIGHT:
        return second[0], second[1] + math.copysign(more, second[1] - first[1])
    return towards(second, way_to(first, second), more / (2 if kind in figures.ACROSS else 1))


def how_written(text, value, times=1, enough=ENOUGH):
    """What makes the program write a text for a number, and how much more that has to be. None if nothing does."""
    text = text.translate(letters.LOOKS).strip()
    plain = letters.known(text)
    if plain != text.replace(",", ".") and plain != text or "#" in text:
        return None, 0
    wanted = _same(text)
    for words, more in _choices(text, value, enough, times):
        if _same(figures.written(words, value + more)) == wanted:
            return words, more
    return None, 0


def _choices(text, value, enough, times):
    for match in dimensions.NUMBER.finditer(text):
        before, said, after = text[: match.start()], match[0].replace(",", "."), text[match.end() :]
        if "." in said and "/" not in said:
            whole, places = said.split(".")
            zero = "0" if whole == "0" and value < 1 else ""
            if times != 1 and len(places) == 2:
                # It can work out a number at another size, but that always has two decimals.
                sum_of = f"dimval*{1 / times:.10g}" if times < 1 else f"dimval/{times:.10g}"
                yield f"{before}{'0' * (whole == '0')}#:{sum_of}:{after}", 0
            words = f"{before}{zero}#.{'#' * len(places)}{after}"
            yield words, 0
            # It can be just between two, and have gone to the other one.
            yield words, math.copysign(max(enough / 10, 10 ** -len(places) / 50), float(said) - value)
            continue
        # These lose a 32nd part of 32, so a number that should be whole has to be a bit more.
        yield f"{before}#:frac:{after}", enough
    if "'" in text:
        yield "#:'\":", enough
    if "FT" in text.upper():
        yield "#:ft-in:", enough


def _same(text):
    """What a text says, without what makes no difference."""
    text = re.sub(r"\s+", " ", text.replace(",", ".")).strip()
    text = re.sub(r"(?<=\d)'\s*-?\s*(?=\d)", "' ", text)
    return re.sub(r"(?<=\d)-(?=\d+/\d)", " ", text)


def _compare(look, drawn, before, scale, note):
    """Say what the program does in another way."""
    heads = look.heads[1:] if look.measure.type == dimensions.RADIUS else look.heads
    if any(kind not in ("arrow", "open") for kind, _ in heads):
        note("dimension-changed: The lines of dimensions end in arrows")
    high = figures.HEIGHT * scale
    text = next(shape for shape in drawn if isinstance(shape, Text))
    off = math.dist(dimensions.middle_of(text), look.middle)
    if off > high / 2 or abs(math.remainder(look.angle, math.tau)) > LEVEL or not 0.8 < look.height / high < 1.25:
        note(
            "dimension-changed: The numbers of dimensions are level, in their lines and as big as the program has them"
        )
