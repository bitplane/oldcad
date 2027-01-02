"""Turns the records of a MacDraft file into a general drawing.

Places in a file are real ones, in small steps that depend on the scale, from the top left corner of
the sheet with y going down. Here they're in the drawing's unit, from the bottom left corner. The
program keeps a shape as it was before it was turned or mirrored, and here it's where it ends up.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.macdraft import document as raw
from oldcad.formats.macdraft import tables
from oldcad.model.drawing import Drawing, Layer, Object, Sheet
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Fill, Line, Pen, Place, Text, named
from oldcad.shared import curves, geometry, parts

KINDS = {
    raw.LABEL: "label",
    raw.GROUP: "group",
    raw.TEXT: "text",
    raw.RECTANGLE: "rectangle",
    raw.ROUNDED: "rounded rectangle",
    raw.OVAL: "oval",
    raw.CIRCLE: "circle",
    raw.WIDE_CIRCLE: "circle",
    raw.ARC: "arc",
    raw.WIDE_ARC: "arc",
    raw.POLYGON: "polygon",
    raw.SMOOTHED: "smoothed polygon",
    raw.FREEHAND: "freehand",
    raw.LEVEL: "line",
    raw.UPRIGHT: "line",
}
TO_CORNER = 0.5523  # how far from the middle of a side towards its corner a curve's handles are
ARROW = 4.5, 1.5  # the length and half the width of an arrowhead, in widths of the line
LEAST_ARROW = 2  # points, for the line that it's worked out from
INSET = 3  # how far from its tip the line goes, in widths
LABEL_EDGE = 2.5  # points on each side of the letters of a label, in its box
LABEL_DOWN = 12  # points from the top of that to where the letters stand
TEXT_EDGE = 0.125  # the same for a text, in sizes of it
FLATNESS = 0.01  # points, for lines instead of curves


def convert(document, tolerant=False):
    return Maker(document, tolerant).drawing


class Maker:
    def __init__(self, document, tolerant):
        self.document, self.tolerant = document, tolerant
        scale = tables.SCALES.get(document.scale)
        if scale is None:
            raise FormatError("Nobody knows the scale that the drawing is at")
        height, width = document.number(raw.HEIGHT), document.number(raw.WIDTH)
        if not height or not width:
            raise FormatError("The sheet has no size")
        self.scale, self.unit = scale, scale.unit
        self.patterns = document.patterns
        self.inch = scale.ratio * tables.UNITS["in"] / tables.UNITS[self.unit]  # how long one on the paper is
        self.point = self.inch / 72
        self.height = height / tables.PAGE_UNITS * self.inch
        self.drawing = Drawing(
            "MacDraft",
            [],
            self.unit,
            sheets=[Sheet("", (width / tables.PAGE_UNITS, height / tables.PAGE_UNITS), "in")],
            layers={1: Layer(1, tables.BLACK, scale=scale.ratio)},
            palette=tables.COLOURS,
            problem=document.problem,
            source=document,
        )
        self.next = 1
        self.objects(document.records, self.drawing.objects, 1, Place((0, self.height, 0)))

    def objects(self, records, found, layer, place):
        """Add the objects for some records, which are in groups that have been moved to a place."""
        last = None
        for record in records:
            if record.kind == raw.LABEL:
                if last:
                    self.attempt(self.label, last, record)
                last = None
                continue
            item = Object(self.next, KINDS.get(record.kind, f"kind {record.kind}"), layer, source=record)
            self.next += 1
            found.append(item)
            if record.kind == raw.GROUP:
                inside = self.attempt(lambda _, record: self.place(record).inside(place), item, record) or place
                self.objects(record.members, item.children, None, inside)
                continue
            if record.kind not in KINDS:
                self.drawing.note(f"object-lost: Nobody knows what a {item.word} is, so it isn't shown")
                continue
            self.attempt(lambda item, record: Shapes(self, record, place).put_in(item), item, record)
            last = item if record.flags & raw.MEASURED else None

    def attempt(self, make, item, record):
        try:
            return make(item, record)
        except FormatError as error:
            if not self.tolerant:
                raise
            self.drawing.problem = self.drawing.problem or f"Can't make sense of an object: {error}"
            return None

    def step(self, code):
        """How long a stored unit is in the drawing's own."""
        if code not in tables.SCALES:
            raise FormatError("nobody knows the scale of an object")
        return tables.SCALES[code].step(self.unit)

    def place(self, record):
        """What mirrors, turns and moves the shape of a record, whose y goes up from where it's measured from."""
        size, start = self.step(record.scale), self.step(record.position_scale)
        down, across = record.position
        degrees, mirrored = record.turn
        to = across * start, -down * start
        if not degrees and not mirrored:
            return Place((*to, 0))
        if record.kind in raw.WITH_POINTS:
            downs, rights = zip(*record.points, strict=True)
            middle = (min(rights) + max(rights)) / 2 * size, -(min(downs) + max(downs)) / 2 * size
        else:
            middle = middle_of(record.box, size)
        cos, sin = exact_turn(-degrees)
        way = -1 if mirrored else 1
        turned = Place((0, 0, 0), (way * cos, way * sin, 0), (-sin, cos, 0))
        x, y = turned.point(middle)
        return replace(turned, origin=(middle[0] - x + to[0], middle[1] - y + to[1], 0))

    def label(self, item, record):
        """Put the length on a dimension line. It stays level, and its box is where it is on the paper."""
        line = item.source
        item.source = [line, record]
        if not item.shapes or len(line.points) != 2:
            return
        settings = self.document.settings
        (up, left), (down, right) = line.points
        font, size, places = record.data[10], record.data[11], record.numbers("B", 24)[0]
        text = tables.length_shown(
            math.hypot(down - up, right - left),
            line.scale,
            min(places, 4),
            settings[raw.SHOWS_FEET],
            settings[raw.SHOWS_INCHES],
            (line.numbers("H", 14)[0] & raw.METRIC_UNIT) >> 10,
        )
        top, left, bottom, right = (length / tables.PAGE_UNITS * self.inch for length in record.page_box)
        shape = item.shapes[0]
        item.word = "dimension"
        item.shapes = [
            Dimension(
                "linear",
                named(("first", "second"), shape.places),
                text=text,
                pen=shape.pen,
                style=tables.Label(min(places, 4), size),
            )
        ]
        corners = [(left, top), (right, top), (right, bottom), (left, bottom)]
        item.drawn.append(Area([[(x, self.height - y) for x, y in corners]], Fill(tables.WHITE)))
        length = max(1, (right - left) / self.point - 2 * LABEL_EDGE) * self.point
        height = size * tables.CAPITALS * self.point
        place = (left + right) / 2, self.height - top - LABEL_DOWN * self.point
        item.drawn.append(
            Text(
                place,
                text,
                tables.font_name(font, size, 0),
                height,
                length / len(text),
                align="centre",
                pen=Pen(colour=tables.BLACK),
                length=length,
            )
        )


