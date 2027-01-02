"""Turns a general drawing into a file for Aegis Draw Plus or Draw 2000."""

import math
from dataclasses import replace

from oldcad.formats.aegisdraw import document as raw
from oldcad.formats.aegisdraw import letters, own, tables
from oldcad.formats.aegisdraw.convert import INCH, PROGRAM, convert, corners_of, layer_name, picture, shape_of
from oldcad.formats.aegisdraw.document import Document, Element, Part
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Fill, Line, Reference, Text
from oldcad.shared import curves, dimensions, native
from oldcad.shared.extent import around, edges
from oldcad.shared.scales import paper_for
from oldcad.shared.simplify import Limits, simplify

SHEETS = (297, 210), (420, 297), (594, 420), (841, 594), (1189, 841)
LETTERS = 3.5  # millimetres, that a text usually is high on paper
ROUGH = 0.05  # millimetres on paper that short lines can be from a curve
ROOM = 1.1  # times the size of what's drawn that the sheet has, if nobody gave another


def _is_own(shape):
    """Whether it's a curve or a dimension like the program's."""
    if isinstance(shape, Bezier):
        return shape.degree == 3 and corners_of([point[:2] for point in shape.places]) is not None
    return isinstance(shape, Dimension) and isinstance(shape.style, own.Made)


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Arc, Ellipse, Area, Text, Reference),
    styles=tables.LINES,
    in_dots=True,
    weights=tables.WEIGHTS,
    fills=(Fill(), *(Fill(cover=sum(row.bit_count() for row in rows) / 64, dots=rows) for rows in tables.FILLS[1:])),
    palette=tables.PALETTE,
    paper=tables.WHITE,
    layers=raw.LAYERS,
    first_layer=0,
    text=250,
    letters="utf-8",  # so that the nearest ones can be found here
    mirrored_text=True,
    aligns=("left",),
    length_of=len,
    even=True,
    nested=False,
    keeps=lambda shape: _is_own(shape),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == replace(original, format=before.format):
        return source.data, []
    return _Writer(original, source, before).run()


