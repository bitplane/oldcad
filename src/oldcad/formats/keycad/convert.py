"""Turns what's in a Key CAD Complete file into a general drawing.

The program is an older relative of DraftChoice, and most objects are stored and drawn in the same way.
"""

import itertools
import math
from dataclasses import replace

from oldcad.formats.draftchoice import document as others
from oldcad.formats.draftchoice import labels
from oldcad.formats.draftchoice.convert import Maker as DraftChoiceMaker
from oldcad.formats.draftchoice.tables import BASELINE, CAPITALS
from oldcad.formats.keycad import document as raw
from oldcad.formats.keycad import letters, tables
from oldcad.model import drawing
from oldcad.model.shapes import BY_LAYER, Area, Colour, Dimension, Ellipse, Fill, Lines, Pen, Text
from oldcad.shared import curves

PROGRAM = "Key CAD Complete"
ELBOW = 1  # the only shape of leader, out of the ones that DraftChoice has
FRAME = "sheet"  # the kind of the first object, which is the edge of the paper
UNKNOWN = "unknown"
ROUNDNESS = 1e-4  # metres that a curve can be out by, in a copy
MOST_TICKS = 20000  # along one line


def convert(document):
    maker = Maker(document)
    numbers = itertools.count(1)
    symbols = []
    for symbol in document.symbols:
        parts = [maker.object(next(numbers), part, in_symbol=True) for part in symbol.parts]
        symbols.append(drawing.Object(next(numbers), "symbol", name=symbol.name, children=parts, source=symbol))
    objects = [maker.object(next(numbers), record) for record in document.objects]
    if document.frame:
        objects[0].word = FRAME
    for item in maker.uses:
        use = item.shapes[0]
        target = symbols[use.target - 1] if 1 <= use.target <= len(symbols) else None
        use.name, use.target = (target.name, target.id) if target else (str(use.target), None)
        item.drawn = _readable(use.place, item.source.real(38), target) if target and use.place.mirrored else None
        item.worked_out = item.drawn is not None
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
        if item.word == UNKNOWN:
            new.note("object-lost: There's an object of a kind that oldcad doesn't know")
    return new


def _readable(place, turn, symbol):
    """What a mirrored copy shows, as the text in it is only turned. None if there isn't any."""
    shapes = [(shape, bool(part.drawn)) for part in symbol.children for shape in part.drawn or part.shapes]
    if not any(isinstance(shape, Text) for shape, _ in shapes):
        return None
    found = []
    for shape, in_label in shapes:
        new = curves.moved(shape, place, ROUNDNESS * max(map(abs, place.scale)))
        if isinstance(new, Text):
            angle = shape.angle + turn
            # A text goes by a point a little below where its letters stand, and one in a label by its middle.
            along, up = (shape.length / 2, shape.height / 2) if in_label else (0, -shape.height / CAPITALS * BASELINE)
            held = place.point(_beside(shape.position, shape.angle, along, up))
            along, up = along * new.width / (shape.width or 1), up * new.height / (shape.height or 1)
            new = replace(new, mirrored=False, angle=angle, position=_beside(held, angle, -along, -up))
        found.append(new)
    return found


def _beside(position, angle, along, up):
    cos, sin = math.cos(angle), math.sin(angle)
    return position[0] + cos * along - sin * up, position[1] + sin * along + cos * up


def colour_of(number):
    return Colour(number & 15, tables.COLOURS[number & 15])


def fill_of(number):
    """What a number for a fill stands for, or None if it has none."""
    number, clear = number & ~tables.SEE_THROUGH, bool(number & tables.SEE_THROUGH)
    if number in (tables.SOLID, tables.HATCH_SOLID):
        return Fill()
    if number in tables.HATCHES:
        return tables.HATCHES[number]
    # See-through ones are mixed with the grey of the paper, so light ones are white and the others don't show.
    back, colour = (None, colour_of(tables.WHITE)) if clear else (colour_of(0), BY_LAYER)
    if number == tables.BLANK:
        return Fill(cover=0, back=back) if back else None
    if number not in tables.DOTS:
        return None
    dots = tables.DOTS[number]
    return Fill(cover=sum(row.bit_count() for row in dots) / 64, colour=colour, back=back, dots=dots)


def size_of(look):
    """What dashes and hatches are measured in, in metres. It's 0 if they're so small that the program has none."""
    return round(look.spacing / tables.SIXTEENTH) * tables.SIXTEENTH