class Shapes:
    """The shapes of one record."""

    def __init__(self, maker, record, place):
        self.maker, self.record = maker, record
        self.size = maker.step(record.scale)
        self.place = maker.place(record).inside(place)
        self.pen = tables.pen(record.weight, record.ink, record.flags & raw.DASHED, maker.patterns)
        self.fill = tables.fill(record.fill, maker.patterns)

    def put_in(self, item):
        """Give an object its shapes, and what the program draws if that isn't the same."""
        kind = self.record.kind
        if kind == raw.TEXT:
            self.place = quarter(self.place, middle_of(self.record.box, self.size))
            item.shapes = self.moved(self.text())
            if self.fill and item.shapes:
                # The box behind the letters hides what's under them.
                item.drawn = [*self.moved([Area([self.edge()], self.fill)]), *item.shapes]
            return
        if kind in raw.WITH_POINTS:
            points = [self.at(*point) for point in self.record.points]
            if len(points) == 2:
                item.word = "line"
            if len(points) == 2 or (kind != raw.SMOOTHED and not self.is_closed()):
                self.line(item, points)
                return
        if not self.pen and not self.fill:
            return
        item.shapes = self.moved(self.around(self.edge()))
        wide = self.pen and self.pen.width * self.maker.scale.ratio / tables.UNITS[self.maker.unit]
        out = {0: -0.5, 2: 0.5}.get(self.record.side, 0) if kind not in raw.WITH_POINTS else 0
        if not self.pen or not (self.pen.name or self.record.weight):
            return
        # The line isn't in the middle of the edge, or it has a pattern, or its corners need to be sharp.
        item.worked_out = True
        grown = out * wide
        shapes = self.around(self.edge(grown))
        dots = tables.fill(self.record.ink, self.maker.patterns)
        inside = [replace(shape, pen=None) for shape in shapes if isinstance(shape, Area)]
        if kind not in raw.WITH_POINTS and kind not in (raw.ARC, raw.WIDE_ARC) and not self.pen.dashes:
            ring = Area([self.edge(grown + wide / 2), self.edge(grown - wide / 2)], dots)
            item.drawn = self.moved([*inside, ring])
            return
        [stroke] = [shape for shape in shapes if getattr(shape, "pen", None)]
        lines = curves.strokes(stroke, FLATNESS * self.maker.point)
        for points in lines:
            if len(points) > 1 and points[0] == points[-1]:
                # It starts halfway along a side, as the ends of a line don't make a corner.
                half = tuple((a + b) / 2 for a, b in zip(*points[:2], strict=True))
                points[:] = [half, *points[1:], half]
        strokes = self.dotted(lines, wide, dots) if self.pen.name else [Line(points, self.pen) for points in lines]
        item.drawn = self.moved([*inside, *strokes])

    def dotted(self, lines, wide, dots):
        """A line with a pattern, as an area for each of its straight parts."""
        found = []
        for points in lines:
            for ends in itertools.pairwise(points):
                edge = geometry.widen(ends, wide)
                found += [Area([edge], dots)] if edge else []
        return found

    def moved(self, shapes):
        return [curves.moved(shape, self.place, FLATNESS * self.maker.point) for shape in shapes]

    def at(self, down, across):
        return across * self.size, -down * self.size

    def is_closed(self):
        points = self.record.points
        return len(points) > 2 and points[0] == points[-1]

    def around(self, edge):
        """What's inside an edge, and the line around it. An arc is a slice, whose straight sides have no line."""
        if self.record.kind in raw.WITH_POINTS and not self.is_closed():
            line = Line(edge, self.pen) if isinstance(edge, list) else edge
            return [*([Area([edge], self.fill)] if self.fill else []), *([line] if self.pen else [])]
        if not isinstance(edge, Arc) or abs(edge.end - edge.start) >= math.tau:
            return parts.closed(edge, self.fill, self.pen)
        found = [edge] if self.pen else []
        if self.fill:
            flat = Ellipse(edge.centre, (edge.radius, edge.radius), 0, edge.start, edge.end, self.pen)
            found.insert(0, Area([parts.wedge(flat)], self.fill))
        return found

    def edge(self, grown=0):
        """The edge of a shape before it's turned, and with some more on every side."""
        kind, record = self.record.kind, self.record
        pen = self.pen or Pen()
        if kind in raw.WITH_POINTS:
            points = [self.at(*point) for point in record.points]
            points = points[:-1] if self.is_closed() else points
            return smooth(points, pen, self.is_closed()) if kind == raw.SMOOTHED else points
        top, left, bottom, right = record.box
        left, bottom, right, top = *self.at(bottom, left), *self.at(top, right)
        left, bottom, right, top = left - grown, bottom - grown, right + grown, top + grown
        across, up = max(0, right - left) / 2, max(0, top - bottom) / 2
        centre = (left + right) / 2, (bottom + top) / 2
        if kind in (raw.RECTANGLE, raw.TEXT):
            return [(left, top), (right, top), (right, bottom), (left, bottom)]
        if kind == raw.ROUNDED:
            corner = [max(0, abs(length) * self.size / 2 + grown) for length in record.numbers("2h", 40)]
            if not all(corner):
                return [(left, top), (right, top), (right, bottom), (left, bottom)]
            return parts.rounded((left, bottom, right, top), corner[1], corner[0], pen)
        if kind in (raw.ARC, raw.WIDE_ARC):
            return self.arc(centre, across, grown, pen)
        if math.isclose(across, up, rel_tol=1e-9):
            return Arc(centre, across, 0, math.tau, pen)
        return Ellipse(centre, (across, up), 0, 0, math.tau, pen)

    def arc(self, centre, radius, grown, pen):
        """Part of a circle. Its angles are only in whole degrees, but the points at its ends are exact."""
        first, sweep, *places = self.record.numbers("8h", 40)
        ends = places[2:6] if self.record.kind == raw.ARC else places[:2] + places[4:6]
        points = [self.at(*ends[:2]), self.at(*ends[2:])]
        rough = math.radians(90 - first), math.radians(90 - first - sweep)
        angles = []
        for (x, y), near in zip(points, rough, strict=True):
            exact = math.atan2(y - centre[1], x - centre[0])
            exact = near + math.remainder(exact - near, math.tau)
            angles.append(exact if abs(exact - near) < math.radians(2) else near)
        return Arc(centre, max(0, radius + grown), *angles, pen)

    def line(self, item, points):
        """A line with ends, which can have arrowheads. One that's measured always has both."""
        inside = self.moved([Area([points], self.fill)]) if self.fill and len(points) > 2 else []
        item.shapes = inside
        if not self.pen:
            return
        flags = self.record.flags
        both = flags & raw.MEASURED
        ends = tuple("arrow" if flags & bit or both else "" for bit in (raw.ARROW_AT_START, raw.ARROW_AT_END))
        weight = tables.WEIGHTS[self.record.weight]
        length, half = (size * max(LEAST_ARROW, weight) * self.maker.point for size in ARROW)
        sizes = tuple(length if end else 0 for end in ends)
        line = curves.moved(Line(points, self.pen), self.place, 0)
        item.shapes = [*inside, replace(line, ends=ends, end_sizes=sizes)]
        if not any(ends) and not self.pen.name:
            return
        wide = self.pen.width * self.maker.scale.ratio / tables.UNITS[self.maker.unit]
        look = tables.fill(self.record.ink, self.maker.patterns)
        points, heads = list(line.points), []
        for end, place, beside in zip(ends, (0, -1), (1, -2), strict=True):
            tip, tail = line.points[place], line.points[beside]
            if end:
                angle = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
                heads.append(parts.arrow(tip, angle, length, half, "delta", Pen(colour=self.pen.colour), look))
                inset = min(INSET * wide, math.dist(tip, tail) / 2)
                points[place] = tip[0] + inset * math.cos(angle), tip[1] + inset * math.sin(angle)
        strokes = self.dotted([points], wide, look) if self.pen.name else [replace(line, points=points)]
        item.drawn = [*inside, *strokes, *heads]
        item.worked_out = True

    def text(self):
        record = self.record
        text, on_paper = record.text
        style, font, size, align, spacing, case = (record.numbers("B", place)[0] for place in (44, 46, 47, 48, 50, 51))
        text = tables.as_shown(text, case).replace("\r", "\n")
        lines = text.split("\n")
        if not text.strip() or not size:
            return []
        _, left, _, right = record.box
        ratio = self.maker.scale.ratio if on_paper else tables.SCALES[record.scale].ratio
        point = self.maker.point * ratio / self.maker.scale.ratio
        length = max(point, (right - left) * self.size - 2 * TEXT_EDGE * size * point)
        align = tables.ALIGNS.get(align, "left")
        x = {"left": point, "centre": 0, "right": -point}[align]
        longest = max(map(len, lines))
        step = tables.heights(font, size)[1] * tables.SPACINGS[min(spacing, 2)]
        shape = Text(
            (x, 0),
            text,
            tables.font_name(font, size, style),
            size * tables.CAPITALS * point,
            length / longest,
            slant=tables.SLANT if style & raw.ITALIC else 0,
            align=align,
            underlined=bool(style & raw.UNDERLINED),
            bold=bool(style & raw.BOLD),
            line_spacing=step / (size * tables.CAPITALS),
            pen=Pen(colour=tables.BLACK),
            length=length,
        )
        if on_paper:
            size = tables.POINT / point
            shape = replace(
                shape, height=shape.height * size, width=shape.width * size, length=shape.length * size, on_paper=True
            )
        return [shape]


