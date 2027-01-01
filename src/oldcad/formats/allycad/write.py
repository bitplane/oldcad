"""Turns a general drawing into an AllyCAD file."""

import base64
import math
import struct
import zlib
from dataclasses import dataclass, field, replace

from oldcad.formats.allycad import dimensions, patterns, tables
from oldcad.formats.allycad import document as raw
from oldcad.formats.allycad.convert import HATCH, convert
from oldcad.formats.allycad.document import Document, Item, Record, Style, record
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.shared import curves, extent, typefaces
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

LAYERS = 250
NAME = 31  # letters
WEIGHTS = tuple(range(1, 21))
SOLID = 0x10  # the top byte of a colour
PAPER = 420, 297  # millimetres, for a drawing that doesn't have a scale
MARGIN = 0.9  # how much of the paper a drawing can take up
OWN_UNIT = 3
# The number and the ending of each unit that the program has.
UNIT_NUMBERS = {"mm": (0, " mm"), "m": (1, " m"), "in": (2, " in"), "ft": (5, "'")}
BASELINE = {"left": (11, 0), "centre": (14, 0), "right": (17, 2 * 0.047)}  # origins of text, and how far off they are
UP = 0.027  # from the letters to these origins, in heights
FIRST_NUMBER = 158  # of an object
PARENT = b"A"
# Everything that's in a new file before the drawing, but for the layers.
_SETTINGS = """
c-
mXT$iM(ZV4%UofB}*jc!AOl_Q4^JK_Q_5D00CiiFqlBMJWm{scDI&IVB1%MTzB^dFc#P1PTm^dFWzB21aIvM#hGy?qraAx<zpE!e
=39^c5J*Fz~?0&;Ywc)(;25y19V(|9?<yNdU1L78MCVtPEx`G9coWGJr6p!9EN~ia>d+Fu5WbUMK8Y8|*_eb5n~I{8Gymg7R}QW0
JvvL5P825s)E@WGb?qmJX=29h6pq&>f3`v>pSxyP$vvhr3QVIu>On<}l<i;C7b)vOCy-
3~`L`z!zeS49q~6Fd{*i+gN~@8!3j+F?m4b05n{nv>uc;fzp;x+73cDI70a@P`(?K4s(FfFgG*8T_wN>NqHc^3#C8UGZIWY3c0z6
{ET2SC?TmVEyZqvI*y#ua(%iZ*!~1(M`V76U@e?xWPlZDOhCvCVP+hF_|#<k0Vv-
A%6C9@Da<yI863b6d0<|7*wMMT5aEL?AeMyt6cJt^TrINB{b5y$J&cB>D~OB!fphYIU>f5G^Er`IEf{b({Hn{^Q!+UNtP_+NrI11
t6bsTwsr>`c&jmmXDqUodOi^(_r!~MP@ImF@F@j215MTzn0qCOLYzZv~ovuFBHke%w3daVKNE^q~>EG=63tA37Gya`Yy$dF;<A@$
LhOTz6qdHqL#CHZ13w^4c=ZLL@5Q&`Q7;|cZ%r%$hgK9s%K6#T_3^l(8hj@+S1+}U3`VKcAy!zDG`iwytR6NHqX5p)*-
3~1WCnU|P3NeJaGsZFX>9ne^0WAmH8&%H*r@+L0aJo~i`}?+U!7T@Gm2h~f9V<Qv<-^5`7Cuus{;<RmUHty-EYDj<`rzU)bJ5L#i
KCkX6Gt}(M&odgBM$dCqMHMXbxp7hag30<LJQ2h2gK}Duj@Vl?a(ElrlCd85t$wZv<I_hg1}CDT=Fj1W78g6n*h1&mjhyXv>F52u
Dr>}1OQ*hMQ#
"""


def fits(shape):
    """Whether it's something that a polyline of AllyCAD's can be, or one of its own dimensions."""
    if isinstance(shape, Dimension):
        return isinstance(shape.style, dimensions.Ours)
    if isinstance(shape, Bezier):
        return shape.degree == 3 and len(shape.points) > 3 and len(shape.points) % 3 == 1
    if not isinstance(shape, Outline):
        return False
    arcs = [part for part in shape.parts if isinstance(part, Arc)]
    plain = all(isinstance(part, (Arc, Line)) for part in shape.parts) and len(shape.parts) > 0
    return plain and all(0 < abs(arc.end - arc.start) < math.tau - 1e-9 and arc.radius > 0 for arc in arcs)


