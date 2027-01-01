"""Turns the records of a STudent-CAD2 drawing into a general drawing."""

import math
from dataclasses import replace

from oldcad.formats.gem import tables as gem
from oldcad.formats.gem.ends import ARROW, ROUND, with_ends
from oldcad.formats.gem.ink import INK, PALETTE, PAPER
from oldcad.formats.gem.tables import BOLD, ITALIC, UNDERLINED
from oldcad.formats.multicad.convert import weight_of
from oldcad.formats.multicad.letters import edges
from oldcad.formats.multicad.tables import dashes
from oldcad.formats.studentcad import document as raw
from oldcad.formats.studentcad import letters
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Pen, Text
from oldcad.shared import parts

PROGRAM = "STudent-CAD2"
UNITS = 100  # in what the program calls a millimetre when it opens a drawing
DOT = 10  # units to a dot of the screen at the zoom factor 1
WINDOW = 6180, 3170  # units that the window shows then
PAGE = 4  # the factor that shows the whole width of the sheet
FACTORS = 1, 1.4, 1.8, 2, 3, PAGE  # from the usual one on
CORNER = 10  # dots across and up in each round corner
DEEPEST = 60  # macros inside macros
OWN_PICTURE = "the program's own picture"  # to fill something with
NAMES = {
    raw.BOX: "filled rectangle",
    raw.ROUNDED: "filled rounded rectangle",
    raw.CIRCLE: "filled circle",
    raw.ELLIPSE: "filled ellipse",
    raw.SLICE: "slice of a circle",
    raw.ELLIPSE_SLICE: "slice of an ellipse",
    raw.ARC: "arc",
    raw.ELLIPSE_ARC: "elliptical arc",
    raw.LINE: "line",
    raw.TEXT: "text",
    raw.PLAIN_BOX: "rectangle",
    raw.PLAIN_ROUNDED: "rounded rectangle",
    raw.PLAIN_CIRCLE: "circle",
    raw.PLAIN_ELLIPSE: "ellipse",
}


def convert(document, factor=None):
    """The drawing. Letters, round corners and arrows are the size that they have at a zoom factor.

    Without one, it's the least that has room for the whole drawing in the program's window.
    """
    return _Converter(document, factor).run()


def factor_for(width, height):
    """The zoom factor to look at something that's this many units wide and high."""
    return next((one for one in FACTORS if width <= WINDOW[0] * one and height <= WINDOW[1] * one), PAGE)


def usual_factor(document):
    boxes = [one.reach for one in document.records if one.type == raw.SIMPLE and one.visible]
    if not boxes:
        return 1
    left, top, right, bottom = zip(*boxes, strict=True)
    return factor_for(max(right) - min(left), max(bottom) - min(top))


