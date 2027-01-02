"""Turns what's in a Thinking2D file into a general drawing."""

import math
from dataclasses import replace

from oldcad.formats.thinking2d import document as raw
from oldcad.formats.thinking2d import labels, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Text,
    named,
)
from oldcad.shared import parts

PROGRAM = "Thinking2D"
KINDS = {
    raw.LINE: "line",
    raw.BEZIER: "curve",
    raw.POLYGON: "polygon",
    raw.THREAD: "thread",
    raw.RECTANGLE: "rectangle",
    raw.ROUNDED: "round rectangle",
    raw.CIRCLE: "ellipse",
    raw.FILLED_RECTANGLE: "filled rectangle",
    raw.FILLED_ROUNDED: "filled round rectangle",
    raw.FILLED_CIRCLE: "filled ellipse",
    raw.ARC: "arc",
    raw.CHORD: "chord",
    raw.PIE: "pie",
    raw.FILLED_CHORD: "filled chord",
    raw.FILLED_PIE: "filled pie",
    raw.TEXT: "text",
    raw.MEASURE: "dimension",
    raw.FLOOD: "fill brush",
}
FILLED = raw.FILLED_RECTANGLE, raw.FILLED_ROUNDED, raw.FILLED_CIRCLE, raw.FILLED_CHORD, raw.FILLED_PIE
BASE_ONLY = 2  # the number of a polygon whose first two points are all that's drawn
CENTRE = "centre"  # a marker for the cross in the middle of something
ROUND_ENDS = 3  # pixels across, for a line whose ends are seen to be round
PIECES = 8  # of a curve in each wave of a thread
MOST_PIECES = 200000  # in all the threads of a drawing
SAME_WAY = 1e-9  # radians


def convert(document):
    return _Converter(document).run()


def point(values):
    """A place in millimetres."""
    return values[0] / tables.UNIT, values[1] / tables.UNIT


def colour_of(stored):
    return Colour(rgb=tables.rgb(stored))


