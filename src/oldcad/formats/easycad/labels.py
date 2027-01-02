"""Draws dimensions as EasyCAD does, since the file only has the points and the number of a style."""

import math

from oldcad.formats.easycad import document as raw
from oldcad.formats.fastcad import document as fastcad
from oldcad.formats.fastcad.labels import MARGIN, Drawer, middle_of, outside, towards, way_to
from oldcad.model.shapes import Arc, Dimension, Line, named

START, END = 1, 2  # flags: which of the lines from what's measured are drawn
DIAMETER = 0x10
OUTSIDE = 1  # a flag of a radius or diameter: its text is at the end of a line that goes on from the edge
SLANTED = 4
OVER, UNDER, ALONG = 1, 2, 0x10  # how the text of a style goes
STEPS = 64
FIT = 4  # arrows have to fit beside the text, or they go outside


def dimension(entity, style, fonts, pen):
    """A dimension, and the lines and texts that it's drawn with."""
    label = fastcad.Label(
        style.font, style.arrow, 0, style.height, style.past, style.gap, style.arrow_length, style.arrow_height,
        0, 0, 0, style.places, style.before, style.after, b"",
    )  # fmt: skip
    draw = {raw.LENGTH: _length, raw.ANGLE: _angle, raw.RADIUS: _radius}[entity.kind]
    return draw(Drawer(label, fonts, pen), entity.body, style)


def is_moved(entity):
    """Whether somebody put the text of a dimension somewhere else."""
    return any(entity.body[-12:])


def _chord(found, way, height):
    """How much of a line through the middle of a text is in the space that it gets."""
    if not found:
        return 0
    margin = 2 * MARGIN * height
    cos, sin = abs(math.cos(way - found.angle)), abs(math.sin(way - found.angle))
    return min((found.length + margin) / max(cos, 1e-9), (height + margin) / max(sin, 1e-9))


def _length(self, body, style):
    (flags,) = raw.numbers("H", body, 2)
    values = raw.numbers("9f", body, 4)
    first, second, line, line_end = points = [values[place : place + 2] for place in range(1, 9, 2)]
    way, found, arrow = way_to(line, line_end), [], style.arrow_length
    for start, end, shown in ((first, line, flags & START), (second, line_end, flags & END)):
        if shown and math.dist(start, end) > style.gap:
            up = way_to(start, end)
            found += self.line(towards(start, up, style.gap), towards(end, up, style.past))
    turn = 0
    if style.flags & ALONG:
        turn = math.remainder(way, math.pi)
        turn = math.pi / 2 if turn < -math.pi / 2 + 1e-6 else turn
    level = abs(math.sin(way)) < 1e-6
    side = {OVER: 1, UNDER: -1}.get(style.flags & (OVER | UNDER), 0) if level or style.flags & ALONG else 0
    lift = side * (MARGIN + 0.5) * style.height
    words, middle = self.words(math.dist(line, line_end)), middle_of(line, line_end)
    text = self.text(words, towards(middle, turn + math.pi / 2, lift), angle=turn)
    if math.dist(line, line_end) >= _chord(text, way, style.height) + FIT * arrow:
        parts = [[line, line_end]] if side else outside([line, line_end], self.around(text, middle))
        found += [Line(part, self.pen) for part in parts]
        found += self.head(line, way) + self.head(line_end, way + math.pi)
    else:
        found += self.line(line, towards(line, way + math.pi, 2 * arrow)) + self.head(line, way + math.pi)
        tail = towards(line_end, way, 2 * arrow)
        ahead = 1 if math.cos(way - turn) >= -1e-6 else -1  # whether the text goes on to its right
        if not level and not style.flags & ALONG:
            ahead = -1 if math.sin(way) < 0 and math.cos(way) < 1e-6 or math.cos(way) < -1e-6 else 1
            jog = tail[0] + ahead * arrow, tail[1]
            found += [Line([line_end, tail, jog], self.pen)]
            tail = jog
        elif side:
            tail = towards(tail, way, text.length if text else 0)
            found += self.line(line_end, tail)
        else:
            found += self.line(line_end, tail)
        found += self.head(line_end, way)
        away = -(text.length if text else 0) if side else MARGIN * style.height
        start = towards(towards(tail, turn, ahead * away), turn + math.pi / 2, lift)
        text = self.text(words, start, 3 if ahead > 0 else 5, turn)
    kind = "aligned" if flags & SLANTED else "linear"
    roles = "first", "second", "line", "line end"
    return Dimension(kind, named(roles, points), pen=self.pen), [*found, *filter(None, [text])]