def pattern_of(fill):
    """The number and size of the pattern that a fill is, or nothing if it isn't one."""
    if fill.back or not (fill.lines or fill.marks):
        return None
    for number in patterns.KNOWN:
        known = patterns.lines(number)
        if fill.lines and len(known) == len(fill.lines):
            sizes = [gap / own for (_, gap), (_, own) in zip(fill.lines, known, strict=True)]
            turned = max(abs(math.sin(a - b)) for (a, _), (b, _) in zip(fill.lines, known, strict=True))
            if turned < 1e-6 and max(sizes) - min(sizes) < 1e-6 * max(sizes):
                return number, sizes[0]
        known = [] if fill.lines else patterns.marks(number)
        if fill.marks and len(known) == len(fill.marks):
            size = math.hypot(*fill.marks[0].row) / (math.hypot(*known[0].row) or 1)
            if size and all(_same_mark(a, b, size) for a, b in zip(fill.marks, known, strict=True)):
                return number, size
    return None


def _same_mark(mark, other, size):
    pairs = zip(
        (mark.start, mark.end, mark.step, mark.row), (other.start, other.end, other.step, other.row), strict=True
    )
    return all(math.dist(a, (b[0] * size, b[1] * size)) < 1e-6 * size for a, b in pairs)


DASHES = {
    number: tables.dashes_of(length, places)
    for number, _, length, _, places in tables.LINE_TYPES
    if number != tables.CONTINUOUS
}


def _fills():
    """The fills that there are, and what they're numbered."""
    found = [(Fill(BY_LAYER), 0)]
    for number, name in enumerate(patterns.NAMES[1:], 1):
        lines, marks = patterns.lines(number), patterns.marks(number)
        if lines:
            found.append((Fill(BY_LAYER, lines=lines), number))
        elif marks:
            found.append((Fill(BY_LAYER, marks=marks), number))
        else:
            found.append((Fill(BY_LAYER, name, cover=0.35), number))
    return found


