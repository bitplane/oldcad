"""Turns the records of a STudent-CAD2 drawing into a general drawing."""

import math

from oldcad import drawing, parts
from oldcad.gem import tables as gem
from oldcad.gem.ends import ARROW, ROUND, with_ends
from oldcad.gem.ink import INK, PALETTE, PAPER
from oldcad.gem.tables import ITALIC, UNDERLINED
from oldcad.multicad.convert import weight_of
from oldcad.multicad.letters import edges
from oldcad.multicad.tables import dashes
from oldcad.shapes import Arc, Area, Ellipse, Fill, Line, Pen, Text
from oldcad.studentcad import document as raw
from oldcad.studentcad import letters

PROGRAM = "STudent-CAD2"
UNITS = 100  # in what the program calls a millimetre when it opens a drawing
DOT = 10  # units to a dot of the screen at the zoom factor 1
WINDOW = 6180, 3170  # units that the window shows then
PAGE = 4  # the factor that shows the whole width of the sheet
FACTORS = 1, 1.4, 1.8, 2, 3, PAGE  # from the usual one on
CORNER = 10  # dots across and up in each round corner
DEEPEST = 60  # macros inside macros
CIRCLES = raw.CIRCLE, raw.PLAIN_CIRCLE
ELLIPSES = raw.ELLIPSE, raw.PLAIN_ELLIPSE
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


def reach(record):
    """The left, top, right and bottom of an object, with the whole circle for part of one, but not the ends of a text."""
    if record.type == raw.MACRO or record.kind not in raw.SIZES:
        return record.x, record.y, record.x, record.y
    if record.kind in (*raw.BOXES, raw.LINE):
        x, y = record.corner
        return min(x, record.x), min(y, record.y), max(x, record.x), max(y, record.y)
    across, up = _radii(record)
    return record.x - across, record.y - up, record.x + across, record.y + up


def _radii(record):
    round_one = record.kind in (*CIRCLES, raw.SLICE, raw.ARC)
    return (abs(record.own[-1]),) * 2 if round_one else (abs(record.own[-1]), abs(record.own[-2]))


class _Converter:
    def __init__(self, document, factor):
        self.document = document
        self.factor = factor or self.usual_factor()
        self.dot = DOT * self.factor / UNITS

    def usual_factor(self):
        boxes = [reach(one) for one in self.document.records if one.type == raw.SIMPLE and one.visible]
        if not boxes:
            return 1
        left, top, right, bottom = zip(*boxes, strict=True)
        return factor_for(max(right) - min(left), max(bottom) - min(top))

    def run(self):
        self.new = drawing.Drawing(PROGRAM, [], paper=PAPER.rgb, palette=PALETTE, source=self.document)
        self.new.problem = self.document.problem
        self.sized = False  # whether anything has a size that's in dots
        made = [self.object(number, record) for number, record in enumerate(self.document.records, 1)]
        for item, parent in zip(made, self.parents(), strict=True):
            (self.new.objects if parent is None else made[parent].children).append(item)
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
            made.worked_out = made.drawn is not None

    def fill(self, look):
        """What an area is filled with. Even one that isn't filled hides what's behind it."""
        paper, ink = PAPER, INK if look.colour else PAPER
        if look.filling == raw.OWN:
            return Fill(ink, "the program's own picture", cover=0.5, back=paper)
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
            left, top, right, bottom = reach(record)
            (left, top), (right, bottom) = self.at(left, top), self.at(right, bottom)
            if kind in (raw.BOX, raw.PLAIN_BOX):
                return [(left, top), (right, top), (right, bottom), (left, bottom)]
            self.sized = True
            return parts.rounded((left, bottom, right, top), CORNER * self.dot, CORNER * self.dot, pen)
        across, up = (radius / UNITS for radius in _radii(record))
        start, turn = 0, math.tau
        if len(record.own) > 2:
            end, start = record.own[:2]
            start, turn = math.radians(start % 3600 / 10), math.radians((end - start) % 3600 / 10)
        if kind in (*CIRCLES, raw.ARC):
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
        grid, quarters = times * self.dot, (angle + 450) // 900 % 4
        long = letters.length(said, font, style) * grid
        place, slant = self.at(record.x, record.y), letters.LEAN if style & ITALIC else 0
        shape = Text(place, said, font.name, font.height * grid, font.width * grid, quarters * math.pi / 2, slant)
        shape.length, shape.underlined, shape.pen = long, bool(style & UNDERLINED), pen
        made.shapes, made.worked_out = [shape], True
        half = self.dot / 2
        cos, sin = ((1, 0), (0, 1), (-1, 0), (0, -1))[quarters]

        def at(point):
            # The first dot of the row that they stand on is just right of the place and under it, and they turn around that.
            x, y = point[0] * grid - half, point[1] * grid - half
            return place[0] + half + x * cos - y * sin, place[1] - half + x * sin + y * cos

        around = [[at(point) for point in edge] for edge in edges(letters.dots(said, font, style))]
        made.drawn = [Area(around, Fill(pen.colour))] if around else []