def _arc(self, centre, radius, start, end):
    return [Arc(centre, radius, start, end, self.pen)] if radius and start != end else []


def _angle(self, body, style):
    (flags,) = raw.numbers("H", body, 2)
    x, y, radius, start, turn, *leaders = raw.numbers("7f", body, 4)
    centre, end, arrow = (x, y), start + turn, style.arrow_length
    found = []
    for at, length, shown in ((start, leaders[0], flags & START), (end, leaders[1], flags & END)):
        if shown:
            found += self.line(towards(centre, at, length + style.gap), towards(centre, at, radius + style.past))
    words = self.words(math.degrees(abs(turn)), after="°")
    middle = towards(centre, start + turn / 2, radius)
    text = self.text(words, middle)
    way, lean = math.copysign(1, turn), arrow / (2 * radius) if radius else 0
    ends = towards(centre, start, radius), towards(centre, end, radius)
    if radius * abs(turn) >= _chord(text, start + turn / 2 + math.pi / 2, style.height) + FIT * arrow:
        arc = [towards(centre, start + turn * step / STEPS, radius) for step in range(STEPS + 1)]
        for part in outside(arc, self.around(text, middle)):
            sides = [start + turn / 2 + math.remainder(way_to(centre, point) - start - turn / 2, math.tau)
                     for point in (part[0], part[-1])]  # fmt: skip
            found += _arc(self, centre, radius, *sides)
        found += self.head(ends[0], start + way * (math.pi / 2 + lean))
        found += self.head(ends[1], end - way * (math.pi / 2 + lean))
    else:
        tail = 2 * arrow / radius if radius else 0
        found += _arc(self, centre, radius, start - way * tail, start) + _arc(
            self, centre, radius, end, end + way * tail
        )
        found += self.head(ends[0], start - way * (math.pi / 2 + lean))
        found += self.head(ends[1], end + way * (math.pi / 2 + lean))
        on = start - way * (tail + math.pi / 2)  # which way the arc goes on from there
        corner = towards(centre, start - way * tail, radius)
        text = self.text(words, towards(corner, on, _chord(text, on, style.height) / 2))
    points = [centre, *ends, middle]
    roles = ("corner", "start", "end", "") if turn >= 0 else ("corner", "end", "start", "")
    return Dimension("angle", named(roles, points), radius, pen=self.pen), [*found, *filter(None, [text])]


def _radius(self, body, style):
    (flags,) = raw.numbers("H", body, 2)
    x, y, radius, angle, length = raw.numbers("5f", body, 4)
    whole = bool(flags & DIAMETER)
    centre, edge = (x, y), towards((x, y), angle, radius)
    words = self.words(radius * 2 if whole else radius, before="Ø" if whole else "R")
    far = towards(centre, angle, -radius) if whole else centre
    found, tip = [], towards(edge, angle, length)
    if flags & OUTSIDE:
        side = 1 if (math.cos(angle) >= -1e-6) == (length >= 0) else -1
        tail = tip[0] + side * style.arrow_length, tip[1]
        if style.inside:
            found += self.line(far, edge)
        found.append(Line([edge, tip, tail], self.pen))
        text = self.text(words, (tail[0] + side * MARGIN * style.height, tail[1]), 3 if side > 0 else 5)
    else:
        tip, middle = edge, middle_of(far, edge)
        turn = math.remainder(angle, math.pi) if style.flags & ALONG else 0
        text = self.text(words, middle, angle=turn)
        found += [Line(part, self.pen) for part in outside([far, edge], self.around(text, middle))]
    across = style.inside or not flags & OUTSIDE
    found += self.head(edge, angle + math.pi if across or length < 0 else angle)
    found += self.head(far, angle) if whole and across else []
    kind = "diameter" if whole else "radius"
    shape = Dimension(kind, named(("centre", "edge", ""), [centre, edge, tip]), radius, pen=self.pen)
    return shape, [*found, *filter(None, [text])]
