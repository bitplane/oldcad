"""Turns what's in a CAD/DRAW file into a general drawing.

Places in the file are millimetres on the paper. The drawing has them the way that they were typed, from the origin
of the rulers and at the scale of the drawing.
"""

import itertools
import math
from dataclasses import replace

from oldcad import curves, drawing
from oldcad.caddraw import dimensions, tables
from oldcad.caddraw import document as raw
from oldcad.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Colour,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
)

PROGRAM = "CAD/DRAW"
KINDS = {
    raw.LINE: "line",
    raw.ZIGZAG: "zigzag",
    raw.HATCH: "hatching",
    raw.POLYLINE: "polyline",
    raw.TRIANGLE: "triangle",
    raw.QUADRANGLE: "quadrangle",
    raw.POLYGON: "polygon",
    raw.POLYGON_ON_THREE: "polygon",
    raw.CIRCLE: "circle",
    raw.CIRCLE_ON_THREE: "circle",
    raw.ARC: "arc",
    raw.ARC_ON_THREE: "arc",
    raw.SECTOR: "sector",
    raw.RING: "ring",
    raw.RING_SECTOR: "part of a ring",
    raw.ELLIPSE: "ellipse",
    raw.ELLIPSE_ARC: "elliptical arc",
    raw.ELLIPSE_SECTOR: "elliptical sector",
    raw.ELLIPSE_RING: "elliptical ring",
    raw.ELLIPSE_RING_SECTOR: "part of an elliptical ring",
    raw.PARABOLA: "parabola",
    raw.PARABOLA_ON_THREE: "parabola",
    raw.BEZIER: "curve",
    raw.SPLINE: "spline",
    raw.OUTLINE: "outline",
    raw.MARK: "point",
    raw.ARROW: "line with ends",
    raw.CURVED_ARROW: "arc with ends",
    raw.LENGTH: "dimension",
    raw.ANGLE: "dimension",
    raw.ARC_LENGTH: "dimension",
}
SYMBOL = "symbol"
BLACK = Colour(rgb=(0, 0, 0))
MOST_CORNERS = 10000  # of a regular polygon
MOST_TEETH = 10000  # of a zigzag line
IN_A_ROW, BETWEEN = 8, 0.2  # symbols of a library, and how far apart they are in sizes of the biggest


