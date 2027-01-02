"""Turns what's in a JustCad file into a general drawing."""

import itertools
import math

from oldcad.formats.justcad import document as raw
from oldcad.formats.justcad import labels, tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Dimension, Ellipse, Line, Marker, Pen, named

KINDS = {
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.ELLIPSE: "ellipse",
    raw.POINT: "point",
    raw.TEXT: "text",
    raw.LINEAR: "dimension",
    raw.RADIAL: "dimension",
    raw.LEADER: "leader",
    raw.ANGULAR: "dimension",
}
PROGRAM = "JustCad"
ALIGNS = "left", "right", "centre"
CLOSE = 1e-3  # of the height of a text, for a point that's on its top
WIDEST = 2  # times longer or shorter than usual that a text can be
WIDE, TALL, OFFSET = "tile width", "tile height", "offset"  # attributes of a hatch, and of multiple lines
STRAND_LENGTH = 6  # times longer than they are apart that multiple lines are drawn


def convert(document, tolerant=False):
    return _Converter(document).run()


def point(values):
    """A place, from two of the file's numbers."""
    return values[0] / raw.STEPS, -values[1] / raw.STEPS


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], "in", tables.BLACK, palette=tables.PENS, source=document)
        self.new.problem = document.problem
        if document.kind == raw.HATCH:
            self.new.objects = [self.hatch()]
        elif document.kind == raw.LINES:
            self.new.objects = [self.strands()]
        else:
            records = [record for record in document.records if record.kind != raw.LAYER]
            self.new.objects = [self.object(record) for record in records]
            self.layers()
        return self.new

    def layers(self):
        names = {
            round(record.numbers(1)[0]) - 2: record.text.decode("cp1252", "replace")
            for record in self.document.records
            if record.kind == raw.LAYER
        }
        used = {item.layer for item in self.new.objects} | set(names)
        if self.document.settings:
            used.add(self.document.settings.layer)
        for number in sorted(used):
            colour = Colour(tables.AQUA, tables.PENS[tables.AQUA])
            self.new.layers[number] = drawing.Layer(number, colour, names.get(number, ""))

    def object(self, record):
        item = drawing.Object(next(self.numbers), KINDS[record.kind], record.layer, source=record)
        item.shapes = [self.shape(record)]
        if record.kind == raw.TEXT and not record.text.strip():
            item.shapes = []
        elif record.kind in labels.KINDS:
            item.drawn, item.worked_out = labels.Drawer(item.shapes[0]).draw(), True
        elif record.kind == raw.POINT:
            # A line that goes nowhere is a dot.
            item.drawn = [Line(item.shapes[0].places * 2, Pen(colour=self.colour(record)))]
        return item

    def colour(self, record):
        rgb = tables.rgb(record.colour)
        return Colour(tables.PENS.index(rgb) if rgb in tables.PENS else None, rgb)

    def pen(self, record):
        return Pen(dots=tables.DASHES[record.style], colour=self.colour(record))

    def shape(self, record):
        kind, pen = record.kind, self.pen(record)
        if kind in (raw.LINE, raw.CIRCLE, raw.ARC):
            return self.plain(record, raw.RADIUS, 52)
        if kind == raw.ELLIPSE:
            end, centre = point(record.numbers(2)), point(record.numbers(2, 2))
            (ratio,) = record.numbers(1, 4)
            across = math.dist(end, centre)
            return Ellipse(centre, (across, across * abs(ratio)), labels.way(centre, end), 0, math.tau, pen)
        if kind == raw.POINT:
            return Marker("point", [point(record.numbers(2))])
        if kind == raw.TEXT:
            return self.text(record)
        # The style that's in one of the others isn't used.
        return self.dimension(record, Pen(colour=self.colour(record)))

    def plain(self, record, radius, angles):
        """A line, circle or arc, given where the last two of its numbers are."""
        pen, first = self.pen(record), point(record.numbers(2))
        if record.kind == raw.LINE:
            return Line([first, point(record.numbers(2, 2))], pen)
        (size,) = record.numbers(1, radius)
        size = abs(size) / raw.STEPS
        if record.kind == raw.CIRCLE:
            return Arc(first, size, 0, math.tau, pen)
        start, end = (angle % math.tau for angle in record.doubles(angles, 2))
        return Arc(first, size, start, end if end > start else end + math.tau, pen)

    def text(self, record):
        x, y, height, align, under, _, *middle = record.numbers(8)
        corner, middle, height = point((x, y)), point(middle), abs(height) / raw.STEPS
        text, font = (value.decode("cp1252", "replace") for value in (record.text, record.font))
        angle = math.radians(record.doubles(52)[0])
        align = ALIGNS[round(align)] if align in (0, 1, 2) else "left"
        length = height * tables.width(text)
        share = {"left": 0, "centre": 0.5, "right": 1}[align]
        if share:
            # The file has where it was put and where that made it start, for the font that the program had.
            cos, sin = math.cos(angle), math.sin(angle)
            across, up = middle[0] - corner[0], middle[1] - corner[1]
            told = (across * cos + up * sin) / share
            level = math.isfinite(told) and abs(up * cos - across * sin) < CLOSE * height
            if level and length / WIDEST < told < length * WIDEST:
                length = told
            corner = labels.along(corner, angle, length * share)
        pen, under = Pen(colour=self.colour(record)), bool(under)
        return labels.text_shape(corner, text, font, height, pen, angle, align=align, underlined=under, length=length)

    def dimension(self, record, pen):
        kind, numbers = record.kind, record.numbers(12)
        places = [point(numbers[start : start + 2]) for start in range(0, 10, 2)]
        arrow, size = numbers[10], abs(numbers[11]) / raw.STEPS
        height, line, radius = record.doubles(60)[0] / raw.STEPS, record.style, 0
        angle = record.doubles(52)[0]
        if kind == raw.LINEAR:
            places[2:4] = places[3], places[2]
        elif kind == raw.LEADER:
            del places[3]
        elif kind == raw.ANGULAR:
            # The place for its line style has the kind of arrow in it.
            arrow, line, height = record.style, 0, arrow / raw.STEPS
            angle = record.doubles(68)[0]
            radius = abs(record.numbers(1, raw.RADIUS)[0]) / raw.STEPS
            places[3] = labels.on_arc(places, radius)
        angle = math.radians(angle) if kind in (raw.LINEAR, raw.ANGULAR) and abs(angle) <= raw.FURTHEST else 0
        height = abs(height) if raw.STEPS / raw.FURTHEST < abs(height) < raw.FURTHEST else size
        arrow = round(arrow) if arrow in (raw.CLOSED, raw.OPEN, raw.SLASH) else raw.CLOSED
        text, font = (value.decode("cp1252", "replace") for value in (record.text, record.font))
        style = labels.Style(kind, arrow, size, height, angle, font, line)
        return Dimension(labels.KINDS[kind], named(labels.ROLES.get(kind, ()), places), radius, text, pen, style)

    # The definitions, which each have one thing in them.

    def hatch(self):
        """A tile, whose top left corner is at 0."""
        records = self.document.records
        children = [
            drawing.Object(
                next(self.numbers), KINDS[record.kind], shapes=[self.plain(record, raw.TILE_RADIUS, 44)], source=record
            )
            for record in records
        ]
        sizes = [drawing.Attribute(value / raw.STEPS, "length", "in") for value in records[0].size]
        name = records[0].name.decode("cp1252", "replace")
        item = drawing.Object(next(self.numbers), raw.HATCH, name=name, children=children)
        item.attributes = dict(zip((WIDE, TALL), sizes, strict=True))
        return item

    def strands(self):
        """Some of each line, going right. The file only has how far apart they are."""
        records = self.document.records
        offsets = [-record.offset / raw.STEPS for record in records]
        length = STRAND_LENGTH * (max(offsets) - min(offsets)) or 1
        children = []
        for record, offset in zip(records, offsets, strict=True):
            line = Line([(0, offset), (length, offset)], self.pen(record))
            item = drawing.Object(next(self.numbers), "line", drawn=[line], worked_out=True, source=record)
            item.attributes = {OFFSET: drawing.Attribute(offset, "length", "in")}
            children.append(item)
        name = records[0].name.decode("cp1252", "replace")
        return drawing.Object(next(self.numbers), raw.LINES, name=name, children=children)
