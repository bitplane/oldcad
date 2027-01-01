"""Turns what's in a MegaCAD file into a general drawing."""

import itertools
import math
import re
import struct
from dataclasses import replace

from oldcad.formats.megacad import document as raw
from oldcad.formats.megacad import figures, labels, letters, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Ellipse,
    Fill,
    Hatch,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Picture,
    Place,
)

PROGRAM = "MegaCAD"
KINDS = {
    raw.SYMBOL_HEAD: "place of the symbol",
    raw.TEXT: "text",
    raw.POINT: "point",
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.ACROSS: "horizontal dimension",
    raw.UP: "vertical dimension",
    raw.ALONG: "parallel dimension",
    raw.ANGLE: "dimension of an angle",
    raw.DIAMETER: "dimension of a diameter",
    raw.RADIUS: "dimension with a pointer",
    raw.LABEL: "text in a frame",
    raw.CURVE: "curve",
    raw.ROWS: "hatching",
    raw.BLOCK: "block of text",
    raw.SYMBOL: "symbol",
    raw.HATCH: "hatching",
    raw.ELLIPSE: "ellipse",
    raw.ELLIPSE_PART: "part of an ellipse",
    raw.LINES: "lines",
    raw.OUTLINE: "outline",
    raw.PICTURE: "picture",
}
SPOT = 3  # dots across a point
STRAIGHT = 1e-9  # millimetres that an arc can be high and still be a line
LEAN = math.radians(12)  # of a font of Windows, when it's in italics


def convert(document):
    return _Maker(document).run()


class _Maker:
    def __init__(self, document):
        self.document = document
        self.size = size(document)
        unit = tables.UNITS[document.unit] if document.unit < len(tables.UNITS) else "mm"
        self.new = drawing.Drawing(PROGRAM, [], unit, tables.BLACK, palette=tables.COLOURS[1:], source=document)
        self.new.problem = document.problem
        self.numbers = itertools.count(1)
        self.shown, self.groups = document.groups_shown, {}
        self.rounds = {
            (*_near(item.numbers(2)), _near(item.numbers(3)[2:])[0])
            for item in document.items
            if item.kind in (raw.CIRCLE, raw.ARC)
        }

    def run(self):
        inside = None
        for items in _together(self.document.items):
            made = self.object(items)
            if items[0].kind == raw.SYMBOL and items[0].placed:
                self.new.objects.append(made)
                inside = made.children
            elif items[0].placed and inside is not None:
                inside.append(made)
            else:
                self.new.objects.append(made)
                inside = None
        self.layers()
        names = self.document.names[1]
        groups = sorted(self.groups.items())
        self.new.groups = [drawing.Group(names.get(number, str(number)), members) for number, members in groups]
        return self.new

    def layers(self):
        names, _ = self.document.names
        used = {item.layer for item in self.new.everything()} | set(names) | {0}
        shown = self.document.layers_shown
        for number in sorted(used):
            self.new.layers[number] = drawing.Layer(
                number, tables.INKS[tables.WHITE], names.get(number, str(number)), shown[number], shown[number]
            )

    def object(self, items):
        """What's in one record, or in the two that hatching has."""
        item = items[0]
        made = drawing.Object(next(self.numbers), KINDS.get(item.kind, ""), item.layer, source=items)
        made.visible = self.shown[item.group]
        if item.group:
            self.groups.setdefault(item.group, []).append(made.id)
        style, _, width, colour, *_ = item.look
        pen = Pen(tables.weight(width), tables.dots(style), colour=tables.INKS[colour])
        if item.kind in raw.MEASURED:
            figures.Figure(item, self.size, pen, self.rounds).into(made)
        elif item.kind in (raw.SYMBOL, raw.SYMBOL_HEAD):
            self.symbol(item, made)
        elif item.kind == raw.HATCH:
            self.hatch(items, pen, made)
        elif item.kind in raw.WORDS:
            made.shapes = labels.shapes(item.words, self.size, replace(pen, dots=()))
        else:
            made.shapes = self.shapes(item, pen)
            if item.kind == raw.POINT:
                point = made.shapes[0].points[0]
                made.drawn, made.worked_out = [Line([point, point], replace(pen, weight=SPOT, dots=()))], True
        return made

    def at(self, point):
        return tuple(self.long(value) for value in point)

    def long(self, value):
        """A length in the drawing's own unit."""
        return labels.plain(value * self.size, self.document.version)

    def shapes(self, item, pen):
        if item.kind == raw.POINT:
            return [Marker("point", [self.at(item.numbers(2))])]
        if item.kind == raw.LINE:
            return [Line([self.at(point) for point in raw.pairs(item.numbers(4))], pen)]
        if item.kind == raw.CIRCLE:
            *centre, radius = item.numbers(3)
            return [Arc(self.at(centre), abs(self.long(radius)), pen=pen)]
        if item.kind == raw.ARC:
            x, y, radius, start, end = item.numbers(5)
            return [Arc(self.at((x, y)), abs(self.long(radius)), *_turns(start, end), pen)]
        if item.kind in (raw.ELLIPSE, raw.ELLIPSE_PART):
            x, y, *radii, angle = item.numbers(5)
            part = _turns(*item.numbers(7)[5:]) if item.kind == raw.ELLIPSE_PART else (0, math.tau)
            return [Ellipse(self.at((x, y)), tuple(abs(self.long(radius)) for radius in radii), angle, *part, pen)]
        if item.kind == raw.CURVE:
            return [Line([self.at(point) for point in item.points], pen)] if item.points else []
        if item.kind in (raw.LINES, raw.ROWS):
            lines = raw.pairs(item.points) if item.kind == raw.LINES else item.rows
            return [Lines([[self.at(point) for point in line] for line in lines], pen)] if lines else []
        if item.kind == raw.OUTLINE:
            return [self.outline(edge, pen) for edge in item.edges]
        return [self.picture(item)] if item.kind == raw.PICTURE else []

    def outline(self, edge, pen):
        """Lines and arcs that are joined up, from how high each is above a straight line."""
        points = [self.at(point) for _, point in edge]
        parts = []
        for start, end, (high, _) in zip(points, points[1:], edge[1:], strict=False):
            high = self.long(high)
            long = math.dist(start, end)
            if abs(high) < STRAIGHT or not long:
                if parts and isinstance(parts[-1], Line):
                    parts[-1].points.append(end)
                else:
                    parts.append(Line([start, end]))
            else:
                parts.append(_bent(start, end, high, long))
        if all(isinstance(part, Line) for part in parts):
            points = parts[0].points if parts else points
            closed = len(points) > 3 and points[0] == points[-1]
            return Line(points[:-1] if closed else points, pen, closed=closed)
        return Outline(parts, pen, closed=points[0] == points[-1])

    def hatch(self, items, pen, made):
        """An area with a pattern, and the lines of that, which are finished in the file."""
        item = items[0]
        *_, scale, angle = item.numbers(8)
        name = item.data[38:46].split(b"\0")[0].decode("cp852")
        edges = [_as_edge(self.outline(edge, pen)) for edge in item.edges]
        edges = [edge for edge in edges if edge]
        if len(items) > 1:
            made.drawn = self.shapes(items[1], pen)
        if not edges:
            made.shapes, made.drawn = made.drawn or [], None
            return
        rules = tables.rules(name, scale, angle)
        if rules:
            made.shapes = [Hatch(edges, self.long(apart), turn, pen) for turn, apart in rules]
        else:
            made.shapes = [Area(edges, Fill(pen.colour, pattern=name))]
            made.drawn = made.drawn or []

    def symbol(self, item, made):
        """A copy of a symbol, whose shapes are finished and come after this. The texts are for lists of parts."""
        texts = [letters.said(text) for text in item.texts] if len(item.data) > 14 else []
        if item.kind == raw.SYMBOL:
            # The file that it's from can have a whole path, with names in it.
            made.name = re.split(r"[\\/:]", texts.pop(0))[-1].rpartition(".")[0] if texts else ""
            if texts == [""]:
                texts = []
        for text in texts:
            name, colon, value = text.partition(":")
            if colon and name.strip():
                made.attributes[name.strip()] = drawing.Attribute(value.strip())

    def picture(self, item):
        left, bottom, right, top = struct.unpack_from("<4d", item.data, 6)
        corner, far = self.at((left, bottom)), self.at((right, top))
        name = letters.said(item.data[38:166].split(b"\0")[0])
        name = re.split(r"[\\/:]", name)[-1]
        self.new.note(f"picture-lost: The picture {name} is in a file of its own")
        return Picture(Place.at(corner, (far[0] - corner[0], far[1] - corner[1])), name=name)