def middle_of(box, size):
    top, left, bottom, right = box
    return (left + right) / 2 * size, -(top + bottom) / 2 * size


def quarter(place, middle):
    """The same place but with its angle rounded to a quarter of a turn, as text can't have any other."""
    way = -1 if place.x[0] * place.y[1] < place.x[1] * place.y[0] else 1
    cos, sin = exact_turn(-90 * math.floor(math.degrees(math.atan2(place.y[0], place.y[1])) / 90 + 0.5 + 1e-9))
    turned = Place((0, 0, 0), (way * cos, way * sin, 0), (-sin, cos, 0))
    was, now = place.point(middle), turned.point(middle)
    return replace(turned, origin=(was[0] - now[0], was[1] - now[1], 0))


def smooth(points, pen, closed=True):
    """The program's curve inside a polygon, which touches the middle of each side. An open one keeps its ends."""
    if len(points) < 3:
        return points
    middles = [
        tuple((a + b) / 2 for a, b in zip(first, last, strict=True))
        for first, last in zip(points, [*points[1:], points[0]], strict=True)
    ]
    if not closed:
        # Its first and last corners are ends, so the curve goes round the ones between them.
        middles = [points[0], *middles[1:-2], points[-1]]
        points = points[1:-1]
        found = [middles[0]]
        for corner, start, end in zip(points, middles[:-1], middles[1:], strict=True):
            found += [toward(start, corner), toward(end, corner), end]
        return Bezier(found, pen)
    found = [middles[-1]]
    for corner, start, end in zip(points, [middles[-1], *middles], middles, strict=False):
        found += [toward(start, corner), toward(end, corner), end]
    return Bezier(found, pen)


def toward(start, corner):
    return tuple(a + (b - a) * TO_CORNER for a, b in zip(start, corner, strict=True))


def exact_turn(degrees):
    """The cosine and sine of an angle, without any error for a quarter of a turn."""
    quarter = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}.get(degrees % 360)
    return quarter or (math.cos(math.radians(degrees)), math.sin(math.radians(degrees)))