def convert(document):
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.settings = document.settings
        self.numbers = itertools.count(1)
        self.dyed = set()  # the layers that give their colour to all that's on them

    def run(self):
        document, settings = self.document, self.settings
        unit = tables.UNITS.get(settings.unit, "mm") if settings else "mm"
        self.new = drawing.Drawing(PROGRAM, [], unit, tables.PAPER, source=document)
        self.new.problem = document.problem
        self.scale = 1 / document.scale
        self.size = self.scale / drawing.UNITS[unit]  # how long a millimetre on the paper is
        self.inside = Place.at(tuple(-place * self.size for place in document.origin), (self.size, self.size))
        if settings:
            self.sheet(settings)
        if document.library:
            self.symbols()
        else:
            self.new.objects = [self.object(record) for record in document.records]
        self.layers()
        self.groups()
        return self.new

    def sheet(self, settings):
        """The sheet, with its middle where the places in the file are from."""
        self.new.sheet = drawing.Sheet("", settings.sheet, "mm")
        corner = (half / 2 + place for half, place in zip(settings.sheet, self.document.origin, strict=True))
        origin = tuple(place * self.size for place in corner)
        self.new.views[1] = drawing.View(scale=self.scale, ratio=self.scale, origin=origin)
        for number, (_, _, colour) in enumerate(settings.layers, 1):
            if colour:
                self.dyed.add(number)

    def layers(self):
        """The layers that are in use, and the ones that have a name or something else of their own."""
        used = {item.layer for item in self.new.everything() if item.layer is not None}
        said = dict(enumerate(self.settings.layers, 1)) if self.settings else {}
        for number in sorted(used | {number for number, (name, seen, _) in said.items() if name or not seen}):
            name, seen, colour = said.get(number, ("", True, None))
            colour = Colour(rgb=colour) if colour else BLACK
            self.new.layers[number] = drawing.Layer(number, colour, name, seen, seen, self.scale)

    def groups(self):
        members = {}
        for item in self.new.objects:
            if item.source and item.source.group:
                members.setdefault(item.source.group, []).append(item.id)
        self.new.groups = [drawing.Group(str(number), found) for number, found in sorted(members.items())]

    def symbols(self):
        """A copy of each symbol of a library in rows, as there's nothing else in one to see."""
        found = self.document.symbols
        boxes = [raw.SYMBOL.unpack_from(symbol.head)[2:6] for symbol in found]
        boxes = [box if all(abs(side) <= raw.FURTHEST for side in box) else (0, 0, 0, 0) for box in boxes]
        step = max((max(box[2] - box[0], box[3] - box[1]) for box in boxes), default=0) * (1 + BETWEEN) or 1
        for number, (symbol, box) in enumerate(zip(found, boxes, strict=True)):
            item = drawing.Object(next(self.numbers), SYMBOL, name=symbol.name, source=symbol)
            item.children = [self.object(record) for record in symbol.records]
            self.new.symbols.append(item)
            row, column = divmod(number, IN_A_ROW)
            place = Place.at((column * step - box[0], -row * step - box[1]))
            copy = Reference(symbol.name, place, item.id)
            self.new.objects.append(drawing.Object(next(self.numbers), SYMBOL, shapes=[copy]))

    def object(self, record):
        # The program counts layers from 1, but the file from 0.
        item = drawing.Object(next(self.numbers), KINDS.get(record.kind, ""), record.layer + 1, source=record)
        item.view = 1 if self.settings else None
        look = _Look(record, record.layer + 1 in self.dyed)
        make = _MAKERS.get(record.kind)
        if not make:
            self.new.note("There's something that oldcad doesn't know")
            return item
        made = make(record, look)
        shapes, drawn = made if isinstance(made, tuple) else (made, None)
        item.shapes = self.placed(shapes)
        if drawn is not None:
            item.drawn, item.worked_out = self.placed(drawn), True
        if record.fill == tables.FILLED and record.kind in _LINES:
            item.drawn = []  # as there's nothing to fill
        return item

    def placed(self, shapes):
        return [curves.moved(shape, self.inside, 1e-3) for shape in shapes]


class _Look:
    """How an object looks."""

    def __init__(self, record, dyed):
        def colour(rgb):
            return BY_LAYER if dyed else Colour(rgb=rgb)

        self.pen = Pen(width=record.width, on_paper=True, colour=colour(record.line))
        if record.style == tables.HAIRLINE or not record.width:
            self.pen = Pen(colour=self.pen.colour)
        self.pen.dashes = tuple(length * record.width for length in tables.STYLES.get(record.style, ()))
        self.thin = replace(self.pen, colour=colour(record.fore), dashes=())  # for a dimension
        self.filled, self.outlined = record.fill != tables.OUTLINE, record.fill != tables.FILLED
        lines = tables.PATTERNS.get(record.pattern, ())
        if lines:
            back = None if record.clear else colour(record.back)
            self.fill = Fill(colour(record.fore), lines=lines, back=back)
        else:
            self.fill = Fill(colour(record.back))

    def closed(self, *edges):
        """Shapes with an inside. Where they overlap, it's outside again."""
        if not self.filled:
            return list(edges)
        boundaries = [edge.points if isinstance(edge, Line) else edge for edge in edges]
        return [Area(boundaries, self.fill, self.pen if self.outlined else None)]


def _line(record, look):
    return [Line(record.points[:2], look.pen)]