class _Converter:
    def __init__(self, document):
        self.document = document
        self.pieces = MOST_PIECES

    def run(self):
        self.new = drawing.Drawing(PROGRAM, [], "mm", source=self.document, problem=self.document.problem)
        # Its lines and patterns are as wide as they'd be on paper, if a drawing is at its real size.
        self.new.layers[0] = drawing.Layer(0, Colour(rgb=tables.BLACK), scale=1)
        records = [record for record in self.document.records if record is not None]
        self.new.objects = [self.object(number, record) for number, record in enumerate(records, 1)]
        return self.new

    def object(self, number, record):
        kind = record.kind
        item = drawing.Object(number, KINDS[kind], 0, source=record)
        pen = Pen(colour=colour_of(record.colour))
        if kind == raw.TEXT:
            item.shapes = self.text(record, pen)
        elif kind == raw.MEASURE:
            words = self.words(record)
            ends = [point(place) for place in record.points]
            item.shapes = [
                Dimension("linear", named(("first", "second"), ends), text=words, pen=pen, style=labels.Style())
            ]
            item.drawn, item.worked_out = labels.draw(ends, words, pen), True
        elif kind == raw.THREAD:
            item.shapes = self.thread(record, pen)
        elif kind == raw.FLOOD:
            item.shapes = [Marker("fill", [point(record.points[0])])]
            style, colour = record.numbers
            item.attributes = {"fill style": drawing.Attribute(style), "colour": drawing.Attribute(tables.rgb(colour))}
            self.new.note(
                "fill-lost: What a click with the fill brush filled isn't there, as that depends on the screen"
            )
        elif kind in FILLED:
            self.filled(item, record, pen)
        else:
            self.lines(item, record, pen)
        return item

    # Lines, and what has a line around it.

    def lines(self, item, record, pen):
        if record.kind == raw.LINE:
            width, style = record.numbers
            cross = 0
        elif record.kind == raw.POLYGON:
            width, style, way = record.numbers
            cross = 0
            item.attributes = {"third point": drawing.Attribute(point(record.points[2]))}
            if way != BASE_ONLY:
                self.new.note("line-lost: A polygon is of a kind that oldcad doesn't know, and only has its base line")
        else:
            width, cross, style = record.numbers
        thin = width <= 1
        if thin:
            pen = replace(pen, dashes=tables.DASHES.get(style, ()), on_paper=style in tables.DASHES)
        else:
            pen = replace(pen, width=width * tables.PIXEL, on_paper=True)
        shape = self.edge(record, pen)
        item.shapes = [Line(shape, pen, True) if isinstance(shape, list) else shape]
        # A line that goes nowhere only shows if it's wide.
        nothing = record.kind == raw.LINE and thin and record.points[0] == record.points[1]
        if style == tables.INVISIBLE or nothing:
            item.drawn = []
        elif record.kind == raw.LINE and width >= ROUND_ENDS:
            item.drawn, item.worked_out = [*item.shapes, *_round_ends(shape)], True
        self.cross(item, cross and record.kind != raw.BEZIER)

    def cross(self, item, shown):
        """Add the small cross in the middle, if there is one."""
        if not shown:
            return
        ends = item.source.points[:2]
        x, y = (sum(values) / 2 / tables.UNIT for values in zip(*ends, strict=True))
        size = tables.CROSS
        lines = [[(x - size, y), (x + size, y)], [(x, y - size), (x, y + size)]]
        picture = item.shapes if item.drawn is None else item.drawn
        item.drawn = [*picture, Lines(lines, Pen(colour=tables.CROSS_COLOUR))]
        item.shapes = [*item.shapes, Marker(CENTRE, [(x, y)])]
        item.worked_out = True

    def edge(self, record, pen):
        """What goes round something, or a line. It's a list if that's all straight and joins up."""
        kind, (first, second, *more) = record.kind, [point(place) for place in record.points]
        if kind in (raw.LINE, raw.POLYGON):
            return Line([first, second], pen)
        if kind == raw.BEZIER:
            return Bezier([first, second, *more], pen)
        (left, right), (bottom, top) = (sorted(values) for values in zip(first, second, strict=True))
        if kind in (raw.RECTANGLE, raw.FILLED_RECTANGLE) or left == right or bottom == top:
            return [(left, bottom), (right, bottom), (right, top), (left, top)]
        if kind in (raw.ROUNDED, raw.FILLED_ROUNDED):
            corner = corner_of(right - left, top - bottom)
            return parts.rounded((left, bottom, right, top), corner, corner, pen)
        centre, radii = ((left + right) / 2, (bottom + top) / 2), ((right - left) / 2, (top - bottom) / 2)
        if kind in (raw.CIRCLE, raw.FILLED_CIRCLE):
            return Ellipse(centre, radii, 0, 0, math.tau, pen)
        # It goes anticlockwise from the way to the third point, to the way to the fourth.
        start, end = (math.atan2((y - centre[1]) / radii[1], (x - centre[0]) / radii[0]) % math.tau for x, y in more)
        arc = Ellipse(centre, radii, 0, start, end if end > start + SAME_WAY else end + math.tau, pen)
        if kind == raw.ARC:
            return arc
        return chord(arc) if kind in (raw.CHORD, raw.FILLED_CHORD) else parts.wedge(arc)

    def filled(self, item, record, pen):
        style, cross = record.numbers
        edge, fill = self.edge(record, pen), tables.fill(style, pen.colour)
        item.shapes = [Area([edge], fill, pen)]
        if style in tables.GREYS:
            # There are three colours in these, so they need two areas.
            under = Fill(Colour(rgb=tables.GREY), back=fill.back, dots=tables.GREYS[style])
            item.drawn = [Area([edge], under), Area([edge], replace(fill, back=None), pen)]
        if style != tables.FILLED and style not in tables.RULED and style not in tables.DOTS:
            self.new.note("fill-lost: An area has a fill that the program doesn't have, and is white there")
        self.cross(item, cross)

    def thread(self, record, pen):
        """A wave, which is part of one that goes on for ever from the corner of the sheet."""
        (across, up), (distance, upright) = zip(*record.points, strict=True), record.numbers
        if distance <= 0:
            return []
        along, over = (up, across) if upright else (across, up)
        size = distance * 25  # is as far as one radian goes
        first, last = sorted(along)
        middle, high = sum(over) / 2, abs(over[1] - over[0]) / 2
        if first == last:
            return []
        count = max(1, math.ceil((last - first) / size / (math.tau / PIECES)))
        if count > self.pieces:
            self.new.note("object-lost: A thread has too many waves to draw, and was left out")
            return []
        self.pieces -= count
        step = (last - first) / count
        points = []
        for number in range(count + 1):
            place = first + number * step
            # It's a smooth curve with the right slope at the end of each piece.
            value, slope = high * math.cos(place / size), -high / size * math.sin(place / size)
            if number:
                points.append((place - step / 3, value - slope * step / 3))
            points.append((place, value))
            if number < count:
                points.append((place + step / 3, value + slope * step / 3))
        places = [(middle + value, place) if upright else (place, middle + value) for place, value in points]
        return [Bezier([point(place) for place in places], pen)]

    # Letters.

    def words(self, record):
        found = record.text.decode("cp1252", "replace")
        return "".join(letter for letter in found if letter >= " ")

    def text(self, record, pen):
        words = self.words(record)
        if not words.strip():
            return []
        self.new.note(
            "font-changed: The file doesn't have the font or size of a text, and the program may show another one"
        )
        if len(record.text) > tables.MOST_LETTERS:
            self.new.note(
                f"text-info: What's after the first {tables.MOST_LETTERS} letters of a text may only be noise"
            )
        x, y = point(record.points[0])
        place = x, y - tables.DROP
        shape = Text(place, words, tables.FONT, tables.HEIGHT, tables.WIDTH, pen=pen, proportional=False)
        return [replace(shape, length=len(words) * tables.WIDTH)]


def _round_ends(line):
    """What's at the ends of a wide line. All of one that goes nowhere is only that."""
    places = line.points if line.points[0] != line.points[1] else line.points[:1]
    radius = line.pen.width / 2
    return [Area([Arc(place, radius, 0, math.tau, None)], Fill(line.pen.colour)) for place in places]


def corner_of(wide, high):
    """How far the corners of a round rectangle go. It isn't cut down to fit, which `rounded` does."""
    return (wide + high) / tables.ROUND


def chord(arc):
    """An arc and the straight line between its ends."""
    x, y = arc.centre
    ends = [(x + arc.radii[0] * math.cos(angle), y + arc.radii[1] * math.sin(angle)) for angle in (arc.end, arc.start)]
    return Outline([arc, Line(ends, arc.pen)], arc.pen, True)


def chord_of(outline):
    """The arc of an outline that's a chord, as part of an ellipse."""
    if len(outline.parts) != 2 or not outline.closed or not isinstance(outline.parts[0], Ellipse):
        return None
    arc, line = outline.parts
    if not isinstance(line, Line) or len(line.points) != 2:
        return None
    ends = chord(arc).parts[1].points
    near = max(map(abs, arc.radii)) * parts.CLOSE
    return arc if all(math.dist(a, b) <= near for a, b in zip(line.points, ends, strict=True)) else None