def size(document):
    """How long a millimetre in the file is in the unit of the drawing."""
    if document.unit == tables.OWN:
        scale = document.own_scale
        return 1 / scale if math.isfinite(scale) and scale > 0 else 1
    unit = tables.UNITS[document.unit] if document.unit < len(tables.UNITS) else "mm"
    return 1 / drawing.UNITS[unit]


def _together(items):
    """The records of each thing, as the lines of hatching come after the one with its edges."""
    place = 0
    while place < len(items):
        item, count = items[place], 1
        if item.kind == raw.HATCH and place + 1 < len(items):
            after = items[place + 1]
            count += after.kind == raw.LINES and after.look == item.look and after.placed == item.placed
        yield tuple(items[place : place + count])
        place += count


def _turns(start, end):
    """The angles of an arc, which always goes anticlockwise."""
    turn = (end - start) % math.tau
    return start, start + (turn if turn > 1e-9 else math.tau)


def _near(values):
    return tuple(round(value / figures.NEAR) for value in values)


def _bent(start, end, high, long):
    """An arc between two points, whose middle is so far to the left of the line between them."""
    half, away = long / 2, abs(high)
    radius = (half * half + away * away) / (2 * away)
    side = math.copysign(1, high)
    # How far its centre is from that line, on the other side than the arc's middle if that's less than half round.
    back = (radius - away) * side
    along = (end[0] - start[0]) / long, (end[1] - start[1]) / long
    middle = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
    centre = middle[0] + back * along[1], middle[1] - back * along[0]
    first, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, end))
    # It goes clockwise if its middle is on the left.
    turn = (first - last) % math.tau if high > 0 else (last - first) % math.tau
    return Arc(centre, radius, first, first - turn if high > 0 else first + turn)


def _as_edge(shape):
    """The edge of an area, as its corners if it only has lines."""
    if isinstance(shape, Outline):
        whole = len(shape.parts) == 1 and isinstance(shape.parts[0], Arc)
        return replace(shape, closed=True, pen=Pen()) if not whole else None
    points = shape.points if len(shape.points) > 1 and shape.points[0] != shape.points[-1] else shape.points[:-1]
    return points if len(points) > 2 else None