def _zigzag(record, look):
    a, b = record.points[:2]
    length = math.dist(a, b)
    plain = Line([a, b], look.pen)
    step = max(record.pairs[0][0] if record.pairs else 0, tables.CLOSEST)
    if not length:
        return [plain], [plain]
    x, y = ((q - p) / length for p, q in zip(a, b, strict=True))
    count = min(math.ceil(length / step - 1e-9) - 1, MOST_TEETH)
    points = [a]
    for number in range(count):
        for part, up in tables.TEETH:
            along, up = (number + 0.25) * step + part * tables.TOOTH, up * tables.HIGH
            points.append((a[0] + along * x - up * y, a[1] + along * y + up * x))
    return [plain], [Line([*points, b], look.pen)]


def _hatch(record, look):
    return [Lines([list(pair) for pair in zip(record.points[::2], record.points[1::2], strict=False)], look.pen)]


def _polyline(record, look):
    return [Line(record.points, look.pen)]


def _corners(record, look):
    return look.closed(Line(record.points[: raw.LEAST[record.kind]], look.pen, closed=True))


def _polygon(record, look):
    """A regular polygon, going by its middle and its first corner."""
    centre, first = (record.points[place] for place in ((0, 2) if record.kind == raw.POLYGON else (4, 3)))
    count = min(max(record.corners, 3), MOST_CORNERS)
    start, radius = math.atan2(first[1] - centre[1], first[0] - centre[0]), math.dist(centre, first)
    angles = (start + math.tau * number / count for number in range(1, count))
    points = [first, *((centre[0] + radius * math.cos(a), centre[1] + radius * math.sin(a)) for a in angles)]
    return look.closed(Line(points, look.pen, closed=True))


def _circle(record, look):
    centre = record.points[0 if record.kind == raw.CIRCLE else 3]
    return look.closed(Arc(centre, math.dist(centre, record.points[1 if centre == record.points[0] else 0]),
                           0, math.tau, look.pen))  # fmt: skip


def _arc(record, look):
    centre = record.points[3 if record.kind == raw.ARC_ON_THREE else 0]
    radius = math.dist(centre, record.points[0 if record.kind == raw.ARC_ON_THREE else 1])
    return [Arc(centre, radius, *dimensions.sweep(*record.pairs[0]), look.pen)]


def _sector(record, look):
    return look.closed(_wedge(_arc(record, look)[0]))


def _ring(record, look):
    centre, *edges = record.points[:3]
    return look.closed(*(Arc(centre, math.dist(centre, edge), 0, math.tau, look.pen) for edge in edges))


def _ring_sector(record, look):
    (outer,) = _arc(record, look)
    return look.closed(_band(outer, replace(outer, radius=math.dist(*record.points[0:3:2]))))


def _ellipse_of(record, look, first, angles):
    """An ellipse from its middle and the ends of two half axes, which don't have to be square to each other."""
    centre, up, across = record.points[0], *record.points[first : first + 2]
    axes = ((x - centre[0], y - centre[1], 0) for x, y in (across, up))
    return curves.moved(Ellipse((0, 0), (1, 1), 0, *angles, look.pen), Place((*centre, 0), *axes), 0)


def _ellipse(record, look):
    return look.closed(_ellipse_of(record, look, 1, (0, math.tau)))


def _ellipse_arc(record, look):
    return [_ellipse_of(record, look, 1, dimensions.sweep(*record.pairs[0]))]


def _ellipse_sector(record, look):
    return look.closed(_wedge(_ellipse_arc(record, look)[0]))


def _ellipse_ring(record, look):
    return look.closed(*(_ellipse_of(record, look, first, (0, math.tau)) for first in (1, 3)))


def _ellipse_ring_sector(record, look):
    angles = [dimensions.sweep(*pair) for pair in (record.pairs[0], record.pairs[-1])]
    return look.closed(_band(*(_ellipse_of(record, look, *each) for each in zip((1, 3), angles, strict=True))))


