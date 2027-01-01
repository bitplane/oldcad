"""Turns what's in a MiniDraft file into a general drawing."""

import math
import struct
from dataclasses import replace

from oldcad.formats.minidraft import document as raw
from oldcad.formats.minidraft import letters
from oldcad.formats.multicad import tables
from oldcad.formats.multicad.convert import WHOLE
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Lines, Pen, Text
from oldcad.shared import parts
from oldcad.shared.atari import BOLD, DOTS, HOLLOW, ITALIC, UNDERLINED, decode, weight_of
from oldcad.shared.ends import with_ends
from oldcad.shared.extent import points_of
from oldcad.shared.fonts import atari as system
from oldcad.shared.lettering import edges

PROGRAM = "MiniDraft"
SHEET = 1  # the number of the one view
PLAIN, GUIDES = 1, 2  # layers. The program only has a mark on each guide
REPLACE, SEE_THROUGH, MIXED, OPPOSITE = 1, 2, 3, 4  # writing modes
LEFTWARDS, OVER = 0x40, 0x80  # looks of those letters: right to left, and upside down
FILLED = 1  # the font whose letters are areas
FONTS = {13: system.TALL, 6: system.MIDDLE, 4: system.SMALL}  # the Atari's letters, by the height that each is made for
BIGGEST = 2  # times that the Atari makes them bigger, at most
WIDEST = 39  # dots, for the Atari's lines
KINDS = {
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.LABEL: "system text",
    raw.BOX: "rectangle",
    raw.POLYGON: "polygon",
    raw.ELLIPSE: "ellipse",
    raw.ELLIPSE_ARC: "elliptical arc",
    raw.POLYLINE: "polyline",
    raw.TEXT: "text",
}


def convert(document):
    return _Converter(document).run()


