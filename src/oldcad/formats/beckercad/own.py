"""Makes BeckerCAD's own dimensions from another program's.

The file only has the points, and the program works out the number and puts everything in its own places. So only those
whose number is one that it'd write can be its own. All of a drawing have the same decimals, unit and ends.
"""

import math
from collections import Counter
from dataclasses import replace

from oldcad.formats.beckercad import figures, tables
from oldcad.formats.beckercad.convert import ENDS, ROLES, Ours
from oldcad.model.shapes import Dimension, Line
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

PRECISIONS = 1, 10, 100, 1000
NEAR = 0.5  # millimetres that a line can be from where the program puts it
SAME = 1e-6  # how far off a number can be and still be the same
MOVED = 3  # heights that a text can be from where the program puts it
SMALLER, BIGGER = 0.4, 2.5  # times the height of its letters that a text can be
MARKS = {"slash": tables.SLASH, "dot": tables.RING, "circle": tables.RING, "arrow": tables.ARROW, "open": tables.ARROW}


def remade(original, same, size, setting=None):
    """A drawing with this program's dimensions, and the setting that they have.

    `size` is how many of the drawing's units a millimetre on the paper is. `setting` is for a file that has one.
    """
    usual, unit = figures.TALL * size, original.unit
    found = []

    def see(item):
        look = dimensions.look_of(item, usual)
        value = look and dimensions.only_value(look, unit)
        if value is not None and not dimensions.has_another_size(original, item):
            found.append((look, value, _is_free(item)))

    if setting is None:
        dimensions.remade(original, same, see)
        setting = _setting(found, size, unit)

    def make(item):
        return None if dimensions.has_another_size(original, item) else _ours(item, size, unit, setting)

    return dimensions.remade(original, same, make), setting


def _setting(found, size, unit):
    """The decimals, unit and ends for most of the dimensions."""
    name = next((name for name, (_, ours, times) in tables.UNITS.items() if ours == unit and times == 1), "")
    signs = Counter(_has_unit(look) for look, *_ in found if not _is_angle(look))
    ends = Counter(MARKS[kind] for look, *_ in found for kind, _ in look.heads if kind in MARKS)
    plain = figures.Setting(
        size,
        unit=" " + name if signs[True] > signs[False] else "",
        ends=ends.most_common(1)[0][0] if ends else tables.ARROW,
    )
    choices = [replace(plain, precision=precision) for precision in PRECISIONS]
    if unit == "in" and (plain.unit or not found):  # its feet and yards are too far off for that
        choices.insert(0, replace(plain, unit=" " + name, precision=PRECISIONS[-1], fractions=True))
    return max(choices, key=lambda one: sum(_says(*each, one) for each in found))


def _is_angle(look):
    return "angle" in dimensions.KINDS[look.measure.type]


def _has_unit(look):
    """Whether there's something like mm after the number."""
    said = dimensions.without_sign(look.text.strip(), look.measure).strip()
    return bool(said) and not said[-1].isdigit()


def _is_free(item):
    """Whether a dimension has whatever its program makes of the number, and not some words of its own."""
    return item.shapes[0].text in ("", "<>")


def _says(look, value, free, setting):
    """Whether the program would write the same number. One that's free can have fewer decimals, but not few."""
    near = 0.51 / PRECISIONS[-1] if free and setting.precision == PRECISIONS[-1] and not setting.fractions else 0
    if _is_angle(look):
        return abs(figures.rounded(math.degrees(look.measure.value), setting) - value) <= max(SAME, near)
    shown = figures.rounded(look.measure.value, setting, setting.fractions)
    return abs(shown - value) <= max(SAME * max(1, abs(value)), near) and _has_unit(look) == bool(setting.unit)