class _Writer:
    def __init__(self, original, source, before):
        self.original, self.source, self.same, self.notes = original, source, {}, []
        self.known = before.layers if before else {}
        self.is_2000 = bool(source and source.is_2000)
        self.sizes = raw.SIZES_2000 if self.is_2000 else raw.SIZES
        self.limits = replace(
            LIMITS, palette=tables.palette(self.is_2000), paper=before.paper if before else LIMITS.paper
        )
        if source:
            were = {item.id: item for item in before.everything()}
            self.same = {item.id: item.source for item in original.everything() if were.get(item.id) == item}

    def run(self):
        original, size = self.original, UNITS.get(self.original.unit, 1)
        paper = None if self.source else paper_for(original, SHEETS, SHEETS[0], LETTERS)
        zoom = self._scale(paper) / size  # how long a millimetre on paper is in the drawing
        plain = dimensions.remade(original, self.same, lambda item: self.dimension_for(item, zoom), placed=False)
        self.new = simplify(plain, self.limits, ROUGH * zoom, same=self.same)
        for note in self.notes:
            self.new.note(note)
        self.layers = self.choose_layers()
        document = Document(name=b"Drawing")
        if self.source and not self.source.is_part:
            document = replace(self.source, parts=[], elements=[])
        elif zoom != 1 or original.unit:
            document.scale = float(f"{zoom * INCH:.6g}")
        self.names = self.choose_names()
        for symbol in self.new.symbols:
            source = self.same.get(symbol.id)
            document.parts.append(source if isinstance(source, Part) else self.part(symbol))
        self.boxes = {symbol.id: part.box for symbol, part in zip(self.new.symbols, document.parts, strict=True)}
        for item in self.new.objects:
            document.elements += self.made(item, item.layer)
        document.sheet = self.sheet(document)
        return document.to_bytes(), self.new.notes

    def _scale(self, paper):
        """How many times smaller things are on paper."""
        if paper:
            return paper.scale
        scales = [layer.scale for layer in self.original.layers.values() if layer.scale]
        return scales[0] if scales else 1

    def sheet(self, document):
        """The part of the drawing that the program shows first."""
        view = self.original.last_view
        if view and view.box:
            left, bottom, right, top = view.box
            return left, bottom, right - left, top - bottom
        edges = around(self.original)
        if not edges:
            return raw.SHEET
        size = UNITS.get(self.original.unit, 1)
        left, bottom, right, top = (value / size for value in edges)
        wide, high = (max(right - left, 1e-6) * ROOM, max(top - bottom, 1e-6) * ROOM)
        _, _, usual, tall = raw.SHEET
        wide = max(wide, high * usual / tall)
        high = wide * tall / usual
        return (left + right - wide) / 2, (bottom + top - high) / 2, wide, high

    def dimension_for(self, item, zoom):
        view = self.original.views.get(item.view) if self.original.front else None
        if view and view.scale != 1:
            return None  # as its number isn't how long it is on the sheet
        return own.made(item, LETTERS * zoom, self.notes.append)

    # What they're called.

    def choose_layers(self):
        """The number of each layer. The program only shows the first ones, so that's where whatever isn't hidden goes."""
        found = {number: number for number in self.new.layers if self.source and number in self.known}
        taken = {*found}
        layers = sorted(self.new.layers.values(), key=lambda layer: layer.number)
        for right in (True, False):
            for layer in layers:
                fits = (layer.number < raw.SHOWN) == bool(layer.visible)
                if fits != right or layer.number in found:
                    continue
                room = range(raw.SHOWN) if layer.visible else range(raw.SHOWN, raw.LAYERS)
                free = layer.number if right else next((place for place in room if place not in taken), None)
                if free is None:
                    free = room[-1]
                    self.new.note("layer-changed: Some layers were put together, as the program only shows 16 at first")
                found[layer.number] = free
                taken.add(free)
        if any(layer.name and layer.name != layer_name(found[layer.number]) for layer in layers):
            self.new.note("layer-changed: The layers have numbers and no names")
        if any(not layer.visible for layer in layers):
            self.new.note(
                "layer-changed: Hidden layers are after the first 16, which are what the program shows at first"
            )
        return found

    def choose_names(self):
        """A name for each part, as it's only found by that."""
        found, taken = {}, set()
        for symbol in self.new.symbols:
            source = self.same.get(symbol.id)
            plain = letters.known(symbol.name or "PART").strip() or "PART"
            name = source.name if isinstance(source, Part) else plain.encode("ascii")[:LONGEST]
            first, number = name, 1
            while name in taken:
                number += 1
                name = first[: LONGEST - 1 - len(str(number))] + b"-%d" % number
            taken.add(name)
            found[symbol.id] = name
        return found

    # Objects.

    def part(self, symbol):
        elements = [one for child in symbol.children for one in self.made(child, child.layer)]
        elements += [one for shape in symbol.shapes for one in self.shape(shape, symbol.layer)]
        return Part(self.names[symbol.id], tuple(elements), _round(one.box for one in elements))

    def made(self, item, layer):
        """What an object becomes in a list, or itself if it hasn't changed."""
        source = self.same.get(item.id)
        if isinstance(source, Element) and self.layers.get(item.layer, item.layer) == source.layer:
            return [source]
        layer = layer if item.layer is None else item.layer
        found = [
            one for shape in item.shapes for one in self.shape(shape, layer if shape.layer is None else shape.layer)
        ]
        for child in item.children:
            found += self.made(child, layer)
        return found

    def shape(self, shape, layer):
        pen, looks = getattr(shape, "pen", None), 0
        if isinstance(shape, Reference):
            kind, numbers = raw.COPY, self.place(shape.place)
        elif isinstance(shape, Area):
            return self.area(shape, layer)
        elif isinstance(shape, Text):
            return self.text(shape, layer)
        elif isinstance(shape, Dimension):
            first, second, up, along = shape.places
            kind, numbers = raw.DIMENSION, (*first[:2], *second[:2], math.dist(first, along), math.dist(first, up))
        elif isinstance(shape, Arc):
            whole = abs(shape.end - shape.start) > math.tau - 1e-6
            start, end = sorted((shape.start, shape.end))
            kind = raw.CIRCLE if whole else raw.ARC
            numbers = (*shape.centre[:2], shape.radius, *(() if whole else (start % math.tau, end % math.tau)))
        elif isinstance(shape, Ellipse) and abs(shape.end - shape.start) > math.tau - 1e-6:
            kind, numbers = raw.ELLIPSE, (*shape.centre[:2], *shape.radii, shape.angle % math.tau)
        elif isinstance(shape, Bezier):
            kind, looks = raw.PATH, raw.SMOOTH
            numbers = corners_of([point[:2] for point in shape.places])
        else:
            kind, numbers = raw.PATH, self.path(shape)
            if not numbers:
                return []
        name = self.names.get(shape.target, b"") if kind == raw.COPY else b""
        colour = self.ink(pen.colour, layer) if pen else 0
        pattern = tables.LINES.index(tuple(pen.dots)) if pen and tuple(pen.dots) in tables.LINES else 0
        weight = min(max(round(pen.weight), 1), 4) - 1 if pen else 0
        if kind == raw.DIMENSION:
            pattern = 0
        return [self.element(kind, numbers, colour, layer, pattern, weight, looks, name, shape)]

    def element(self, kind, numbers, colour, layer, pattern, weight, looks, text=b"", shape=None):
        one = Element(
            kind, tuple(numbers), colour, self.layers.get(layer, 0), pattern, weight, looks, text, self.sizes[kind]
        )
        return replace(one, box=self.box(one, shape))

    def box(self, one, shape):
        """How far something goes."""
        if one.kind == raw.COPY:
            left, bottom, right, top = self.boxes.get(shape.target, (0, 0, 0, 0))
            points = [
                shape.place.point(point)[:2] for point in ((left, bottom), (right, bottom), (left, top), (right, top))
            ]
            return _round([(*point, *point) for point in points])
        found = shape_of(one, self.is_2000)
        parts = picture(*found.places[:2], *one.numbers[4:], found.pen) if one.kind == raw.DIMENSION else [found]
        parts = [edge for part in parts for edge in (part.boundaries if isinstance(part, Area) else [part])]
        points = [point[:2] for part in parts for point in (part if isinstance(part, list) else edges(part))]
        return _round([(*point, *point) for point in points])

    @staticmethod
    def place(place):
        across, up = place.scale
        up = -up if place.mirrored else up
        return (*place.origin[:2], across, up, math.atan2(place.x[1], place.x[0]) % math.tau, 0)

    def path(self, shape):
        """The points of a line, or of a curve that there isn't."""
        if isinstance(shape, Line):
            points = [tuple(point[:2]) for point in shape.places]
            return [*points, points[0]] if shape.closed and len(points) > 2 else points
        found = curves.strokes(shape, self.new_tolerance())
        return [tuple(point[:2]) for stroke in found for point in stroke]

    def new_tolerance(self):
        return ROUGH * self._scale(None) / UNITS.get(self.original.unit, 1)

    def ink(self, colour, layer):
        """The number of the colour that's nearest to one."""
        rgb = self.new.rgb(colour, layer) or (0, 0, 0)
        palette = self.limits.palette
        if colour.number is not None and 0 <= colour.number < 16 and palette[colour.number] == tuple(rgb):
            return colour.number
        return palette.index(min(palette, key=lambda one: sum((a - b) ** 2 for a, b in zip(one, rgb, strict=True))))

    def area(self, shape, layer):
        colour = self.ink(shape.fill.colour, layer)
        pattern = tables.FILLS.index(tuple(shape.fill.dots)) if tuple(shape.fill.dots) in tables.FILLS else 0
        found = []
        for edge in shape.boundaries:
            kind = raw.PATH
            if isinstance(edge, Arc | Ellipse) and abs(edge.end - edge.start) > math.tau - 1e-6:
                kind = raw.CIRCLE if isinstance(edge, Arc) else raw.ELLIPSE
                sizes = (edge.radius,) if kind == raw.CIRCLE else (*edge.radii, edge.angle % math.tau)
                numbers = (*edge.centre[:2], *sizes)
            else:
                points = edge if isinstance(edge, list) else self.path(edge)
                numbers = [tuple(point[:2]) for point in points]
                if len(numbers) < 3:
                    continue
                numbers += numbers[:1] if numbers[0] != numbers[-1] else []
            found.append(self.element(kind, numbers, colour, layer, pattern, 0, raw.FILLED))
            around = shape.pen and self.ink(shape.pen.colour, layer)
            if shape.pen and (around != colour or shape.pen.weight > 1 or shape.pen.dots):
                edge = Line(list(edge), shape.pen, True) if isinstance(edge, list) else replace(edge, pen=shape.pen)
                found += self.shape(edge, layer)
        return found

    def text(self, shape, layer):
        said = letters.known(shape.text)
        if not said.strip() or not shape.height:
            return []
        if said != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that the program has")
        high = shape.height * letters.CELL / letters.HEIGHT
        high = -high if shape.mirrored else high
        place = dimensions.towards(shape.position[:2], shape.angle - math.pi / 2, high * letters.BASE / letters.CELL)
        wide = shape.length / len(shape.text) if shape.length else shape.width * (1 + shape.letter_spacing)
        numbers = (*place, wide, high, shape.angle % math.tau)
        weight = min(max(round(shape.pen.weight), 1), 4) - 1
        colour = self.ink(shape.pen.colour, layer)
        return [self.element(raw.TEXT, numbers, colour, layer, 0, weight, 0, said.encode("ascii"))]


LONGEST = 30  # letters in the name of a part


def _round(boxes):
    """The box round some others."""
    boxes = list(boxes)
    if not boxes:
        return 0, 0, 0, 0
    left, bottom, right, top = zip(*boxes, strict=True)
    return min(left), min(bottom), max(right), max(top)