FILLS = _fills()
LIMITS = Limits(
    program="AllyCAD",
    unit="mm",
    shapes=(Arc, Area, Ellipse, Line, Marker, Reference, Text),
    weights=WEIGHTS,
    fills=tuple(fill for fill, _ in FILLS),
    palette=tables.PENS,
    layers=LAYERS,
    layer_name=NAME,
    letters="cp1252",
    length_of=lambda text: typefaces.length_of(text) / tables.AVERAGE,
    points=1000,
    degree=3,
    wide_pens=True,
    furthest=1e30,
    keeps=fits,
    keeps_fill=lambda fill: pattern_of(fill) is not None,
    dashes=10,
    holes=True,
    slants=True,
    bold=True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source, same = original.source, []
    if isinstance(source, Document):
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        same = _unchanged(before, original)
    original = at_real_size(original)
    unit = original.sheet.unit if original.sheet else original.unit
    limits = replace(LIMITS, unit=unit if unit in drawing.UNITS else "mm")
    millimetre = drawing.UNITS.get(original.unit, 1)
    if same:
        size = source.scale / millimetre
        with_own, _ = dimensions.remade(original, same, size, dimensions.settings_in(source, size))
        new = simplify(with_own, limits, same=same)
        if len(new.layers) == len(original.layers):
            return _Writer(new, source, same, list(original.layers)).run(source.scale), new.notes
    with_own, sizes = dimensions.remade(original, [], extent.millimetre(original))
    new = simplify(with_own, limits)
    scales = {layer.scale for layer in original.layers.values() if layer.scale}
    scale = 1 if original.sheet else scales.pop() if len(scales) == 1 else 0
    return _Writer(new, sizes_of_dimensions=sizes.times(millimetre / drawing.UNITS[new.unit])).run(scale), new.notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    scales = [[layer.scale for layer in one.layers.values()][: len(before.layers)] for one in (before, original)]
    numbers = list(original.layers)[: len(before.layers)]
    if before.unit != original.unit or scales[0] != scales[1] or numbers != list(before.layers):
        return []
    if before.symbols != original.symbols:
        return []
    were = {item.id: item for item in before.objects}
    found = [item.id for item in original.objects if item == were.get(item.id) and isinstance(item.source, Item)]
    return [*found, *(symbol.id for symbol in before.symbols)] if found else []


@dataclass
class _Writer:
    new: drawing.Drawing
    source: Document | None = None
    same: list = field(default_factory=list)
    old_layers: list = field(
        default_factory=list
    )  # the numbers of the layers in the drawing that things are the same as
    sizes_of_dimensions: dimensions.Settings | None = None

    def run(self, scale):
        self.millimetre = drawing.UNITS[self.new.unit]
        self.sizes = {}  # the edges of the symbols
        for _ in range(drawing.DEEPEST if any(map(_has_references, self.new.symbols)) else 1):
            before = dict(self.sizes)
            for symbol in self.new.symbols:
                self.sizes[symbol.id] = self.around(shape for item in symbol.children for shape in item.shapes)
            if before == self.sizes:
                break
        self.box = self.around(shape for item in self.new.objects for shape in item.shapes)
        size = (self.box[2] - self.box[0]) * self.millimetre, (self.box[3] - self.box[1]) * self.millimetre
        self.scale = scale or _round_scale(max(size[0] / PAPER[0], size[1] / PAPER[1]) / MARGIN)
        self.layers = {number: place for place, number in enumerate(sorted(self.new.layers))}
        self.types = set()  # the numbers of the line types
        self.number = FIRST_NUMBER
        self.zooms = [layer.magnification for layer in self.source.layers] if self.source else []
        self.records = []
        if self.source:
            blocks, items = self.source.tree()
            every = [item.record.get("I", 16) for item in [*items, *(item for block in blocks for item in block.items)]]
            self.number = max(every, default=self.number) + 1
        self.blocks = self.block_numbers()
        for symbol in self.new.symbols:
            self.symbol(symbol)
        if self.new.symbols:
            self.records.append(record(raw.BLOCK_END, b""))
        for item in self.new.objects:
            self.item(item)
        return b"".join(one.data for one in [*self.settings(), record(raw.SETTINGS_END, b""), *self.records])

    def around(self, shapes):
        """The left, bottom, right and top of some shapes, with what's in the symbols."""
        plain, corners = [], []
        for shape in shapes:
            if isinstance(shape, Reference) and shape.target in self.sizes:
                left, bottom, right, top = self.sizes[shape.target]
                corners += [shape.place.point((x, y)) for x in (left, right) for y in (bottom, top)]
            else:
                plain.append(shape)
        return _around([*plain, Marker("", corners)])

    def block_numbers(self):
        """The number of each symbol, where the ones from the file keep theirs."""
        found = {}
        for symbol in self.new.symbols:
            if symbol.id in self.same:
                found[symbol.id] = symbol.source.record.get("H", 6)
        free = max(found.values(), default=-1) + 1
        for symbol in self.new.symbols:
            if symbol.id not in found:
                found[symbol.id] = free
                free += 1
        return found

    def settings(self):
        """What's before the drawing in the file."""
        records = Document([]).records
        data = b"".join(one.data for one in self.source.settings) if self.source else _template()
        place = 0
        while place < len(data):
            size = struct.unpack_from("<I", data, place)[0]
            records.append(Record(data[place : place + size]))
            place += size
        layers = self.layer_records()
        found = []
        known = {one.get("H", 10) for one in records if one.kind == raw.LINE_TYPE}
        for one in records:
            if one.kind == raw.PREVIEW:
                continue  # it's a picture of how the drawing was
            if one.kind == raw.ABOUT and not self.source:
                # The program goes by these, and not the ones that are with the paper.
                number = UNIT_NUMBERS.get(self.new.unit, (OWN_UNIT,))[0]
                one = one.changed("B", 33, number).changed("f", 36, self.scale)
                one = one.changed("d", 386, self.millimetre * raw.MILLIMETRE)
            if one.kind == raw.PAPER and not self.source:
                one = self.paper(one)
            if one.kind == raw.DIMENSION_STYLE and self.sizes_of_dimensions:
                one = self.sizes_of_dimensions.record(one, self.on_paper)
            if one.kind == raw.SCREEN and not self.source:
                one = one.changed("4B", 62, *self.new.paper, SOLID)
            if one.kind == raw.LAYERS:
                current = min(one.get("H", 16), len(layers) - 1)
                found += [_line_type(*kind) for kind in self.line_types() if kind[0] not in known]
                one = one.changed("H", 10, len(layers)).changed("H", 16, current)
                found += [one, *layers]
            elif one.kind != raw.LAYER:
                found.append(one)
        return found

    def line_types(self):
        return [kind for kind in tables.LINE_TYPES if kind[0] == tables.CONTINUOUS or kind[0] in self.types]

    def layer_records(self):
        before = [one for one in self.source.settings if one.kind == raw.LAYER] if self.source else []
        found = []
        for place, number in enumerate(sorted(self.new.layers)):
            layer = self.new.layers[number]
            name = (layer.name or str(place)).encode("cp1252", "replace")[:NAME].ljust(32, b"\0")
            pen = self.pen_number(layer.colour)
            if place < len(before):
                was = before[place]
                old = self.source.layers[place]
                flags = was.data[10] & ~(raw.SHOWN | raw.SHOWN_ONLY) if old.visible != layer.visible else was.data[10]
                flags |= raw.SHOWN * (layer.visible and not old.visible)
                pen = old.pen if tables.PENS[max(old.pen, 1) % 256] == tables.PENS[pen] else pen
                found.append(was.changed("H", 10, flags).changed("I", 20, pen).changed("32s", 30, name))
                continue
            body = struct.pack("<4xHffIIH", raw.SHOWN * layer.visible, 1, 1, pen, tables.CONTINUOUS, 0)
            found.append(record(raw.LAYER, body + name))
        return found

    def paper(self, one):
        """The scale, and what lengths are measured in. The middle of the paper is always at 0,0."""
        number, ending = UNIT_NUMBERS.get(self.new.unit, (OWN_UNIT, f" {self.new.unit}"))
        one = one.changed("d", 14, self.scale).changed("H", 52, number)
        one = one.changed("12s", 226, ending.encode("cp1252")).changed("12s", 56, ending.encode("cp1252"))
        return one.changed("d", 238, self.millimetre * raw.MILLIMETRE)

    def symbol(self, symbol):
        if symbol.id in self.same:
            self.records.append(symbol.source.record)
            for item in symbol.source.items:
                self.records += [item.record, *item.parts]
        else:
            box = self.sizes[symbol.id]
            wide, high = self.point((box[2] - box[0], box[3] - box[1]))
            name = symbol.name.encode("cp1252", "replace")[:NAME]
            body = struct.pack("<H2x2d8xd12x50s2dH", self.blocks[symbol.id], 0, 0, self.scale, name, wide, high, 1)
            self.records.append(record(raw.BLOCK, body.ljust(raw.SHORTEST[raw.BLOCK] - raw.HEAD, b"\0")))
            for item in symbol.children:
                self.item(item)
        self.records.append(record(raw.BLOCK_END, b""))

    def item(self, item):
        """The records of an object, which are as they were if it hasn't changed."""
        if item.id in self.same:
            layer = self.old_layers.index(item.layer) if item.layer in self.old_layers else item.layer
            self.records += [item.source.record.changed("H", 116, layer), *item.source.parts]
            return
        self.layer = self.layers.get(item.layer, 0)
        self.zoom = self.zooms[self.layer] if self.layer < len(self.zooms) else 1
        for shape in item.shapes:
            if isinstance(shape, Area):
                self.area(shape, item.layer)
            elif isinstance(shape, Marker):
                for point in shape.points:
                    self.add([_line(self.point(point), self.point(point), 0, tables.CONTINUOUS)], [shape])
            else:
                self.add(self.parts(shape, item.layer), [shape])

    def add(self, parts, shapes, fill=0, size=1):
        """An object with some records in it."""
        if not parts:
            return
        left, bottom, right, top = self.around(shapes)
        name = f"P{self.number}".encode()
        length = raw.SHORTEST[raw.OBJECT] + sum(len(part.data) for part in parts)
        body = struct.pack("<4xBBII16s16s", 0, 1, length, self.number, PARENT, name)
        body += struct.pack("<6d", *self.point((left, bottom)), *self.point((left, bottom)), *self.point((right, top)))
        body += struct.pack("<3f4xHIH", size, size, 0, self.layer, fill, 0)
        self.records += [record(raw.OBJECT, body), *parts]
        self.number += 1

    def point(self, point):
        size = self.millimetre / self.scale * raw.MILLIMETRE * getattr(self, "zoom", 1)
        return tuple(value * size for value in point[:2])

    def on_paper(self, length):
        """In tenths of a millimetre."""
        return length * self.millimetre / self.scale * 10 * getattr(self, "zoom", 1)

    def pen_number(self, colour):
        if colour.by:
            return 0
        return (colour.number if colour.number is not None and 0 <= colour.number < 256 else 0) or 1

    def plain_pen(self, colour, layer):
        """The number of a pen for text, hatches and polylines, which can't have the layer's."""
        return self.pen_number(self.new.layers[layer].colour if colour.by and layer in self.new.layers else colour) or 1

    def pen(self, pen):
        """The number of a pen, its line type and its width."""
        width = pen.width if pen.width else (pen.weight - 1) * DOT
        return self.pen_number(pen.colour), self.line_type(pen.dashes), width * 10

    def line_type(self, dashes):
        """The program's own line type that's most like some dashes, as it doesn't take others from a file."""
        if not any(dashes):
            return tables.CONTINUOUS
        dashes = dashes * (1 + len(dashes) % 2)

        def apart(known):
            size = abs(math.log(sum(known) / sum(dashes)))
            if len(known) != len(dashes):
                return 1 + abs(len(known) - len(dashes)) + size
            return size + sum(abs(a / sum(known) - b / sum(dashes)) for a, b in zip(known, dashes, strict=True))

        number = min(DASHES, key=lambda number: apart(DASHES[number]))
        if apart(DASHES[number]) > 0.05:
            self.new.note("dash-changed: A line has the nearest style there is")
        self.types.add(number)
        return number

    def parts(self, shape, layer=None):
        """The records for a shape that's been cut down to the ones that there are."""
        if isinstance(shape, Text):
            return self.text(shape, self.plain_pen(shape.pen.colour, layer))
        if isinstance(shape, Reference):
            return self.insert(shape)
        if isinstance(shape, Dimension):
            return [dimensions.record(shape, self.plain_pen(shape.pen.colour, layer), self.point)]
        pen = self.pen(shape.pen)
        if isinstance(shape, (Arc, Ellipse)):
            return [self.arc(shape, pen)] if _is_round(shape) else []
        if isinstance(shape, Line) and len(shape.points) == 2:
            return [_line(*map(self.point, shape.points), *pen)]
        return [self.polyline(shape, (self.plain_pen(shape.pen.colour, layer), *pen[1:]))]

    def polyline(self, shape, pen, fill=(0, 1, 1)):
        flags, corners = 0, []
        if isinstance(shape, Bezier):
            flags, corners = 4, [(point, 0) for point in shape.points]
        elif isinstance(shape, Outline):
            corners = _bulges(shape)
            flags = 16 * shape.closed
        else:
            flags, corners = 16 * shape.closed, [(point, 0) for point in shape.points]
        number, line_type, width = pen
        body = struct.pack("<6xH8xff2xIIIfHH", flags, width, width, number, *fill, line_type, len(corners))
        for point, kind in corners:
            body += struct.pack("<2d12xH", *self.point(point), kind)
        return record(raw.POLYLINE, body)

    def arc(self, shape, pen):
        radii, angle = (shape.radii, shape.angle) if isinstance(shape, Ellipse) else ((shape.radius,) * 2, 0)
        cos, sin = math.cos(angle), math.sin(angle)

        def at(turn):
            x, y = radii[0] * math.cos(turn), radii[1] * math.sin(turn)
            return self.point((shape.centre[0] + x * cos - y * sin, shape.centre[1] + x * sin + y * cos))

        whole = abs(shape.end - shape.start) >= math.tau * (1 - 1e-9)
        first = at(shape.start)
        last = first if whole else at(shape.end)
        clockwise = shape.end < shape.start
        body = struct.pack("<6x6dI", *first, *self.point(shape.centre), *last, clockwise)
        return record(raw.ARC, body + struct.pack("<IHfffH", *pen, radii[0] / radii[1], math.degrees(angle) % 360, 0))

    def area(self, area, layer):
        """An area, and the line around it if that can't be part of the same thing."""
        pattern = pattern_of(area.fill)
        colour = self.plain_pen(area.fill.colour, layer)
        if not pattern:
            named = {fill.pattern: number for fill, number in FILLS if fill.pattern}
            pattern = (named[area.fill.pattern], 1) if area.fill.pattern in named else None
        rgb = self.new.rgb(area.fill.colour, layer) or (0, 0, 0)
        fill = HATCH << 24 | pattern[0] if pattern else int.from_bytes((*rgb, SOLID), "little")
        size = pattern[1] if pattern else 1
        edges = area.boundaries
        curved = not isinstance(edges[0], (list, Bezier, Outline))
        if area.pen and len(edges) == 1 and not curved:
            edge = Line(edges[0], area.pen, not area.open) if isinstance(edges[0], list) else edges[0]
            pen = self.plain_pen(area.pen.colour, layer), *self.pen(area.pen)[1:]
            self.add([self.polyline(edge, pen, (fill, colour, size))], [edge])
            return
        parts = []
        for edge in edges:
            parts += self.edges(edge, (colour, tables.CONTINUOUS, 0))
        self.add(parts, [area], fill, size)
        for edge in edges if area.pen else ():
            edge = Line(edge, area.pen, not area.open) if isinstance(edge, list) else replace(edge, pen=area.pen)
            self.add(self.parts(edge, layer), [edge])

    def edges(self, edge, pen):
        """A closed edge as lines and arcs, which is what the program fills."""
        if isinstance(edge, (Arc, Ellipse)):
            parts = [self.arc(edge, pen)] if _is_round(edge) else []
            points = [] if abs(edge.end - edge.start) >= math.tau * (1 - 1e-9) else curves.flatten(edge, math.inf)
            return [*parts, _line(self.point(points[-1]), self.point(points[0]), *pen)] if points else parts
        if isinstance(edge, Bezier):
            edge = curves.flatten(edge, (max(_size([edge])) or 1) / 1000)
        if isinstance(edge, Line):
            edge = edge.points
        if isinstance(edge, list):
            points = [point for place, point in enumerate(edge) if point != edge[place - 1]]
            pairs = zip(points, [*points[1:], *points[:1]], strict=True)
            return [_line(self.point(a), self.point(b), *pen) for a, b in pairs]
        corners = _bulges(edge)
        corners += corners[:1]
        found, place = [], 0
        while place < len(corners) - 1:
            middle = corners[place + 1] if corners[place + 1][1] else None
            after = corners[place + 1 + bool(middle)][0]
            start = corners[place][0]
            if middle:
                points = *self.point(start), *self.point(middle[0]), *self.point(after)
                body = struct.pack("<6x6dI", *points, middle[1] == 1)
                found.append(record(raw.ARC, body + struct.pack("<IHfffH", *pen, 1, 0, 0)))
            elif start != after:
                found.append(_line(self.point(start), self.point(after), *pen))
            place += 1 + bool(middle)
        return found

    def insert(self, shape):
        place = shape.place
        across, up = place.scale
        number = self.blocks[shape.target]
        name = next(symbol.name for symbol in self.new.symbols if symbol.id == shape.target)
        body = struct.pack("<6xH2d8x4dIHH", number, *self.point(place.origin), across, -up if place.mirrored else up, 1,
                           math.degrees(place.angle), self.pen_number(shape.colour), tables.CONTINUOUS, 0)  # fmt: skip
        return [record(raw.INSERT, body + name.encode("cp1252", "replace")[:NAME].ljust(34, b"\0"))]

    def text(self, shape, pen):
        if not shape.text.strip():
            return []
        font = shape.font.lower()
        name = "Times New Roman" if typefaces.is_serif(font) else "Courier New" if "courier" in font else "Arial"
        origin, off = BASELINE[shape.align]
        height = self.on_paper(shape.height) / tables.CAPITALS[typefaces.is_serif(name)]
        natural = typefaces.length_of(shape.text, name)
        length = LIMITS.length_of(shape.text) * shape.width
        size = self.on_paper(length) / (natural or 1)
        width = 0 if math.isclose(size, height * tables.EM, rel_tol=0.01) else size * tables.AVERAGE
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)

        def at(x, y):
            """A place in the text, in heights."""
            x, y = x * height * raw.MILLIMETRE / 10, y * height * raw.MILLIMETRE / 10
            return start[0] + x * cos - y * sin, start[1] + x * sin + y * cos

        start = self.point(shape.position)
        left = {"left": 0, "centre": -0.5, "right": -1}[shape.align]
        long = self.on_paper(length) / height
        places = *at(-off, UP), *at(left * long, 0.35), *at((left + 1) * long, 0.35)
        flags = 0x4000 | raw.BOLD * shape.bold | raw.ITALIC * (shape.slant > 0)
        turn = round(math.degrees(shape.angle) * 10) % 3600
        style = Style(pen, origin, turn, height, width, 1, name, flags)
        text = shape.text.encode("cp1252", "replace") + b"\0"
        return [record(raw.TEXT, struct.pack("<6x6d", *places) + style.to_bytes() + text)]