class _Converter:
    def __init__(self, document, factor):
        self.document = document
        self.factor = factor or usual_factor(document)
        self.dot = DOT * self.factor / UNITS

    def run(self):
        self.new = drawing.Drawing(PROGRAM, [], paper=PAPER.rgb, palette=PALETTE, source=self.document)
        self.new.problem = self.document.problem
        self.sized = False  # whether anything has a size that's in dots
        made = [self.object(number, record) for number, record in enumerate(self.document.records, 1)]
        parents = self.parents()
        # Things are drawn in the order of the file, but it doesn't matter where in that a macro is itself.
        first = [math.inf if one.type == raw.MACRO else place for place, one in enumerate(self.document.records)]
        for place, record in enumerate(self.document.records):
            above = parents[place]
            while record.type != raw.MACRO and above is not None:
                first[above], above = min(first[above], place), parents[above]
        for place in sorted(range(len(made)), key=first.__getitem__):
            parent = parents[place]
            (self.new.objects if parent is None else made[parent].children).append(made[place])
        if self.sized and self.factor != 1:
            what = "Letters, round corners and arrows have one size on the screen, so they're as at the zoom factor"
            self.new.note(f"{what} {self.factor:g}")
        return self.new

    def parents(self):
        """The place in the file of the macro that each record is in, or None."""
        records = self.document.records
        macros = {}
        for place, record in enumerate(records):
            if record.type == raw.MACRO:
                macros.setdefault(record.id, place)
        inside = [macros.get(record.parent) if record.parent else None for record in records]
        depths = {None: 0}
        for place, record in enumerate(records):
            if record.parent and inside[place] is None:
                self.new.note("Something is in a macro that isn't in the file")
            way = []
            while place not in depths and place not in way:
                way.append(place)
                place = inside[place]
            if place not in depths:
                self.new.note("A macro that's inside itself was taken out")
                inside[place] = None
                way = way[: way.index(place) + 1]
                depths[way.pop()] = 1
            for one in reversed(way):
                depths[one] = depths[inside[one]] + 1
                if depths[one] > DEEPEST:
                    self.new.note(f"There are more than {DEEPEST} macros in each other")
                    inside[one], depths[one] = None, 1
        return inside

    def object(self, number, record):
        if record.type == raw.MACRO:
            return drawing.Object(number, "macro", name=record.title, visible=record.visible, source=record)
        kind = record.kind
        made = drawing.Object(number, NAMES.get(kind, "unknown"), visible=record.visible, source=record)
        if kind == raw.TEXT:
            self.text(record, made)
        elif kind in NAMES:
            self.shape(record, made)
        else:
            self.new.note(f"There's an object of kind {kind}, which the program doesn't draw either")
        return made

    def at(self, x, y):
        return x / UNITS, -y / UNITS

    def pen(self, look):
        weight = weight_of(look.width)
        # Wide lines never have gaps.
        return Pen(weight, dashes(look.line if weight == 1 else 1), colour=INK if look.colour else PAPER)

    def shape(self, record, made):
        look, pen = record.look, self.pen(record.look)
        edge = self.edge(record, pen)
        if record.kind in raw.FILLED:
            made.shapes = [Area([edge], self.fill(look), pen if look.outlined else None)]
            return
        made.shapes = [Line(edge, pen, record.kind == raw.PLAIN_BOX) if isinstance(edge, list) else edge]
        ends = look.start, look.end
        if record.kind in (raw.LINE, raw.ARC, raw.ELLIPSE_ARC) and (ARROW in ends or ROUND in ends):
            self.sized |= ARROW in ends
            made.shapes[0], made.drawn = with_ends(made.shapes[0], ends, self.dot)
        if pen.dots:
            # The gaps cover what's behind them.
            made.drawn = [
                replace(made.shapes[0], pen=replace(pen, dots=(), colour=PAPER)),
                *(made.drawn or made.shapes),
            ]
        made.worked_out = made.drawn is not None

    def fill(self, look):
        """What an area is filled with. Even one that isn't filled hides what's behind it."""
        paper, ink = PAPER, INK if look.colour else PAPER
        if look.filling == raw.OWN:
            return Fill(ink, OWN_PICTURE, cover=0.5, back=paper)
        if not look.filling or not look.colour:
            return Fill(paper)
        if look.filling == raw.SOLID:
            return Fill(ink)
        known = (look.filling, look.pattern) in gem.DOTS
        return gem.fill(look.filling, look.pattern if known else 1, ink, paper)

    def edge(self, record, pen):
        """The corners of an object, or a curve."""
        kind, middle = record.kind, self.at(record.x, record.y)
        if kind == raw.LINE:
            return [middle, self.at(*record.corner)]
        if kind in raw.BOXES:
            left, top, right, bottom = record.reach
            (left, top), (right, bottom) = self.at(left, top), self.at(right, bottom)
            if kind in (raw.BOX, raw.PLAIN_BOX):
                return [(left, top), (right, top), (right, bottom), (left, bottom)]
            self.sized = True
            return parts.rounded((left, bottom, right, top), CORNER * self.dot, CORNER * self.dot, pen)
        across, up = (radius / UNITS for radius in record.radii)
        start, turn = 0, math.tau
        if len(record.own) > 2:
            end, start = record.own[:2]
            start, turn = math.radians(start % 3600 / 10), math.radians((end - start) % 3600 / 10)
        if kind in raw.CIRCLES and kind != raw.SLICE:
            return Arc(middle, across, start, start + turn, pen)
        found = Ellipse(middle, (across, up), 0, start, start + turn, pen)
        return parts.wedge(found) if kind in (raw.SLICE, raw.ELLIPSE_SLICE) else found

    def text(self, record, made):
        said, angle, style, _, size, _ = record.text
        if not said:
            return
        self.sized = True
        pen = Pen(colour=INK if record.look.colour else PAPER)
        font, times = letters.font_of(size)
        tall, quarters = times * self.dot, (angle + 450) // 900 % 4
        long = letters.length(said, font, times, style) * self.dot
        place, slant = self.at(record.x, record.y), letters.LEAN if style & ITALIC else 0
        shape = Text(place, said, font.name, font.height * tall, font.width * tall, quarters * math.pi / 2, slant)
        shape.length, shape.pen = long, pen
        shape.underlined, shape.bold = bool(style & UNDERLINED), bool(style & BOLD)
        made.shapes, made.worked_out = [shape], True
        half = self.dot / 2
        cos, sin = ((1, 0), (0, 1), (-1, 0), (0, -1))[quarters]

        def at(point):
            # The first dot of the row that they stand on is just right of the place and under it, and they turn around that.
            x, y = point[0] * self.dot - half, point[1] * self.dot - half
            return place[0] + half + x * cos - y * sin, place[1] - half + x * sin + y * cos

        # A text covers what's behind it, with paper round its letters.
        for dots, colour in ((letters.cell, PAPER), (letters.dots, pen.colour)):
            around = [[at(point) for point in edge] for edge in edges(dots(said, font, times, style))]
            made.drawn = [*(made.drawn or []), Area(around, Fill(colour))] if around else made.drawn
