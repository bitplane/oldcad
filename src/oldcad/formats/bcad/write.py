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
from oldcad.shared.simplify import Limits
from oldcad.shared.writer import Writer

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
    return _Writer(original).run()


class _Writer(Writer):
    limits, document = LIMITS, Document

    def convert(self, source):
        return convert(source)

    def as_it_was(self):
        return self.source.data

    def unchanged(self):
        return super().unchanged() if self.before.unit == self.original.unit else {}

    def file(self):
        self.layers = {}
        for number, layer in enumerate(self.source.layers if self.source else [], 1):
            if number in self.original.layers:
                name = _name(self.original.layers[number].name)
                self.layers[number] = replace(layer, records=[]) if name == layer.name else Layer(name)
        for item in self.new.objects:
            self.layer(item.layer).records.extend(self.made([item]))
        layers = list(self.layers.values())
        if self.source and self.source.base:
            together = Layer(records=[record for layer in layers for record in layer.records])
            return Document([together], self.source.base).to_bytes()
        return Document(layers or [Layer(b"default")]).to_bytes()

    def layer(self, number):
        if number not in self.layers:
            layer = self.new.layers.get(number)
            self.layers[number] = Layer(_name((layer.name if layer else "") or f"layer {number}"))
        return self.layers[number]

    def whole(self, item, made):
        """Groups can't be in others, so there's one for an object and all that's in it."""
        return [Record(GROUP, parts=made)] if self.deep == 0 and len(made) > 1 else made

    def colour(self, colour, layer):
        return NUMBERS.get(tuple(self.new.rgb(colour, layer) or ()), LIGHT)

    def area(self, shape, layer):
        colour = tuple(self.new.rgb(shape.fill.colour, layer) or ())
        edges = [[point[:2] for point in points] for points in self.edges(shape)]
        outline = shape.pen
        if colour == PAPER:
            self.new.note("fill-lost: Areas as dark as the paper were left out, as bCAD has no black")
        else:
            # It goes wrong with anything that bends both ways, so that's in parts.
            whole = len(edges) == 1 and triangles.is_convex(edges[0])
            for edge in edges if whole else triangles.pieces(edges) or edges:
                points = [_deep(point) for point in edge]
                record = Record(POLYLINE, points, shape=FILLED, colour=self.colour(shape.fill.colour, layer))
                self.found.append(record)
            if outline and tuple(self.new.rgb(outline.colour, layer) or ()) == colour:
                outline = None
        for edge in edges if outline else ():
            self.path(Line(edge, outline, True), layer)

    def look(self, pen, layer):
        line = TYPES.get(len(pen.dashes), DASHED) if any(pen.dashes) else THICK if pen.weight >= HEAVY else 0
        return {"colour": self.colour(pen.colour, layer), "line": line}

    def line(self, points, pen, layer):
        if len(points) > 1:
            pieces = _pieces(points, pen.dashes) if pen.dashes else []
            points = [_deep(point) for point in points[::-1]]
            self.found.append(Record(POLYLINE, points, pieces, **self.look(pen, layer)))

    def arc(self, shape, layer):
        self.found.append(_arc(shape, shape.pen.dashes, self.look(shape.pen, layer)))

    def edges(self, area):
        """The corners of an area, where a curve has many."""
        sizes = [edge.radius for edge in area.boundaries if isinstance(edge, Arc)]
        return curves.boundaries(area, max(sizes, default=1) * ROUND)

    def text(self, shape, layer):
        text = "".join(nearest(letter, letters.LETTERS) for letter in shape.text)
        if text != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that bCAD has")
        if not text.strip():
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
        record = Record(
            TEXT,
            [put(0, 0)],
            pieces[::-1],
            text=text.encode("ascii"),
            size=(width, height),
            angle=angle,
            slant=slant,
            colour=self.colour(shape.pen.colour, layer),
        )
        self.found.append(record)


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