def _has_references(symbol):
    return any(isinstance(shape, Reference) for item in symbol.children for shape in item.shapes)


def _template():
    return zlib.decompress(base64.b85decode("".join(_SETTINGS.split())))


def _line(start, end, number, line_type, width=0):
    return record(raw.LINE, struct.pack("<6x4d4xIHfH", *start, *end, number, line_type, width, 0))


def _is_round(shape):
    return min(shape.radii if isinstance(shape, Ellipse) else (shape.radius,)) > 0 and shape.end != shape.start


def _bulges(outline):
    """The corners of an outline, with the middle of an arc between the ones that it joins."""
    corners = []
    for part in outline.parts:
        if isinstance(part, Arc):
            ends = [(part.centre[0] + part.radius * math.cos(turn), part.centre[1] + part.radius * math.sin(turn)) for turn in (part.start, part.end)]  # fmt: skip
            points = [(ends[0], 0), (part.centre, 2 if part.end > part.start else 1), (ends[1], 0)]
        else:
            points = [(point, 0) for point in part.points]
        size = 1e-9 * (1 + max(abs(value) for point, _ in points for value in point))
        corners += points[1:] if corners and math.dist(corners[-1][0], points[0][0]) <= size else points
    if outline.closed and len(corners) > 2 and math.dist(corners[0][0], corners[-1][0]) <= size and not corners[-2][1]:
        corners.pop()
    return corners