def _wedge(curve):
    """A curve, and the lines from its ends to its middle."""
    start, *_, end = curves.flatten(curve, 1e9)
    return Outline([curve, Line([end, curve.centre, start], curve.pen)], curve.pen, closed=True)


def _band(outer, inner):
    """What's between two curves with the same middle."""
    back = replace(inner, start=inner.end, end=inner.start)
    a, b = (curves.flatten(curve, 1e9) for curve in (outer, back))
    sides = [Line(ends, outer.pen) for ends in ([a[-1], b[0]], [b[-1], a[0]])]
    return Outline([outer, sides[0], back, sides[1]], outer.pen, closed=True)


def _parabola(record, look):
    """A parabola from its top and its two ends, as one curve."""
    if record.kind == raw.PARABOLA:
        top, on_axis, end, start = record.points[:4]
        axis = on_axis[0] - top[0], on_axis[1] - top[1]
    else:
        start, end, _, top = record.points[:4]
        axis = start[1] - end[1], end[0] - start[0]
    length = math.hypot(*axis)
    if not length:
        return [Line([start, end], look.pen)]
    x, y = (part / length for part in axis)
    (a, high), (b, other) = (
        ((p[1] - top[1]) * x - (p[0] - top[0]) * y, (p[0] - top[0]) * x + (p[1] - top[1]) * y) for p in (start, end)
    )
    bend = high / a**2 if abs(a) >= abs(b) and a else other / b**2 if b else 0
    # Where the lines meet that it leaves and arrives along.
    side, up = (a + b) / 2, bend * a * b
    corner = top[0] + up * x - side * y, top[1] + up * y + side * x
    return [Bezier([start, corner, end], look.pen, degree=2)]


def _bezier(record, look):
    """Curves with four points each. If there aren't enough points for the last one, it's a straight line."""
    points = record.points
    whole = (len(points) - 1) // 3 * 3
    if whole == len(points) - 1:
        return [Bezier(points, look.pen)]
    rest = Line([points[whole], points[-1]], look.pen)
    return [Outline([Bezier(points[: whole + 1], look.pen), rest], look.pen)] if whole else [rest]


def _spline(record, look):
    points = [point for point, _ in itertools.groupby(record.points)]
    if len(points) < 3:
        return [Line(record.points, look.pen)]
    return [Bezier(spline(points), look.pen, degree=4)]


def spline(points):
    """The curve that the program draws through points, as Bézier curves with five points each.

    Through any three points in a row there's a curve of two cubics, which is straight at its ends. Between two
    points the program goes bit by bit from the curve round the first of them to the one round the second.
    """
    lengths = [math.dist(a, b) for a, b in itertools.pairwise(points)]
    slopes = [None]  # how fast the curve round each point goes through it
    for (a, b, c), before, after in zip(zip(points, points[1:], points[2:], strict=False), lengths, lengths[1:],
                                        strict=False):  # fmt: skip
        whole = before + after
        slopes.append(tuple(((q - p) / before * after + (r - q) / after * before) / whole
                            for p, q, r in zip(a, b, c, strict=True)))  # fmt: skip
    found = [points[0]]
    for place, (a, b) in enumerate(itertools.pairwise(points)):
        third, halves = lengths[place] / 3, []
        if place:
            leave = tuple(p + slope * third for p, slope in zip(a, slopes[place], strict=True))
            halves.append((a, leave, _middle(leave, b), b))
        if place < len(points) - 2:
            arrive = tuple(p - slope * third for p, slope in zip(b, slopes[place + 1], strict=True))
            halves.append((a, _middle(a, arrive), arrive, b))
        first, last = halves[0], halves[-1]
        # One curve fades into the other, which makes a curve that has one more point.
        for step in range(1, 4):
            found.append(
                tuple((p * step + q * (4 - step)) / 4 for p, q in zip(last[step - 1], first[step], strict=True))
            )
        found.append(b)
    return found


