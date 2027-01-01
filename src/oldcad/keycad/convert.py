"""Turns what's in a Key CAD Complete file into a general drawing.

The program is an older relative of DraftChoice, and most objects are stored and drawn in the same way.
"""

import itertools
import math

from oldcad import curves, drawing
from oldcad.draftchoice import document as others
from oldcad.draftchoice import labels
from oldcad.draftchoice.convert import Maker as DraftChoiceMaker
from oldcad.draftchoice.tables import STEP
from oldcad.keycad import document as raw
from oldcad.keycad import tables
from oldcad.shapes import Area, Colour, Dimension, Ellipse, Fill, Lines, Pen

PROGRAM = "Key CAD Complete"
ELBOW = 1  # the only shape of leader, out of the ones that DraftChoice has
FRAME = "sheet"  # the kind of the first object, which is the edge of the paper
UNKNOWN = "unknown"
MOST_TICKS = 20000  # along one line


def convert(document):
    maker = Maker(document)
    numbers = itertools.count(1)
    symbols = []
    for symbol in document.symbols:
        parts = [maker.object(next(numbers), part) for part in symbol.parts]
        symbols.append(drawing.Object(next(numbers), "symbol", name=symbol.name, children=parts, source=symbol))
    objects = [maker.object(next(numbers), record) for record in document.objects]
    if document.frame:
        objects[0].kind = FRAME
    for item in maker.uses:
        use = item.shapes[0]
        target = symbols[use.target - 1] if 1 <= use.target <= len(symbols) else None
        use.name, use.target = (target.name, target.id) if target else (str(use.target), None)
    new = drawing.Drawing(
        program=PROGRAM,
        objects=objects,
        unit="m",
        paper=tables.PAPER,
        layers={
            number: drawing.Layer(number, colour_of(layer.colour), layer.name, layer.visible, scale=document.scale)
            for number, layer in enumerate(document.layers, 1)
        },
        symbols=symbols,
        palette=tables.COLOURS,
        problem=document.problem,
        source=document,
    )
    for item in new.everything():
        if item.kind == UNKNOWN:
            new.note("There's an object of a kind that oldcad doesn't know")
    return new


def colour_of(number):
    return Colour(number & 15, tables.COLOURS[number & 15])


def fill_of(number):
    """What a number for a fill stands for, or None if it has none."""
    number, clear = number & ~tables.SEE_THROUGH, bool(number & tables.SEE_THROUGH)
    if number in (tables.SOLID, tables.HATCH_SOLID):
        return Fill()
    if number in tables.HATCHES:
        lines, marks = tables.HATCHES[number]
        return Fill(lines=lines, marks=marks)
    back = None if clear else colour_of(0)
    if number == tables.BLANK:
        return Fill(cover=0, back=back) if back else None
    if number not in tables.DOTS:
        return None
    dots = tables.DOTS[number]
    return Fill(cover=sum(row.bit_count() for row in dots) / 64, back=back, dots=dots)


class Maker(DraftChoiceMaker):
    """Makes an object from a record."""

    def object(self, number, record):
        known = record.kind in others.OBJECTS and record.kind in raw.OBJECTS
        if not known:
            return drawing.Object(number, UNKNOWN, source=record)
        item = super().object(number, record)
        look = self.document.look(record)
        if not item.shapes:
            item.shapes, item.drawn, item.visible = [], None, True
        elif look.style in tables.STYLE_NAMES and item.drawn is None:
            item.drawn = self.ticked(item.shapes, look)
            item.worked_out = item.drawn is not None
        return item

    def shows(self, record, look):
        return True

    def unit_for(self, number):
        return number if number == raw.FEET_AND_INCHES else tables.UNITS.get(number, number)

    def fill(self, look):
        fill = fill_of(look.fill)
        if fill and fill.spacing and look.spacing > 0 and self.document.scale:
            # The size is for the paper, and a hatch is as close as it was drawn.
            size = look.spacing * 1000 / STEP / self.document.scale
            return fill if abs(size - 1) < 0.01 else fill.spaced(fill.spacing * size)
        return fill

    def pen(self, look, record):
        if look.details == raw.NOTHING:
            return None
        pattern = tables.STYLES[look.style] if look.style < len(tables.STYLES) and look.spacing > 0 else ()
        dashes = tuple(length * look.spacing * tables.DASH for length in pattern)
        name = tables.STYLE_NAMES.get(look.style, "") if look.spacing > 0 else ""
        return Pen(tables.WEIGHTS[min(look.width, 2)], dashes=dashes, name=name)

    def shape(self, record, look, pen, fill):
        shape, drawn = super().shape(record, look, pen, fill)
        if record.kind == raw.CIRCLE:
            # The program doesn't turn them, even if the file says so.
            round_one = shape.boundaries[0] if isinstance(shape, Area) else shape
            if isinstance(round_one, Ellipse):
                round_one.angle = 0
        return shape, drawn

    def label(self, record, look, pen, reals):
        if record.kind == raw.LEADER:
            x, y, across, up, angle = reals(5)
            shape = Dimension("leader", [(x, y), (x + across, y + up)], pen=pen, style={"angle": angle})
            return shape, labels.leader((x, y), (across, up), angle, record.real(44), ELBOW, pen)
        return super().label(record, look, pen, reals)

    def ticked(self, shapes, look):
        """A line with the marks along it that are part of its style, or None if there aren't any."""
        firsts, step, lines = tables.TICKS[look.style]
        size = look.spacing * tables.DASH
        pen = getattr(shapes[0], "pen", None)
        if not pen or size <= 0 or not isinstance(shapes[0], (*curves.STROKES, Area)):
            return None
        found = []
        for stroke in curves.strokes(shapes[0], size / 100):
            found += _ticks(stroke, [first * size for first in firsts], step * size, lines, size)
            if len(found) > MOST_TICKS:
                return None
        return [*shapes, Lines(found, Pen(pen.weight, colour=pen.colour))] if found else None


def _ticks(points, firsts, step, lines, size):
    """The marks along a line, which are lines themselves."""
    found, gone = [], 0
    for a, b in itertools.pairwise(points):
        length = math.dist(a, b)
        if not length:
            continue
        along = (b[0] - a[0]) / length, (b[1] - a[1]) / length
        for first in firsts:
            count = max(0, math.ceil((gone - first) / step))
            while first + count * step < gone + length and len(found) <= MOST_TICKS:
                at = first + count * step - gone
                x, y = a[0] + along[0] * at, a[1] + along[1] * at
                for line in lines:
                    ends = ((right * size, up * size) for right, up in line)
                    found.append([(x + c * along[0] - d * along[1], y + c * along[1] + d * along[0]) for c, d in ends])
                count += 1
        gone += length
    return found
