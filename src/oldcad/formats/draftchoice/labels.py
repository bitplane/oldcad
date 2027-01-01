"""The lines and text that DraftChoice makes for a label, as its files only have what it's measuring."""

import math
from dataclasses import replace

from oldcad.formats.draftchoice import tables
from oldcad.model.shapes import Arc, Area, Bezier, Line, Text
from oldcad.shared import parts


def measure(metres, unit, decimals, padded=True):
    """A length as the program writes it. The unit is a number from `tables.UNITS`, or something like what it has there."""
    if unit == 5:
        return _feet(metres)
    _, mark, size = unit if isinstance(unit, tuple) else tables.UNITS.get(unit, ("", " ", 1))
    number = f"{metres / size:.{decimals}f}" if size else "<>"
    return f"{number:>6}{' ' if mark else ''}{mark}" if padded else f"{number} {mark}"


def _feet(metres):
    parts_of_inch = round(abs(metres) / 0.0254 * 32)
    feet, left = divmod(parts_of_inch, 12 * 32)
    inches, left = divmod(left, 32)
    text = f"{'-' if metres < 0 else ''}{feet}'-{inches}"
    if left:
        size = math.gcd(left, 32)
        text += f"-{left // size}/{32 // size}"
    return text + '"'


def written(position, text, height, width, angle, pen, align="left"):
    """A text whose place is given in the program's way, a little below its baseline."""
    down = tables.BASELINE * height
    x, y = position[0] - math.sin(angle) * down, position[1] + math.cos(angle) * down
    capital, letter = height * tables.CAPITALS, width * tables.LETTER_WIDTH
    length = width * tables.length_of(text)
    return Text((x, y), text, "0", capital, letter, angle, align=align, pen=pen, length=length)


def head(tip, angle, length, half, kind, pen, fill=None):
    """An arrow, by the number of its type."""
    if kind == 4:
        x, y = length * math.sqrt(0.5), length * math.sqrt(0.5)
        turn = math.cos(angle), math.sin(angle)
        ends = [(x * way, y * way) for way in (-1, 1)]
        return [Line([(tip[0] + a * turn[0] - b * turn[1], tip[1] + a * turn[1] + b * turn[0]) for a, b in ends], pen)]
    if kind > 4:
        return []
    shape = parts.arrow(tip, angle, length, half, tables.ARROWS[kind], pen, fill)
    if fill is None and isinstance(shape, Area):
        shape = Line(shape.boundaries[0], pen, True)
    return [shape]


def dimension(start, step, height, width, look, unit, pen):
    length, angle = math.hypot(*step), math.atan2(step[1], step[0])
    end = start[0] + step[0], start[1] + step[1]
    middle = start[0] + step[0] / 2, start[1] + step[1] / 2
    kind, arrows = look.details >> 4 & 3, look.details >> 6
    text = measure(length, unit, look.details & 15)
    size = height / 2, height / 8
    if kind == 3:
        degrees = math.degrees(math.atan2(abs(step[0]), abs(step[1])))
        minutes = round(degrees * 60)
        way = f"{'N' if step[1] >= 0 else 'S'}{minutes // 60}°{minutes % 60:02}'{'E' if step[0] >= 0 else 'W'}"
        return [Line([start, end], pen), written(middle, f"{text}  {way}", height, width, angle, pen, "centre")]
    if kind == 1:
        turn = angle - math.pi / 2
        return [
            *head(end, angle + math.pi, *size, arrows, pen),
            written(end, text, height, width, turn, pen, "right"),
        ]
    ends = [*head(start, angle, *size, arrows, pen), *head(end, angle + math.pi, *size, arrows, pen)]
    if kind == 0:
        return [Line([start, end], pen), *ends, written(middle, text, height, width, angle, pen, "centre")]
    across, up = abs(math.cos(angle)), abs(math.sin(angle))
    half = tables.length_of(text) * width / 2
    gap = min(half / across if across > 1e-9 else math.inf, height / up if up > 1e-9 else math.inf)
    lines = []
    if gap < length / 2:
        part = 0.5 - gap / length
        near = start[0] + step[0] * part, start[1] + step[1] * part
        far = end[0] - step[0] * part, end[1] - step[1] * part
        lines = [Line([start, near], pen), Line([far, end], pen)]
    place = middle[0], middle[1] - height / 2
    return [*lines, *ends, written(place, text, height, width, 0, pen, "centre")]