def _ours(item, size, unit, setting):
    shape = item.shapes[0]
    if isinstance(shape.style, Ours) and shape.style.setting == setting:
        points = [point[:2] for point in shape.points[: 3 if shape.style.mode in figures.THREE else 2]]
        if _text(shape.style.mode, points, setting) == shape.text:
            return _made(item, shape.style.mode, points, shape.style.reach, setting)
    look = dimensions.look_of(item, figures.TALL * size)
    value = look and dimensions.only_value(look, unit)
    if value is None or not _says(look, value, _is_free(item), setting):
        return None
    if not SMALLER < look.height / (figures.TALL * size) < BIGGER:
        return None
    a, b = look.measure.tips
    for mode, points, reach in _choices(look, size, setting, a, b):
        figure = figures.Figure(mode, [_over(point, size) for point in points], reach / size, setting, None)
        middle = [place * size for place in dimensions.middle_of(figure.found[-1])]
        far = max(MOVED * max(look.height, figures.TALL * size), math.dist(a, b) / 2 if look.straight else 0)
        if math.dist(middle, look.middle) <= far:
            left = _left(look, item, mode) if mode not in (figures.BELOW, figures.ABOVE) else []
            return _made(item, mode, points, reach, setting, left)
    return None


def _over(point, size):
    return tuple(value / size for value in point[:2])


def _text(mode, points, setting):
    return figures.says(mode, [_over(point, setting.size) for point in points], setting)


def _choices(look, size, setting, a, b):
    """Each way that the program has to draw a dimension, with its points, and the best first."""
    measure = look.measure
    if look.straight:
        first, second = (measure.points[code][:2] for code in (13, 14))
        if look.whole and look.gap < NEAR * size and abs(look.past / size - figures.PAST) < NEAR:
            for mode in (figures.ABOVE, figures.BELOW):
                ends = figures.line_of(mode, _over(first, size), _over(second, size))
                if all(math.dist(end, _over(tip, size)) < NEAR for end, tip in zip(ends, (a, b), strict=True)):
                    yield mode, [first, second], 0
        yield figures.MANUAL, [a, b], 0
    elif measure.type == DIAMETER:
        yield figures.DIAMETER, [a, b], 0
    elif measure.type == RADIUS:
        yield figures.RADIUS, [a, b], 0
        # Or it's outside, with a level line to its text.
        wide = len(_text(figures.LEADER, [a, b], setting)) * figures.TALL
        side = 1 if look.middle[0] >= b[0] else -1
        away = side * (wide / 2 + figures.SHELF) * size
        yield figures.LEADER, [a, b, (look.middle[0] - away, look.middle[1] - figures.TALL / 2 * size)], 0
    else:
        # Its sides are as long as they can be, as these are rounded and the angle comes from them.
        corner, reach = measure.arc[0], math.dist(measure.arc[0], a)
        long = max([reach, *(math.dist(corner, measure.points[code][:2]) for code in (13, 14))]) / reach
        sides = [tuple(c + (value - c) * long for c, value in zip(corner, tip, strict=True)) for tip in (a, b)]
        yield figures.ANGLE, [*sides, corner], reach


def _made(item, mode, points, reach, setting, left=()):
    shape = item.shapes[0]
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    kind, roles = ROLES.get(mode, ("aligned", ENDS))
    size = setting.size
    places = list(points)
    if mode in (figures.BELOW, figures.ABOVE):
        first, _ = figures.line_of(mode, *(_over(point, size) for point in points))
        places.append(tuple(value * size for value in first))
        roles = *ENDS, "line"
    made = Dimension(
        kind,
        places,
        figures.TALL * size,
        _text(mode, points, setting),
        pen,
        Ours(mode, reach, setting),
        roles=roles,
        layer=shape.layer,
    )
    return replace(item, shapes=[made, *left], drawn=None, worked_out=False)


def _left(look, item, mode):
    """The lines up to the one with the arrows, which aren't part of these dimensions."""
    pen = replace(item.shapes[0].pen, dashes=(), dots=(), width=figures.LINE, on_paper=True)
    found = []
    if look.straight:
        for code, tip, ends in zip((13, 14), look.measure.tips, look.extensions, strict=True):
            point = look.measure.points[code][:2]
            long = math.dist(point, tip)
            if ends and long:
                angle = figures.way(point, tip)
                found.append([figures.moved(point, angle, far) for far in (ends[0], long + ends[1])])
    elif mode == figures.ANGLE and item.drawn:
        found = [list(pair) for pair in dimensions.other_lines(look, item.drawn, [])]
    return [Line(points, pen) for points in found]