def _middle(a, b):
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def _outline(record, look):
    """Any number of edges, which each have straight lines and curves. The first point of each starts it."""
    edges, bends = [], []
    for number, point in zip(record.numbers, record.points, strict=True):
        if number == raw.FIRST or not edges:
            edges.append([[point]])
        elif number in (raw.LEAVE, raw.ARRIVE):
            bends.append(point)
            continue
        elif number == raw.CURVE_END and len(bends) == 2:
            edges[-1].append([*bends, point])
        else:
            edges[-1].append([point])
        bends = []
    return look.closed(*(_edge(steps, look.pen) for steps in edges))


def _edge(steps, pen):
    if all(len(step) == 1 for step in steps):
        return Line([point for (point,) in steps], pen, closed=True)
    parts, last = [], steps[0][0]
    for step in steps[1:]:
        if len(step) > 1:
            parts.append(Bezier([last, *step], pen))
        elif parts and isinstance(parts[-1], Line):
            parts[-1].points.append(step[0])
        else:
            parts.append(Line([last, step[0]], pen))
        last = step[-1]
    return Outline(parts, pen, closed=True)


def _mark(record, look):
    return [Marker("point", record.points)]


def _arrow(record, look):
    kinds = dimensions.ends_of(record)
    names, sizes = dimensions.names_of(kinds, look.pen)
    line = Line(record.points[:2], look.pen, ends=names, end_sizes=sizes)
    return [line], dimensions.with_ends(line.points, kinds, look.pen)


def _curved_arrow(record, look):
    kinds = dimensions.ends_of(record)
    names, sizes = dimensions.names_of(kinds, look.pen)
    centre, edge = record.points[:2]
    arc = Arc(centre, math.dist(centre, edge), *dimensions.sweep(*record.pairs[0]), look.pen, names, sizes)
    return [arc], dimensions.arc_with_ends(arc, kinds, look.pen)


def _dimension(record, look):
    return [dimensions.meaning(record, look.thin)], dimensions.picture(record, look.thin)


_LINES = (raw.LINE, raw.ZIGZAG, raw.HATCH, raw.POLYLINE, raw.ARC, raw.ARC_ON_THREE, raw.ELLIPSE_ARC, raw.PARABOLA)
_LINES += (raw.PARABOLA_ON_THREE, raw.BEZIER, raw.SPLINE)  # which can't be filled
_MAKERS = {
    raw.LINE: _line,
    raw.ZIGZAG: _zigzag,
    raw.HATCH: _hatch,
    raw.POLYLINE: _polyline,
    raw.TRIANGLE: _corners,
    raw.QUADRANGLE: _corners,
    raw.POLYGON: _polygon,
    raw.POLYGON_ON_THREE: _polygon,
    raw.CIRCLE: _circle,
    raw.CIRCLE_ON_THREE: _circle,
    raw.ARC: _arc,
    raw.ARC_ON_THREE: _arc,
    raw.SECTOR: _sector,
    raw.RING: _ring,
    raw.RING_SECTOR: _ring_sector,
    raw.ELLIPSE: _ellipse,
    raw.ELLIPSE_ARC: _ellipse_arc,
    raw.ELLIPSE_SECTOR: _ellipse_sector,
    raw.ELLIPSE_RING: _ellipse_ring,
    raw.ELLIPSE_RING_SECTOR: _ellipse_ring_sector,
    raw.PARABOLA: _parabola,
    raw.PARABOLA_ON_THREE: _parabola,
    raw.BEZIER: _bezier,
    raw.SPLINE: _spline,
    raw.OUTLINE: _outline,
    raw.MARK: _mark,
    raw.ARROW: _arrow,
    raw.CURVED_ARROW: _curved_arrow,
    raw.LENGTH: _dimension,
    raw.ANGLE: _dimension,
    raw.ARC_LENGTH: _dimension,
}
