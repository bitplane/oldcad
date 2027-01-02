"""What BeckerCAD draws for a dimension. The file only has its points, so the program works out the number and the rest.

Everything's in millimetres on the paper here, with y going up.
"""

import math
from dataclasses import dataclass
from fractions import Fraction

from oldcad.formats.beckercad import tables
from oldcad.formats.beckercad.letters import HEIGHT, STANDARD, STEP, WIDTH
from oldcad.model.shapes import Arc, Area, Fill, Line, Pen, Text

BELOW, ABOVE, DIAMETER, MANUAL, MANUAL2, RADIUS, ANGLE, LEADER, LENGTH = 0, 1, 2, 3, 4, 5, 10, 11, 12
MODES = BELOW, ABOVE, DIAMETER, MANUAL, MANUAL2, RADIUS, ANGLE, LEADER, LENGTH  # it draws nothing for the others
THREE = ANGLE, LEADER, LENGTH  # those with a third point
LINE = 0.25  # how thick its lines are, and 0.5 for some of their ends
THICK = 0.5
AWAY = 9  # from what's measured to the line
PAST = 1  # how much further the lines beside it go
TALL = 3.5  # what its letters are on, and how far apart they are
OVER = 1.5  # from the line to the letters
UNDER_ARC, OVER_ARC = 7.25, 3  # from the arc of an angle to the line that they stand on
ARROW, HALF = 2.8, 0.42  # how long an arrow is, and half of how wide
SLASH, RADIUS_OF_RING = 1, 1.25
SPACE = 10  # that's needed beside the text, or the arrows go outside
SIGNS = {"inches": '"', "feet": "'"}  # the program has the one for inches after feet too
OUTSIDE = 5  # how long the lines to those are
SHELF = 10  # the level line of a leader, before its text


@dataclass(frozen=True)
class Setting:
    """What's the same for all the dimensions of a drawing."""

    size: float = 1  # how many of its units a millimetre on the paper is
    precision: float = 10
    unit: str = ""  # what's after each number
    ends: int = tables.ARROW
    fractions: bool = False  # of an inch, a foot or a yard, as the program does until it's told not to


def rounded(value, setting, fractions=False):
    """What a number is when the program has written it."""
    steps = setting.precision if setting.precision > 0 else 1
    value = math.floor(value * steps + 0.5) / steps
    if not fractions:
        return value
    parts = 2 ** (int(steps).bit_length() - 1)  # as many as it can without having more than that
    return math.floor(value * parts + 0.5) / parts


def number(value, setting, fractions=False):
    """A number as the program writes it, which has no more decimals than it needs."""
    value = rounded(value, setting, fractions)
    if not fractions:
        return f"{value:.3f}".rstrip("0").rstrip(".")
    whole, rest = divmod(Fraction(value), 1)
    parts = [str(whole)] if whole or not rest else []
    parts += [str(rest)] if rest else []
    return " ".join(parts)


def says(mode, points, setting):
    """The text of a dimension."""
    a, b, *more = points
    if mode == ANGLE:
        return number(math.degrees(opening(a, b, more[0])), setting) + "°"
    text = number(math.dist(a, b) * setting.size, setting, setting.fractions)
    if setting.fractions:
        text += SIGNS.get(setting.unit.strip(), setting.unit) if setting.unit else ""
    else:
        text += setting.unit
    return {DIAMETER: "ø ", RADIUS: "R ", LEADER: "R "}.get(mode, "") + text


def way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def opening(a, b, corner):
    """How far it is from the first side of an angle round to the second."""
    return (way(corner, b) - way(corner, a)) % math.tau


def moved(point, angle, far):
    return point[0] + far * math.cos(angle), point[1] + far * math.sin(angle)


def readable(angle):
    """The same way or the opposite one, so that letters along it aren't upside down."""
    angle = math.remainder(angle, math.tau)
    return angle - math.copysign(math.pi, angle) if not -math.pi / 2 + 1e-6 < angle <= math.pi / 2 + 1e-6 else angle


