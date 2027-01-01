"""Turns a general drawing into a bCAD drawing or macro, with the lines that bCAD itself would draw for everything.

Whatever hasn't changed in a file from bCAD stays as it was there.
"""

import math
from dataclasses import replace

from oldcad.formats.bcad import letters
from oldcad.formats.bcad.convert import (
    CENTRE,
    DASHED,
    HEAVY,
    LIGHT,
    PAPER,
    PHANTOM,
    PROGRAM,
    RGB,
    THICK,
    convert,
)
from oldcad.formats.bcad.document import ARC, CIRCLE, FILLED, GROUP, NAME, POLYLINE, TEXT, Document, Layer, Record
from oldcad.model.shapes import Arc, Area, Fill, Line, Lines, Text
from oldcad.shared import curves, geometry, triangles
from oldcad.shared.lettering import KNOWN, nearest
from oldcad.shared.simplify import Limits, at_real_size, simplify

STEPS = 36  # in a circle
ROUND = 0.0005  # how far off the edge of a round area can be, in its size
FINE = math.radians(3)  # a step of an arc
MOST_LAYERS = 250
MOST_DASHES = 2000  # in one line
MOST_POINTS = 1000
TYPES = {2: DASHED, 4: CENTRE, 6: PHANTOM}  # by how many dashes and gaps they have
OFFERED = [number for number in RGB if number != 8]  # as that one is for what's marked
NUMBERS = {RGB[number]: number for number in OFFERED}
LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Arc, Area, Line, Lines, Text),
    dashes=6,
    real_dashes=True,
    weights=(1, HEAVY),
    fills=(Fill(),),
    palette=(*(RGB[number] for number in OFFERED), PAPER),
    paper=PAPER,
    layers=MOST_LAYERS,
    layer_name=NAME - 1,
    hides_layers=False,
    text=250,
    letters="latin-1",
    aligns=("left",),
    length_of=letters.length,
    slants=True,
    mirrored_text=True,
    points=MOST_POINTS,
    several=True,
    groups=True,
)