def font_of(height):
    """The Atari's letters for a height, and how many times bigger they are."""
    made = next((least for least in FONTS if height >= least), min(FONTS))
    return FONTS[made], min(height / made, BIGGEST)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.origin = document.header.origin if document.header else (0, 0)

    def run(self):
        header = self.document.header
        self.new = drawing.Drawing(PROGRAM, [], paper=tables.WHITE, palette=tables.PALETTE, source=self.document)
        self.new.problem = self.document.problem
        self.new.layers[PLAIN] = drawing.Layer(PLAIN, tables.INK)
        if any(record.guide for record in self.document.records):
            # They go as soon as the program draws its window again, and they're only printed if somebody asks for them.
            self.new.layers[GUIDES] = drawing.Layer(GUIDES, tables.INK, "Guides", False, False)
        for number, record in enumerate(self.document.records, 1):
            layer = GUIDES if record.guide else PLAIN
            made = drawing.Object(number, KINDS[record.kind], layer, source=record)
            made.shapes = self.shapes(record, made)
            self.new.objects.append(made)
        if header and header.sheet:
            self.sheet(header)
        return self.new

    def sheet(self, header):
        """Put the drawing on its sheet, unless some of it is somewhere else."""
        size = [side / header.dot for side in header.sheet]
        start = [place - corner for place, corner in zip(self.origin, header.corner, strict=True)]
        for found in self.new.walk():
            for point in points_of(found.shape):
                away = [place + more for place, more in zip(point, start, strict=True)]
                if not all(-1 <= place <= side + 1 for place, side in zip(away, size, strict=True)):
                    self.new.note("place-lost: The sheet was left out, as some of the drawing isn't on it")
                    return
        self.new.sheets = [drawing.Sheet("", header.sheet, "mm")]
        self.new.views[SHEET] = drawing.View(scale=1 / header.dot, ratio=1 / header.dot, origin=tuple(start))
        for item in self.new.objects:
            item.view = SHEET

    def at(self, x, y):
        return x - self.origin[0], y - self.origin[1]

    def shapes(self, record, made):
        numbers = record.numbers
        if record.kind == raw.LABEL:
            return self.label(record, made)
        if record.kind == raw.TEXT:
            return self.text(record, made)
        if record.kind in raw.LINES:
            return self.line(record, made)
        interior, colour, style, edge, mode = record.look[:5]
        fill = self.fill(interior, colour, style, mode)
        pen = self.pen(1, colour, 1, mode) if edge else None
        if record.kind == raw.POLYGON:
            around = [self.at(*point) for point in record.points]
            around = around[:-1] if len(around) > 1 and around[0] == around[-1] else around
        elif record.kind == raw.BOX:
            (x, y), (wide, high) = self.at(*numbers[:2]), numbers[2:]
            around = [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)]
        else:
            centre, radii, line = self.at(*numbers[:2]), numbers[2:], pen or Pen(colour=tables.INK)
            around = Arc(centre, abs(radii[0]), 0, math.tau, line)
            if record.kind == raw.ELLIPSE:
                around = Ellipse(centre, tuple(map(abs, radii)), 0, 0, math.tau, line)
        if isinstance(around, list) and len(around) < 3:
            return [Line(around, pen)] if pen and len(around) == 2 else []
        return parts.closed(around, fill, pen)

    def line(self, record, made):
        width, colour, style, *ends, mode = record.look
        pen = self.pen(width, colour, style, mode)
        if not pen:
            # It's there, but all of it is left out.
            pen, made.drawn, made.worked_out = Pen(colour=tables.PAPER), [], True
        shape = self.stroke(record, pen, any(ends))
        if not shape or made.drawn is not None:
            return [shape] if shape else []
        if any(ends):
            shape, made.drawn = with_ends(shape, ends, 1)
        elif isinstance(shape, Line) and pen.weight > 1 and len(set(shape.points)) == 1:
            # A line that goes nowhere is a round dot.
            dot = Arc(shape.points[0], pen.weight / 2, 0, math.tau, Pen(colour=pen.colour))
            made.drawn = [Area([dot], Fill(pen.colour))]
        if pen.dashes and self.mode(mode) == REPLACE:
            # The gaps cover what's behind them.
            made.drawn = [replace(shape, pen=replace(pen, dashes=(), colour=tables.PAPER)), *(made.drawn or [shape])]
        made.worked_out = made.drawn is not None
        made.drawn = made.drawn and [_real(part) for part in made.drawn]
        return [_real(shape)]

    def stroke(self, record, pen, ended):
        """A line or curve, or None if there's nothing of it."""
        numbers = record.numbers
        if record.kind in (raw.LINE, raw.POLYLINE):
            points = [self.at(*point) for point in record.points]
            closed = len(points) > 3 and points[0] == points[-1] and not ended
            return Line(points[:-1] if closed else points, pen, closed) if len(points) > 1 else None
        # It always goes anticlockwise.
        centre, (start, end) = self.at(*numbers[:2]), (angle / 10 for angle in numbers[-2:])
        turn = 360 if abs(end - start) >= WHOLE else (end - start) % 360
        start = math.radians(start % 360)
        if record.kind == raw.ARC:
            return Arc(centre, abs(numbers[2]), start, start + math.radians(turn), pen)
        return Ellipse(centre, tuple(map(abs, numbers[2:4])), 0, start, start + math.radians(turn), pen)

    # How things look.

    def mode(self, mode):
        if mode == MIXED:
            self.new.note(
                "order-changed: Something is drawn as if it covers what's behind it, and the program mixed them"
            )
        return mode

    def colour(self, number):
        return tables.INK if number else tables.PAPER

    def pen(self, width, colour, style, mode):
        """How a line looks, or None if there's nothing of it to see. Its weight is the width in units."""
        weight = weight_of(min(width, WIDEST))
        # Wide lines never have gaps.
        dashes = tables.dashes(style if weight == 1 else 1, self.mode(mode) == OPPOSITE)
        return None if dashes is None else Pen(weight, dashes=dashes, colour=self.colour(colour))

    def fill(self, interior, colour, style, mode):
        see_through = self.mode(mode) in (SEE_THROUGH, MIXED, OPPOSITE)
        if not colour and not see_through:
            interior = HOLLOW  # as its dots don't show
        style = style if interior == HOLLOW or (interior, style) in DOTS else 1
        return tables.fill(interior, style, min(colour, 1), not see_through, mode == OPPOSITE)

    # Texts.

    def label(self, record, made):
        """A text in the Atari's own letters."""
        text = decode(record.text)
        if not text.strip():
            return []
        angle, height, style, colour, mode = struct.unpack(">H4B", record.look)
        (font, times), pen = font_of(height), Pen(colour=self.colour(colour))
        quarters = (angle + 450) // 900 % 4
        cos, sin = ((1, 0), (0, 1), (-1, 0), (0, -1))[quarters]
        x, y = self.at(*record.numbers)
        up = font.under * times  # from there to the row that the letters stand on
        place = x - up * sin, y + up * cos
        shape = Text(place, text, font.name, font.height * times, font.width * times, quarters * math.pi / 2, pen=pen)
        whole = int(times) if times in (1, BIGGEST) else 1
        zoom = times / whole
        shape.length, shape.underlined = system.length(text, font, whole, style) * zoom, bool(style & UNDERLINED)
        shape.slant, shape.bold = system.LEAN if style & ITALIC else 0, bool(style & BOLD)

        def at(point):
            x, y = point[0] * zoom - 0.5, point[1] * zoom - 0.5
            return place[0] + x * cos - y * sin, place[1] + x * sin + y * cos

        made.drawn, made.worked_out = [], True
        cell, dots = (find(text, font, whole, style) for find in (system.cell, system.dots))
        layers = [(cell, tables.PAPER)] if self.mode(mode) == REPLACE else []
        for some, ink in (*layers, (cell - dots if mode == OPPOSITE else dots, pen.colour)):
            around = [[at(point) for point in edge] for edge in edges(some)]
            made.drawn += [Area(around, Fill(ink))] if around else []
        return [shape]

    def text(self, record, made):
        """A text in the program's own letters, whose size is in hundredths."""
        text = decode(record.text)
        x, y, angle, size = record.numbers
        look, interior, colour, style, font, mode = record.look
        if not text.strip() or size <= 0:
            return []
        name = letters.FILLED if font == FILLED else letters.LINE
        pen, angle = Pen(colour=self.colour(colour)), math.radians(angle / 10)
        shape = letters.placed(
            self.at(x, y), text, name, size / 100, angle, bool(look & LEFTWARDS), bool(look & OVER), pen
        )
        if name == letters.FILLED:
            made.drawn, made.worked_out = letters.filled(shape, self.fill(interior, colour, style, mode), pen), True
        return [shape]


def _real(shape):
    """The same with a real width for its line, as that gets bigger with the drawing."""
    if isinstance(shape, (Line, Lines, Arc, Ellipse)) and shape.pen.weight > 1:
        return replace(shape, pen=replace(shape.pen, weight=1, width=shape.pen.weight))
    return shape