def line_of(mode, a, b):
    """The ends of the line, which is beside what's measured if the program chose where."""
    if mode not in (BELOW, ABOVE):
        return a, b
    side = readable(way(a, b)) + (math.pi / 2 if mode == ABOVE else -math.pi / 2)
    return moved(a, side, AWAY), moved(b, side, AWAY)


class Figure:
    """The shapes of one dimension, for a pen with the colour of everything."""

    def __init__(self, mode, points, reach, setting, colour):
        self.mode, self.setting, self.colour = mode, setting, colour
        self.pen = Pen(width=LINE, on_paper=True, colour=colour)
        self.text = says(mode, points, setting)
        self.wide = len(self.text) * TALL
        self.found = []
        a, b, *more = points
        if mode == ANGLE:
            self.angle(a, b, more[0], reach)
        elif mode in (LEADER, LENGTH):
            self.leader(a, b, more[0])
        else:
            self.straight(a, b)

    def line(self, *points):
        self.found.append(Line(list(points), self.pen))

    def end(self, tip, back):
        """An end of a line. `back` is the way from there along the line."""
        thick = Pen(width=THICK, on_paper=True, colour=self.colour)
        if self.setting.ends == tables.SLASH:
            slant = readable(back) + math.pi / 4
            long = SLASH * math.sqrt(2)
            self.found.append(Line([moved(tip, slant, -long), moved(tip, slant, long)], thick))
        elif self.setting.ends == tables.RING:
            self.found.append(Arc(tip, RADIUS_OF_RING, 0, math.tau, thick))
        else:
            self.arrow(tip, back)

    def arrow(self, tip, back):
        tail = moved(tip, back, ARROW)
        corners = [tip, moved(tail, back + math.pi / 2, HALF), moved(tail, back - math.pi / 2, HALF)]
        self.found.append(Area([corners], Fill(self.colour)))

    def letters(self, middle, angle, align="centre"):
        self.found.append(
            Text(
                middle,
                self.text,
                STANDARD,
                TALL * HEIGHT / STEP,
                TALL * WIDTH / STEP,
                angle,
                align=align,
                proportional=False,
                length=self.wide - TALL * (STEP - WIDTH) / STEP,
                pen=self.pen,
            )
        )

    def straight(self, a, b):
        first, second = line_of(self.mode, a, b)
        if first != a:
            for start, end in ((a, first), (b, second)):
                self.line(start, moved(end, way(start, end), PAST))
        along, long = way(first, second), math.dist(first, second)
        outside = self.setting.ends == tables.ARROW and long < self.wide + SPACE
        if not (outside and self.mode == RADIUS):
            self.line(first, second)
        angle, middle = readable(along), ((first[0] + second[0]) / 2, (first[1] + second[1]) / 2)
        if outside:
            for tip, back in ((first, along + math.pi), (second, along))[self.mode == RADIUS :]:
                self.line(tip, moved(tip, back, OUTSIDE))
                self.end(tip, back)
            if self.wide > long:
                right = second if math.cos(along - angle) > 0 else first
                middle = moved(right, angle, OUTSIDE + self.wide / 2)
        else:
            if self.mode != RADIUS:
                self.end(first, along)
            self.end(second, along + math.pi)
        self.letters(moved(middle, angle + math.pi / 2, OVER), angle)

    def leader(self, a, b, knee):
        tip = b if self.mode == LEADER else ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        right = knee[0] >= tip[0]
        shelf = knee[0] + (SHELF if right else -SHELF), knee[1]
        self.line(tip, knee, shelf)
        self.arrow(tip, way(tip, knee))
        self.letters(shelf, 0, "left" if right else "right")

    def angle(self, a, b, corner, reach):
        start, turn = way(corner, a), opening(a, b, corner)
        self.found.append(Arc(corner, reach, start, start + turn, self.pen))
        for at, back in ((start, math.pi / 2), (start + turn, -math.pi / 2)):
            self.end(moved(corner, at, reach), at + back)
        middle = start + turn / 2
        # The tops of the letters are outwards in the upper half, and inwards at the sides and below.
        upper = math.sin(middle) > 1e-6
        inside = moved(corner, middle, reach - (UNDER_ARC if upper else OVER_ARC))
        angle = middle + (-math.pi / 2 if upper else math.pi / 2)
        self.letters(inside, angle)
