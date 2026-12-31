"""Turns what's in a MultiCAD file into a general drawing."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad import curves, drawing, parts
from oldcad.extent import millimetre
from oldcad.gem.tables import decode
from oldcad.ink import INK, PALETTE, PAPER, WHITE
from oldcad.multicad import document as raw
from oldcad.multicad import letters, tables
from oldcad.shapes import Arc, Area, Ellipse, Fill, Line, Pen

PROGRAM = "MultiCAD"
SHEET = 1  # the number of the one view
SEE_THROUGH, MIXED, OPPOSITE = 2, 3, 4  # writing modes. Any other covers what's behind it
ARROW, ROUND = 1, 2  # what's on the end of a line
ARROW_LENGTH, ARROW_HALF, LEAST_ARROW = 3, 1.5, 3  # in widths of the line, which counts as three dots if it's thinner
DOT = 25.4 / 72  # millimetres on paper, for the few things that are in dots but have to have a size
WHOLE = 359.89  # degrees, as the program makes its own circles go to 359.9
KINDS = {
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.LABEL: "bit image text",
    raw.RECTANGLE: "rectangle",
    raw.POLYGON: "polygon",
    raw.ELLIPSE: "ellipse",
    raw.ELLIPSE_ARC: "elliptical arc",
    raw.POLYLINE: "polyline",
    raw.TEXT: "text",
}


def convert(document):
    return _Converter(document).run()


def unit_of(header):
    """The unit of a drawing, and how many of those there are in each of its own."""
    size = header.inches * drawing.UNITS["in"]
    for unit in tables.UNITS.values():
        if math.isclose(size, drawing.UNITS[unit], rel_tol=1e-3):
            return unit, 1
    return "in", header.inches


def weight_of(width):
    """How many dots across a line is. The Atari only has odd ones."""
    return max(1, width - 1 + width % 2)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.size = 1

    def run(self):
        header = self.document.header
        self.new = drawing.Drawing(PROGRAM, [], paper=WHITE, palette=PALETTE, source=self.document)
        self.new.problem = self.document.problem
        if header:
            self.new.unit, self.size = unit_of(header)
            size = header.size[::-1] if header.landscape else header.size
            self.new.sheet = drawing.Sheet("", size, "mm")
            one, other = header.scale
            self.new.views[SHEET] = drawing.View(scale=one / other, ratio=one / other)
        # How long one on the paper is.
        self.millimetre = millimetre(self.new) * (self.new.views[SHEET].scale if header else 1)
        used = {item.layer for item in self.document.items}
        for number in sorted(used | set(self.document.names)):
            name = self.document.names.get(number, tables.NAMES.get(number, ""))
            self.new.layers[number] = drawing.Layer(number, INK, name)
        for item in self.document.items:
            view = SHEET if header else None
            made = drawing.Object(next(self.numbers), KINDS[item.kind], item.layer, view, source=item)
            made.shapes = self.shapes(item, made)
            self.new.objects.append(made)
            if item.kind in raw.LINES and any(item.look[3:5]):
                self.ends(made, DOT * self.millimetre)
        return self.new

    def shapes(self, item, made):
        numbers = item.numbers
        if item.kind == raw.LABEL:
            return self.label(item, made)
        if item.kind == raw.TEXT:
            return self.text(item, made)
        sizes = [value * self.size for value in numbers[:4]]
        if item.kind in raw.LINES:
            pen = self.pen(*item.look[:3], item.look[5])
            if not pen:
                # It's there, but all of it is left out.
                pen, made.drawn, made.worked_out = Pen(colour=PAPER), [], True
            if item.kind == raw.LINE:
                return [Line([tuple(sizes[:2]), tuple(sizes[2:])], pen)]
            if item.kind == raw.POLYLINE:
                return self.polyline(item, pen)
            return self.arc(item, sizes, pen)
        interior, colour, style, edge, mode = item.look[:5]
        fill = self.fill(interior, colour, style, mode)
        pen = self.pen(1, colour, 1, mode) if edge else None
        if item.kind == raw.POLYGON:
            around = [(x * self.size, y * self.size) for x, y in item.points]
            around = around[:-1] if len(around) > 1 and around[0] == around[-1] else around
        elif item.kind == raw.RECTANGLE:
            x, y, wide, high = sizes
            around = [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)]
        else:
            centre, radii = tuple(sizes[:2]), tuple(abs(size) for size in sizes[2:4])
            line = pen or Pen(colour=INK)
            around = Arc(centre, radii[0], 0, math.tau, line)
            if item.kind == raw.ELLIPSE:
                around = Ellipse(centre, radii, 0, 0, math.tau, line)
        if isinstance(around, list) and len(around) < 3:
            return [Line(around, pen)] if pen and len(around) == 2 else []
        return parts.closed(around, fill, pen)

    def polyline(self, item, pen):
        points = [(x * self.size, y * self.size) for x, y in item.points]
        if len(points) < 2:
            return []
        closed = len(points) > 3 and points[0] == points[-1] and not any(item.look[3:5])
        return [Line(points[:-1] if closed else points, pen, closed)]

    def arc(self, item, sizes, pen):
        """It always goes anticlockwise, however big its angles are."""
        centre = tuple(sizes[:2])
        start, end = item.numbers[-2:]
        turn = end - start
        if turn >= WHOLE or turn <= -WHOLE:
            turn = 360
        turn = math.radians(turn % 360 or (360 if turn else 0))
        start = math.radians(start % 360)
        if item.kind == raw.ARC:
            return [Arc(centre, abs(sizes[2]), start, start + turn, pen)]
        return [Ellipse(centre, (abs(sizes[2]), abs(sizes[3])), 0, start, start + turn, pen)]

    # How things look.

    def mode(self, mode):
        if mode == MIXED:
            self.new.note("Something is drawn as if it covers what's behind it, and the program mixed them")
        return mode

    def colour(self, number):
        return INK if number else PAPER

    def pen(self, width, colour, style, mode):
        """How a line looks, or None if there's nothing of it to see."""
        weight = weight_of(width)
        # Wide lines never have gaps.
        dots = tables.dashes(style if weight == 1 else 1, self.mode(mode) == OPPOSITE)
        return None if dots is None else Pen(weight, dots, colour=self.colour(colour))

    def fill(self, interior, colour, style, mode):
        see_through = self.mode(mode) in (SEE_THROUGH, MIXED, OPPOSITE)
        return tables.fill(interior, style, min(colour, 1), not see_through, mode == OPPOSITE)

    def ends(self, made, dot):
        """What the program draws for a line with something on its ends, whose size is in dots."""
        item, (shape, *_) = made.source, made.shapes or [None]
        if shape is None or made.drawn is not None:
            return
        pen, ends = shape.pen, item.look[3:5]
        wide = max(pen.weight, LEAST_ARROW)
        length, half = ((share * wide + 1) * dot for share in (ARROW_LENGTH, ARROW_HALF))
        if isinstance(shape, (Line, Arc)) and ARROW in ends:
            shape.ends = tuple("arrow" if end == ARROW else "" for end in ends)
            shape.end_sizes = tuple(length if end == ARROW else 0 for end in ends)
        plain = replace(shape, ends=("", "")) if hasattr(shape, "ends") else shape
        flat = curves.strokes(plain, dot / 10)
        if not flat or len(flat[0]) < 2:
            return
        points, extra, thin = flat[0], [], Pen(colour=pen.colour)
        for end in ends:
            tip = points[0]
            if end == ROUND and pen.weight > 1:
                extra.append(Area([Arc(tip, pen.weight * dot / 2, 0, math.tau, thin)], Fill(pen.colour)))
            elif end == ARROW:
                place = next((n for n, point in enumerate(points) if math.dist(point, tip) >= length), len(points) - 1)
                tail = points[place]
                angle = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
                extra.append(parts.arrow(tip, angle, length, half, "delta", thin))
                inside = min(length, math.dist(tip, tail)) / 2
                points = [(tip[0] + inside * math.cos(angle), tip[1] + inside * math.sin(angle)), *points[place:]]
            points = points[::-1]
        if extra:
            made.drawn, made.worked_out = [Line(points, pen), *extra], True

    # Texts.

    def label(self, item, made):
        """A text in the Atari's own letters, whose size is in dots of a printer."""
        angle, points, effects, colour, _ = struct.unpack(">H4B", item.look)
        text = decode(item.text)
        if not text.strip():
            return []
        place = tuple(value * self.size for value in item.numbers)
        pen = Pen(colour=self.colour(colour))
        size = letters.DOT * self.millimetre
        shape, made.drawn = letters.label(place, text, math.radians(angle / 10), points, effects, pen, size)
        made.worked_out = True
        return [shape]

    def text(self, item, made):
        text = decode(item.text)
        x, y, angle, size = item.numbers
        _, font, interior, colour, style, edge, orientation, mode = item.look
        size *= self.size
        if not text.strip() or not size > 0:
            return []
        name = letters.FONTS[min(font, 3)]
        pen = Pen(colour=self.colour(colour))
        angle = math.radians(angle % 360)
        shape = letters.placed((x * self.size, y * self.size), text, name, size, angle, orientation, pen)
        if name in letters.SOLID:
            fill = self.fill(interior, colour, style, mode)
            made.drawn, made.worked_out = letters.filled(shape, fill, pen if edge else None), True
        return [shape]
