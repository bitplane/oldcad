"""What Campus CAD draws for its dimensions, in millimetres on the sheet.

The file has the points of each one and its texts, and the program adds the arrows, which always have the same size.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.campus import document as raw
from oldcad.formats.campus import letters
from oldcad.model.shapes import Arc, DimensionStyle, Line, Numbers, Pen, Text
from oldcad.shared.dimensions import towards, way_to
from oldcad.shared.styles import numbers_of

NOTHING, ARROW, DOT, SLASH, OUTSIDE = 0, 1, 2, 3, 255  # the last is an arrow from the other side
LENGTH, HALF = 2.5, 1 / 3  # of an arrow
ENDS = {"arrow": ARROW, "open": ARROW, "slash": SLASH, "dot": DOT, "circle": DOT}
ROUND = 0.8  # the radius of a dot
SLANTED = 1.5 * math.sqrt(2)  # how far a slash goes each way
INSET = 5  # how far a line goes on past an arrow from the other side
PAST = 2  # how far the sides of an angle go past its arc
SMALLER, APART = 2 / 3, 0.25  # how high the two limits are, in heights of the number, and half the gap between them


@dataclass(frozen=True)
class Parts:
    """The points of one dimension by what they are, with where its two arrows point."""

    tips: tuple  # where each arrow is, and the way from there to its tail
    lines: tuple
    measured: tuple = ()
    arc: tuple = ()  # the centre, the start and how far it goes round


def parts(record):
    """What's in a record."""
    values, ends = record.numbers, record.data[raw.ENDS : raw.PLACES]
    points = list(zip(values[::2], values[1::2], strict=False))
    if record.kind in (raw.LENGTH, raw.POINTS):
        start, end = points[-2:]
        way = way_to(start, end)
        tips = [(start, way), (end, way + math.pi)]
        tips = [_from_outside(*tip) if kind == OUTSIDE else tip for tip, kind in zip(tips, ends, strict=True)]
        if record.kind == raw.POINTS:
            return Parts(tuple(tips), (points,))
        return Parts(tuple(tips), (points[:2], points[2:4], points[4:]), (points[0], points[2]))
    if record.kind == raw.ROUND:
        far, near = points[3:]
        way = way_to(near, far)
        tips = [(far, way + math.pi), (near, way)]
        tips = [_from_outside(*tip) if kind == OUTSIDE else tip for tip, kind in zip(tips, ends, strict=True)]
        return Parts(tuple(tips), (points[:3],))
    sides = points[:4] if record.kind == raw.ANGLE else []
    centre, start = points[len(sides) : len(sides) + 2]
    turn = math.radians(values[-1])
    radius, way = math.dist(centre, start), way_to(centre, start)
    finish = towards(centre, way + turn, radius)
    tips = []
    for place, kind in zip(sides[1::2] or [start, finish], ends, strict=True):
        far = math.dist(centre, place)
        back = 1 if math.dist(place, start) <= math.dist(place, finish) else -1
        # Its tail is on the circle too.
        step = 2 * math.asin(min(1, LENGTH / 2 / far)) if far else 0
        other = -1 if sides and kind == OUTSIDE else 1
        side = way_to(centre, place) + math.copysign(step, turn) * back * other
        tips.append((place, way_to(place, towards(centre, side, far))))
    lines = tuple((point, towards(centre, way_to(centre, tip), math.dist(centre, tip) + PAST))
                  for point, tip in zip(sides[::2], sides[1::2], strict=True))  # fmt: skip
    return Parts(tuple(tips), lines, tuple(sides[::2]), (centre, start, turn))


def _from_outside(tip, way):
    return towards(tip, way, INSET), way + math.pi


def style(record):
    """How a dimension looks, in the model's words."""
    ends = record.data[raw.ENDS : raw.PLACES]
    signs = {ARROW: "arrow", OUTSIDE: "arrow", DOT: "circle", SLASH: "slash"}
    return DimensionStyle(
        arrows=tuple(signs.get(kind, "") for kind in ends),
        arrow_size=LENGTH,
        arrow_width=2 * HALF / LENGTH,
        outside=OUTSIDE in ends,
        font=letters.FONT,
        height=record.letters[3] if record.texts else 0,
        offset=0,
        past=PAST,
        sides=(record.kind in (raw.LENGTH, raw.ANGLE),) * 2,
        numbers=numbers_of(letters.decode(record.texts[0])) if record.texts else Numbers(),
    )


def picture(record, pen, drafter=False):
    """All the lines and texts of a dimension. The Drafter also has lines for the arrows outside an angle."""
    found, thin = parts(record), Pen(colour=pen.colour)
    drawn = [Line(list(points), pen) for points in found.lines]
    if found.arc:
        centre, start, turn = found.arc
        way = way_to(centre, start)
        drawn.append(Arc(centre, math.dist(centre, start), min(way, way + turn), max(way, way + turn), pen))
    if drafter and record.kind == raw.ANGLE:
        beside = len(record.texts[0]) * record.letters[3] if record.texts and record.letters[-1] & raw.BESIDE else 0
        for (tip, way), kind, more in zip(found.tips, record.data[raw.ENDS : raw.PLACES], (beside, 0), strict=True):
            if kind == OUTSIDE:
                drawn.append(Line([tip, towards(tip, way, INSET + PAST + more)], thin))
    for (tip, way), kind in zip(found.tips, record.data[raw.ENDS : raw.PLACES], strict=True):
        if kind in (ARROW, OUTSIDE):
            tail = towards(tip, way, LENGTH)
            sides = [towards(tail, way + turn, HALF) for turn in (math.pi / 2, -math.pi / 2)]
            drawn.append(Line([tip, *sides], thin, closed=True))
        elif kind == DOT:
            drawn.append(Arc(tip, ROUND, 0, math.tau, thin))
        elif kind == SLASH:
            drawn.append(Line([towards(tip, way + math.pi / 4, far) for far in (-SLANTED, SLANTED)], thin))
    return drawn + texts(record, thin)


def texts(record, pen):
    """The number of a dimension, and then its limits, which are smaller and one over the other."""
    number, *limits = record.texts
    x, y, angle, height, lean, _ = record.letters
    first = text((x, y), number, height, math.radians(angle), lean, pen)
    found = [first] if first else []
    for said, up in zip(limits, (height / 2 + APART, height / 2 - APART - SMALLER * height), strict=False):
        place = towards(towards((x, y), math.radians(angle), len(number) * height), math.radians(angle + 90), up)
        limit = text(place, said, SMALLER * height, math.radians(angle), lean, pen)
        found += [limit] if limit else []
    return found


def text(place, said, height, angle, lean, pen, underlined=False):
    """A text, or None if there's nothing to see. Each letter takes up as much as it's high."""
    said = letters.decode(said)
    slant = math.radians(raw.UPRIGHT - lean)
    if not said.strip() and not (said and underlined) or height <= 0 or abs(slant) > math.radians(85):
        return None
    found = Text(place, said, letters.FONT, height * math.cos(slant), height, angle, slant, underlined=underlined)
    return replace(found, pen=pen, length=len(said) * height)
