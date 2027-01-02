"""Turns what's in a file from Campus CAD or one of its relatives into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad.formats.campus import document as raw
from oldcad.formats.campus import figures, letters
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Dimension, Line, Lines, Pen, Place, Reference
from oldcad.shared import atari

PROGRAM = "Campus CAD"
WORDS = {raw.LINE: "line", raw.ARC: "arc", raw.HATCH: "hatching", raw.TEXT: "text", raw.SYMBOL: "symbol"}
CIRCLE, DIMENSION, LEADER, SYMBOL = "circle", "dimension", "leader", WORDS[raw.SYMBOL]
LENGTH = "first", "second", "line", "line end"
ACROSS, RADIUS = ("far", "edge"), ("centre", "edge")
CORNER = "corner", "first", "second", "line"
WHOLE = 360
GAP = 10  # millimetres between the symbols of a library
NEAR = 0.02  # millimetres that a dimension can be from the circle that it's for


def convert(document):
    """What's in a file. Everything has its real size in millimetres, and the sheet has the scale."""
    return _Converter(document).run()


def ink(pen):
    """The colour for a pen. They're all black on the screen, and only its number is in the file."""
    return Colour(pen, atari.BLACK)


class _Converter:
    def __init__(self, document):
        self.document, self.numbers = document, itertools.count(1)
        self.scale, self.origin = 1, (0, 0)
        self.new = drawing.Drawing(PROGRAM, [], "mm", atari.WHITE, palette=[atari.BLACK] * 32, source=document)
        self.new.problem = document.problem
        self.circles, self.views = [], {}

    def run(self):
        document, new = self.document, self.new
        if not document.head:
            self.library()
            return new
        new.sheets = [drawing.Sheet("", document.sheet, "mm")]
        self.find_circles([record for layer in document.layers for record in layer.records] + document.records)
        # Each layer has its own scale and origin. A plot file has neither layers nor an origin.
        whole = raw.Layer(1, raw.ACTIVE, bytes(raw.LAYER.size), document.records)
        for layer in document.layers or [whole]:
            view = self.view(layer.scale or document.scale, layer.origin)
            seen = layer.state != raw.HIDDEN
            if layer.number not in new.layers:
                new.layers[layer.number] = drawing.Layer(layer.number, ink(1), "", seen, seen)
            new.objects += self.objects(layer.records, layer.number, view)
        return new

    def view(self, scale, origin):
        """The number of the view for a scale and an origin, which what comes next is in."""
        scale = scale if 1e-9 < scale < 1e9 else 1
        origin = tuple(origin) if all(abs(value) < raw.FURTHEST for value in origin) else (0, 0)
        self.scale, self.origin = scale, origin
        if (scale, origin) not in self.views:
            self.views[scale, origin] = number = len(self.views) + 1
            ratio = _near(1 / scale)
            start = tuple(_near(place / scale) for place in origin)
            self.new.views[number] = drawing.View(scale=ratio, ratio=ratio, origin=start)
        return self.views[scale, origin]

    def library(self):
        """The symbols of a library, which are in a row. The ones that somebody deleted are still in the file."""
        new, x = self.new, 0
        new.layers[1] = drawing.Layer(1, ink(1))
        for symbol in self.document.symbols:
            if symbol.deleted:
                new.note("symbol-info: There are symbols in the file that somebody deleted")
                continue
            self.scale = raw.number(symbol.head[2:6])
            self.circles = []
            self.find_circles(symbol.records)
            name = letters.decode(symbol.name)
            made = drawing.Object(next(self.numbers), SYMBOL, name=name, source=symbol)
            made.children = self.objects(symbol.records, None, None)
            new.symbols.append(made)
            left, bottom, right, top = (value / self.scale for value in raw.numbers(symbol.head[10:26]))
            place = Place.at((x - min(left, right), -min(bottom, top)), (1, 1))
            x += abs(right - left) + GAP / self.scale
            new.objects.append(drawing.Object(next(self.numbers), SYMBOL, 1, shapes=[Reference(name, place, made.id)]))

    def find_circles(self, records):
        """The middle and radius of each arc, for the dimensions, which don't say what they're for."""
        for record in records:
            if record.kind == raw.ARC:
                x, y, *start = record.numbers[:4]
                self.circles.append(((x, y), math.dist((x, y), start)))
            self.find_circles(record.members)

    def objects(self, records, layer, view):
        return [made for record in records if (made := self.object(record, layer, view))]

    def object(self, record, layer, view):
        made = drawing.Object(next(self.numbers), WORDS.get(record.kind, ""), layer, view, source=record)
        kind, pen = record.kind, self.pen(record)
        if kind == raw.LINE:
            values = record.numbers
            made.shapes = [Line([self.point(values[:2]), self.point(values[2:])], pen)]
        elif kind == raw.ARC:
            x, y, a, b, _, _, turn = record.numbers
            centre, way = (x, y), math.atan2(b - y, a - x)
            radius = math.dist(centre, (a, b))
            if not radius or not turn:
                return None
            if abs(turn) >= WHOLE - 1e-3:
                made.word, ends = CIRCLE, (0, math.tau)
            else:
                ends = sorted((way, way + math.radians(turn)))
            made.shapes = [Arc(self.point(centre), _near(radius / self.scale), *ends, pen)]
        elif kind == raw.TEXT:
            x, y, angle, height, lean, look = record.letters
            pen = replace(pen, dots=())
            text = figures.text(
                (x, y), record.text, height, math.radians(angle), lean, pen, bool(look & raw.UNDERLINED)
            )
            if not text:
                return None
            made.shapes = [self.sized(text)]
        elif kind in raw.GROUPS:
            made.name = letters.decode(record.name) if kind == raw.SYMBOL else ""
            plain = {(member.kind, member.data[3]) for member in record.members}
            if kind == raw.HATCH and len(plain) == 1 and record.members[0].kind == raw.LINE:
                lines = [member.numbers for member in record.members]
                lines = [[self.point(line[:2]), self.point(line[2:])] for line in lines]
                made.shapes = [Lines(lines, self.pen(record.members[0]))]
            else:
                made.children = self.objects(record.members, layer, view)
            if not made.shapes and not made.children:
                return None
        elif kind in raw.DIMENSIONS:
            self.dimension(made, record, pen)
        else:
            self.new.note("object-lost: There's something of a kind that oldcad doesn't know")
            return None
        return made

    def dimension(self, made, record, pen):
        """What a dimension measures, and the lines and texts that the program draws for it."""
        made.drawn, made.worked_out = (
            [self.sized(part) for part in figures.picture(record, pen, self.document.kind == raw.DRAFTER)],
            True,
        )
        made.word = DIMENSION
        found = figures.parts(record)
        tips = [tip for tip, _ in found.tips]
        text = letters.decode(record.texts[0]) if record.texts else ""
        if record.kind == raw.LENGTH:
            points, kind, roles = [*found.measured, *found.lines[2]], "linear", LENGTH
        elif found.arc:
            centre, start, turn = found.arc
            radius, way = math.dist(centre, start), figures.way_to(centre, start)
            sides = list(found.measured)
            if not sides or centre in sides:
                sides = tips
            points = [centre, *sides, figures.towards(centre, way + turn / 2, radius)]
            kind, roles = "angle", CORNER
        elif record.data[raw.ENDS + 1] or not record.data[raw.ENDS]:
            circle = self.circle(tips[0], tips[1], across=True) or text.startswith("ø")
            points = tips
            kind, roles = ("diameter", ACROSS) if record.kind == raw.ROUND or circle else ("aligned", LENGTH[:2])
        else:
            circle = self.circle(tips[0], found.lines[0][-1])
            if not circle:
                made.word, made.shapes, made.drawn, made.worked_out = LEADER, made.drawn, None, False
                return
            points, kind, roles = [circle[0], tips[0]], "radius", RADIUS
        radius = 0
        if kind in ("radius", "diameter"):
            radius = _near(math.dist(*points) / self.scale / (1 + (kind == "diameter")))
        points = [self.point(point) for point in points]
        style = figures.style(record)
        made.shapes = [Dimension(kind, dict(zip(roles, points, strict=True)), radius, text, pen, style)]

    def circle(self, edge, other, across=False):
        """The middle and radius of the circle that a dimension is for, which has a point of it on the edge."""
        for centre, radius in self.circles:
            if abs(math.dist(centre, edge) - radius) > NEAR or radius < NEAR:
                continue
            if across:
                if math.dist(centre, [(a + b) / 2 for a, b in zip(edge, other, strict=True)]) < NEAR:
                    return centre, radius
                continue
            lean = math.sin(figures.way_to(edge, other) - figures.way_to(edge, centre))
            if abs(lean) * math.dist(edge, other) < NEAR * max(1, math.dist(edge, other) / radius):
                return centre, radius
        return None

    # Shapes.

    def pen(self, record):
        """The pen and the type of line of an element, whose dashes have the same size on the screen at any scale."""
        return Pen(dots=atari.DASHES.get(record.style, ()), colour=ink(record.pen))

    def point(self, point):
        return tuple(_near((value - start) / self.scale) for value, start in zip(point, self.origin, strict=True))

    def sized(self, shape):
        """Something that's in millimetres on the sheet, at its real size."""
        if isinstance(shape, Line):
            return replace(shape, points=[self.point(point) for point in shape.points])
        if isinstance(shape, Arc):
            return replace(shape, centre=self.point(shape.centre), radius=_near(shape.radius / self.scale))
        sizes = {name: _near(getattr(shape, name) / self.scale) for name in ("height", "width", "length")}
        return replace(shape, position=self.point(shape.position), **sizes)


def _near(value):
    """A number without the last few figures, which the file doesn't have room for."""
    return float(f"{value:.7g}")