def _line_type(number, name, length, dots, places):
    """The record of a line type, with the dots that show it on the screen."""
    lit, start = 0, 0
    for place, end in enumerate(places):
        if place % 2 == 0:
            for dot in range(max(math.ceil(start * dots / 100) - 1, 0), math.ceil(end * dots / 100)):
                lit |= 1 << (63 - dot % 64)
        start = end
    if not 64 % dots:
        lit = sum((lit >> (64 - dots)) << shift for shift in range(0, 64, dots))
    body = struct.pack(
        "<4xHd4H10H32sHH6x", number, length, dots, 0, 0, 0, *places, *(0,) * (10 - len(places)), name.encode(), 0, 1
    )
    return record(raw.LINE_TYPE, body + struct.pack("<2Q", lit, lit))


def _round_scale(scale):
    """The next 1, 2 or 5 with some noughts after it."""
    if not scale > 0:
        return 1
    size = 10.0 ** math.floor(math.log10(scale))
    return next((step * size for step in (1, 2, 5) if step * size >= scale), 10 * size)


def _size(shapes):
    left, bottom, right, top = _around(shapes)
    return right - left, top - bottom


def _around(shapes):
    """The left, bottom, right and top of some shapes, near enough."""
    points = []
    for shape in shapes:
        if isinstance(shape, Text):
            length = LIMITS.length_of(shape.text) * shape.width
            left = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * length
            cos, sin = math.cos(shape.angle), math.sin(shape.angle)
            corners = [(x, y) for x in (left, left + length) for y in (0, shape.height)]
            points += [
                (shape.position[0] + x * cos - y * sin, shape.position[1] + x * sin + y * cos) for x, y in corners
            ]
        elif isinstance(shape, Marker):
            points += [point[:2] for point in shape.points]
        elif isinstance(shape, Reference):
            points.append(shape.place.origin[:2])
        elif isinstance(shape, (Arc, Ellipse)):
            reach = max(shape.radii) if isinstance(shape, Ellipse) else shape.radius
            points += curves.flatten(shape, reach / 50 or 1)
        elif isinstance(shape, Area):
            for edge in shape.boundaries:
                left, bottom, right, top = _around([Line(edge, Pen()) if isinstance(edge, list) else edge])
                points += [(left, bottom), (right, top)]
        elif isinstance(shape, Outline):
            left, bottom, right, top = _around(shape.parts)
            points += [(left, bottom), (right, top)]
        else:
            points += [point[:2] for point in shape.points]
    if not points:
        return 0, 0, 0, 0
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)