def write(original):
    """The bytes of a file, and notes on what was lost."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before == original:
        return source.data, []
    kept, rest = [], original.objects
    if before and before.unit == original.unit:
        were = {item.id: item for item in before.objects}
        rest = [item for item in original.objects if item.source is None or were.get(item.id) != item]
        changed = set(map(id, rest))
        kept = [item for item in original.objects if id(item) not in changed]
    new = simplify(at_real_size(replace(original, objects=rest)), LIMITS)
    if not rest:
        new.layers = {}
    return _Writer(new, original, source).run(kept).to_bytes(), new.notes


class _Writer:
    def __init__(self, new, original, source):
        self.new, self.original, self.source = new, original, source
        self.layers = {}

    def run(self, kept):
        if self.source:
            for number, layer in enumerate(self.source.layers, 1):
                if number in self.original.layers:
                    name = self.original.layers[number].name
                    same = name.encode("cp866", "replace") == layer.name
                    self.layers[number] = replace(layer, records=[]) if same else Layer(_name(name))
        for item in kept:
            self.layer(item.layer, self.original).records.append(item.source)
        for item in self.new.objects:
            records = list(self.records(item, item.layer))
            if len(records) > 1:
                records = [Record(GROUP, parts=records)]
            self.layer(item.layer, self.new).records.extend(records)
        layers = list(self.layers.values())
        if self.source and self.source.base:
            return Document([Layer(records=[record for layer in layers for record in layer.records])], self.source.base)
        return Document(layers or [Layer(b"default")])

    def layer(self, number, drawing):
        if number not in self.layers:
            layer = drawing.layers.get(number)
            self.layers[number] = Layer(_name((layer.name if layer else "") or f"layer {number}"))
        return self.layers[number]

    def records(self, item, layer):
        """The records for an object and all that's in it, as groups can't be in others."""
        for shape in item.shapes:
            yield from self.shape(shape, layer if shape.layer is None else shape.layer)
        for child in item.children:
            yield from self.records(child, layer if child.layer is None else child.layer)

    def colour(self, colour, layer):
        return NUMBERS.get(tuple(self.new.rgb(colour, layer) or ()), LIGHT)

    def shape(self, shape, layer):
        if isinstance(shape, Area):
            colour = tuple(self.new.rgb(shape.fill.colour, layer) or ())
            if colour == PAPER:
                self.new.note("fill-lost: Areas as dark as the paper were left out, as bCAD has no black")
                if shape.pen:
                    for edge in self.edges(shape):
                        yield from self.shape(Line(edge, shape.pen, True), layer)
                return
            # It goes wrong with anything that bends both ways, so that's in parts.
            edges = [[point[:2] for point in points] for points in self.edges(shape)]
            whole = len(edges) == 1 and triangles.is_convex(edges[0])
            for edge in edges if whole else triangles.pieces(edges) or edges:
                points = [_deep(point) for point in edge]
                yield Record(POLYLINE, points, shape=FILLED, colour=self.colour(shape.fill.colour, layer))
            if shape.pen and self.new.rgb(shape.pen.colour, layer) != self.new.rgb(shape.fill.colour, layer):
                for edge in edges:
                    yield from self.shape(Line(edge, shape.pen, True), layer)
            return
        pen = shape.pen
        look = {"colour": self.colour(pen.colour, layer)}
        if isinstance(shape, Text):
            yield from self.text(shape, look)
            return
        look["line"] = TYPES.get(len(pen.dashes), DASHED) if any(pen.dashes) else THICK if pen.weight >= HEAVY else 0
        if isinstance(shape, Arc):
            if shape.radius and shape.start != shape.end:
                yield _arc(shape, pen.dashes, look)
            return
        for line in shape.lines if isinstance(shape, Lines) else [shape.points]:
            points = [*line, line[0]] if isinstance(shape, Line) and shape.closed else line
            if len(points) > 1:
                pieces = _pieces(points, pen.dashes) if pen.dashes else []
                yield Record(POLYLINE, [_deep(point) for point in points[::-1]], pieces, **look)

    def edges(self, area):
        """The corners of an area, where a curve has many."""
        sizes = [edge.radius for edge in area.boundaries if isinstance(edge, Arc)]
        return curves.boundaries(area, max(sizes, default=1) * ROUND)

    def text(self, shape, look):
        text = "".join(nearest(letter, letters.LETTERS) for letter in shape.text)
        if text != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that bCAD has")
        if not text.strip() or not shape.height:
            return
        longest = KNOWN[letters.FONT].starts(text)[1]
        step = shape.length / longest if shape.length else shape.width / letters.WIDTH
        width, height = step * letters.ACROSS, shape.height * letters.UP / (letters.TOP - letters.BASE)
        lean, base = math.tan(shape.slant), height * letters.BASE / letters.UP
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)

        def put(x, y):
            x, y = x + (y - base) * lean, (y - base) * (-1 if shape.mirrored else 1)
            return shape.position[0] + x * cos - y * sin, shape.position[1] + x * sin + y * cos, 0

        pieces = [[put(x * width, y * height) for x, y in line] for line in letters.lines(text)]
        for sign, code in letters.SIGNS.items():
            text = text.replace(sign, code)
        angle, slant = shape.angle % math.tau, shape.slant % math.tau
        yield Record(
            TEXT,
            [put(0, 0)],
            pieces[::-1],
            text=text.encode("ascii"),
            size=(width, height),
            angle=angle,
            slant=slant,
            **look,
        )


def _arc(shape, dashes, look):
    def at(angle):
        x, y = shape.centre[:2]
        return x + shape.radius * math.cos(angle), y + shape.radius * math.sin(angle), 0

    turn = shape.end - shape.start
    if abs(turn) >= math.tau - 1e-9:
        points = [at(-math.tau * step / STEPS) for step in range(STEPS)]
        return Record(CIRCLE, [_deep(shape.centre)], _pieces([*points, points[0]], dashes), radius=shape.radius, **look)
    count = max(2, math.ceil(abs(turn) / FINE))
    points = [at(shape.end - turn * step / count) for step in range(count + 1)]
    ends = [at(shape.start), at(shape.start + turn / 2), at(shape.end)]
    return Record(ARC, ends, _pieces(points, dashes), **look)


def _pieces(points, dashes):
    """The lines that a line is made of, which is one if it has no dashes."""
    found = geometry.split_dashes([points], dashes, MOST_DASHES) if dashes else [points]
    return [[_deep(point) for point in piece] for piece in found]


def _deep(point):
    return (*point[:2], 0)


def _name(name):
    return name.encode("cp866", "replace")[: NAME - 1]