class Maker(DraftChoiceMaker):
    """Makes an object from a record."""

    def __init__(self, document):
        super().__init__(document)
        self.colours = {number: layer.colour for number, layer in enumerate(document.layers, 1)}

    def object(self, number, record, in_symbol=False):
        known = record.kind in others.OBJECTS and record.kind in raw.OBJECTS
        if not known or record.kind == raw.DIMENSION and record.word(2) >> 4 & 3 == 3:
            return drawing.Object(number, UNKNOWN, source=record)
        item = super().object(number, record, in_symbol)
        look = self.document.look(record)
        if look.font and record.kind == raw.TEXT:
            item.shapes[0].font = letters.SECOND
        else:
            item.shapes = [_dressed(shape) for shape in item.shapes]
            item.drawn = item.drawn and [_dressed(shape) for shape in item.drawn]
        if not item.shapes:
            item.shapes, item.drawn, item.visible = [], None, True
        elif look.style in tables.STYLE_NAMES and item.drawn is None:
            item.drawn = self.ticked(item.shapes, look)
            item.worked_out = item.drawn is not None
        return item

    def shows(self, record, look):
        return True

    def unit_for(self, number):
        return number if number == raw.FEET_AND_INCHES else tables.UNITS.get(number, tables.NO_UNIT)

    def fill(self, look):
        fill = fill_of(look.fill)
        if fill and fill.dots and not fill.back and self.colours.get(look.layer, 0) < tables.LIGHT:
            return None
        if fill and fill.spacing and look.width == raw.NOTHING:
            return None  # as its lines are drawn with the pen of the outline
        if fill and fill.spacing:
            # The size is for the drawing, and a hatch here is for the paper.
            apart = size_of(look) * 1000 / (self.document.scale or 1)
            return fill.spaced(fill.spacing * apart if apart else tables.CLOSEST)
        return fill

    def pen(self, look, record):
        if look.width == raw.NOTHING:
            return None
        size = size_of(look)
        pattern = tables.STYLES[look.style] if look.style < len(tables.STYLES) else ()
        name = tables.STYLE_NAMES.get(look.style, "") if size else ""
        dashes = tuple(length * size for length in pattern) if size else ()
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
        if record.kind == raw.DIMENSION:
            look = replace(look, font=0)  # which would be another bit for the arrows in DraftChoice
        elif record.kind == raw.ANGLE:
            numbers = reals(6)
            numbers[3] = 1  # how much wider than high it is, which an angle can't be
            shape, (arc, *_) = super().label(record, look, pen, lambda count: numbers)
            shape.roles = "corner", "end", "start"  # as it goes clockwise, and can go more than half way round
            return shape, labels.angle(arc, self.document.text_size, self.decimals, pen, left=-1e-9)
        elif record.kind == raw.COORDINATE:
            shape, (text,) = super().label(record, look, pen, reals)
            unit = self.unit_for(self.unit)
            text.text = f"({','.join(labels.measure(value, unit, self.decimals) for value in shape.points[0])})"
            return shape, [text]
        elif record.kind == raw.LEADER:
            x, y, across, up, angle = reals(5)
            shape = Dimension("leader", [(x, y), (x + across, y + up)], pen=pen, style={"angle": angle})
            return shape, labels.leader((x, y), (across, up), angle, record.real(44), ELBOW, pen)
        return super().label(record, look, pen, reals)

    def ticked(self, shapes, look):
        """A line with the marks along it that are part of its style, or None if there aren't any."""
        places, step, lines = tables.TICKS[look.style]
        size = size_of(look)
        pen = getattr(shapes[0], "pen", None)
        if not pen or not size or not isinstance(shapes[0], (*curves.STROKES, Area)):
            return None
        plain = Pen(pen.weight, colour=pen.colour)
        found, shown = [], shapes
        if pen.dashes:
            shown = [replace(shape, pen=None) for shape in shapes if isinstance(shape, Area)]
        for stroke in curves.strokes(shapes[0], size / 100):
            for a, b in itertools.pairwise(stroke):
                found += _ticks(a, b, [place * size for place in places], step * size, lines, size)
                found += _dashes(a, b, pen.dashes) if pen.dashes else []
            if len(found) > MOST_TICKS:
                return None
        return [*shown, Lines(found, plain)] if found else None


def _along(a, b):
    """The end of a line that the program starts from, the way that it goes, and how far it was from the axis there."""
    steep = abs(b[1] - a[1]) > abs(b[0] - a[0])
    a, b = (b, a) if b[steep] < a[steep] else (a, b)
    length = math.dist(a, b)
    along = (b[0] - a[0]) / length, (b[1] - a[1]) / length
    return a, along, a[steep] / along[steep]


def _dashes(a, b, pattern):
    if a == b:
        return []
    end = math.dist(a, b)
    a, (x, y), start = _along(a, b)
    end += start
    edges = list(itertools.accumulate(pattern, initial=0))
    found, place = [], math.floor(start / edges[-1]) * edges[-1]
    while place < end and len(found) <= MOST_TICKS:
        for first, last in zip(edges[::2], edges[1::2], strict=False):
            first, last = max(start, place + first) - start, min(end, place + last) - start
            if first < last:
                found.append([(a[0] + x * first, a[1] + y * first), (a[0] + x * last, a[1] + y * last)])
        place += edges[-1]
    return found


def _ticks(a, b, places, step, lines, size):
    """The marks along a line, which are lines themselves. They're counted from where the line would cross the axis."""
    if a == b:
        return []
    length = math.dist(a, b)
    a, along, start = _along(a, b)
    found = []
    for first in places:
        place = math.ceil((start - first) / step) * step + first
        while place <= start + length and len(found) <= MOST_TICKS:
            x, y = a[0] + along[0] * (place - start), a[1] + along[1] * (place - start)
            for line in lines:
                # They don't turn with the line, but get lower the steeper it is.
                ends = ((right * size, up * size * along[0]) for right, up in line)
                found.append([(x + c * along[0], y + c * along[1] + d) for c, d in ends])
            place += step
    return found


def _dressed(shape):
    return letters.dressed(shape) if isinstance(shape, Text) else shape