def radius(start, step, width, height, look, unit, pen):
    length, angle = math.hypot(*step), math.atan2(step[1], step[0])
    end = start[0] + step[0], start[1] + step[1]
    across = bool(look.details & 0x40)
    text = ("Ø" if across else "R") + measure(length, unit, look.details & 15, padded=False)
    size = height, height / 5, 1, pen
    outside, inside = look.details & 0x10, look.details & 0x20
    left = -1 if step[0] < 0 else 1
    if inside:
        found = [Line([start, (start[0] - left * height, start[1])], pen)]
        found += head(end, angle, *size)
        if across:
            found += head(start, angle + math.pi, *size)
        beside, align = (start[0] - left * 2 * height, start[1]), "right" if left > 0 else "left"
        return [*found, written((beside[0], beside[1] - height / 2), text, height, width, 0, pen, align)]
    found = [Line([start, end], pen), *head(end, angle + math.pi, *size)]
    if across:
        found += head(start, angle, *size)
    if outside:
        corner = end[0] + math.cos(angle) * height, end[1] + math.sin(angle) * height
        found.append(Line([end, corner, (corner[0] + left * height, corner[1])], pen))
        place = corner[0] + left * 2 * height, corner[1] - height / 2
        return [*found, written(place, text, height, width, 0, pen, "left" if left > 0 else "right")]
    middle = start[0] + step[0] / 2, start[1] + step[1] / 2
    return [*found, written(middle, text, height, width, angle, pen, "centre")]


def angle(arc: Arc, size, decimals, pen, left=1e-9):
    """An angle has an arc with an arrow along it at each end. Its number is to the left if its middle is that far."""
    wide, high = size  # which the program swaps
    turn = arc.end - arc.start
    text = f"{abs(math.degrees(turn)):.{decimals}f}"
    way = 1 if turn >= 0 else -1
    length = wide / 2
    found = [arc]
    for at, along in ((arc.start, way), (arc.end, -way)):
        tip = arc.centre[0] + arc.radius * math.cos(at), arc.centre[1] + arc.radius * math.sin(at)
        found += head(tip, at + along * math.pi / 2, length, length / 4, 0, pen)
    middle = (arc.start + arc.end) / 2
    away = 1.05 * (arc.radius + wide)
    x, y = arc.centre[0] + away * math.cos(middle), arc.centre[1] + away * math.sin(middle)
    if math.cos(middle) <= left:
        x -= high * (1.29 + tables.length_of(text))
    return [*found, written((x, y), text, high, wide, 0, pen)]


def leader(tip, step, angle, length, shape, pen):
    end = tip[0] + step[0], tip[1] + step[1]
    slope = math.tan(angle)
    side = math.copysign(abs(step[1] / slope), step[0]) if slope else step[0]
    elbow = tip[0] + side, end[1]
    if shape == 1:
        line = [tip, elbow, end]
    elif shape == 2:
        line = [tip, elbow, end]
        return [Bezier(line, pen, 2), *head(tip, _way(tip, elbow), length, length / 4, 1, pen)]
    elif shape == 3:
        turn = tip[1] + step[1] * 0.75
        line = [tip, (tip[0], turn), (end[0], turn), end]
    elif shape == 4:
        turn = tip[0] + step[0] * 0.75
        line = [tip, (turn, tip[1]), (turn, end[1]), end]
    elif shape == 5:
        line = [tip, end]
    else:
        return []
    return [Line(line, pen), *head(tip, _way(tip, line[1]), length, length / 4, 0 if shape == 1 else 1, pen)]


def balloon(tip, step, radius_, length, pen):
    centre = tip[0] + step[0], tip[1] + step[1]
    away, way = math.hypot(*step), math.atan2(step[1], step[0])
    reach = max(0, away - radius_)
    edge = tip[0] + math.cos(way) * reach, tip[1] + math.sin(way) * reach
    circle = Arc(centre, radius_, 0, math.tau, replace(pen))
    return [circle, Line([tip, edge], pen), *head(tip, way, length, length / 4, 1, pen)]


def _way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])
